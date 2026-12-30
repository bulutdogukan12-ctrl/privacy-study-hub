import json,random,collections,re
from pathlib import Path as P
p=P('src/data/content.json')
d=json.loads(p.read_text())
notes=P('scripts/v4notes.txt').read_text().splitlines()
assert len(notes)==36
refs=['Charter Arts 7–8, 52 · Convention 108 · OECD Guidelines · Lisbon','TEU Arts 13–19 · TFEU Art 267 · ECHR Arts 34–35','TFEU Art 288 · Directive 2002/58 · LED · NIS2 · AI Act','GDPR Arts 4, 9–10, 26, 28 · Recital 26','GDPR Arts 28, 32–34','GDPR Arts 12–23','GDPR Arts 5, 6(4), 89','GDPR Arts 6–10','GDPR Arts 12–14','GDPR Arts 44–49 · Decision 2021/914','GDPR Arts 2–3, 27','GDPR Arts 24–26, 30–31, 35–39','GDPR Arts 51–66 · Regulation 2018/1725','GDPR Arts 77–83','GDPR Arts 5–10, 88 · ECHR Art 8','GDPR Arts 5, 9, 13, 35–36','GDPR Arts 6, 9, 14, 21 · ePrivacy Arts 5, 13','GDPR Arts 5, 22, 25, 28, 44 · ePrivacy Art 5(3)']
d['questions']=[q for q in d['questions'] if not q['id'].startswith('case-')]
units=list(dict.fromkeys(q['competencyId'] for q in d['questions']))
prac=P('scripts/v4practice.txt').read_text().splitlines()
cases=[]
for line in P('scripts/v4mock.txt').read_text().splitlines():
 if '|' not in line:cases.append([line,[]])
 else:cases[-1][1].append(line.split('|'))
assert len(cases)==len(set(c[0] for c in cases))==36
seen=collections.Counter()
for i,q in enumerate(d['questions']):
 u=units.index(q['competencyId']);pool=q['pool'];n=seen[pool,u];seen[pool,u]+=1
 rnd=random.Random('v4-'+q['id'])
 if i<180:
  labels=prac[u*11].split('|');key,stem=prac[u*11+n+1].split(' ',1);k=int(key)-1
  candidates=[a for a in range(10) if a!=k]
  candidates.sort(key=lambda a:abs(a-k)+rnd.random()*3)
  indexes=[k]+candidates[:3]
  if n==8:
   k2,t=prac[u*11+10].split(' ',1);k2=int(k2)-1
   stem+=' '+t+' Select TWO, one for each part.'
   indexes=[k,k2]+[z for z in candidates if z!=k2][:3]
  opts=[labels[j] for j in indexes]
  count=2 if n==8 else 1
  contexts={labels[int(x.split(' ',1)[0])-1]:x.split(' ',1)[1] for x in prac[u*11+1:u*11+11]}
 else:
  case,items=cases[u+(18 if i>=270 else 0)]
  task,*opts=items[n]
  stem=case+'\n\n'+task
  count=2 if len(opts)==5 else 1
  contexts={}
  assert len(opts) in (4,5)
 reason=' · '.join(opts[:count])+'. '+notes[u+(18 if i>=270 else 0)] if i>=180 else ' · '.join(opts[:count])+'. '+refs[u]+'.'
 os=[]
 for j,v in enumerate(opts):
  why=('Correct. ' if j<count else 'Incorrect. ')+(reason if j<count or not contexts else '')
  if j>=count and contexts:why+=' Compare the situation that calls for this option: '+contexts[v]
  os.append(dict(id=chr(97+j),text=v,explanation=why))
 rnd.shuffle(os)
 correct=[]
 for pos,o in enumerate(os):
  valid=o['id'] in 'ab'[:count];o['id']=chr(97+pos)
  if valid:correct.append(o['id'])
 q.update(prompt=stem,options=os,correctIds=correct,version=4,locator=refs[u],explanation=reason)
d['version']='4.0.0'
p.write_text(json.dumps(d,ensure_ascii=False,indent=2))
print(seen)
