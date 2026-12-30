from pathlib import Path as P
import json,random,collections,re
root=P('.private/review')
d=json.loads((root/'baseline.json').read_text())
rows=[x.split('|') for x in P('scripts/items.txt').read_text().splitlines()]
assert len(rows)==180 and all(len(x)==11 for x in rows)
units=[l['competencyId'] for l in d['lessons'][::2]]
facts=[s for l in d['lessons'] for s in l['sections']]
seen=collections.Counter()
for i,q in enumerate(d['questions']):
 cid=q['competencyId'];base=units.index(cid)*10
 pos=seen[cid,q['pool']];seen[cid,q['pool']]+=1
 slot=pos if q['pool']!='mock2' else 9-pos
 idx=base+slot
 row=rows[idx];fact=facts[idx]
 context=row[0]
 second=i>=180
 if q['pool']=='mock2' and slot<sum(1 for z in d['questions'] if z['competencyId']==cid and z['pool']=='mock1'):
  context=context
  context=context.replace('A company','The organisation').replace('A business','The company')
  stem='Which recommendation should the reviewer adopt?'
  # Challenge the learner to select the correct combination of the two decisions.
  stem=row[1]+' '+row[6]+' Choose the pair that answers both questions in order.'
  opts=[row[2]+' — '+row[7],row[2]+' — '+row[8],row[3]+' — '+row[7],row[4]+' — '+row[9]]
 else:
  start=6 if second else 1
  stem=row[start];opts=row[start+1:start+5]
 if q['pool']=='mock1' and pos==0 or q['pool']=='mock2' and pos==0 or q['pool']=='practice' and pos==8:
  stem=row[1]+' '+row[6]+' Select TWO answers, one for each question.'
  opts=list(dict.fromkeys([row[2],row[7],row[3],row[8],row[9],row[4],row[5],row[10]]))[:5]
  count=2
 else:count=1
 if second and (pos<2 or pos==4):
  context=P('scripts/context.txt').read_text().splitlines()[base//10]+' '+context
 explanation=fact['body']+' '+row[1]+' '+row[2]+'. '+row[6]+' '+row[7]+'.'
 opts=[dict(id=chr(j+97),text=v,explanation=('Correct. '+fact['body'] if j<count else 'The relevant distinction is '+fact['title'].lower()+'. '+(row[1]+' '+row[2]+'.' if not second and count==1 else row[6]+' '+row[7]+'.')+' '+fact['body'])) for j,v in enumerate(opts)]
 random.Random(i+152).shuffle(opts)
 q.update(version=3,prompt=context+' '+stem,options=opts,correctIds=list('ab'[:count]),locator=fact['locator'],explanation=explanation,difficulty='Foundation' if i<180 and pos in (0,2,5) else 'Applied')
for l in d['lessons']:l['minutes']+=3
d['version']='3.0.0'
P('src/data/content.json').write_text(json.dumps(d,indent=2,ensure_ascii=False))
