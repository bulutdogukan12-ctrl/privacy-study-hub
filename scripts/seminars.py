import pathlib,json,subprocess,re
from kokoro_onnx import Kokoro
import numpy as np,soundfile as sf
root=pathlib.Path('/private/tmp/cippvoice')
k=Kokoro(str(root/'model.onnx'),str(root/'voices.bin'))
out=pathlib.Path('public/seminars')
out.mkdir(exist_ok=True)
for i,l in enumerate(json.load(open('src/data/content.json'))['lessons']):
 dest=out/(l['id']+'.m4a')
 if dest.exists():continue
 page,case,ask,answer,wrong,right=pathlib.Path('scripts/seminars.txt').read_text().splitlines()[i].split('|')
 lines=[case,ask,answer,'So, which approach would you choose? '+wrong+', or '+right[0].lower()+right[1:]+'?',right+'. Think of one change to the facts that could change your answer.']
 chunks=[]
 for n,t in enumerate(lines):
  t=re.sub(r'\b(GDPR|DPO|DPIA|EDPB|CJEU|EU|EEA|SCC|OECD|EDPS|ECHR|NIS)\b',lambda m:' '.join(m[0]),t)
  a,sr=k.create(t,voice='af_heart' if n%2==0 else 'am_michael',speed=.98,lang='en-us')
  chunks.extend([a,np.zeros(int(.38*sr))])
 wav=root/'lesson.wav'
 sf.write(wav,np.concatenate(chunks),sr)
 subprocess.run(['afconvert','-f','m4af','-d','aac','-b','64000',str(wav),str(dest)],check=True)
 print(i+1,flush=True)
