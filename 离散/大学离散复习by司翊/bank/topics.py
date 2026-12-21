from pathlib import Path
import re,json
root=Path('bank')
import json
s=Path('00 离散数学刷题.html').read_text('utf8').split('<script>')[1].split('</script>')[0]
P,Q,Z,F,T,O=json.loads(s.split('=',1)[1].split(';\nconst $')[0])

G=[];B=[]
for row in (root/'outline.txt').read_text('utf-8-sig').splitlines():
 if '|' not in row:G.append(row);continue
 name,t,desc,task,*rest=row.split('|')
 formula,how,pit=T[t][1:]
 B.append([len(G)-1,name,desc,task,*(rest+[formula,how,pit][len(rest):])])
assert len(B)==54
defaults=dict(zip('命题 范式 完备集 推理 ND 谓词 解释 集合 计数 容斥 关系 等价关系 偏序 函数 基数 连通性 度数 图的矩阵 欧拉 哈密顿 树 生成树 表达式 哈夫曼 平面图 覆盖 匹配 着色 代数结构 递推 整除 PC FC 待补'.split(),[0,2,3,4,5,6,7,11,14,15,16,20,21,23,25,26,27,30,32,33,34,35,37,38,39,43,44,46,49,50,51,52,53,-1]))
M={
'1':'0,2 12 19,18,20,21 23,24 28,27 32,33 37 40 31 43,44 3 2 33,29 41,32 44,43 2 11 20 25 -1 32,27 -1 34,27 39 46,47 2,0 34,35 33 40,39 46',
'2':'8,7 34,29 23,15,14 11 0 28 33 37 3 -1 18,19 32,29 38 39 42,43 43,27 24,23 23,20 33,31 -1 2,20 46,47,31 32 20 2 37,34 34,27 -1 -1 -1 1 18,17 15,14 33 39,40,46',
'11':'25,12 23,24 16,12,14 11,13 20,21,18 28,27 33 40 37 43,44 11 34,29 23 43 26 20 41 32,31 44,45,31 29 11 23,14 20,14 34,27 35 43,44 21,22 32,27 15 21,22 39,40 38 36,35 39,40,46',
'14':'11 20,14 17 32,27 21,22 28,27 25 32,33 33,29 39 40 37 41 42,43,44 46,47 11 21,22 29,34 32 35 25 44,45,31 28 33,29 40 11 43,44 20 20,21 32,27 34,27 37 39 46,47 35,26 15,14 20,17,18 39,40 38 35,29',
'15':'0 0 1 2 2 4 4,5 5 5 8 7 10 0 0 0 1 2 2 3,1 4,5 8,6',
'5':'2 3 4 52 5 53 7 6','8':'2 3 4 52 5 53 7 6','9':'2 3 4 52 5 53 7 6','7':'2 3 4 52 5 53 53 7 6',
'H0':'2 4,1 7 3 52 5 53 6,4','H1':'2 3 7 4,1 52 5 -1','H2':'2 3 2 4 52 5 53 7 6,10','H3':'2 3 7,53 1 52 5 53 6,10'}
M['12']=M['11']
M['16']='5,8 8,15 19,21 21,22 25,27 32,33 33,35 36,38 41,43 46,47'
M['18']='32 32,33 33'
M['19']='42,43 44 45,31,46 47,48'
for q in Q:
 p=q['p'];i=P[p][3];s=re.sub(r'\s','',q['s']);t=q['t']
 if p in M:tags=list(map(int,M[p].split()[int(q['id'].split('-')[1])-1].split(',')))
 else:
  tags=[defaults[t]]
  def match(reg,*ids,replace=False):
   if re.search(reg,s):
    if replace:tags.clear()
    tags.extend(ids)
  if i in range(21,37) and not q['n'].startswith('教材'):
   j=q['q'][0][1]+1
   if i==21:tags=[0]
   if i==22:tags=[1 if j<18 else 2 if j<39 else 3 if j<45 or j==50 else 2]
   if i==23:tags=[4] if j<24 or j==39 else [5]
   if i==24:tags=[6 if j<27 or j==36 or j==37 else 7]
   if i==25:tags=[8 if j<15 else 9 if j<23 else 10]
   if i==26:tags=[11] if j<60 or j>=76 else [15]
   if i==27:tags=[20 if j<34 else 21 if j<43 else 22 if j<68 else 18]
   if i==28:tags=[16 if j<34 else 17]
   if i==29:tags=[18 if j<34 else 19]
   if i==30:tags=[23 if j<42 else 24]
   if i==31:tags=[25]
   if i==32 and j in [84,85,86,87,88,89]:tags=[27 if j==84 else 26 if j==85 else 29 if j<88 else 31 if j==88 else defaults[t]]
   if i==33:tags=[32 if j<25 else 33]
   if i==34:tags=[35 if j in [29,76,78] else 36 if j==45 else defaults[t]]
   if i==35:tags=[41 if j in [58,72] else 39 if j in [63,70] else 40]
   if i==36:tags=[42,43] if j==18 else [45,31] if j==24 else [defaults[t]]
  if q['n'].startswith('教材'):
   tags=[{21:0,22:2,23:5,24:6,25:8,26:11,27:21,28:16,29:18,30:23,31:25,32:26,33:32,34:34,35:39,36:43}[i]]
   if i==22 and q['n'].endswith(' 4'):tags=[1]
   if i==34:tags=[{20:34,46:35,65:37}[q['q'][0][1]+1]]
   if i==36:tags=[{33:43,78:46,116:47}[q['q'][0][1]+1]]
  elif t not in ['代数结构','整除','递推']:
   if t in ('命题','范式','推理','完备集') or i in [21,22,23]:
    match('等值|等价式',1);match('范式|极小项|极大项',2);match('完备集|与非|或非|↑|↓',3)
   if t in ('谓词','解释') or i in [24,25]:
    match('前束',9);match('量词|等值',8);match('构造解释|赋值|真假|解释为',7);match('推理|证明.*有效',10)
   if t in ('集合','计数','容斥') or i==26:
    match('幂集|子集|P\\(|⊆|隶属',12);match('证明|求证|证:',13);match('容斥|至少会|恰好被',15)
   if t in ('关系','等价关系','偏序') or i in (27,28,29):
    match('复合|关系运算|逆关系|限制与像',17);match('自反|传递|对称',18);match('闭包|Warshall',19);match('等价关系|商集|划分|等价类',20);match('偏序|半序',21);match('哈斯|Hass|大元|小元|上界|下界',22)
   if t=='函数':match('逆函数|反函数|复合',24);match('单射|满射|双射',23)
   if t in ('连通性','度数','树','生成树','欧拉','哈密顿','匹配','覆盖','平面图','着色') or 32<=i<=36:
    match('度数列|度序列|图化',28);match('握手|度数和|度顶点|奇度',27);match('割点|桥|连通度|强连通',29);match('邻接矩阵|可达矩阵',30);match('二部图|二分图',31);match('欧拉图|欧拉回路|欧拉通路|Euler',32);match('哈密|汉密',33);match('生成树|基本回路|基本割集',35);match('最小生成|Kruskal|Prim',36);match('根树|二叉树|叉正则|正则树',37);match('哈夫曼|最佳前缀',38);match('非平面|不可平面|可平面性',40);match('对偶',41);match('支配集',42);match('点覆盖|点独立',43);match('匹配|边覆盖|边独立',44);match('完备匹配|完全匹配|Hall',45);match('点色数|点着色|课程安排',46);match('边色数|边着色',47);match('地图|面着色|面色数',48)
  if i==17:tags=[53]
  if i==20 and t=='解释':tags=[7]
  if id_:= {'36-11':[46],'36-12':[46],'36-14':[46],'36-2':[45,31],'34-33':[34,35],'34-34':[38],'28-1':[16],'29-20':[19,18],'27-26':[21,22],'26-18':[12,13],'35-17':[40,31]}.get(q['id']):tags=id_
 if '前束' in s:tags=[9,8]
 if q['id']=='25-7':tags=[7]
 if q['id']=='25-1':tags=[6,8]
 if q['id']=='H3-3':tags=[7,10]
 q['tags']=list(dict.fromkeys(tags))
 q['zone']='cq' if P[p][1]=='重庆大学' else 'ppt' if P[p][1]=='深圳课件' else 'hit'
 q['out']=all(x>=49 for x in tags)
 q['miss']='待补' in q['c'] or t=='待补'
assert len({q['id']for q in Q})==len(Q)==1037
print([(g,sum(q['zone']==g for q in Q),sum(q['out']and q['zone']==g for q in Q)) for g in ['hit','cq','ppt']])
print('empty',[b[1] for k,b in enumerate(B)if not any(k in q['tags'] for q in Q)])
(root/'taxonomy.json').write_text(json.dumps([G,B,{q['id']:[q['tags'],q['zone'],q['out'],q['miss']]for q in Q}],ensure_ascii=False),'utf8')

