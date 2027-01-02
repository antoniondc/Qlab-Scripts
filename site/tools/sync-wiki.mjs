import {readFileSync,writeFileSync,readdirSync,mkdirSync,copyFileSync,existsSync,mkdtempSync} from 'node:fs'
import {resolve,relative,dirname,basename,join} from 'node:path'
const root=resolve(process.argv[2]||'../../Qlab-Scripts.wiki')
import {createHash} from 'node:crypto'
const pages=new Map(), media=new Map()
const digest=file=>createHash('sha256').update(readFileSync(file)).digest('hex')
const known=new Map(readdirSync('public/images').map(name=>[digest(join('public/images',name)),name]))
const names={'Installation and update':'Installation','Recovery and Troubleshooting':'Recovery','Recall Scripts':'Recalls','QLab Show-Logger':'Show-Logger','QLab Exchange':'Exchange','QLab Remote':'Remote'}
for(const folder of ['','Scripts','Coding']){
 for(const file of readdirSync(join(root,folder))){
  if(!file.endsWith('.md')||file.startsWith('_'))continue
  const name=basename(file,'.md').replace(/^\d+\. /,'')
  const slug=names[name]||name.replaceAll(' ','-')
  if([...pages.values()].includes(slug))throw Error('Duplicate '+slug)
  pages.set(join(folder,file),slug)
 }
}
function link(file,url){
 if(/^(https?:|mailto:|#)/.test(url))return url
 const [path,hash]=url.split('#')
 const local=relative(root,resolve(root,dirname(file),decodeURIComponent(path)))
 const suffix=hash?'#'+hash:''
 if(local.startsWith('Imagens/')&&existsSync(join(root,local))){
  const hash=digest(join(root,local))
  const name=known.get(hash)||'review-'+hash.slice(0,16)+'.'+local.split('.').pop().toLowerCase()
  media.set(local,name)
  return '/Qlab-Scripts/images/'+name+suffix
 }
 const slug=pages.get(local)||pages.get('Scripts/'+basename(local))
 if(!slug)throw Error(file+' -> '+url)
 return '/Qlab-Scripts/docs/'+slug+'/'+suffix
}
// Convert the wiki's simple flowcharts to accessible, offline relationships.
function flow(_,content){
 const labels=new Map([...content.matchAll(/(\w+)\["([^"]+)"\]/g)].map(m=>[m[1],m[2]]))
 return content.trim().split('\n').slice(1).map(line=>{
  const edge=line.replace(/\["[^"]+"\]/g,'').trim().match(/^(\w+) -->\s*(?:\|([^|]+)\|\s*)?(\w+)$/)
  if(!edge)throw Error(line)
  const [,a,verb,b]=edge
  return '- **'+labels.get(a)+'** → '+(verb?verb+' ':'')+labels.get(b)
 }).join('\n')
}
const output=new Map()
for(const [file,slug] of pages){
 const md=readFileSync(join(root,file),'utf8')
 .replace(/\*\*📋 Project\*\*\n\n- \[QLab 3\]\(7.%20QLab-3.md\)/,pages.has('7. QLab-3.md')?'$&':'')
 .replace(/\]\(([^)\n]+)\)/g,(_,url)=>']('+link(file,url)+')')
 .replace(/```mermaid\n([\s\S]*?)```/g,flow)
 output.set(slug,md)
}
// Keep CMS-managed files intact. Review and merge the import separately.
mkdirSync('.wiki-import',{recursive:true})
const preview=mkdtempSync('.wiki-import/review-')
mkdirSync(join(preview,'src/docs/en'),{recursive:true})
for(const [slug,md] of output)writeFileSync(join(preview,'src/docs/en',slug+'.md'),md)
for(const [file,name] of media){
 const dest=join(preview,'public/images',name)
 mkdirSync(dirname(dest),{recursive:true})
 copyFileSync(join(root,file),dest)
}
console.log(preview,output.size+' pages, '+media.size+' assets')
