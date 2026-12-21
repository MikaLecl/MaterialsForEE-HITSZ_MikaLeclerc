from pathlib import Path
import json,subprocess

s=Path('00 离散数学刷题.html').read_text('utf8').split('<script>')[1].split('</script>')[0]
P,Q,Z,F,T,O=json.loads(s.split('=',1)[1].split(';\nconst $')[0])

from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
from pypdf import PdfReader
for f,name in [('simhei.ttf','hei'),('simsun.ttc','song'),('seguisym.ttf','sym'),('cambria.ttc','math')]:
 fm.registerFont(TTFont(name,'C:/Windows/Fonts/'+f,subfontIndex=int(name=='math')))
out=Path('bank/answers');out.mkdir(exist_ok=True)
missing=set()
def write(t,y,size=13,color='#193253',font='song'):
 x=46;c.setFillColor(HexColor(color))
 for ch in t:
  f=next((z for z in [font,'math','sym'] if ord(ch) in fm.getFont(z).face.charWidths),None)
  if not f:missing.add(ch);f=font
  w=fm.stringWidth(ch,f,size)
  if x+w>547:x=46;y-=size*1.75
  c.setFont(f,size);c.drawString(x,y,ch);x+=w
 return y-size*1.75
for p,(title,h,ans,src) in P.items():
 if ans!=None:continue
 file=out/(p+'.pdf');c=canvas.Canvas(str(file),pagesize=(595,842));c.setTitle(title+' 补写参考')
 for j,q in enumerate([q for q in Q if q['p']==p],1):
  write(h+'   /   '+title,795,11,'#254dae','hei')
  write('第 '+q['n']+' 题    '+q['t'],739,22,'#112644','hei')
  c.setStrokeColor(HexColor('#cad6e5'));c.line(46,710,549,710)
  y=write('参考推导（形式系统题为证明提纲）',671,14,'#057568','hei')
  for v in q.get('w','原题缺失，待补。').split('|'):y=write(v,y-12)
  t=T[q['t']]
  for label,v in zip(['解题方法','相关公式与判据','易错点'],[t[2],t[1],t[3]]):
   y=write(v,write(label,y-32,14,'#057568','hei')-7)
  assert y>50
  write('补写参考，非官方答案    /    原卷第 '+str(q['q'][0][1]+1)+' 页                                      '+str(j),38,10)
  c.showPage()
 c.save();assert len(PdfReader(file).pages)==j
print('glyphs',missing)
print('pdfs',len(list(out.glob('*.pdf'))))
for q in Q:
 for i,j,a,b in q['q']+q['a']:
  assert Path(f'bank/{i}/{j}.webp').stat().st_size>0 and 0<=a<b<=1
assert all(Path(f).is_file() for f in F)
test="""let elements={},document={querySelectorAll(){return []},getElementById(id){return elements[id]??={innerHTML:'',scrollIntoView(){}}}},localStorage={getItem(){return '[]'},setItem(){}},window={scrollTo(){}};
"""+s+"""
for(let q of Q)if(card(q).includes('undefined'))throw Error(q.id)
for(let p of order){paper=p;mode=1;side=0;dual();side=1;dual()}
change(0);word='范式';list();star('1-1',{classList:{toggle(){}}});change(2);if(!elements.results.innerHTML.includes('q1-1'))throw Error('fav');console.log('OK',Q.length,order.length,Q.filter(exam).length,Q.filter(q=>q.w).length)
"""
subprocess.run(['node'],input=test.encode(),check=True)

