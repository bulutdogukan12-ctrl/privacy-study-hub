import json,pathlib,collections
R=pathlib.Path(__file__).resolve().parents[1];d=json.loads((R/'src/data/content.json').read_text());coverage=json.loads((R/'research/coverage.json').read_text())
sources={s['id'] for s in d['sources']};comps={c['id'] for c in d['competencies']}; indicators={i['id'] for c in d['competencies'] for i in c['indicators']};lessons={l['id'] for l in d['lessons']};errors=[]
def check(ok,message):
 if not ok:errors.append(message)
check(len(comps)==18,'18 competencies required');check(len(indicators)==63,'63 indicator rows required');check(len(lessons)>=36,'36 lessons required');check(len(d['flashcards'])>=180,'180 flashcards required');check(len(d['diagnosticIds'])==30,'30 diagnostic items required')
for coll in ['sources','competencies','lessons','questions','flashcards']:
 check(len({x['id'] for x in d[coll]})==len(d[coll]),f'Duplicate IDs in {coll}')
for obj in d['lessons']+d['questions']+d['flashcards']:
 check(bool(obj['sourceIds']) and set(obj['sourceIds'])<=sources,f'Missing source {obj["id"]}')
 check(obj['competencyId'] in comps,f'Unknown competency {obj["id"]}')
for c in d['competencies']:
 for ind in c['indicators']:
  mapped=[x for x in coverage if x['id']==ind['id']]
  check(len(mapped)==1,f'Missing indicator mapping {ind["id"]}')
  check(any(ind['id'] in l['indicatorIds'] for l in d['lessons']),f'Uncovered indicator {ind["id"]}')
  if mapped:check(set(mapped[0]['lessonIds'])<=lessons and len(mapped[0]['lessonIds'])>0,f'Bad lesson links {ind["id"]}')
for q in d['questions']:
 opts={o['id'] for o in q['options']}
 check(len(opts)==len(q['options']) and set(q['correctIds'])<=opts and len(q['correctIds'])>0,f'Invalid answer key {q["id"]}')
 check(all(o['explanation'].strip() for o in q['options']) and bool(q['locator']),f'Missing reasoning {q["id"]}')
 check(len({o['text'] for o in q['options']})==len(q['options']),f'Duplicate options {q["id"]}')
check(len({q['prompt'] for q in d['questions']})==550,'All 550 question stems must be distinct')
for pool,count in [('practice',370),('mock1',90),('mock2',90)]:
 qs=[q for q in d['questions'] if q['pool']==pool];check(len(qs)==count,f'{pool} count')
 check(any(len(q['correctIds'])>1 for q in qs),f'{pool} lacks multiselect')
 if pool!='practice':
  dist=collections.Counter(q['domain'] for q in qs)
  check(dict(dist)=={1:10,2:27,3:20,4:17,5:16},f'{pool} domain distribution {dist}')
practice={q['id'] for q in d['questions'] if q['pool']=='practice'};check(set(d['diagnosticIds'])<=practice,'Diagnostic leaked mock pool')
for s in d['sources']:check(s['url'].startswith('https://') and bool(s['review']) and bool(s['version']),f'Bad metadata {s["id"]}')
cases=collections.defaultdict(set)
for q in d['questions']:
 opts=[o['text'].strip().casefold() for o in q['options']]
 check(len(opts)==len(set(opts)),q['id']+' repeated option')
 cases[q['pool']].add(q['prompt'].split('\n\n')[0].casefold())
for pool in ['mock1','mock2']:
 check(len(cases[pool])==18,pool+' case count')
 check(not any(c in stem for c in cases[pool] for stem in cases['practice']),pool+' practice overlap')
check(not cases['mock1'] & cases['mock2'],'shared mock case')
extended=[q for q in d['questions'] if q['id'].startswith('case-')]
check(len(extended)==190 and all(len({o['explanation'] for o in q['options'] if len(o['explanation'])>65})==4 for q in extended),'Extended explanation coverage')
ai=json.loads((R/'src/data/aigp-v1.json').read_text())
check(len(ai)==13 and all(len(m['choices'])==4 and sum(o['correct'] for o in m['choices'])==1 and all(o['why'] for o in m['choices']) for m in ai),'AIGP coverage')
summary={'contentVersion':d['version'],'sources':len(sources),'competencies':len(comps),'indicators':len(indicators),'lessons':len(lessons),'practiceQuestions':370,'aigpLessons':len(ai),'mockQuestions':180,'flashcards':len(d['flashcards']),'errors':errors,'limit':'Structural coverage and references validated automatically; not independent legal or psychometric review.'}
(R/'research/validation.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2));raise SystemExit(1 if errors else 0)
