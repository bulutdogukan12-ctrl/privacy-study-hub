import pathlib,json,subprocess,re,time
from kokoro_onnx import Kokoro
import numpy as np,soundfile as sf
root=pathlib.Path('/private/tmp/cippvoice')
k=Kokoro(str(root/'model.onnx'),str(root/'voices.bin'))
out=pathlib.Path('public/lectures')
out.mkdir(exist_ok=True)
for i,l in enumerate(json.load(open('src/data/content.json'))['lessons']):
 dest=out/(l['id']+'.m4a')
 if dest.exists():continue
 p=pathlib.Path(f'.private/edited/lecture-{i}.txt')
 while not p.exists():time.sleep(15)
 lines=re.findall(r'(?im)^\s*(Teacher|Student):\s*(.+)',p.read_text().replace('*',''))
 if len(lines)<4:print('Bad transcript',i,flush=True);continue
 chunks=[]
 for who,t in lines:
  t=re.sub(r'\b(GDPR|DPO|DPIA|EDPB|CJEU|EU|EEA|SCC|OECD|EDPS|ECHR|NIS)\b',lambda m:' '.join(m[0]),t)
  a,sr=k.create(t,voice='af_heart' if who.lower()=='teacher' else 'am_michael',speed=.98,lang='en-us')
  chunks.extend([a,np.zeros(int(.38*sr))])
 wav=root/'deep.wav'
 sf.write(wav,np.concatenate(chunks),sr)
 subprocess.run(['afconvert','-f','m4af','-d','aac','-b','64000',str(wav),str(dest)],check=True)
 print(i+1,flush=True)
