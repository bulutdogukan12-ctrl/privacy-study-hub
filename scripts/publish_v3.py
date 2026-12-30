from pathlib import Path as P
import json,re,subprocess
root=P('.private/review')
d=json.loads((root/'baseline.json').read_text())
pages=json.loads((root/'pages.json').read_text())
ranges=eval(P('scripts/course_v3.py').read_text().split('ranges=')[1].splitlines()[0])
audit=[]
for i,lines in enumerate(pages,1):
 n=(i-1)//3*3+1
 assert (root/f'read-{n}.txt').stat().st_size
 audit.append(dict(page=i,lines=len(lines),batch=n,review='Local model batch' if lines else 'Blank' if i==508 else 'Cover'))
P('research/line-coverage.json').write_text(json.dumps(audit,indent=2))
ext={}
for i,l in enumerate(d['lessons']):
 turns=[x.split(': ',1) for x in P(f'.private/edited/lecture-{i}.txt').read_text().splitlines()]
 a,b=ranges[i]
 ext[l['id']]=dict(turns=turns,pages=f'{a}–{b}'+(', 485–499' if i==9 else ''))
 l['minutes']+=3
P('src/data/lectures.json').write_text(json.dumps(ext,indent=2))
if all((root/f'item-{i}.json').exists() for i in range(360)):
 d['questions']=[json.loads((root/f'item-{i}.json').read_text()) for i in range(360)]
 d['version']='3.0.0'
 P('src/data/content.json').write_text(json.dumps(d,indent=2))
