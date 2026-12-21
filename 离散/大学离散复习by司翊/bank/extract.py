from scan import *
import pdfplumber,logging
logging.disable(60)
for i in [*range(15),*range(37,len(fs)),*range(15,37)]:
 pages=[]
 with pdfplumber.open(fs[i]) as d:
  for p in d.pages:
   lines=[[round(l['top']/p.height,4),round(l['bottom']/p.height,4),round(l['x0']/p.width,4),l['text']] for l in p.extract_text_lines(return_chars=False,x_tolerance=2)]
   pages.append(lines);p.close()
 (root/f'{i}.json').write_text(json.dumps(pages,ensure_ascii=False),'utf8')
 print(i,fs[i].stem[:11],len(pages),str(pages[0])[:80],flush=True)
