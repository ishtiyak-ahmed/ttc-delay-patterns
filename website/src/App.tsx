import { useEffect, useRef, useState } from 'react'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import captures from './data/report-captures.json'
import { FigureGraphic, FigureValues, ScopeTable, SourceLinks, Provenance } from './Charts'
import { figureInfo } from './figure-catalog'
import type { FigureId } from './figure-catalog'

const repository='https://github.com/ishtiyak-ahmed/ttc-delay-patterns'
const isNotes=window.location.pathname.includes('technical-notes')
const narrative=(isNotes?await import('../content/technical-notes.md?raw'):await import('../content/ttc-publication.md?raw')).default
const opening=narrative.split(/^## /m)[0].trim()
const mainIds=['overview','findings','pipeline','enrichment','modeling','methodology','report','reproducibility']
const notesIds=['source-provenance','ingestion-recovery','cleaning-eligibility','code-enrichment','grains-sql','definitions','power-bi','validation']
const slug=(x:string)=>x.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')
const sections=narrative.split(/^## /m).slice(1).map((s,i)=>({id:(isNotes?notesIds:mainIds)[i],title:s.split('\n')[0],body:s.slice(s.indexOf('\n')+1).trim()}))
const toc=sections.map(s=>({...s,children:[...s.body.matchAll(/^### (.+)$/gm)].map(m=>({label:m[1],id:`${s.id}-${slug(m[1])}`}))}))
type Enlarged={kind:'figure';id:FigureId}|{kind:'capture';id:number}|null

export default function App(){
 const [menu,setMenu]=useState(false),[contents,setContents]=useState(false),[narrow,setNarrow]=useState(()=>window.innerWidth<1100),[active,setActive]=useState(sections[0].id),[enlarged,setEnlarged]=useState<Enlarged>(null)
 const header=useRef<HTMLElement>(null),dialog=useRef<HTMLDialogElement>(null)
 useEffect(()=>{
  const update=()=>{setNarrow(window.innerWidth<1100);document.documentElement.style.setProperty('--header-height',`${header.current?.getBoundingClientRect().height??56}px`)}
  update();const ro=new ResizeObserver(update);if(header.current)ro.observe(header.current);window.addEventListener('resize',update)
  let ticking=false
  const scroll=()=>{if(ticking)return;ticking=true;requestAnimationFrame(()=>{const top=(header.current?.getBoundingClientRect().height??56)+95;let current=sections[0].id;document.querySelectorAll<HTMLElement>('.section[id],.section h3[id]').forEach(s=>{if(s.getBoundingClientRect().top<=top)current=s.id});setActive(current);ticking=false})}
  const target=()=>{const el=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(el)requestAnimationFrame(()=>el.scrollIntoView({behavior:'instant'}));scroll()}
  document.fonts.ready.then(target);window.addEventListener('hashchange',target);window.addEventListener('scroll',scroll,{passive:true});scroll()
  return()=>{ro.disconnect();window.removeEventListener('resize',update);window.removeEventListener('scroll',scroll);window.removeEventListener('hashchange',target)}
 },[])
 useEffect(()=>{if(enlarged){dialog.current?.showModal()}else if(dialog.current?.open)dialog.current.close()},[enlarged])
 useEffect(()=>{if(narrow&&!contents)return;const rail=document.querySelector<HTMLElement>('aside.toc');const link=rail?.querySelector<HTMLElement>('a[aria-current="location"]');if(rail&&link){const r=rail.getBoundingClientRect(),a=link.getBoundingClientRect();if(a.bottom>r.bottom)rail.scrollTop+=a.bottom-r.bottom+12;else if(a.top<r.top)rail.scrollTop-=r.top-a.top+12}},[active,narrow,contents])

 function go(id:string){setContents(false);requestAnimationFrame(()=>{location.hash=id;const el=document.getElementById(id);el?.scrollIntoView({behavior:'instant'});el?.focus({preventScroll:true})})}
 function figure(id:FigureId){const [title,caption]=figureInfo[id];return <figure className="technical-figure" data-figure={id} key={id} id={({pipeline:"sub-pipeline-architecture",enrichment:"sub-enrichment-results",concentration:"sub-finding-1-bus-delay-minutes-are-concentrated-in-long-duration-records",subway:"sub-finding-2-zero-minute-records-dominate-subway-incident-frequency",persistence:"sub-finding-3-subway-line-leadership-differs-by-measure-and-month"} as Partial<Record<FigureId,string>>)[id]}><figcaption>{title}</figcaption><div className="diagram-scroll" tabIndex={0} aria-label={`Scrollable ${title}; use Enlarge for full resolution`}><button type="button" className="diagram-enlarge" onClick={()=>setEnlarged({kind:'figure',id})} aria-label={`Enlarge ${title}`}><span>Enlarge figure ↗</span><FigureGraphic id={id} compact/></button></div><p className="caption">{caption} <a href={isNotes?'#validation':'technical-notes.html#validation'}>Evidence and definitions</a>.</p>{['concentration','subway','persistence','enrichment'].includes(id)&&<details><summary>Read exact figure values</summary><div className="table-scroll" tabIndex={0} role="region" aria-label={`Exact values for ${title}`}><FigureValues id={id}/></div></details>}</figure>}
 function capture(id:number){const c=captures.find(c=>c.id===id)!;return <figure className="report-panel" data-capture={id} id={`report-page-${id}`}><p className="capture-label">Report page {id} · {c.page} · Windows-validated capture</p><button className="capture-enlarge" onClick={()=>setEnlarged({kind:'capture',id})} aria-label={`Enlarge ${c.page}`}><img src={`/report-captures/${c.file}`} width={c.width} height={c.height} alt={c.alt}/><span>Enlarge original capture ↗</span></button><figcaption>{c.caption}</figcaption></figure>}
 function body(text:string,sectionId:string){return text.split(/\[\[figure:([a-z0-9]+)\]\]/g).map((part,i)=>{
  if(i%2){if(part==='scope')return <ScopeTable key={i}/>;if(part==='sources')return <SourceLinks key={i}/>;if(part==='provenance')return <Provenance key={i}/>;if(part.startsWith('capture'))return <div key={i}>{capture(Number(part.slice(7)))}</div>;if(part in figureInfo)return figure(part as FigureId);return null}
  return <ReactMarkdown key={i} remarkPlugins={[remarkGfm]} components={{h3:({children})=><>{!isNotes&&String(children)==='Interpretation Limits'&&<span id="limitations" className="edition-anchor-fallback"/>}{!isNotes&&String(children)==='Conclusion'&&<span id="conclusion" className="edition-anchor-fallback"/>}<h3 id={`${sectionId}-${slug(String(children))}`} tabIndex={-1}>{children}</h3></>,h4:({children})=><h4>{children}</h4>,table:({children})=><div className="table-scroll" tabIndex={0} role="region" aria-label={isNotes?'Technical contract table':'Case-study evidence table'}><table><caption className="sr-only">{sections.find(s=>s.id===sectionId)?.title}: evidence and contract table</caption>{children}</table></div>}}>{part}</ReactMarkdown>
 })}
 const zoomFigure=enlarged?.kind==='figure'?figureInfo[enlarged.id]:null
 const zoomCapture=enlarged?.kind==='capture'?captures.find(c=>c.id===enlarged.id):null
 return <>
  <a className="skip" href="#main">Skip to content</a>
  <header ref={header}><div className="header-inner"><a className="brand" href="/">Ishtiyak Ahmed</a><button className="menu-toggle" aria-controls="publication-nav" aria-expanded={menu} onClick={()=>setMenu(!menu)}>Menu <span aria-hidden="true">⌄</span></button><nav id="publication-nav" className={`site-nav ${menu?'is-open':''}`} aria-label="Publication navigation"><span className="portfolio-placeholder" aria-disabled="true" title="Portfolio URL has not yet been supplied">Portfolio <small>(soon)</small></span><a href="/" aria-current={!isNotes?'page':undefined}>Case study</a><a href="technical-notes.html" aria-current={isNotes?'page':undefined}>Technical Notes</a><a href="https://github.com/ishtiyak-ahmed">GitHub profile</a><a href="https://www.linkedin.com/in/ishtiyaka/">LinkedIn</a></nav></div></header>
  <div className="publication-layout"><main id="main"><div className="title-block" id="top"><h1>{isNotes?'Technical Notes':'TTC Delay Patterns'}</h1><p className="deck">{isNotes?'Source identity, lossless ingestion, analytical grains and reporting contracts behind the TTC investigation.':'An end-to-end data investigation into the frequency, duration and persistence of recorded Toronto transit delays.'}</p>{!isNotes&&<div className="opening-report">{body(opening,'opening')}</div>}<p className="metadata">Ishtiyak Ahmed <span>·</span> Data through August 2026 <span>·</span> Recorded TTC delay investigation</p><nav className="article-links" aria-label="Article resources">{isNotes?<a href="/">Return to case study</a>:<><a href="#report">Power BI report</a><a href="#pipeline">Pipeline architecture</a></>}<a href={repository}>Project source code</a>{!isNotes&&<a href="technical-notes.html">Technical Notes</a>}</nav></div>
   <article>{sections.map(s=><section className="section" id={s.id} key={s.id} tabIndex={-1} aria-labelledby={`title-${s.id}`}>
    {!isNotes&&s.id==='report'&&<span id="dashboard" className="edition-anchor-fallback"/>}
    {!isNotes&&s.id==='reproducibility'&&<span id="sources" className="edition-anchor-fallback"/>}
    <h2 id={`title-${s.id}`}>{s.title}</h2>{body(s.body,s.id)}
   </section>)}</article>
  </main><aside className={`toc ${contents?'is-open':''}`} aria-label="Table of contents"><p className="toc-title">On this page</p><button type="button" className="toc-toggle" aria-expanded={contents} aria-controls="contents-list" onClick={()=>setContents(!contents)}>Contents <span aria-hidden="true">{contents?'−':'+'}</span></button><nav id="contents-list" hidden={narrow&&!contents} aria-label={isNotes?'Technical Notes contents':'Case-study contents'}><ul>{toc.map(s=><li key={s.id}><a href={`#${s.id}`} className={active===s.id?'active':undefined} aria-current={active===s.id?'location':undefined} onClick={e=>{e.preventDefault();go(s.id)}}>{s.title}</a>{s.children.length>0&&<ul>{s.children.map(h=><li key={h.id}><a href={`#${h.id}`} className={active===h.id?'active':undefined} aria-current={active===h.id?'location':undefined} onClick={e=>{e.preventDefault();go(h.id)}}>{h.label}</a></li>)}</ul>}</li>)}</ul></nav></aside></div>
  <footer><p><strong>Ishtiyak Ahmed</strong> · <a href="https://github.com/ishtiyak-ahmed">GitHub</a> · <a href="https://www.linkedin.com/in/ishtiyaka/">LinkedIn</a> · <a href="#top">Back to top</a></p><p>Independent work; not affiliated with or endorsed by the Toronto Transit Commission. Contains information licensed under the <a href="https://open.toronto.ca/open-data-licence/">Open Government Licence – Toronto</a>. Data attribution is not a software licence grant.</p><p className="qualification">Windows Power BI validation is owner-confirmed. Recorded minutes are not passenger delay or an exposure-adjusted reliability measure.</p></footer>
  <dialog ref={dialog} className="figure-dialog" aria-labelledby="figure-dialog-title" onKeyDown={e=>{
   if(e.key!=='Tab')return
   const items=dialog.current?.querySelectorAll<HTMLElement>('button,[tabindex="0"]')
   if(!items?.length)return
   const first=items[0],last=items[items.length-1]
   if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus()}
   else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus()}
  }} onCancel={()=>setEnlarged(null)} onClick={e=>{if(e.target===e.currentTarget)setEnlarged(null)}}><div className="dialog-bar"><h2 id="figure-dialog-title">{zoomFigure?.[0]??zoomCapture?.page??'Figure'}</h2><button type="button" autoFocus onClick={()=>setEnlarged(null)}>Close <span aria-hidden="true">×</span></button></div><div className="dialog-viewport" tabIndex={0} role="region" aria-label="Enlarged figure; use arrow keys to pan">{enlarged?.kind==='figure'&&<FigureGraphic id={enlarged.id}/ >}{zoomCapture?.file&&<img src={`/report-captures/${zoomCapture.file}`} alt={zoomCapture.alt}/>}</div><p>{zoomFigure?.[1]??'Authentic Windows-validated report capture.'}</p><p className="qualification">On narrow screens, pan horizontally. Escape closes this view.</p></dialog>
 </>
}
