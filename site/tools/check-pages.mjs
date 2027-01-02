import {readFileSync,readdirSync,existsSync} from 'node:fs'
import {createHash} from 'node:crypto'
const usedImages=new Set()
const pages=new Map()
for(const file of readdirSync('dist',{recursive:true}).filter(p=>p.endsWith('index.html'))){
 const html=readFileSync('dist/'+file,'utf8')
 pages.set('/Qlab-Scripts/'+file.slice(0,-10),html)
}
const errors=new Set()
// English guides and their Portuguese counterparts share technical examples.
for(const name of readdirSync('src/docs/en')){
 if(!name.endsWith('.md')||name==='Contents.md')continue
 if(!readFileSync('src/docs/en/'+name,'utf8').startsWith('---'))continue
 const en=readFileSync('src/docs/en/'+name,'utf8').replace(/^---[\s\S]*?\n---\n/,'')
 const pt=readFileSync('src/docs/pt/'+name,'utf8')
 for(const [label,pattern] of Object.entries({
  examples:/```[\s\S]*?```|`[^`\n]+`/g,
  versions:/\b\d+\.\d+\.\d+\b/g,
  alerts:/^> \[!\w+\]/gm,
  sections:/^#{2,6} /gm,
  media:/!\[[^\]]*\]\([^)]+\)/g
 })){
  const values=text=>JSON.stringify((text.match(pattern)||[]).map(v=>v.replace(/^!\[[^\]]*\]/,'')))
  if(values(en)!==values(pt))errors.add(name+' translation mismatch in '+label)
 }
}
const base='/Qlab-Scripts/'
const oldIndex=base+'docs/Contents/'
if(!pages.get(oldIndex)?.includes('content="0;url='+base+'"'))errors.add('Missing Contents redirect')
for(const [page,html] of pages){
 if(page===oldIndex)continue
 if(/<blockquote>\s*<p>(?:\[!\w+\]|⚠)/i.test(html))errors.add(page+' unformatted callout')
 if(!html.includes('🚀</span>'))errors.add(page+' missing Contents category icon')
 if(page.endsWith('/docs/Add-Cue/')&&!html.includes('data-kind="IMPORTANT"'))errors.add(page+' missing important callout')
 const pt=page.startsWith(base+'pt/')
 const home=base+(pt?'pt/':'')
 const suffix=page.slice(home.length)
 for(const lang of ['en','pt']){
  const href=base+(lang==='pt'?'pt/':'')+suffix
  if(!html.includes(`href="${href}" hreflang="${lang}"`))errors.add(page+' missing '+lang+' alternative')
 }
 if(!suffix){
  const nav=html.match(/<nav>(.*?)<\/nav>/s)?.[1]||''
  if(!nav||/href="#(start|apps|guia)"/.test(nav))errors.add(page+' home navigation')
 }
 if(html.includes('href="'+oldIndex+'"'))errors.add(page+' links to obsolete index')
 for(const [,ref] of html.matchAll(/(?:href|src)="([^"]+)"/g)){
  const url=new URL(ref,'https://local'+page)
  if(url.origin!=='https://local')continue
  const path=decodeURIComponent(url.pathname)
  if(path.startsWith(base+'images/'))usedImages.add(path.slice((base+'images/').length))
  const target=pages.get(path)
  if(!target&&(!path.startsWith('/Qlab-Scripts/')||!existsSync('dist/'+path.slice('/Qlab-Scripts/'.length))))errors.add(page+' → '+path)
  if(target&&url.hash&&!target.includes('id="'+decodeURIComponent(url.hash.slice(1))+'"'))errors.add(page+' → '+path+url.hash)
 }
}
const hashes=new Map()
for(const name of readdirSync('public/images')){
 if(name.endsWith('.json'))continue
 if(!/^[a-z0-9]+(-[a-z0-9]+)*\.(png|gif|svg|jpg|webp|mp4)$/.test(name))errors.add('Invalid image name '+name)
 if(!usedImages.has(name))errors.add('Unused image '+name)
 const hash=createHash('sha256').update(readFileSync('public/images/'+name)).digest('hex')
 if(hashes.has(hash))errors.add('Duplicate media '+name+' and '+hashes.get(hash))
 hashes.set(hash,name)
}
console.log(pages.size+' pages, '+errors.size+' validation errors')
for(const error of errors)console.error(error)
if(errors.size)process.exitCode=1
