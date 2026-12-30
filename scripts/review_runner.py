import subprocess,time,pathlib,sys
root=pathlib.Path('.private/review')
while not (root/'lecture-35.txt').exists():time.sleep(20)
for i in range(3):
 subprocess.run([sys.executable,'scripts/questions_v3.py'],check=True)
 if len(list(root.glob('item-*.json')))==360:break
