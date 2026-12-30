import json,re,pathlib,collections
P=pathlib.Path
load=lambda name:json.load(open('tmp/pdfs/'+name+'.json'))
p=load('exam')
def clean(x):return ' '.join(x.split())
def pages(a,b):return re.sub(r'(?m)^ *©2022.*$', '', '\n'.join(p[a:b]))
s=pages(6,28)
cases={}
for x in re.split(r'(?m)^ *SCENARIO [IVX]+ *\nPlease[^\n]+',s)[1:]:
 block=x.split('END OF SCENARIO')[0]
 for n in re.findall(r'(?m)^ *(\d+)\. ',block):cases[int(n)]=clean(re.split(r'(?m)^ *\d+\. ',block)[0])
key={int(n):a for n,a in re.findall(r'(?m)^ *(\d+) +([A-D]) ',pages(28,31))}
r=re.split(r'(?m)^ *(\d+)\. +The correct answer is ([A-D])\. ',pages(31,51))
answers={int(n):(a,clean(t)) for n,a,t in zip(r[1::3],r[2::3],r[3::3])}
qs=[]
for i,x in enumerate(re.split(r'(?m)^ *\d+\. ',s)[1:],1):
 x=re.split(r'(?m)^ *(?:END OF )?SCENARIO ',x)[0]
 stem,*opts=map(clean,re.split(r'(?m)^ *[A-D]\.\s+',x))
 assert len(opts)==4 and all(opts) and answers[i][0]==key[i],i
 qs.append(dict(n=i,case=cases.get(i,''),prompt=stem,options=opts,answer=ord(key[i])-65,why=answers[i][1],page=next(j+1 for j in range(6,28) if re.search(r'(?m)^ *'+str(i)+r'\. ',p[j])),ref=next(j+1 for j in range(31,51) if re.search(r'(?m)^ *'+str(i)+r'\. The correct',p[j]))))
assert len(qs)==90 and len(cases)==17
P('.private/documents/practice.json').write_text(json.dumps(qs))
book=load('book')
rows=[]
section='Front matter'
for i,t in enumerate(book,1):
 if i==500:section='Contributors and index'
 heads=re.findall(r'(?m)^\d{1,2}\.\d{1,2} [A-Z].{2,80}',t) if 17<=i<500 else []
 if heads:section=heads[-1]
 rows.append(dict(page=i,words=len(t.split()),section=section,headings=heads,articles=sorted(set(re.findall(r'Article[s]? (\d+)',t))),terms={w:t.lower().count(w) for w in 'consent controller processor breach transfer security objection profiling retention transparency employment adequacy monitoring supervision liability'.split() if w in t.lower()}))
P('research/page-audit.json').write_text(json.dumps(rows,indent=2).replace('\\u0000',''))
print(len(rows),sum(x['words'] for x in rows),len(qs),len(cases),len(set(cases.values())))
print([(q['n'],len(q['why']),q['why'][-65:]) for q in qs if len(q['why'])<95 or q['n']==90])
print([(q['n'],q['prompt'][:35]) for q in qs if len(q['prompt'])<35])
d=json.load(open('src/data/content.json'))
seminars={}
for l,row in zip(d['lessons'],P('scripts/seminars.txt').read_text().splitlines()):
 page,case,ask,answer,wrong,right=row.split('|')
 seminars[l['id']]=dict(page=int(page),case=case,ask=ask,answer=answer,wrong=wrong,right=right)
P('src/data/seminars.json').write_text(json.dumps(seminars,indent=2))
