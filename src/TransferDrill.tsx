import {useState} from 'react'
import {shuffle} from './engine'
const items=[
 {ask:'Which part of the file falls most clearly within Article 20?',choices:[
 ['The measurements Noor entered','Noor provided these personal data. The service processes them automatically under the contract.'],
 ['Every field relating to Noor, including the calculated fit score','That applies the broader access test. The shop created the score through its own analysis.'],
 ['Only the fit score used to fulfil the order','Contract necessity concerns the basis. It does not turn the shop’s inference into information Noor provided.'],
 ['Only the account identifiers supplied when signing up','The provision test is not limited to registration. It also covers measurements submitted later.']]},
 {ask:'The shop offers an export. Which delivery best meets the format test?',choices:[
 ['A CSV with labelled fields, units and one record per fitting','The recipient can parse the individual values and interpret the units using a common format.'],
 ['An image-only scan of the complete measurement table','A person can read the table, but the scan does not encode its values as structured data.'],
 ['A proprietary file readable exclusively by the shop’s internal tool','Internal software can parse it, but that does not make the format commonly used.'],
 ['A searchable narrative with the values embedded in prose','Searching for characters does not give another service structured measurement fields.']]},
 {ask:'Noor requests direct delivery to a rival. Both systems already support a secure, compatible transfer. What follows?',choices:[
 ['Verify the destination and transmit the eligible data directly','Article 20(2) makes technical feasibility decisive for this request. The facts establish a working route.'],
 ['Offer a download and leave transmission to Noor because the businesses compete','Competition is not an exception to a feasible direct transfer.'],
 ['Require Noor to terminate the original contract before sending','Portability is independent of whether Noor continues to use the first service.'],
 ['Treat the transfer as an instruction to erase the original profile','Article 20(3) keeps erasure separate. A request to move data does not itself request deletion.']]}
]
export function TransferDrill(){
 const [step,setStep]=useState(0),[answer,pick]=useState<number|null>(null)
 const [order]=useState(()=>items.map((_,i)=>shuffle([0,1,2,3],Math.floor(Math.random()*1e9)+i)))
 const item=items[step]
 return <details className="panel drill"><summary>Case drill · Moving a tailoring profile · 3 questions</summary>
 <p>For practice only. This exercise does not affect your scores.</p>
 <blockquote>Noor uses a made-to-measure clothing service. Under the subscription contract, its software processes measurements Noor enters and calculates a fit score. Noor wants to move the profile to another tailor.</blockquote>
 <h3 aria-live="polite">{step+1} / 3 · {item.ask}</h3>
 {order[step].map(i=><button className="choice" key={i} disabled={answer!==null} onClick={()=>pick(i)}>{answer!==null&&(i===0?'Correct · ':answer===i?'Your choice · ':'')}{item.choices[i][0]}</button>)}
 {answer!==null&&<div role="status"><p><b>{answer===0?'Correct.':'Reconsider this choice.'}</b> {item.choices[answer][1]}</p>
 {answer!==0&&<p>{item.choices[0][1]}</p>}
 {order[step].filter(i=>i!==answer&&i!==0).map(i=><details key={i}><summary>{item.choices[i][0]}</summary><p>{item.choices[i][1]}</p></details>)}
 <div className="action-row"><a href="https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng#art_20" target="_blank" rel="noreferrer">GDPR · Article 20 ↗</a><button className="btn" onClick={()=>{pick(null);setStep((step+1)%3)}}>{step===2?'Try again':'Next case question'}</button></div></div>}</details>
}
