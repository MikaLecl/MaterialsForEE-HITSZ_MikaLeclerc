from scan import *
from PIL import Image
import unicodedata as u
L=[json.loads((root/f'{i}.json').read_text('utf8'))for i in range(62)]
Z=[Image.open(root/str(i)/'0.webp').size for i in range(62)]
cn='〇一二三四五六七八九十'
def lines(i):
 for j,p in enumerate(L[i]):
  for a,b,x,t in p:yield j+a,x,u.normalize('NFKC',t).strip()
def cut(i,a,b):
 return [[i,j,round(max(.01,a-j-.004),4),round(min(.99,b-j-.004),4)]for j in range(int(a),min(len(L[i]),int(b)+1)) if min(.99,b-j)-max(.01,a-j)>.012 and not (min(.99,b-j)<.16 and j>int(a) and not any(y<b and y>=j and len(t)>7 and '哈尔滨工业大学' not in t for y,x,t in lines(i)))]
def txt(i,a,b):return ' '.join(t for y,x,t in lines(i) if a<=y<b and '哈尔滨工业大学' not in t)[:550]
def nums(i):
 m=[]
 for a,x,t in lines(i):
  k=re.match(r'(\d{1,2})\.(?!\d)',t)
  if i==12:k=re.fullmatch(r'(\d{1,2})',t)
  if not k:continue
  if i in [0,10,11,13,1] and x>.15:continue
  if i in [3,2] and x>.12:continue
  if i==4 and not re.match('^.\\. (在|找|设|将|求|判|分|只|用|构|给|假|把)',t):continue
  if i==14 and '分)' not in t:continue
  m.append((a,k[1]))
 return m
def spans(i,m,end=None):
 return [(a,b,n)for (a,n),(b,_) in zip(m,m[1:]+[(end or len(L[i]),'')])]
Q=[];P={}
def paper(i,name,school='深圳',ans=None,src=None):
 P[str(i)]=[name,school,ans,src if src!=None else i]
def add(i,n,k,a,b,ans=[],topic='',note='',stem=''):
 f=P[str(i)][3]
 Q.append(dict(p=str(i),n=str(n),k=k,q=cut(f,a,b),a=ans,t=topic,c=note,s=stem or txt(f,a,b)))
def seg(i,m,end=None):
 s=spans(i,m,end)
 return [cut(i,a,b)for a,b,n in s]
topics={
1:'命题 集合 关系 函数 度数 欧拉 表达式 平面图 匹配 覆盖 完备集 范式 哈密顿 平面图 覆盖 范式 集合 等价关系 基数 待补 欧拉 待补 树 平面图 着色 范式 树 哈密顿 平面图 着色',
2:'谓词 树 容斥 集合 命题 度数 哈密顿 表达式 完备集 待补 关系 欧拉 哈夫曼 平面图 覆盖 覆盖 函数 函数 哈密顿 待补 范式 着色 欧拉 等价关系 范式 树 树 待补 待补 待补 命题 关系 容斥 哈密顿 平面图',
11:'基数 函数 关系 集合 关系 度数 哈密顿 平面图 表达式 覆盖 集合 连通性 函数 覆盖 连通性 等价关系 平面图 着色 匹配 着色 集合 函数 等价关系 树 连通性 覆盖 偏序 欧拉 容斥 偏序 平面图 哈夫曼 生成树 平面图',
14:'集合 等价关系 关系 欧拉 偏序 度数 基数 欧拉 连通性 平面图 连通性 表达式 覆盖 匹配 着色 集合 偏序 连通性 欧拉 生成树 基数 匹配 度数 哈密顿 连通性 集合 覆盖 等价关系 关系 欧拉 树 表达式 平面图 着色 生成树 容斥 关系 平面图 哈夫曼 生成树'}
topics[12]=topics[11]
logic='范式 完备集 推理 PC ND FC 解释 谓词'
for i,name,h in [(2,'2025 秋 · 离散数学回忆','待核校区'),(1,'2024 秋 · 离散数学','深圳'),(14,'2022 秋 · 集合论与图论','深圳'),(11,'2021 秋 · 集图再编','深圳'),(12,'2021 计科 · 集图回忆','待核校区'),(8,'2023 秋 · 数理逻辑','深圳'),(7,'2022 春 · 数理逻辑（文件名 2020 秋）','深圳'),(9,'2022 · 数理逻辑自收集','待核校区'),(5,'2019 春 · 数理逻辑（文件名秋）','深圳')]:
 r={1:0,2:3,5:4,11:10,12:10,14:13}.get(i)
 paper(i,name,h,r)
 A=seg(r,nums(r)) if r!=None else []
 if i==2:A=seg(3,[(a-.006,n)for a,n in nums(3)])
 if i==1:A=[A[k-1]if k else []for k in [*range(1,13),16,18,0,*range(21,36)]]
 for j,(a,b,n) in enumerate(spans(i,nums(i))):
  t=topics.get(i,logic.replace('FC','FC FC') if i==7 else logic).split()[j]
  if i in topics:
   z=sum(j>=k for k in {1:[10,15,25],11:[10,20,28],12:[10,20,28],14:[15,25,35]}.get(i,[10,20,30]))
   k=['选择','判断','填空','证明' if t in ['平面图','关系','哈密顿','生成树'] and i!=1 else '解答'][z]
   n=cn[z+1]+' · '+n
  else:k='证明' if t in ['PC','ND','FC','推理'] else '解答'
  note=''
  if i==8 and j==5:n='5（FC）'
  if i==12:note='参照再编卷，题干与选项可能不同，不可套用选项字母。'
  if i==1:
   if j in [1,6,7,8,17,18,23,24]:note='原卷缺项，可对照答案卷重述。'
   if j>=25:note='对应答案卷第 '+str(j+6)+' 题。'
   if j in (19,21):note='题干缺失，待补。'
  if i==2 and j in [4,5,6,9,19,24,27,28,29,30]:note='题干或选项缺失，待补。'
  add(i,n,k,a,b,A[j] if A else [],t,note)
for j,(year,bounds,ts) in enumerate([
('2015',[.165,.195,.266,.325,.368,.536,.625,.722,.85],'范式 推理 解释 完备集 PC ND FC 谓词'),
('2016',[1.125,1.178,1.212,1.255,1.36,1.527,1.66,1.72],'范式 完备集 解释 推理 PC ND 待补'),
('2017 A',[2.16,2.198,2.235,2.269,2.366,2.566,2.626,2.681,2.718,2.75],'范式 完备集 范式 推理 PC ND FC 解释 谓词'),
('2017 B',[2.78,2.818,2.85,3.085,3.145,3.31,3.4,3.51,3.63],'范式 完备集 FC 推理 PC ND FC 谓词')]):
 id='H'+str(j);paper(id,year+' · 数理逻辑','本部',None,6)
 for k,t in enumerate(ts.split()):
  n=['一','二','二（重复编号）','三','四','五','六','七','八'][k] if j==2 else cn[k+1]
  add(id,n,'证明' if t in ['PC','ND','FC','推理'] else '解答',bounds[k],bounds[k+1],[],t,'第七、八题原文缺失' if t=='待补' else '',year+t)
for i in range(37,62,2):
 paper(i,chr(65+(i-37)//2)+' 卷','重庆大学',i+1 if i<61 else i)
 z=0;m=[];am=[]
 for y,x,t in lines(i):
  if i==61 and y>=4.42:break
  v=re.match('^([一二三四五六七八])、',t)
  if v:
   z=cn.index(v[1])
   if i!=61 and z>3:m.append((y,(z,'')))
  elif z and (i==61 or z<=3):
   v=re.match(r'^(\d{1,2})(?:\.(?![0-9])| (?=[设若下命]))',t) if i==61 else re.match(r'^(\d{1,2})\.',t)
   if v and x<.24:m.append((y,(z,v[1])))
 if i!=61:
  am=[(y,cn.index(t.replace(' ','')[0])) for y,x,t in lines(i+1) if re.match('^[一二三四五六七八]、',t.replace(' ',''))]
  ans={z:cut(i+1,a,b)for a,b,z in spans(i+1,am)}
 else:
  am=[(y,1)for y,x,t in lines(i)if y>4.4 and re.match('^[一二三四五][、 ]',t)]
  print('M',am)
  ans={j+1:cut(i,a,b)for j,(a,b,_) in enumerate(spans(i,am[:4],10.2))}
 print(i,len(m),[n for y,n in am],','.join(str(z)+n for y,(z,n) in m) if len(m) not in (20,25) else '')
 for a,b,(z,n) in spans(i,m,am[0][0] if i==61 else None):
  k=['','填空','选择','判断'][z] if z<=3 else ('证明' if '证' in txt(i,a,b) else '解答')
  if i==61 and z==3:k='计算'
  add(i,cn[z]+(' · '+n if n else ''),k,a,b,ans.get(z,[]),'','同组答案，按小题号核对。' if n else '')

for j in range(2):
 id='M'+str(j);paper(id,'M 附卷 '+'AB'[j],'重庆大学',61,61)
 m=[(y,t[0])for y,x,t in lines(61) if 10.22+3.9*j<=y<(14.1 if j==0 else 17) and re.match('^[一二三四五六七八]、',t)]
 for a,b,n in spans(61,m,14.05 if j==0 else 17):
  v=next((y for y,x,t in lines(61)if a<y<b and re.match('^(解|证明|证:)',t)),b)
  add(id,n,'证明' if '证' in txt(61,a,v) else '解答',a,v,cut(61,v,b) if v<b else cut(61,a,b))
base='命题 范式 推理 谓词 谓词 集合 偏序 关系 关系 函数 基数 连通性 欧拉 树 平面图 覆盖'.split()
for i in range(21,37):
 paper(i,fs[i].stem.split('-2026')[0],'深圳课件',i)
 for j,p in enumerate(L[i]):
  a0=j+1
  ll=[(y,t)for y,x,t in lines(i)if j<=y<j+1]
  marks=[(y,t)for y,t in ll if re.match(r'^(?:【?例(?!如|外|题$)|练习|课堂练习|习题|随堂|思考题|问题[0-9]|作业$)',t) and not re.search(r'解答|答案|续|中所|的解|课后',t[:12])]
  if (i,j) in [(21,6),(27,67),(29,61),(25,34)]:continue
  if i==33 and j>=44 and j<50:marks=[(j+.01,'习题课')]
  if i==27 and j==63:marks=[(j+.01,'偏序作业')]
  if not marks:continue
  if len(marks)>1 and ('例题' in marks[0][1] or marks[0][1] in marks[1][1]):marks=marks[1:]
  for v,(y,t) in enumerate(marks):
   a=j+.01 if not v else y
   b=marks[v+1][0] if v+1<len(marks) else j+.99
   sol=next((z for z,s in ll if y<z<b and re.match(r'^(?:解[:答 ]|解$|证[:明 ]|答案|分析:|答:|证明$)',s)),b)
   en=b
   if v==len(marks)-1:
    for h in range(j+1,min(j+5,len(L[i]))):
     head=txt(i,h,h+.48)
     if re.search('解答|答案|解:|证明:|续上|续\\)|上例',head) and not re.search(r'例\d+ (求|设|已知|判断)',head):en=h+.99
     else:break
   add(i,'P'+str(a0)+(' · '+str(v+1) if len(marks)>1 else ''),'例题' if '例' in t else '练习',a,sol,cut(i,sol,en) if en>sol else [],'', '' if en>sol else '课件原页，可能含随题讲解。')
hw=['49 3 4 27','57 4 6 11 12 13 15 18','45 3 7 11 14 16','42 2 5 9 10 13','36 7 8 12 13 15','91 4 8 9 15 16 17 20(3/4) 25 35 41 44 47','68 32(4/5) 33 36 39 46 50','72 3 11 14 17 19','62 21 22 24 25 29 30','75 7 10 12 21 23','38 29 34 37 39','91 4 6 11 14 18 23 28 34 39 41 48','51 7 13 22 23 10 14 18 19 21','20 4 5 9 13;46 24 25 29 30;65 36 41 42','34 4 7 14 15;73 17 21 24','33 8 10 11 17 18;78 21 22 25;116 32 34 35']
for i,g in enumerate(hw,21):
 for line in g.split(';'):
  j,*ids=line.split()
  for n in ids:
   a=int(j)-1;ref=[]
   if i==21:ref=cut(15,3,4) if n=='27' else cut(15,13,13.68)
   if i==22:ref=cut(15,13.66,15)
   add(i,'教材 '+n,'作业',a,a+1,ref,base[i-21],'仅有教材题号，待补题干。' if i!=29 or n!='24' else '课件列出反例要求。')
for i in [15,16,17,18,19,20]:
 paper(i,fs[i].stem,'练习资料',i)
 if i in [17,20]:
  m=[(y,t[:2])for y,x,t in lines(i)if y>1 and re.match('例[一二三四五]',t)]
  for a,b,n in spans(i,m):
   v=next((y for y,x,t in lines(i) if a+.018<y<b and re.match('解|证明|思路|分析|法|首先|方法',t)),min(b,a+.077))
   add(i,'P'+str(int(a)+1)+n,'练习',a,v,cut(i,a,b),'FC' if i==17 else {1:'范式',2:'完备集',3:'推理',6:'解释',7:'解释'}.get(int(a),'推理'))
 elif i==15:
  for j in (3,5,6,9,11,12,15):
   m=[(y,t)for y,x,t in lines(i) if int(y)==j and re.search('课堂练习|习题[12]第|周六出游|^\\d+\\. 能否|^\\d+\\. “|^\\d+\\. 已知|^\\d+\\. 给出|^例',t)]
   for k,(a,b,n)in enumerate(spans(i,m,j+.96)):
    add(i,f'P{j+1} · {k+1}','自测' if j==15 else '练习',a,min(a+.06,b),[] if j==15 else cut(i,a,b))
 else:
  for j,p in enumerate(L[i]):
   add(i,f'P{j+1}','方法复习',j,j+1,cut(i,j,j+1),'','按原资料页复习，不计入考频。')
for i in range(15,37):print(i,sum(q['p']==str(i) and q['k']!='作业' for q in Q),end=' ')

from collections import Counter
sol={};idx=Counter()
for line in (root/'sol.txt').read_text('utf-8-sig').splitlines():
 if line in P:p=line;sol[p]=[]
 elif line:sol[p].append(line)
for p in sol:assert len(sol[p])==sum(q['p']==p for q in Q),(p,len(sol[p]))
tips={}
for line in (root/'tips.txt').read_text('utf-8-sig').splitlines():
 if line:
  t,pattern,*parts=line.split('|');tips[t]=[pattern.replace("/","|"),*parts]
for q in Q:
 p=q['p'];i=P[p][3];j=idx[p];idx[p]+=1
 q['id']=p+'-'+str(j+1)
 if p in sol:
  v=sol[p][j]
  if v!='-':q['w']=sol['2'][26] if v.startswith('@') else v
 if q['id']=='29-'+str(idx['29']) and p=='29' and q['n']=='教材 24':q['w']='A={1,2}。取 R=S=I，则差为空，不自反。取 R={(1,2)}、S={(2,1)}，二者均反对称且传递，并集既非反对称也不传递，因为缺 (1,1)。'
 if not q['t']:
  st=q['s'].replace(' ','')
  q['t']=next((t for t,v in tips.items() if re.search(v[0],st)),base[i-21] if 21<=i<=36 else '命题' if i==15 else '综合')
 if q['q']==[]:print('blank',p,q['n'])
 if q['t'] not in tips:print('unknown',q['t'])
 if p=='2' and j in [1,2,3,7]:q['c']='部分选项未回忆出，按已知题干求解。'
 if p=='1' and j in [0,11,26,28]:q['c']+=' 原卷与参考卷有差异，见订正。'
 if p=='1' and j==2:q['c']='选项 C 缺失。'
tags={
'37':'集合 计数 范式 代数结构 树 集合 谓词 代数结构 代数结构 度数 函数 计数 代数结构 树 生成树 集合 等价关系 谓词 代数结构 平面图',
'39':'集合 关系 谓词 代数结构 欧拉 偏序 命题 代数结构 关系 连通性 代数结构 完备集 代数结构 代数结构 连通性 函数 关系 范式 平面图 计数',
'41':'集合 关系 命题 代数结构 连通性 集合 关系 谓词 代数结构 连通性 函数 代数结构 代数结构 代数结构 连通性 集合 等价关系 谓词 度数 递推',
'43':'集合 谓词 关系 连通性 连通性 集合 关系 命题 代数结构 连通性 函数 完备集 代数结构 代数结构 欧拉 集合 关系 范式 连通性 递推',
'45':'集合 关系 整除 代数结构 连通性 代数结构 关系 谓词 代数结构 连通性 集合 代数结构 代数结构 代数结构 连通性 函数 关系 推理 谓词 连通性',
'47':'集合 代数结构 谓词 代数结构 连通性 函数 等价关系 代数结构 偏序 连通性 集合 完备集 偏序 代数结构 连通性 函数 关系 范式 度数 连通性',
'49':'等价关系 函数 关系 代数结构 连通性 集合 等价关系 关系 完备集 谓词 代数结构 代数结构 代数结构 代数结构 度数 集合 命题 代数结构 代数结构 连通性 偏序 完备集 谓词 代数结构 平面图',
'51':'集合 关系 完备集 代数结构 代数结构 集合 关系 关系 命题 谓词 代数结构 代数结构 代数结构 代数结构 连通性 集合 关系 计数 代数结构 欧拉 函数 关系 谓词 树 计数',
'53':'集合 关系 范式 代数结构 连通性 集合 谓词 代数结构 度数 连通性 集合 关系 代数结构 代数结构 连通性 函数 偏序 范式 代数结构 哈夫曼',
'55':'集合 关系 谓词 代数结构 欧拉 集合 命题 代数结构 偏序 连通性 集合 完备集 整除 代数结构 平面图 关系 谓词 代数结构 度数 表达式',
'57':'关系 关系 完备集 代数结构 连通性 函数 代数结构 集合 哈密顿 树 集合 关系 关系 谓词 代数结构 命题 关系 偏序 谓词 连通性',
'59':'集合 函数 集合 欧拉 图的矩阵 集合 关系 关系 关系 命题 谓词 代数结构 偏序 连通性 树 集合 代数结构 函数 推理 代数结构 推理 关系 图的矩阵 集合 度数',
'M0':'命题 谓词 集合 关系 关系 函数 代数结构 平面图','M1':'命题 推理 容斥 集合 关系 平面图 函数 代数结构'}
extra={
'15-13':'按 pq=00、01、10、11 排列。¬p 为 1100，p∧q 为 0001，p∨q 为 0111，p→q 为 1101，p↔q 为 1001。因 p→q 等值于 ¬p∨q，p 假时必真。',
'15-14':'只有 p 才 q 表示 q→p，只要 p 就 q 表示 p→q。前者中 p 必要，后者中 p 充分。',
'15-15':'任取赋值 v，若 A∧B 恒真，则 v(A)=v(B)=1。因 v 任意，两者都恒真。反之，若 A、B 恒真，则任取 v 均有 v(A∧B)=1，故合取恒真。',
'15-16':'p→q≡¬p∨q；¬(p∧q)≡¬p∨¬q；p∧(q∨r)≡(p∧q)∨(p∧r)；p∨(p∧q)≡p。',
'15-17':'101 对应 m₅=p∧¬q∧r，M₅=¬p∨q∨¬r。前者在该行真，后者在该行假。',
'15-18':'把真行对应的极小项析取，把剩余行的极大项合取。真行数分别为 0、2ⁿ 或介于其间时，公式依次为矛盾式、重言式或偶然式。',
'15-19':'p∨q≡¬(¬p∧¬q)，p→q≡¬(p∧¬q)，p↔q≡¬(p∧¬q)∧¬(q∧¬p)。',
'15-20':'例如 p→q、q 推 p 不成立，取 p 假 q 真。证 B→C 时临时假设 B 并推出 C；证 ¬B 时临时假设 B 并推出矛盾。最后解除各自的假设。',
'15-21':'不都是为 ∃x¬P(x)，都不是为 ∀x¬P(x)。∀x∃y 允许 y 随 x 变化，∃y∀x 要求固定同一个 y。闭式无自由变项，仍可能在某个解释下为假。',
'21-6':'① 按 pqr 从 000 到 111 排列，真值依次为 11101010，成假行为 011、101、111。② 按 pq 排列为 1111，是分离规则对应的重言式。③ ¬(¬p∨q)∧q≡p∧¬q∧q，四行全假。',
'21-8':'p=1，q=1，r=0。代入各式得到 0、1、0、0。例如第 4 式内层 ¬r→¬q 为假，而 p→¬r 真，外层前件 q→p 真，故全式假。',
'27-26':'① 依次为假、真、假、假、假、真、真。关系图包含所有自环及 e→c、e→a、d→c、d→b、d→a、c→a、b→a。最大元 a，无最小元，极大元 a，极小元 d、e。B₁ 上界 {c,a}，上确界 c，无下界。B₂ 上界 {a}、下界 {d}，上确界 a、下确界 d。B₃ 上界 {a}，上确界 a，无下界。② 哈斯图自 c 向上连 a、d，另有 b、e 两个孤立点。极大元 a、b、d、e，极小元 b、c、e。',
'34-8':'依次合并 1+1=2，2+2=4，3+4=7，4+5=9，7+9=16。最小带权路径长度为 2+4+7+9+16=38。',
'34-16':'设有 i 个内部顶点。每个内部顶点有两个孩子，故 2i=n−1。又 n=i+t，合并得 i=t−1，n=2t−1。'}
refs={'H0-3':(20,7.5327,8),'H0-7':(17,5.0623,6),'H1-3':(20,7.323,7.5327),'H1-4':(20,3.7858,5),'H2-2':(20,2.527,3),'H2-4':(20,3.4722,3.7858),'H3-3':(20,6.7953,7.323)}
for q in Q:
 id=q['id'];p=q['p'];j=int(id.split('-')[-1])-1
 if p in tags:q['t']=tags[p].split()[j]
 if id in extra:q['w']=extra[id]
 if id in refs:q['a']=cut(*refs[id])
 if id=='61-10':q['t']='关系'
 if id=='61-31':q['t']='图的矩阵'
 if id=='14-11':q['t']='平面图'
 if id=='11-20' or id=='12-20':q['t']='连通性'
 if id=='27-26':q['k']='作业';q['t']='偏序'
 if p in ['21','22','23','24','25'] and q['k']!='作业':
  q['t']={'21':'命题','22':'范式','23':'推理','24':'谓词','25':'谓词'}[p] if q['t'] in ['集合','函数','关系','代数结构','连通性','度数'] else q['t']
 if p.isnumeric() and 21<=int(p)<=36 and q['k'] in ('练习','例题') and not q['a'] and not q.get('w'):
  i=int(p);a=q['q'][0][1];s=q['s']
  if (i,a+1) in [(35,61),(35,62),(33,45)]:q['k']='方法复习'
  if i in [32,35,36] and len(s)<14:q['k']='练习组'
  if i==35:q['t']='平面图'
  if i==36:q['t']='匹配' if a+1 in [30,31,32] else '着色' if a>=34 else '覆盖'
  if i==32:q['t']='度数' if a==83 else '图的矩阵' if a==88 else '连通性'
  if i in (27,29,28):q['t']='等价关系' if i==27 and a<34 else '偏序' if i==27 else '关系'
  if i==30:q['t']='函数'
  if i==31:q['t']='基数'
  if i==26:q['t']='集合' if a<59 else '容斥'
  if (i,a+1) in [(33,47),(34,72),(35,66),(21,36),(27,63)]:q['a']=cut(i,a+1,a+2)
  if i in [21,22,24] and not q['a']:q['a']=cut(i,a,a+1)

pairs={21:{45:48},22:{46:48,52:56},23:{39:42,43:44},26:{76:77,78:79,80:82,83:85,86:89},27:{11:12,45:46,71:72,78:79},28:{36:37,41:42,62:63,64:66},29:{17:19,24:25,37:38,44:49,59:60},30:{23:24,25:26,30:31,59:60,62:63,64:65,68:69,70:71},31:{16:17,30:31},32:{96:100},33:{47:48},34:{59:61,70:71,72:73},35:{63:65,66:67},36:{103:104,105:106,109:112}}
for j in (75,76,77,78,79):
 if j in (75,76):add(34,'P'+str(j),'练习',j-1,j-1+.48,cut(34,j-1+.48,j),'树' if j==75 else '生成树')
 if j==78:add(34,'P78','练习',77,78,cut(34,77,78),'生成树','本页右侧附有原解。')
 if j==77:
  add(34,'P77 · 1','练习',76.12,76.33,[],'树')
  add(34,'P77 · 2','练习',76.33,77,[],'生成树')
 if j==79:
  for k,(a,b,t) in enumerate([(.14,.285,'树'),(.3,.44,'树'),(.45,.66,'哈夫曼')]):add(34,'P79 · '+str(k+1),'练习',78+a,78+b,[],t)
sup={
(26,'P19'):'这是归纳定义。0、1 已在 A 中，按连接规则 01 也在 A 中，所以可以举 0、1、01。每个非空有限二进制串都能按长度归纳构造。',
(26,'P20'):'a₀=1=2⁰。若 aᵢ=2ⁱ，则 aᵢ₊₁=2aᵢ=2ⁱ⁺¹。故 S={1,2,4,8,…}。',
(27,'P7 · 2'):'m 整除 0，故 xRx。若 m 整除 x−y，则 m 也整除其相反数，故对称。若 m 分别整除 x−y 与 y−z，则 m 整除二者之和 x−z，故传递。因此 R 是等价关系。',
(27,'P43'):'整除图的覆盖边为 1→2,3,5,7；2→4,6；3→6,9；4→8。幂集的哈斯图按集合大小 0、1、2、3 分四层，只连相差一个元素的包含对。',
(27,'P80'):'对 k 归纳证明 Rᵏ⊆Sᵏ。k=1 由已知。若 (x,z)∈Rᵏ⁺¹，取 y 满足 (x,y)∈Rᵏ 且 (y,z)∈R，归纳假设给出 (x,z)∈Sᵏ⁺¹。对所有正整数 k 取并即得。',
(28,'P43'):'用 ij 表示 (i,j)。并为 {11,12,13,22,23}，交为 {23}，差为 {11,12}，补为 {13,21,22,31,32,33}，对称差为 {11,12,13,22}。先 R₁ 再 R₂，复合为 {12,13}。矩阵题按行列出，行间用 / 分隔。并 1110/1101/1111/0110，交 1000/0100/0010/0010，差 0110/0000/1001/0000，补 0001/1011/0100/1101，对称差 0110/1001/1101/0100，布尔积 1111/1101/1110/0110。',
(29,'P26'):'① 正整数上的整除是自反、反对称、传递的，既非对称也非反自反。② 按所给顺序关系矩阵各行为 1011111、0101111、0010111、0001111、0000111、0000010、0000001。逆关系为被整除，矩阵转置，性质相同。③ 只列成立的性质。R₁、R₂ 反对称且传递，R₃、R₅ 反自反、反对称且传递，R₄ 对称、反对称且传递。',
(29,'P61'):'R₁ 是按 {a,b}、{c}、{d,e} 分块的等价关系，三种闭包都等于自身。R₂ 缺 aa、ee，不自反；缺 ed，不对称；ab 与 ba 缺 aa，不传递。自反闭包补 aa、ee，对称闭包补 ed，传递闭包只补 aa。第二问沿链可达即属于闭包，补 ac、ad、ae、bd、be、ce。',
(32,'P84'):'① 按双向完全有向图，入度和出度均为 n−1，总度为 2(n−1)。② 2m=4+6+n−4=m+6，故 m=6。③ 奇度之和为 20−6−8=6，可能为六个 1、三个 1 与一个 3、两个 3，或 1 与 5。',
(34,'P75'):'八个顶点的树度数和必须为 14。第一列和为 20，排除。第二、三列和为 14 且均为正数，故都可实现。第二列两个 3 度点之间放 0、1、2 个 2 度点，分别有 3、1、1 种。第三列三条枝长之和为 7，分拆为 1+1+5、1+2+4、1+3+3、2+2+3。',
(34,'P77 · 1'):'n=t+5，m=t+4。由握手定理 t+4+6+4=2(t+4)，故 t=6，n=11，m=10。',
(34,'P77 · 2'):'生成树有 5 条边。余边数为 m−5，故 m=9 或 12 均不可。m=10 时可取 1-2-3-4-5-6 与 1-3-5-2-6-4 两条边不相交的路径之并。',
(34,'P79 · 1'):'根深度为 0。每层全部分叉时至多 rʰ 片叶。达到高度 h 至少有 h 个内部点，设内部点 i，则叶数为 (r−1)i+1，最少 (r−1)h+1，每层仅延长一条分支即可。',
(34,'P79 · 2'):'若无圈，连通图便是树，只有 n−1 条边，矛盾。亦可取生成树，任加一条树外边即形成圈。',
(34,'P79 · 3'):'依次合并 5+6、9+10、10+11、15+15、19+21、30+30、40+60。一个最优编码为 a=10，b=110，c=111，d=001，e=010，f=000，g=0111，h=0110。带权路径长度 281（权按百分数计）。',
(35,'P63'):'反设所有面的次数都至少为 5，则 5f≤2m。若题设 f<12，由 n≤2m/3 得 m≤3f−6，再由 5f≤2m 得 f≥12，矛盾。f=12 的正十二面体说明严格不等号不可省。',
(36,'P107'):'Kₙ 中最大点独立集只有 1 个点，最小点覆盖数 n−1。顶点两两配对得最大匹配数 ⌊n/2⌋，故最小边覆盖数 ⌈n/2⌉。',
(36,'P108'):'Kᵣ,ₛ 中取较大一侧得最大独立集大小 s，最小点覆盖数 r。较小一侧各配一个不同邻点，得最大匹配数 r，最小边覆盖数 s。',
(36,'P113'):'3n=2m，故 n 偶。将哈密顿圈交替染两色，余下每点恰接一条边，构成完美匹配，统一染第三色。又任一点的三条边需三色，故 χ′=3。'}
keep=[]
for q in Q:
 i=P[q['p']][3]
 if 'id' not in q:
  idx[str(i)]+=1;q['id']=str(i)+'-'+str(idx[str(i)])
 if 21<=i<=36 and q['n'].startswith('P'):
  j=int(q['n'][1:].split()[0])
  if q['s'].strip() in ['例子','练习','例题'] and ' · ' in q['n']:continue
  if (i,j) in [(33,45),(35,61),(35,62),(27,69),(27,70)]:continue
  if (i,q['n']) in sup:q['w']=sup[i,q['n']]
  en=pairs.get(i,{}).get(j)
  if en:
   q['a']=cut(i,j,en);q['q']=cut(i,j-1,j);q['c']=''
   if (i,j)==(32,96):q['q']=cut(i,95,97);q['a']=cut(i,97,100)
  elif any(s<j<=end for s,end in pairs.get(i,{}).items()):continue
  if not q.get('w') and not q['a'] and q['k']!='练习组':
   sol=next((y for y,x,t in lines(i)if int(y)==j-1 and y>j-.80 and re.match('^(解[ :]|解$|分析[: ]|答[: ]|证[ :]|证明[: ]|方法一)',t)),None)
   if sol and len(q['q'])==1 and q['q'][0][2]<.18:
    q['q']=cut(i,j-1,sol);q['a']=cut(i,sol,j);q['c']=''
  if i==36 and j>=103:q['t']='覆盖' if j<109 else '着色'
  if i==34 and j in (56,59):q['t']='哈夫曼'
  if i==27 and j==64:q['c']=''
  if q.get('w') and q['c'].startswith('课件原页'):q['c']=''
  if q['k']=='练习组':q['c']='图片合页，可能含解答，按原页阅读。'
 keep.append(q)
Q=keep

exec((root/'extra.py').read_text('utf-8-sig'))
print('count',len(Q),'no solution',Counter(q['p'] for q in Q if not q.get('w') and not q['a'] and q['k']!='作业'))
print('uncat',Counter(q['p']for q in Q if q['t']=='综合'))
def save():
 data=[P,Q,Z,[p.as_posix()for p in fs],tips,list(P)]
 s=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
 Path('00 离散数学刷题.html').write_text((root/'ui.html').read_text('utf-8-sig').replace('/*DATA*/',s).replace('/*LENS*/',str(list(map(len,L)))),'utf8')
if (root/'ui.html').exists():save()

