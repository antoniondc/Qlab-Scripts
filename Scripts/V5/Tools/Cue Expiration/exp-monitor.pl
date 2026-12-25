use strict;
use warnings;
use IO::Socket::INET;
use JSON::PP;
use Time::HiRes qw(time sleep);
my ($ws,$dir,$pid,$mode)=@ARGV;
my ($src,$list,$audio,$pos,$advance,%deps);
my $label = ($mode//'') eq 'move' ? 'MOVE_PLAYHEAD' : 'diagnostic';
my ($sample,$blocked);
my $panic=0;
my %trace;
sub trace_event {
 my ($id,$event)=@_;
 return if ($trace{$id}//'') eq $event;
 $trace{$id}=$event;
 warn scalar(localtime)." $id $event\n" if $0 =~ /exp-monitor[.]pl$/;
}
sub status {
 open my $fh,'>',"$dir/$pid.tmp" or die $!;
 print $fh "ATIVA · $label · ".(scalar keys %deps)." cues · $_[0]";
 close $fh; rename "$dir/$pid.tmp","$dir/$pid.state" or die $!;
}
sub current {
 open my $f,'<',"$dir/current" or return 0;
 return scalar(<$f>) eq $pid;
}
sub inhibit {
 $blocked=$src; undef $sample; $panic++;
 status("Panic/Stop · aguardando nova execução");
}
$SIG{PIPE}='IGNORE';
my $sock;
sub str { my $s=shift."\0"; return $s.("\0"x((-length $s)%4)) }
my %lastRead;
my $buffer='';
sub ask {
 my ($a,$arg)=@_;
 # Avoid duplicate OSC reads inside QLab's short suppression window.
 if(!defined $arg){
  my $wait=0.115-(time()-($lastRead{$a}//0));
  sleep $wait if $wait>0;
  $lastRead{$a}=time();
 }
 my $packet=str($a);
 if($a eq '/alwaysReply'){ $packet.=str(',i').pack('N',1) }
 elsif(defined $arg){die unless $mode eq 'move' && $a eq $advance && $arg eq 'advance'; $packet.=str(',')}
 else{$packet.=str(',')}
 $packet =~ s/\xdb/\xdb\xdd/g; $packet =~ s/\xc0/\xdb\xdc/g;
 warn "$a\n" if $ENV{EXP_TRACE};
 local $SIG{ALRM}=sub{die "OSC timeout $a\n"};
 alarm 3;
 $sock->print("\xc0$packet\xc0") or die $!;
 while(1){
  while(index($buffer,"\xc0") < 0){sysread($sock,my $chunk,8192) or die "OSC offline";$buffer.=$chunk}
  my $frame=substr($buffer,0,index($buffer,"\xc0")+1,"");chop $frame; next unless length $frame;
  $frame =~ s/\xdb\xdc/\xc0/g; $frame =~ s/\xdb\xdd/\xdb/g;
  my ($addr)=split /\0/,$frame;
  if($addr =~ m{^/qlab/event/}){inhibit(); next}
  die "Unexpected $addr" unless $addr eq "/reply$a";
  $frame =~ s/^[^{]+//s; $frame =~ s/\0+$//;
  my $r=decode_json($frame); alarm 0;
  die "$a failed" unless $r->{status} eq 'ok';
  die "Different workspace" if $r->{workspace_id} && $r->{workspace_id} ne $ws;
  return $r->{data};
 }
}
sub valid {
 my $notes=ask("/cue_id/$src/notes");
 my @flags=grep { /^\h*EXP::/i } split /\R/,$notes;
 return @flags && !(grep { !/^\h*EXP::\h*TRUE\h*$/i } @flags) &&
 ask("/cue_id/$src/cueTargetID") eq $audio;
}
# A sample belongs only to the current uninterrupted standby position.
sub observe {
 my ($id,$epoch)=@_;
 my $base="/cue_id/$id";
 my $paused=ask("$base/isPaused");
 my $active=$paused || ask("$base/isRunning");
 return if $epoch!=$panic;
 if(defined $blocked){
  undef $blocked unless $active;
  return;
 }
 if($active){
  if($paused){undef $sample;return}
  trace_event($id,"playing") if !defined $sample;
  my $stamp=time();
  my $t=ask("$base/actionElapsed");
  my $left=ask("$base/duration")-$t;

  return if $epoch!=$panic;
  # QLab may reset elapsed between the running and elapsed reads.
  if($t<=0 && $sample && defined $sample->{end} && !ask("$base/isRunning")){return}
  undef $sample;
  return if $t<=0 || $left<0 || $left>=0.35;
  trace_event($id,"near end");
  $sample={end=>$stamp+$left};
  return;
 }
 my $s=$sample or return;


 if(defined $s->{due}){
  return if time()<$s->{due};
  if(time()-$s->{due}<0.4 && $epoch==$panic){
   trace_event($id,"expired");
   undef $sample;
   return 1;
  }
 }elsif(time()>=$s->{end}-0.02 && time()<$s->{end}+0.40){
  $s->{due}=time()+0.2;
  return;
 }
 undef $sample;
 return;
}
sub tick {
 my $epoch=$panic;
 my $key=ask('/playbackPositionID');
 if(!defined($src) || $key ne $src){
  undef $sample;
  undef $blocked;
  $src=$key;
 }
 return if $epoch!=$panic;
 my $dep=$deps{$src} or return;
 ($audio,$list)=@$dep{qw(targetID cueListID)};
 return unless observe($audio,$epoch) && $epoch==$panic;
 $pos="/cue_id/$list/playbackPositionID";
 warn "confirmed $src\n";
 my $cont=ask("/cue_id/$src/continueMode");
 return unless defined $cont && $cont =~ /^[012]$/;
 $advance="/cue_id/$list/playbackPosition/".($cont==0 ? "next" : "nextSequence");
 return unless valid() && !ask("/cue_id/$src/isRunning") &&
 ask('/playbackPositionID') eq $src && !ask("/cue_id/$audio/isPaused") &&
 !ask("/cue_id/$audio/isRunning") && ask($pos) eq $src &&
 $epoch==$panic && current();

 if($mode ne 'move'){status("Candidato $src"); return}
 ask($advance,'advance');
 my $dest=ask($pos);
 trace_event($src,"$advance -> $dest");
 status($dest eq $src ? "Posição inalterada $src" : "Playhead $dest");
}
sub configure {
 my ($index)=@_;
 die "Invalid config" unless $index->{workspaceID} eq $ws && $index->{enabled} && $index->{version} eq '1.0';
 for my $dep (@{$index->{dependencies}}){
  for (@$dep{qw(cueID targetID cueListID)}){die "Invalid ID" unless defined && /^[A-Fa-f0-9-]{36}$/}
  die "Duplicate" if $deps{$dep->{cueID}};
  $deps{$dep->{cueID}}=$dep;

 }
}
unless(caller){
 $sock=IO::Socket::INET->new(PeerAddr=>'127.0.0.1',PeerPort=>53000,Proto=>'tcp',Timeout=>3) or die $!;
 ask("/workspace/$ws/connect");ask('/alwaysReply');
 ask("/listen/$_") for qw(panicAll hardStopAll stopAll resetAll);
 my $index=JSON::PP->new->decode(ask('/cue/EXP.CONFIG/notes'));
 configure($index);
 status('aguardando');
 while(current()){
  eval { tick(); 1 } or do {
   my $why=$@; alarm 0;
   warn scalar(localtime)." $why";
   die $why unless $why =~ /OSC timeout/ && current();
   # Never retry an advance. Drop the old sample and all pending replies.
   undef $sample; undef $src; undef $blocked; $buffer='';
   close $sock;
   sleep 0.3;
   $sock=IO::Socket::INET->new(PeerAddr=>'127.0.0.1',PeerPort=>53000,Proto=>'tcp',Timeout=>3) or die $!;
   ask("/workspace/$ws/connect");ask('/alwaysReply');
   ask("/listen/$_") for qw(panicAll hardStopAll stopAll resetAll);
   status('OSC reconectado · aguardando');
  };
  sleep 0.12;
 }
}
1;
