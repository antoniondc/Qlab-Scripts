import {readFileSync,readdirSync,existsSync} from 'node:fs'
const pages=new Map()
for(const file of readdirSync('dist',{recursive:true}).filter(p=>p.endsWith('index.html'))){
 const html=readFileSync('dist/'+file,'utf8')
 pages.set('/Qlab-Scripts/'+file.slice(0,-10),html)
}
const errors=new Set()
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
  const target=pages.get(path)
  if(!target&&(!path.startsWith('/Qlab-Scripts/')||!existsSync('dist/'+path.slice('/Qlab-Scripts/'.length))))errors.add(page+' → '+path)
  if(target&&url.hash&&!target.includes('id="'+decodeURIComponent(url.hash.slice(1))+'"'))errors.add(page+' → '+path+url.hash)
 }
}
console.log(pages.size+' pages, '+errors.size+' broken links')
for(const error of errors)console.error(error)
if(errors.size)process.exitCode=1
