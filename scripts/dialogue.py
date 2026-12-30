import pathlib,json,subprocess,re
from kokoro_onnx import Kokoro
import numpy as np,soundfile as sf
root=pathlib.Path('/private/tmp/cippvoice')
k=Kokoro(str(root/'model.onnx'),str(root/'voices.bin'))
out=pathlib.Path('public/dialogue')
out.mkdir(exist_ok=True)
for i,l in enumerate(json.load(open('src/data/content.json'))['lessons']):
 dest=out/(l['id']+'.m4a')
 if dest.exists():continue
 lines=['Let’s talk about '+l['title'].split(':')[0]+'. I have five situations for you.']
 for j,s in enumerate(l['sections']):
  lines.extend([s['scenario']+' '+['What should I look for here?','How would you explain that?','What’s the key distinction?','What should I remember?','How does the rule work here?'][(j+i)%5],s['body']])
 lines+=['Can I try one last question? What if someone says, '+l['sections'][i%5]['trap'],'That would be a mistake. '+l['sections'][i%5]['body']+' Now try explaining that to a colleague in your own words.']
 if not i:lines=['Imagine you order a birthday cake. You give the bakery your address, and a week later you find out they’ve used it to build a marketing profile. What’s bothering you about that?', 'Well, I gave them the address myself. And it’s already in a public directory. Does that make a difference?', 'It matters, but it doesn’t settle the question. Article seven of the European Union Charter protects private and family life. Article eight separately protects personal data. An address linked to you can still be personal data, even when other people can look it up.', 'So I should ask what the bakery actually did with it?', 'Exactly. Delivering a cake and building a marketing profile are different purposes. Ask what justifies the new use, what the customer was told, and whether that use fits the original purpose. A perfectly secure database can still be used unfairly.', 'Where did these ideas come from? I keep seeing Convention one oh eight in the reading.', 'That’s a Council of Europe treaty. It dates back to nineteen eighty one. Its modernisation, often called Convention one oh eight plus, strengthens safeguards such as accountability and independent oversight.', 'And are the O E C D guidelines another treaty?', 'No. They’re voluntary principles. Think about purpose specification and use limitation. Why collect this address, and what happens to it next? That takes us right back to the bakery.', 'Let me try the exam question. A business uses public contact details to profile customers. Can we rule out data protection law just because those details were public?', 'No. Start by asking whether the information relates to an identifiable person. Then examine the purpose and the basis for using it. That’s the reasoning to carry into your first practice session.']
 chunks=[]
 for n,t in enumerate(lines):
  t=re.sub(r'\b(GDPR|DPO|DPIA|EDPB|CJEU|EU|EEA|SCC|OECD|EDPS|ECHR|NIS)\b',lambda m:' '.join(m[0]),t)
  a,sr=k.create(t,voice='af_heart' if n%2==0 else 'am_michael',speed=.98,lang='en-us')
  chunks.extend([a,np.zeros(int(.38*sr))])
 wav=root/'lesson.wav'
 sf.write(wav,np.concatenate(chunks),sr)
 subprocess.run(['afconvert','-f','m4af','-d','aac','-b','64000',str(wav),str(dest)],check=True)
 print(i+1,flush=True)
