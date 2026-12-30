from pathlib import Path as P
import json,random,re,time
root=P('.private/review')
while not (root/'item-359.json').exists():time.sleep(30)
exec(P('scripts/batch_v3.py').read_text().split('try:work(')[0])
c.ask=ask
exec(P('scripts/questions_v3.py').read_text().split("for i,q in enumerate(data['questions']):")[0],c.__dict__)
def verify(i):
 p=root/f'item-{i}.json'
 audit=root/f'check-{i}.json'
 if audit.exists():return
 for attempt in range(5):
  if not p.exists():c.make(i,c.data['questions'][i])
  if not p.exists():continue
  q=json.loads(p.read_text())
  opts=q['options'].copy()
  random.Random(603+i+attempt).shuffle(opts)
  lines='\n'.join(f"{chr(65+j)}. {x['text']}" for j,x in enumerate(opts))
  key=''.join(chr(65+j) for j,x in enumerate(opts) if x['id'] in q['correctIds'])
  answer=ask(f"""Solve this CIPP/E item. {q['prompt']}
{lines}
Return ONLY the {len(key)} correct letter(s) in alphabetical order without punctuation. If there is no unique solution say INVALID.""",12)
  result=re.sub('<[^>]*>','',answer).strip().upper().replace(' ','').replace(',','').rstrip('.')
  if result==key:
   audit.write_text(json.dumps(dict(id=q['id'],attempt=attempt+1,expected=key,selected=result)))
   return
  p.rename(root/f'rejected-{i}-{attempt}.json')
 print('Needs review',i,flush=True)
work(range(360),verify,4)
