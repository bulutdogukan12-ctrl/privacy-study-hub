import json,random,pathlib,re
P=pathlib.Path
p=P('src/data/content.json')
d=json.loads(p.read_text())
extra='''Check only whether the directory charged for access|Treat the original publication notice as the lender’s own notice
Collect the data first and test necessity at the first audit|Require consent as the sole possible authority for the register
Appeal to the Commission under the Convention|Ask the EDPB to award damages against the state
Replace the leaders with the national supervisory authorities|Replace Parliament with the European Council
Use the criminal investigation framework for all public bodies|Apply the general regulation to both because records are digital
Treat restoration as sufficient to erase any documentation duty|Use only the cybersecurity incident threshold
Treat the records as anonymous once access is contractual|Consider only whether the researcher personally holds the key
Assume joint control of every delivery and analytics activity|Classify the courier by the ownership of the delivery vehicle
Wait until the service has calculated individual losses|Notify the authority first and let it contact the controller
Offer an objection only if the subcontractor suffers an incident|Treat a transfer assessment as a substitute for prior notice
Supply a list of data categories instead of a copy|Withhold every email that mentions another person
Exclude routes recorded passively by the app|Make portability depend on the destination using identical software
Rely on the insurer’s interests without assessing the original collection|Assume the sale is compatible because both businesses serve consumers
Replace all retention deadlines with a yearly review alone|Retain the whole profile but restrict it to finance staff
Add partner marketing to the standard contract terms|Require withdrawal after purchase to avoid future advertising
Treat a signed privacy notice as explicit consent|Use the criminal conviction rules for all fraud screening data
Wait for a reply before identifying the broker|Provide only the retailer’s identity until a request is made
Require archive users to ask for information individually|Apply a direct collection exemption to the archive
Wait for the first export of a downloadable file|Classify all technicians as employees of the exporter
Accept the clauses because requests have been rare|Rely on the importer’s promise to notify after disclosure
Treat the billing currency as independently decisive|Require proof of an EU establishment before considering targeting
Count only paper files already scanned into a database|Exclude current loose records regardless of plans to index them
Treat a short pilot as exempt until extended|Submit every camera proposal directly for prior consultation
Assign the officer operational responsibility for compliance|Require external appointment solely because the organisation is a clinic
Select the office with the largest number of staff|Choose the authority where the first complaint was lodged
Classify both as requests for evidence|Treat the restriction as a nonbinding advisory opinion
Base the fine exclusively on annual revenue|Apply a separate maximum for each person affected
Require a prior regulatory fine before hearing the claim|Require a medically diagnosed condition in every case
Retain all content but limit access to senior management|Substitute consultation with staff for an intrusion assessment
Keep unrestricted copies of the phone for later verification|Delete only the employee’s account and leave offline files accessible
Retain footage until the next annual loss review|Rely on a new entrance sign to establish necessity
Assess special category status by image resolution alone|Use the admission contract as a complete biometric exception
Use a group-wide unsubscribe link as the sole condition|Treat a shared customer database as proof of similarity
Consider only the subsequent advertising profile|Use continued browsing as affirmative agreement
Use one processor classification for all uses of the service|Review only the customer-facing privacy notice
Treat every ranking as a prohibited final decision|Rely solely on a statement that staff may override results'''.splitlines()
rows=P('scripts/seminars.txt').read_text().splitlines()
assert len(rows)==len(extra)==36
for i,(l,line) in enumerate(zip(d['lessons'],rows)):
 page,case,ask,answer,wrong,right=line.split('|')
 pool='mock'+str(i%2+1)
 q=next(x for x in d['questions'] if x['pool']==pool and x['competencyId']==l['competencyId'] and x['id'].endswith('-02'))
 opts=[right,wrong,*extra[i].split('|')]
 q.update(version=2,prompt=P('scripts/variants.txt').read_text().splitlines()[i]+' Which response best addresses the issue?',correctIds=['a'],explanation=answer,locator='IAPP third edition · PDF p. '+page,sourceIds=list(set(l['sourceIds']+['book'])),options=[dict(id=k,text=t,explanation=('Correct. ' if k=='a' else 'This misses the decisive point. ')+answer) for k,t in zip('abcd',opts)])
 random.Random(i+71).shuffle(q['options'])
 l['minutes']=max(l['minutes'],8)
d['version']='2.0.0'
for s in d['sources']:
 if s['id']=='book':s['review']='All 531 pages indexed by text extraction. Selected passages and section headings reviewed. See the chapter search and case workshops. Historical proposals need current-law checks.'
 if s['id']=='officialmock':s['review']='All 90 keys matched against the printed rationales. Six shared scenarios. See Practice for the interactive personal copy and selected legal corrections.'
p.write_text(json.dumps(d,indent=2,ensure_ascii=False))
P('research/sources.json').write_text(json.dumps(d['sources'],indent=2))
book=json.load(open('tmp/pdfs/book.json'))
P('.private/documents/index.json').write_text(json.dumps([' '.join(t.replace(chr(0),'').split()) for t in book]))
