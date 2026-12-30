from course_v3 import *
from collections import Counter
exam=json.loads(P('.private/documents/practice.json').read_text())
def make(i,q):
 candidates=[j for j,l in enumerate(lessons) if l['competencyId']==q['competencyId']]
 unit=candidates[(i%10)//5 if i<180 else (i%2)]
 l=lessons[unit]
 f=l['sections'][i%5 if i<180 else (i//2)%5]
 topic=f['title']
 if q['pool']!='practice':
  fs=sum([lessons[j]['sections'] for j in candidates],[])
  n=int(q['id'][-2:])-1
  f=fs[(n+(4 if q['pool']=='mock2' else 0))%10]
  unit=candidates[fs.index(f)//5]
  topic=f['title']
 ref=exam[(i*13)%90]
 style='Use a focused conceptual distinction.' if i%5==0 else 'Give a realistic detailed scenario with at least two legally relevant facts and ask for the best next step or most accurate conclusion.'
 count=2 if len(q['correctIds'])==2 else 1
 path=root/f'item-{i}.json'
 if path.exists():return
 for attempt in range(6):
  prompt=f"""Create ONE original challenging CIPP/E question in English on {topic}. This is {q['pool']}. {style} Use a fresh context unlike this textbook scenario: {f['scenario']}. Test this precise rule: {f['body']} ({f['locator']}). Use this 2022 practice item only as a difficulty and phrasing benchmark. Do not reuse names or facts: {ref['prompt']} {' | '.join(ref['options'])}
Your question must be self-contained, answerable without a missing scenario, and have exactly {count} correct choices. Start the options with the {count} correct choices followed by three plausible incorrect choices that confuse adjacent legal rules, timing, actors or exceptions. Make options similar in length and grammar. Avoid absolutes, obvious nonsense, and negative stems. Do not mention answer letters. Give each option its own one-sentence legal explanation identifying the decisive fact. Output only JSON of the form {{"prompt":"...", "options":[["answer text","why"],["answer text","why"],...]}}. Exactly {count+3} pairs. No markdown. Keep total under 280 words.
Teaching notes: {(root/f'lecture-{unit}.txt').read_text()[:1400]}"""
  raw=ask(prompt,660,.35+attempt*.06)
  try:
   obj=json.loads(raw[raw.index('{'):raw.rindex('}')+1])
   assert len(obj['options'])==count+3 and len(obj['prompt'])>44
   assert all(isinstance(pair,list) and len(pair)==2 and all(isinstance(v,str) and len(v)>6 for v in pair) for pair in obj['options'])
   assert len(set(x[0] for x in obj['options']))==count+3
   assert not re.search(r'\b(?:option|choice|answer) [A-E]\b',str(obj))
   if count==2 and 'select two' not in obj['prompt'].lower():obj['prompt']+=' Select TWO answers.'
   opts=[dict(id=chr(97+j),text=x[0],explanation=x[1]) for j,x in enumerate(obj['options'])]
   random.Random(26000+i).shuffle(opts)
   result={**q,'version':3,'prompt':obj['prompt'],'options':opts,'correctIds':list('ab'[:count]),'explanation':f['body'],'locator':f['locator'],'difficulty':'Applied' if i%5 else 'Foundation'}
   path.write_text(json.dumps(result))
   return
  except Exception:pass
 print('Retry needed',i,flush=True)
for i,q in enumerate(data['questions']):
 make(i,q)
 if i%10==9:print('Questions',i+1,flush=True)
