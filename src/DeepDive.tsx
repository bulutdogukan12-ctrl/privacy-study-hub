import lessons from './data/lectures.json'
export function DeepDive({id}:{id:string}){
 const lesson=lessons[id as keyof typeof lessons] as {pages:string,turns:string[][]}|undefined
 if(!lesson)return null
 return <section className="workshop"><span className="eyebrow">DEEP DIVE · TEXTBOOK PP. {lesson.pages}</span>
 <h2>Follow the reasoning</h2>
 <audio controls preload="none" src={'/lectures/'+id+'.m4a'} aria-label="Extended teaching dialogue"/>
 <p>Read along and pause before each answer. What fact would change your conclusion?</p>
 {lesson.turns.map(([speaker,line],i)=><div key={i} style={{background:speaker==='Student'?'#e3eee9':'white',padding:'14px 18px',borderRadius:12,marginBottom:12}}><b>{speaker}</b><p style={{margin:'6px 0'}}>{line}</p></div>)}
 <small>AI-assisted study notes. Check the cited sources for precise legal wording.</small></section>
}
