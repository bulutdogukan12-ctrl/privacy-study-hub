import {useState,useEffect} from 'react'
import seminars from './data/seminars.json'
export function Seminar({id}:{id:string}){
 const x=seminars[id as keyof typeof seminars]
 const [choice,choose]=useState('')
 const options=id.split('').reduce((a,b)=>a+b.charCodeAt(0),0)%2?[x.right,x.wrong]:[x.wrong,x.right]
 return <section className="workshop"><span className="eyebrow">CASE WORKSHOP</span><h2>{x.ask}</h2><p>{x.case}</p>
 {options.map(o=><button key={o} aria-pressed={choice===o} onClick={()=>choose(o)}>{o}</button>)}
 {choice&&<div role="status"><b>{choice===x.right?'Correct':'Reconsider the facts'}</b><p>{x.answer}</p></div>}
 <details><summary>Read the full explanation</summary><p>{x.answer}</p></details>
 <a href={'/personal/book.pdf#page='+x.page} target="_blank" rel="noreferrer">Read alongside the textbook · PDF p. {x.page} ↗</a>
 <h3>Listen to the case discussion</h3><audio controls preload="none" src={'/seminars/'+id+'.m4a'}/></section>
}
type Item={n:number,case:string,prompt:string,options:string[],answer:number,why:string,page:number,ref:number}
const caution:Record<number,string>={
20:'Historical framework. Privacy Shield was invalidated in Schrems II. Do not use it as a current transfer mechanism.',
47:'The archived explanation is misleading. Under Article 288 TFEU, a directive binds Member States as to the result. National authorities choose the form and methods.',
66:'Use Article 12(3) GDPR. The deadline is one month, which can differ from 30 days. Explain any qualifying extension within the first month.',
73:'Separate the GDPR basis from ePrivacy Article 13. Legitimate interests alone cannot displace a consent requirement. Check the existing-customer exception and national law.',
82:'Article 49 contains several distinct grounds. Conditions for the residual compelling-interest route do not apply to every derogation.',
89:'Article 8 concerns consent for information society services offered directly to a child. Member States can lower the threshold from 16 to no lower than 13.'}
const key='cippe-private-2022'
export function Workshop(){
 const [items,set]=useState<Item[]>([]),[error,fail]=useState(false)
 const [state,save]=useState<{i:number,a:Record<number,number>,review:boolean}>(()=>JSON.parse(localStorage.getItem(key)||'null')??{i:0,a:{},review:false})
 useEffect(()=>{fetch('/personal/practice.json').then(r=>r.json()).then(set).catch(()=>fail(true))},[])
 useEffect(()=>localStorage.setItem(key,JSON.stringify(state)),[state])
 const {i,a,review}=state,q=items[i]
 if(!q)return <p>{error?'Open the local server to access your personal practice PDF.':'Opening practice set…'}</p>
 const missed=items.filter(x=>a[x.n]!==undefined&&a[x.n]!==x.answer)
 const count=Object.keys(a).length
 const selected=a[q.n]
 return <section className="panel workshop"><a href="#practice">← Practice</a><h1>IAPP practice exam · 2022</h1>
 <p>Your personal copy · Untimed study · {count-missed.length} correct out of {count} answered. The historical key uses an earlier syllabus. These results stay in this browser separately from your course backup.</p>
 <select aria-label="Jump to question" value={i} onChange={e=>save({...state,i:+e.target.value})}>{items.map((x,n)=><option value={n} key={n}>Question {n+1} {a[x.n]!==undefined?a[x.n]===x.answer?'✓':'· revisit':''}</option>)}</select>
 {q.case&&<div className="scenario"><b>Shared scenario</b><p>{q.case}</p></div>}<h2>{q.n}. {q.prompt}</h2>
 {q.options.map((o,n)=><button key={n} aria-pressed={selected===n} disabled={selected!==undefined} onClick={()=>save({...state,a:{...a,[q.n]:n}})}>{'ABCD'[n]}. {o}</button>)}
 {selected!==undefined&&<div role="status"><h3>{selected===q.answer?'Correct':'Review this answer'} · Key {'ABCD'[q.answer]}</h3>{caution[q.n]&&<div className="scenario"><b>Study correction</b><p>{caution[q.n]}</p></div>}<details open={!caution[q.n]} key={i}><summary>Original 2022 rationale</summary><p>{q.why}</p></details><a href={'/personal/officialmock.pdf#page='+q.ref} target="_blank" rel="noreferrer">See rationale on PDF page {q.ref} ↗</a></div>}
 <div className="action-row"><button disabled={!i} onClick={()=>save({...state,i:i-1})}>Previous</button><button disabled={i===89} onClick={()=>save({...state,i:i+1})}>Next</button></div>
 {missed.length>0&&<button onClick={()=>save({i:missed[0].n-1,a:Object.fromEntries(Object.entries(a).filter(([n,v])=>items[+n-1].answer===v)),review:!review})}>Retry {missed.length} missed items</button>}
 {count===90&&<button onClick={()=>{if(confirm('Clear this practice set and start again?'))save({i:0,a:{},review:false})}}>Start again</button>}</section>}
export function BookSearch(){
 const [term,search]=useState(''),[pages,set]=useState<string[]>([]),[error,fail]=useState(false)
 const query=term.toLowerCase().trim()
 const results=query.length<3?[]:pages.flatMap((t,i)=>{const j=t.toLowerCase().indexOf(query);return j<0?[]:[{n:i+1,s:t.slice(Math.max(0,j-55),j+query.length+90)}]})
 return <section className="panel workshop"><h2>Search your textbook</h2><p>Third edition · PDF pages 1–531. Scanned text and unusual spacing can affect matches.</p><div className="search-box"><input aria-label="Search textbook" placeholder="Try legitimate interests" value={term} onFocus={()=>{if(!pages.length)fetch('/personal/index.json').then(r=>r.json()).then(set).catch(()=>fail(true))}} onChange={e=>search(e.target.value)}/></div>
 {error?<p>Text index unavailable. Open your personal PDF below.</p>:query.length>=3&&<p>{pages.length?results.length+' matching pages':'Loading…'}</p>}
 {results.map(r=><a key={r.n} href={'/personal/book.pdf#page='+r.n} target="_blank" rel="noreferrer"><b>Page {r.n}</b> · …{r.s}…</a>)}</section>
}
