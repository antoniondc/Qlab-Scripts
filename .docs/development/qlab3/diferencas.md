# Diferenças do AppleScript

Código, tipo, acesso e assinatura. Travessão indica ausência naquele contexto.

Contexto|Categoria|Termo|QLab 4.7|QLab 3.2.15
---|---|---|---|---
|class|light cue|LITq   cue |—
|class|light dashboard|qLDb   item |—
|class|network cue|NETq   cue |—
|class|osc cue|—|OSCq   cue 
|class|override controller|qOvC   item |—
|class|preferences controller|qPrC   item |—
|class|text cue|TTLq   cue |—
|class|titles cue|—|TTLq   video cue 
|command|clear|QLabldcl direct-parameter::light dashboard|—
|command|collapse|QLabcoll direct-parameter::group cue|—
|command|collateAndStart|QLablxcs direct-parameter::light cue|—
|command|expand|QLabexpd direct-parameter::group cue|—
|command|movePlayheadDown|QLabmvpd direct-parameter::specifier|—
|command|movePlayheadDownASequence|QLabmvsd direct-parameter::specifier|—
|command|movePlayheadUp|QLabmvpu direct-parameter::specifier|—
|command|movePlayheadUpASequence|QLabmvsu direct-parameter::specifier|—
|command|newCueWithAll|QLabldna direct-parameter::light dashboard|—
|command|newCueWithChanges|QLabldnc direct-parameter::light dashboard|—
|command|prune|QLabprun direct-parameter::light cue|—
|command|recordAllToLatest|QLabldrl direct-parameter::light dashboard|—
|command|recordAllToSelected|QLabldrs direct-parameter::light dashboard|—
|command|redo|QLabredo direct-parameter::specifier|—
|command|removeLightCommandsMatching|QLablxrl direct-parameter::cue,parameter:command:text|—
|command|replaceLightCommand|QLablxur direct-parameter::cue,parameter:oldCommandText:text,parameter:newCommandText:text|—
|command|revert|QLabldrv direct-parameter::light dashboard|—
|command|setLight|QLablxsl direct-parameter::specifier,parameter:selector:text,parameter:value:|—
|command|undo|QLabundo direct-parameter::specifier|—
|command|updateLatestCue|QLabldul direct-parameter::light dashboard|—
|command|updateLightCommand|QLablxul direct-parameter::cue,parameter:selector:text,parameter:value:real|—
|command|updateOriginatingCues|QLablduo direct-parameter::light dashboard|—
|command|updateSelectedCues|QLabldus direct-parameter::light dashboard|—
|enumeration|light dashboard view mode|LDvm |—
|record-type|range record|RNGr |—
|record-type|rgba color record|RGBc |—
|record-type|slice marker record|aSmr |—
|record-type|text format record|TTLt |—
application|property|overrides|qOve override controller r |—
application|property|preferences|qPrf preferences controller r |—
audio cue|property|last slice infinite loop|qInl boolean |—
audio cue|property|last slice play count|qLCl integer |—
audio cue|property|lock fade to cue|qIFk enabled disabled |—
audio cue|property|slice markers|qASm type::slice marker record|—
camera cue|property|full surface|qFSf boolean |—
cue|property|current duration|qTDt real r |—
cue|property|parent list|qPrl cue r |—
cue|property|q color|qCol text |—
cue|property|temp duration|qTDu real |—
cue|property|timecode bits|qtcB integer |—
cue|property|timecode frames|qtcF integer |—
cue|property|timecode hours|qtcH integer |—
cue|property|timecode minutes|qtcM integer |—
cue|property|timecode seconds|qtcS integer |—
cue|property|timecode show as timecode|qtcT boolean |—
cue list|property|playhead|qPLH cue |—
fade cue|property|audio fade mode|qAba absolute relative |—
fade cue|property|video fade mode|qAbv absolute relative |—
group modes|enumerator|timeline|qGFT |—
light cue|property|always collate|qAlc boolean |—
light cue|property|command text|qClx text |—
light cue|property|submaster|qSlx boolean |—
light dashboard|property|dashboard fade time|qLDs real |—
light dashboard|property|dashboard mode|qLDm light dashboard view mode |—
light dashboard|property|dashboard visibility|qLDv boolean |—
light dashboard view mode|enumerator|sliders|LDvs |—
light dashboard view mode|enumerator|tiles|LDvt |—
network cue|property|custom message|qCuM text |—
network cue|property|osc message type|qOSc osc type |—
network cue|property|patch|qPOh integer |—
network cue|property|q_command|qCQm number |—
network cue|property|q_num|qCuN text |—
network cue|property|q_params|qCuP text |—
network cue|property|udp message|qCuD text |—
osc cue|property|custom message|—|qCuM text 
osc cue|property|osc message type|—|qOSc osc type 
osc cue|property|patch|—|qPOh integer 
osc cue|property|q_command|—|qCQm number 
osc cue|property|q_num|—|qCuN text 
osc cue|property|q_params|—|qCuP text 
osc cue|property|udp message|—|qCuD text 
override controller|property|artnet enabled|qANE boolean |—
override controller|property|midi input enabled|qMIE boolean |—
override controller|property|midi output enabled|qMOE boolean |—
override controller|property|msc input enabled|qMTO boolean |—
override controller|property|msc output enabled|qMTI boolean |—
override controller|property|osc input enabled|qOIE boolean |—
override controller|property|osc output enabled|qOOE boolean |—
override controller|property|overrides visibility|qOvv boolean |—
override controller|property|sysex input enabled|qSIE boolean |—
override controller|property|sysex output enabled|qSOE boolean |—
override controller|property|timecode input enabled|qTIE boolean |—
override controller|property|timecode output enabled|qTOE boolean |—
preferences controller|property|live fade preview|qLFP boolean |—
range record|property|rangeLength|RNGl type::integer,type::text|—
range record|property|rangeOffset|RNGi type::integer,type::text|—
removeLightCommandsMatching|parameter|command|lxcs text |—
replaceLightCommand|parameter|newCommandText|lxcn text |—
replaceLightCommand|parameter|oldCommandText|lxco text |—
rgba color record|property|alpha|RGBa real |—
rgba color record|property|blue|RGBb real |—
rgba color record|property|green|RGBg real |—
rgba color record|property|red|RGBr real |—
setLight|parameter|selector|lxcs text |—
setLight|parameter|value|lxcv    yes type::real,type::text|—
slice marker record|property|playCount|aSlp integer |—
slice marker record|property|time|aSlt real |—
text cue|property|custom quartz file|qQFi file |—
text cue|property|do video effect|qCuR boolean |—
text cue|property|fixed width|qTfw number |—
text cue|property|full screen|qFSc boolean |—
text cue|property|full surface|qFSf boolean |—
text cue|property|layer|qLay integer |—
text cue|property|live text|qLTx text |—
text cue|property|live text alignment|qLTa text |—
text cue|property|live text format|qLTf type::text format record|—
text cue|property|live text output size|qLTs  r type::number|—
text cue|property|opacity|qOpa real |—
text cue|property|preserve aspect ratio|qPAs boolean |—
text cue|property|scale x|qScX real |—
text cue|property|scale y|qScY real |—
text cue|property|text|qTxt text |—
text cue|property|text alignment|qTxa text |—
text cue|property|text format|qTxf type::text format record|—
text cue|property|text output size|qTxs  r type::number|—
text cue|property|translation x|qTrX real |—
text cue|property|translation y|qTrY real |—
text format record|property|backgroundRgbaColor|TTLb rgba color record |—
text format record|property|fontFamily|TTLm text |—
text format record|property|fontName|TTLn text |—
text format record|property|fontSize|TTLs real |—
text format record|property|fontStyle|TTLe text |—
text format record|property|lineSpacing|TTLh real |—
text format record|property|range|TTLr range record |—
text format record|property|rgbaColor|TTLc rgba color record |—
text format record|property|strikethroughRgbaColor|TTLg rgba color record |—
text format record|property|strikethroughStyle|TTLi text |—
text format record|property|underlineRgbaColor|TTLu rgba color record |—
text format record|property|underlineStyle|TTLd text |—
text format record|property|wordIndex|TTLw integer |—
titles cue|property|live text|—|qLTx text 
titles cue|property|text|—|qTxt text 
updateLightCommand|parameter|selector|lxcs text |—
updateLightCommand|parameter|value|lxcv real   yes |—
video cue|property|full surface|qFSf boolean |—
video cue|property|integrated fade|qIFA enabled disabled |—
video cue|property|last slice infinite loop|qInl boolean |—
video cue|property|last slice play count|qLCl integer |—
video cue|property|lock fade to cue|qIFK enabled disabled |—
video cue|property|slice markers|qASm type::slice marker record|—
workspace|property|current light dashboard|qCLD light dashboard r |—
workspace|property|live fade preview|—|qLFP enabled disabled 
