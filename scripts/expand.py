from pathlib import Path as P
import random,json
p=P('src/data/content.json')
d=json.loads(p.read_text())
qbank=d['questions']=[q for q in d['questions'] if not q['id'].startswith('case-')]
assert len(qbank)==360
links={
'fr':('CNIL','Consent in France','https://cnil.fr/fr/les-bases-legales/consentement'),
'ep':('European Parliament','2024–29 parliamentary term','https://www.europarl.europa.eu/RegData/etudes/BRIE/2024/760403/EPRS_BRI%282024%29760403_EN.pdf'),
'treaty':('EUR-Lex','EU treaties','https://eur-lex.europa.eu/collection/eu-law/treaties/treaties-force.html'),
'dsa':('EUR-Lex','Digital Services Act','https://eur-lex.europa.eu/eli/reg/2022/2065/oj/eng'),
'led':('EUR-Lex','Law Enforcement Directive','https://eur-lex.europa.eu/eli/dir/2016/680/oj/eng'),
'old':('EUR-Lex','Directive 95/46/EC (historical)','https://eur-lex.europa.eu/eli/dir/1995/46/oj/eng'),
'udhr':('United Nations','Universal Declaration of Human Rights','https://www.un.org/en/about-us/universal-declaration-of-human-rights'),
'uk':('UK Parliament','Data Protection Act 2018','https://www.legislation.gov.uk/ukpga/2018/12/contents'),
'echr':('European Court of Human Rights','Convention text','https://www.echr.coe.int/documents/d/echr/convention_eng'),
'ec':('EUR-Lex','Electronic Commerce Directive','https://eur-lex.europa.eu/eli/dir/2000/31/oj/eng')}
d['sources']=[s for s in d['sources'] if s['id'] not in links]
for k,(pub,t,url) in links.items():
 d['sources'].append(dict(id=k,title=t,url=url,publisher=pub,competencies=[],version='Extended practice references',priority='Optional',status='Reference link',access='Free',verifiedAt='2026-12-27' if k in ['ep','fr'] else 'Not independently checked',focus='Reference for '+t,review='Check the applicable date and jurisdiction before using this material.'))
extra="""Thirteen as the statutory floor|Thirteen is the lowest national threshold permitted under Article 8. It is not a universal age across all Member States.
Eighteen as the age of majority|Civil majority can affect contract capacity, which Article 8 leaves to national law. It does not determine the specific digital consent threshold.
Likely high risk|High risk usually determines communication to individuals. The authority notification threshold is lower.
Confirmed material loss|Actual financial damage can support a claim. Preventive breach notification does not require loss to have materialised.
No confirmed unauthorised reading|Risk can also arise from loss or alteration. Lack of evidence of reading does not settle the overall impact.
At first subsequent communication|This timing concerns indirect collection where the data will be used to contact the person. The original collector has a different further-use rule.
At the next monthly review|One month is an outer bound for certain indirect collection notices. It is not a general grace period for changing purposes.
At the next collection event|Collection triggers initial information duties. A controller can change purposes without collecting new data, so waiting could leave people uninformed.
Ordinary purchasing preferences|Routine preferences do not appear as a protected class under the original treaty. Particular purchases may independently reveal sensitive traits.
705 allocated seats|This was the post-withdrawal allocation in the preceding term. It does not give the allocation chosen for the following election.
751 including the President|The treaty limit distinguishes 750 members plus the President. A ceiling need not be filled in a specific term.
750 excluding the President|This figure describes a limit on membership excluding the President. It is not the electoral allocation adopted for this period.
European Council and Parliament agreement|National leaders set policy direction. They do not replace ministers in the ordinary legislative vote.
Commission and Council agreement|The Commission generally initiates the proposal. Agreement with ministers alone leaves the elected co-legislator out.
Parliament consent to a Commission act|Consent procedures differ from joint legislative adoption. Parliament can negotiate amendments under the ordinary procedure.
Binding preliminary ruling|The court decides the referred legal issue. An adviser cannot issue that binding interpretation.
Judgment annulling a Union act|Annulment is a judicial remedy following proceedings. An Advocate General does not exercise the judges’ power to annul.
Member State litigation submission|National governments may submit observations to defend their views. The Advocate General is independent of those parties.
Parliamentary budget amendment|Budgetary powers influence resources. They do not create the specific collective resignation consequence.
Preliminary reference|A national court may request an interpretation of EU law. Parliament cannot use this procedure to dismiss the executive.
Action for annulment|A court may review the legality of an act. Setting aside an act does not remove the Commission as a body.""".splitlines()
rows=[x.split('|') for x in P('scripts/extended.txt').read_text().splitlines()]
pairs=[x.split() for x in P('scripts/contrasts.txt').read_text().splitlines()]
assert len(rows)==len(pairs)==190
opts=[None]+[r[2:] for r in rows]+[s.split('|') for s in extra]
reviews=P('scripts/review-notes.txt').read_text().splitlines()
assert len(reviews)==190
report=['# Set A • item review and original practice map','','[PrivacyLawHub ordered set](https://privacylawhub.com/free-tests/cipp-e) · 27 December 2026','', 'Each row identifies the teaching point or correction selected for the numbered source item. Some exercises test a neighbouring rule or reverse the facts. These are independent questions, not an answer key or a legal certification of the source.','','|Item|Source review|New case|Focus|Reasoning and limits|','|---|---|---|---|---|']
for n,((head,stem,key,why),pair) in enumerate(zip(rows,pairs),1):
 u,group,ref=head.split(' ',2);comp=d['competencies'][int(u)]
 src,loc=ref.split(':',1)
 src={111:'fr',152:'udhr',153:'echr',161:'old',164:'treaty',168:'uk',172:'ep',179:'echr',181:'old',188:'ec',189:'dsa',190:'led'}.get(n,'treaty' if 171<=n<=180 else src)
 if src in links:
  s=next(x for x in d['sources'] if x['id']==src)
  if comp['id'] not in s['competencies']:s['competencies'].append(comp['id'])
 ids=[n,*map(int,pair)];random.Random(n+473).shuffle(ids)
 options=[]
 for j,k in enumerate(ids):
  name,note=opts[k]
  exp='Correct. '+why if k==n else 'Incorrect. '+note+' Compare the facts. '+why.split('. ')[0].rstrip('.')+'.'
  options.append(dict(id=chr(97+j),text=name,explanation=exp))
 locator=('GDPR · ' if src=='gdpr' else next(s['title'] for s in d['sources'] if s['id']==src)+' · ')+loc
 qid=f'case-{n:03}'
 qbank.append(dict(id=qid,version=1,pool='practice',domain=comp['domain'],competencyId=comp['id'],difficulty='Foundation' if n>=151 or 51<=n<=99 else 'Applied',prompt=stem,options=options,correctIds=[chr(97+ids.index(n))],sourceIds=list(dict.fromkeys([src]+(['gdpr'] if 1<=n<=150 else []))),locator=locator,explanation=why))
 report.append(f'|{n}|{reviews[n-1]}|{qid}|{key}|{why}|')
d['version']='4.1.0'
p.write_text(json.dumps(d,ensure_ascii=False,indent=2))
P('research/Set-A.md').write_text('\n'.join(report)+'\n')
ai=[]
for line in P('scripts/aigp.txt').read_text().splitlines():
 code,title,body,prompt,*items=line.split('|')
 assert len(items)==8 and all(items)
 choices=[dict(label=x,why=y,correct=i==0) for i,(x,y) in enumerate(zip(items[::2],items[1::2]))]
 random.Random(code+'-aim').shuffle(choices)
 ai.append(dict(code=code,title=title,body=body,prompt=prompt,choices=choices))
assert len(ai)==len(set(t['code'] for t in ai))==13
P('src/data/aigp-v1.json').write_text(json.dumps(ai,ensure_ascii=False,indent=2))
