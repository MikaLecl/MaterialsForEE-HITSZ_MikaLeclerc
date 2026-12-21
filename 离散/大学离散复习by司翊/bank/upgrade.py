from pathlib import Path
import json,re,subprocess
root=Path('bank')
def read(f):return (root/f).read_text('utf-8-sig')
dest=Path('00 离散数学刷题.html')
raw=dest.read_text('utf8')
data=raw.split('const [P,Q,Z,F,T,order]=')[1].split(';\nconst $')[0]
lens=raw.split('const lens=')[1].split(';')[0]
ui=read('ui.html')
def part(a,b):return ui[ui.index(a):ui.index(b,ui.index(a)+1)]
card=part('function card(','function locate(').replace('f=counts[t]','f=rate(q).sum').replace("miss=q.c.includes('待补')||t=='待补'","miss=q.miss").replace("""<span class="tag">'+t+'</span>""","""'+q.tags.map(unitLink).join('')+'""")
card=card[:card.index('该知识点出现于')]+"""'+(q.out?'考纲外补充　·　':'')+(q.miss?'题干待补，不计考频':freqText(rate(q)))+'</div></article>'
}
"""
card=card.replace('tip=T[t]',"tip=q.tags[0]<0?T[t]:['',...units[u>=0&&q.tags.includes(u)?u:q.tags[0]].slice(4)]")
dual=ui[ui.index('function turn('):].replace("let ids=order.filter(i=>!school||P[i][1]==school);","let pool=zonePool(),schools=unique(pool.map(q=>P[q.p][1])),ids=order.filter(i=>pool.some(q=>q.p===i)&&(!school||P[i][1]==school));").replace("let qs=Q.filter","let qs=pool.filter").replace("qs.indexOf(q)+1);","Q.filter(x=>x.p==paper).indexOf(q)+1);").replace("ans==null?qs.indexOf(q)+1:a","ans==null?Q.filter(x=>x.p==paper).indexOf(q)+1:a").replace("innerHTML='<div class=\"row pages\">'+sel(unique(order.map(i=>P[i][1]))","innerHTML=zones()+'<div class=\"row pages\">'+sel(schools").replace("x.n+'　'+x.t","x.n+'　'+(units[x.tags[0]]?.[1]||'待补')")
css="""<style>
.zones{margin:17px 0}.zones label{cursor:pointer;display:flex;align-items:center;gap:7px;font-size:14px}.zones input{min-width:16px;width:16px;height:16px;accent-color:#244abb}.hint{margin-top:13px}.layout{grid-template-columns:265px minmax(0,1fr)}aside details{margin:4px 0}aside summary{color:#243c5f;background:#f6f8fc;padding:9px;font-size:14px}aside summary small{float:right;font-weight:400}aside button{font-size:14px;padding:7px 9px}aside details button{padding-left:20px}button.on small{color:#e2ecff}aside p{margin:14px 6px}.tag{border:none}.guide{border:1px solid #c8dcdf;border-radius:15px;background:#fff;padding:19px 24px;margin-bottom:20px;box-shadow:inset 4px 0 #208475}.guide b,.guide strong{color:#116e66}.guide .math{background:#edf7f6;color:#115f57}.guide h2{font-size:22px;margin:6px 0}.guide p{margin:7px 0}.recs{padding-top:12px;margin-top:15px;border-top:1px solid #e6ebf1}.recs button{margin:4px 1px;font-size:13px;color:#254ba9;padding:6px 9px}.focus{outline:2px solid #368b83}.crumb{font-size:14px;color:#536988;margin-bottom:10px}.scroll article{scroll-margin-top:12px}@media(max-width:850px){aside{display:block;position:static;max-height:290px;margin-bottom:18px}.zones .push{margin-left:0}.guide{padding:14px}.pages small{display:none}}
</style>"""
s=ui[:ui.index('const exam=')].replace('</head>',css+'</head>')+read('catalog.js')+'\n'+part('function sel(','function card(')+card+dual
s=s.replace('/*DATA*/',data).replace('/*TREE*/',read('taxonomy.json')).replace('/*LENS*/',lens).replace('/*DOC*/',json.dumps(next(Path('.').rglob('COMP*.doc')).as_posix(),ensure_ascii=False))
subprocess.run(['node','--check'],input=s.split('<script>')[1].split('</script>')[0].encode(),check=True)
dest.write_text(s,'utf8')

