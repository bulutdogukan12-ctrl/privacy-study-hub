import {useState} from 'react'
import modules from './data/aigp-v1.json'
const domains=['Governance foundations','Law and standards','Development','Deployment and use']
export function Aigp({answers,save}:{answers:Record<string,number>,save:(answers:Record<string,number>)=>void}){
 const [index,select]=useState(()=>Math.max(0,modules.findIndex(m=>answers[m.code]===undefined)))
 const unit=modules[index],selected=answers[unit.code]
 const count=modules.filter(m=>answers[m.code]!=null).length
 const score=modules.filter(m=>m.choices[answers[m.code]]?.correct).length
 function jump(i:number){select(i);document.getElementById('ai-unit')?.scrollIntoView({block:'start'})}
 return <><header className="ai-heading"><span className="eyebrow">AIGP · STARTER COURSE</span><h1>AI governance</h1><p>Four domains · 13 lessons · One case per competency</p>
 <a href="https://assets.contentstack.io/v3/assets/bltd4dd5b2d705252bc/blt0d33152fd20bc134/AIGP_Cert%20BOK.pdf" target="_blank" rel="noreferrer">IAPP blueprint v2.1 ↗</a> · <a href="https://www.nist.gov/itl/ai-risk-management-framework" target="_blank" rel="noreferrer">NIST AI RMF ↗</a> · <a href="https://eur-lex.europa.eu/eli/reg/2024/1689" target="_blank" rel="noreferrer">EU AI Act ↗</a></header>
 <div className="ai-layout"><section className="panel ai-list"><b>{count} / 13 attempted · {score} correct</b><div className="progress-line"><i style={{width:count/13*100+'%'}}/></div>
 {domains.map((d,i)=><div key={d}><h3>{d}</h3>{modules.map((m,j)=>m.code.split('.')[0]===['I','II','III','IV'][i]&&<button key={m.code} aria-pressed={j===index} onClick={()=>jump(j)}>{m.code} · {m.title} {answers[m.code]!=null?(m.choices[answers[m.code]].correct?'✓':'↺'):''}</button>)}</div>)}</section>
 <section id="ai-unit" className="panel ai-unit"><span className="eyebrow">LESSON {unit.code}</span><h2>{unit.title}</h2><p>{unit.body}</p><h3>{unit.prompt}</h3>
 {unit.choices.map((c,i)=><button key={unit.code+i} disabled={selected!=null} className={'ai-option '+(selected==null?'':c.correct?'right':selected===i?'wrong':'')} onClick={()=>save({...answers,[unit.code]:i})}><b>{'ABCD'[i]} · {c.label}</b>{selected!=null&&<span>{selected===i?'Your choice. ':''}{c.correct?'Correct. ':'Incorrect. '}{c.why}</span>}</button>)}
 <div className="action-row">{selected!=null&&<button className="btn secondary" onClick={()=>{const copy={...answers};delete copy[unit.code];save(copy)}}>Try again</button>}<button className="btn" onClick={()=>jump((index+1)%modules.length)}>{index===12?'Back to first lesson':'Next lesson →'}</button></div></section></div></>
}
