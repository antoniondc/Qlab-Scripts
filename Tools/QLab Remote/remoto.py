from consulta import ask
import json,secrets,sys,time,re
from pathlib import Path
from http.server import BaseHTTPRequestHandler,HTTPServer

key=secrets.token_urlsafe(18)
ws=ask('/workspaces')['data'][0]
prefix='/workspace/'+ws['uniqueID']
last=None
deadline=0
def read(path):
    r=ask(prefix+path)
    if r['status']!='ok':raise ValueError('Verifique as permissões OSC do QLab')
    return r['data']

def flatten(items,depth=0):
    for x in items:
        yield dict(id=x['uniqueID'],name=x['listName'],num=x['number'],type=x['type'],depth=depth)
        yield from flatten(x.get('cues',[]),depth+1)

def run(d):
    global last,deadline
    if 'point' in d:
        stage,region,sub,index=d['point']
        if not all(re.fullmatch(r'[\w .-]+',v) for v in (stage,region)) or min(int(sub),int(index))<0:
            raise ValueError('Confira os nomes e índices')
        path=f'/settings/video/stage/{stage}/region/{region}/subregionIndex/{int(sub)}/controlPointIndex/{int(index)}'
        old=read(path)
        if 'xy' in d:
            if old!=d['old']:raise ValueError('Ponto mudou. Leia novamente.')
            x,y=d['xy']
            ask(prefix+path,int(x),int(y))
            time.sleep(.1)
        return {'value':read(path)}
    lists=[x for x in read('/cueLists') if x['type']=='Cue List']
    current=next(x for x in lists if x['uniqueID']==(d.get('list') or lists[0]['uniqueID']))
    uid=current['uniqueID']
    base='/cue_id/'+uid
    rows=list(flatten(current['cues']))
    head=read(base+'/playheadID')
    action=d.get('action')
    if action:
        if d.get('list')!=uid or head!=d.get('head') or time.monotonic()<deadline:
            raise ValueError('Posição mudou ou comando muito rápido')
        deadline=time.monotonic()+0.4
        if action in ('previous','next'):
            ask(prefix+base+'/playhead/'+action)
            last=None
        elif action=='go':
            cue=next(x for x in rows if x['id']==head)
            active=read('/runningOrPausedCues/uniqueIDs')
            ask(prefix+base+'/go')
            last=(uid,cue) if cue['num'] and head not in active and cue['type'] in ('Audio','Video','Text') else None
        elif action=='undo' and last and last[0]==uid and last[1]['id']==d.get('undo'):
            cue=last[1]
            if cue not in rows or cue['id'] not in read('/runningOrPausedCues/uniqueIDs'):
                raise ValueError('Cue não está mais ativo')
            last=None
            ask(prefix+'/cue_id/'+cue['id']+'/stop')
            ask(prefix+base+'/playhead',cue['num'])
        else:raise ValueError('Comando indisponível')
        time.sleep(.08)
        head=read(base+'/playheadID')
    active=list(flatten(read('/runningOrPausedCues/shallow')))
    undo=last[1] if last and last[0]==uid and any(x['id']==last[1]['id'] for x in active) else None
    return dict(workspace=ws['displayName'],lists=[ [x['uniqueID'],x['listName']] for x in lists],list=uid,rows=rows,head=head,active=active,undo=undo,stages=read('/settings/video/stages'))

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def reply(self,body,mime):
        self.send_response(200)
        self.send_header('Content-Type',mime+'; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.send_header('Content-Security-Policy',"frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        self.reply(Path(__file__).with_name('index.html').read_bytes(),'text/html')
    def do_POST(self):
        if self.headers.get('X-Key')!=key:return self.send_error(403)
        try:result=run(json.loads(self.rfile.read(min(2048,int(self.headers['Content-Length'])))))
        except Exception as e:result={'error':str(e) or 'Confira a lista e o workspace'}
        self.reply(json.dumps(result).encode(),'application/json')
if __name__=='__main__':
    host=sys.argv[1] if len(sys.argv)>1 else '127.0.0.1'
    server=HTTPServer((host,8795),Handler)
    print('http://'+host+':8795/#'+key,flush=True)
    server.serve_forever()
