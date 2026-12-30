import pymupdf as fitz,json,pathlib,re,unicodedata
P=pathlib.Path
doc=fitz.open('.private/documents/book.pdf')
old=json.load(open('tmp/pdfs/book.json'))
pages=[]
for n,page in enumerate(doc,1):
 t=unicodedata.normalize('NFKC',page.get_text())
 if len(t)<70:page.get_pixmap(matrix=fitz.Matrix(.6,.6)).save(f'.private/review/p{n}.png')
 if len(t.strip())<len(old[n-1].strip())*.8:t=old[n-1]
 t=t.replace('M ember','Member').replace('U nion','Union').replace('U nited','United').replace('U S','US').replace('o�cer','officer').replace('�e ','The ').replace('con�d','confid').replace('pro�','profi').replace('�rst','first').replace('�n','fin').replace('de�','defi').replace('e�ect','effect').replace('�ow','flow').replace('�er','ffer')
 pages.append([x.strip() for x in t.splitlines() if x.strip()])
P('.private/review/pages.json').write_text(json.dumps(pages))
print(len(pages),sum(map(len,pages)),[(n+1,len(t)) for n,t in enumerate(pages) if len(t)<2],pages[18][:5])
