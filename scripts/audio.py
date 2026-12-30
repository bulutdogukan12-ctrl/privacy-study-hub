import json,subprocess,pathlib,concurrent.futures
out=pathlib.Path('public/audio')
out.mkdir(exist_ok=True)
def make(pair):
 i,l=pair
 text=f"Lesson {i+1}. {l['title']}. "+' '.join(f"{s['title']}. Imagine this. {s['scenario']} Pause for a moment. What rule would you apply? ... {s['body']} Here is a common mistake. It would be wrong to say that {s['trap']} Remember the distinction. {s['body']}" for s in l['sections'])+" Now close your notes. Explain one example in your own words, then try the practice questions."
 path=f'/private/tmp/cippe-lesson-{i}.aiff'
 subprocess.run(['say','-v','Samantha','-r','155','-o',path,text.replace('GDPR','G D P R').replace('CJEU','C J E U')],check=True)
 subprocess.run(['afconvert','-f','m4af','-d','aac','-b','48000',path,str(out/(l['id']+'.m4a'))],check=True)
 assert (out/(l['id']+'.m4a')).stat().st_size>100000
with concurrent.futures.ThreadPoolExecutor(3) as pool:list(pool.map(make,enumerate(json.load(open('src/data/content.json'))['lessons'])))
