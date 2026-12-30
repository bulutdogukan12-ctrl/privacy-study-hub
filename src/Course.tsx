import {useState,useEffect} from 'react'
import type {Lesson,StudyProgress} from './types'
import {Headphones,CheckCircle2,ArrowRight,BookOpen} from 'lucide-react'
import './course.css'
const units=[
['Privacy from scratch','I.A I.B','A customer gives a shop a delivery address. Explain why even ordinary information deserves protection. Draw two columns for EU institutions and the Council of Europe.'],
['Who handles the data?','II.A I.C','Trace an order from shopper to retailer to cloud provider. Identify who decides why the data is used and who follows instructions. Then identify the applicable legal instrument.'],
['Scope and principles','IV.A III.A','A Canadian store advertises in France. Separate the question of EU targeting from the question of how long to retain abandoned carts. Write one fact that would change each answer.'],
['Lawful use and notices','III.B III.C','A gym collects payment details and health information. Assign a purpose and legal basis to each use. Check the additional condition for health data. Draft a five-line notice.'],
['Responding to people','II.C','A former customer asks for a copy, deletion and an end to advertising. Treat each request separately. Explain what must stop and which records may need to be retained.'],
['Security and accountability','II.B IV.B','A payroll vendor emails salaries to the wrong client. Sketch the reporting chain. Separate the threshold for notifying the authority from the higher threshold for informing individuals.'],
['International transfers','III.D','Map a support team outside the EEA accessing EU records. Check the recipient, adequacy coverage, safeguards and effective remedies. Explain why a service contract alone is insufficient.'],
['Enforcement and remedies','IV.C IV.D','A person complains about profiling and seeks damages. Draw separate paths for a regulatory investigation and compensation. Identify the evidence needed in each.'],
['Work and surveillance','V.A V.B','Compare an entrance badge with facial recognition for attendance. Explain the purpose, less intrusive options, the employment power imbalance and the safeguards needed.'],
['Marketing and technology','V.C V.D','Separate a website’s shopping cart, advertising tracker and newsletter. For each, identify the device-access rule, any personal data use and how a person can decline.'],
['First timed rehearsal','','Reserve a 165-minute window including the break. After the exam, classify misses as a missing rule, a missed fact or a timing issue. Reopen the two weakest topics.'],
['Final rehearsal','','Sit the second form under the same conditions. Compare both attempts by domain. Rework every missed rule without notes and explain why the other options fail.']
]
export const order=units.flatMap(u=>u[1].split(' ')).filter(Boolean)
export function Samples(){return <div className="samples panel"><h3>Extra practice sets</h3><a href="#workshop">Solve your IAPP practice exam · 90 questions →</a><p>Try each set before reading the explanations. Check disputed answers against the primary sources in Library.</p>
<a href="/personal/officialmock.pdf" target="_blank" rel="noreferrer">IAPP · Your 2022 practice PDF ↗</a>
<a href="https://simplycertifiedbooks.com/pages/free-cipp-e-practice-questions" target="_blank" rel="noreferrer">Simply Certified · 12 free questions ↗</a>
<a href="https://privacycertprep.com/free-practice/certified-information-privacy-professional-europe-cipp-e" target="_blank" rel="noreferrer">Privacy Cert Prep · 20 free questions ↗</a>
<a href="https://privacylawhub.com/free-tests/cipp-e" target="_blank" rel="noreferrer">PrivacyLawHub · 190 questions or a timed 90-question mock ↗</a>
<small>The online sets are independent. Use the current handbook for timing.</small></div>}
export function Course({p,lessons,practice,mock}:{p:StudyProgress,lessons:Lesson[],practice:(ids:string[])=>void,mock:(form:string)=>void}){
const weeks=units.map(([title,codes,task],i)=>{
const list=codes.split(' ').flatMap(id=>lessons.filter(l=>l.competencyId===id))
const done=list.filter(l=>p.completedLessons.includes(l.id)).length
const form='mock'+(i-9)
const result=p.examResults.filter(r=>r.form===form).at(-1)
return {title,task,list,done,form,result,complete:list.length?done===list.length:!!result}})
const next=weeks.findIndex(w=>!w.complete)
const [selected,set]=useState<number|null>(null)
const i=selected??(next<0?11:next),w=weeks[i]
return <section className="course panel"><div className="section-title"><h2>Your 12-week course</h2><b>{weeks.filter(x=>x.complete).length} / 12 weeks</b></div>
<p>Choose a week. Aim for six 30-minute sessions and one rest day. A week is checked when its lessons or timed exam are complete.</p>
<div className="weeks">{weeks.map((x,n)=><button key={n} aria-label={'Week '+(n+1)+' '+x.title} aria-pressed={n===i} onClick={()=>set(n)}>{x.complete?'✓':String(n+1).padStart(2,'0')}</button>)}</div>
<div className="coursebody"><div><span className="eyebrow">WEEK {i+1} / 12</span><h2>{w.title}</h2><p>{w.task}</p>
{w.list.length?<><b>Days 1–4</b><p>Listen and read in order. With two lessons, use alternate days to explain the examples from memory.</p><b>Days 5–6</b><p>Take the weekly quiz, then revisit missed rules and due cards.</p><button className="btn" onClick={()=>practice(w.list.map(l=>l.competencyId))}>Weekly quiz <ArrowRight size={16}/></button></>:<><p>{w.result?'Latest result · '+w.result.score+' / 90':'Two 75-minute halves · Optional 15-minute break'}</p><button className="btn" onClick={()=>mock(w.form)}>{p.activeExam&&p.activeExam.stage!=='done'?'Resume active exam':'Start mock '+(i-9)}</button></>}</div>
<div>{w.list.map(l=><a className="track" href={'#lesson/'+l.id} key={l.id}>{p.completedLessons.includes(l.id)?<CheckCircle2/>:<Headphones/>}<span>{l.title}</span><ArrowRight/></a>)}{!w.list.length&&<Samples/>}<a className="track" href="#review"><BookOpen/>Review cards</a><a className="track" href="#progress">Check topic accuracy →</a></div></div></section>}
export function Player({lesson}:{lesson:Lesson}){
 const [waiting,setWaiting]=useState(false)
 useEffect(()=>{
  if(!waiting)return
  const timer=setTimeout(()=>setWaiting(false),30000)
  return ()=>clearTimeout(timer)
 },[waiting])
 return <div className="listen"><b><Headphones size={18}/> Teacher &amp; student</b>
 {waiting?<p role="status">This conversation is being prepared. You can read the lesson below while you wait.</p>:<audio controls preload="metadata" src={'/dialogue/'+lesson.id+'.m4a'} aria-label={lesson.title} onError={()=>setWaiting(true)}/>}
 <small>English · Two AI voices · Kokoro</small></div>}
