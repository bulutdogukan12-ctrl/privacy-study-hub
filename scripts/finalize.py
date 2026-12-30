import json,pathlib
P=pathlib.Path
d=json.load(open('src/data/content.json'))
fix={182:'Which organisation developed Convention 108?',191:'What safeguard is intrinsic to pseudonymisation?',222:'Which processing is objectively necessary to perform the delivery contract?',223:'Which limit follows from reliance on a statutory reporting obligation?',282:'Which requirement follows where these parties jointly determine the purposes and essential means?',308:'What does pseudonymisation alone fail to establish about further processing?',312:'What does reasonable verification of parental authorisation take into account?',329:'What does appointing an Article 27 representative itself establish?',324:'Which feature is essential for binding corporate rules?',310:'Which evidence best demonstrates the controller’s accountability?',345:'Which additional legal condition matters for processing an employee’s medical diagnosis?',198:'Which control best supports detection of unauthorised alterations?'}
for i,t in fix.items():
 q=d['questions'][i];q['prompt']=q['prompt'].rsplit('. ',1)[0]+'. '+t
for i,q in enumerate(d['questions']):
 for o in q['options']:
  if o['id'] not in q['correctIds']:o['explanation']='Compare this choice with the facts. '+q['explanation']
  else:o['explanation']='Correct. '+q['explanation']
for s in d['sources']:
 if s['id']=='book':s['review']='531 pages processed locally in 177 batches, with visual checks for covers and the blank page. Machine notes can omit details. Refer to the original text for exact wording.'
P('src/data/content.json').write_text(json.dumps(d,indent=2,ensure_ascii=False))
audit=[json.load(open(f'.private/review/check-{i}.json')) for i in range(360)]
P('research/second-pass.json').write_text(json.dumps(audit,indent=2))
