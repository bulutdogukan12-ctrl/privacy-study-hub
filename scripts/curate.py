import pathlib,json
P=pathlib.Path
rows=P('scripts/clinics.txt').read_text().splitlines()
out=P('.private/edited')
out.mkdir(exist_ok=True)
for i,row in enumerate(rows):
 parts=row.split('|')
 assert len(parts)==4
 l=json.load(open('src/data/content.json'))['lessons'][i]
 turns=['Teacher: '+l['sections'][0]['body']+' Let’s see what happens when we put that idea into practice.']
 turns.extend(('Student: ' if j%2==0 else 'Teacher: ')+x for j,x in enumerate(parts))
 turns+=['Student: What should I test myself on before moving on?', 'Teacher: Consider this situation. '+l['sections'][-1]['scenario']+' Give yourself a moment to decide. '+l['sections'][-1]['body']+' Explain which fact supports that conclusion, and which fact you would need to check next.']
 (out/f'lecture-{i}.txt').write_text('\n'.join(turns))
