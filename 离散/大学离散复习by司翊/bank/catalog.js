const [groups,units,lookup]=/*TREE*/;
for(let q of Q)[q.tags,q.zone,q.out,q.miss]=lookup[q.id];
const exam=q=>!['深圳课件','练习资料'].includes(P[q.p][1]);
let zone='hit',includeCQ=false,outside=false,g=-1,u=-1;
const groupOf=q=>q.tags.map(j=>units[j]?.[0]??-2);
const inZone=q=>q.zone===zone||zone==='hit'&&includeCQ&&q.zone==='cq';
const zonePool=()=>Q.filter(q=>inZone(q)&&(outside||!q.out));
const count=(set,h)=>new Set(set.filter(q=>!q.miss&&exam(q)&&P[q.p][1]===h).map(q=>q.p)).size;
function stats(a){let sz=count(a,'深圳'),hb=count(a,'本部');return {sz,hb,sum:sz+hb}}
const rates=units.map((_,i)=>stats(Q.filter(q=>q.tags.includes(i))));
function rate(q){return u>=0&&q.tags.includes(u)?rates[u]:rates[q.tags[0]]||{sz:0,hb:0,sum:0}}
function freqText(r){return '深圳 '+r.sz+' 卷　·　本部 '+r.hb+' 卷　·　合计 '+r.sum+' 卷'}
function topbar(){$('nav').innerHTML=['按题型与考纲','按试卷','★ 收藏 '+fav.size].map((v,i)=>'<button class="'+(mode==i?'on':'')+'" onclick="change('+i+')">'+v+'</button>').join('');$('meta').textContent='COMP2030　/　离散数学'}
function clearFilters(){school=kind=word=source=sort='';g=u=-1;page=side=0}
function change(i){mode=i;clearFilters();render()}
function setZone(z){zone=z;includeCQ=false;clearFilters();active='';paper='';render()}
function pick(a,b=-1){g=a;u=b;page=0;render();window.scrollTo(0,0)}
function zones(){
return '<div class="row zones">'+[['hit','主库 · 非重庆大学'],['cq','重庆大学 · 补充'],['ppt','课件例题与作业']].map(([z,label])=>'<button class="'+(zone===z?'on':'')+'" onclick="setZone(\''+z+'\')">'+label+(mode===2?' ('+Q.filter(q=>q.zone===z&&fav.has(q.id)).length+')':'')+'</button>').join('')+'<div class="push row">'+(zone==='hit'?'<label><input type="checkbox" '+(includeCQ?'checked':'')+' onchange="includeCQ=this.checked;school=source=\'\';page=0;render()"> 同时看重庆大学</label>':'')+'<label><input type="checkbox" '+(outside?'checked':'')+' onchange="outside=this.checked;if(!outside&&g===11)g=u=-1;source=school=\'\';page=0;render()"> 显示考纲外</label></div></div>'}
function hint(){return '<div class="muted hint">'+(zone==='ppt'?'课件独立展示，含教材题号。只有题号的作业可用筛选项排除。':zone==='cq'?'重庆大学仅作补充，不计入哈工大考频。':'主库含深圳、本部、校区待核试卷与独立练习。课件单列。')+'　考频按两校区已确认的不同试卷计，同一卷同一知识点只算一次。<a target="_blank" href="'+encodeURI(/*DOC*/) +'">查看大纲 ↗</a></div>'}
function unitLink(j){return j<0?'<span class="tag">题干待补</span>':'<button class="tag" onclick="jumpUnit('+j+')">'+units[j][1]+'</button>'}
function jumpUnit(j){if(mode===1){mode=0;clearFilters()}pick(units[j][0],j)}
function locate(id){let q=Q.find(q=>q.id===id);zone=q.zone;includeCQ=false;if(q.out)outside=true;paper=q.p;active=id;change(1);window.scrollTo(0,0)}
function render(){
 topbar();$('main').className=mode==1?'wide':'';if(mode===1)return dual()
 let all=zonePool(),schools=unique(all.map(q=>P[q.p][1])),papers=order.filter(i=>all.some(q=>q.p===i&&(!school||P[i][1]===school))),go=';page=0;render()'
 if(!papers.includes(source))source=''
 $('main').innerHTML='<div class="row"><h1>'+(mode===2?'我的收藏':'按考纲练习')+'</h1><button class="push" onclick="backup()">导出收藏</button><button onclick="$(\'load\').click()">导入收藏</button><input id="load" hidden type="file" accept=".json" onchange="restore(this.files[0])"></div>'+zones()+'<div class="panel"><div class="row">'+(schools.length>1?sel(schools,school,'全部校区与来源','school=this.value;source=\'\''+go):'')+sel(papers.map(i=>[i,P[i][0]]),source,'全部试卷与资料','source=this.value'+go)+sel(unique(all.map(q=>q.k)),kind,'全部题型','kind=this.value'+go)+sel([['hot','两校合计考频优先'],['ans','有参考解答'],['full','排除待补与方法页'],['todo','待补题干']],sort,'默认排序','sort=this.value'+go)+'</div><div class="row"><input aria-label="搜索" value="'+esc(word)+'" placeholder="搜索知识点、题干、年份…" oninput="word=this.value;page=0;list()"><button onclick="clearFilters();render()">清空筛选</button></div>'+hint()+'</div><div class="layout"><aside id="menu"></aside><div><div id="results"></div></div></div>';list()
}
function guide(a){
 if(u<0)return ''
 let [parent,name,desc,task,formula,how,pit]=units[u]
 let other=Q.find(q=>!q.miss&&!inZone(q)&&q.tags.includes(u)&&q.k!=='方法复习'&&q.zone==='ppt')||Q.find(q=>!q.miss&&!inZone(q)&&q.tags.includes(u)&&q.k!=='方法复习')
 let ids=a.filter(q=>!q.miss&&q.k!=='方法复习').sort((a,b)=>rank(b)-rank(a)).slice(0,3)
 return '<section class="guide"><div class="row"><b>考前速学</b><small class="push">'+freqText(rates[u])+'</small></div><h2>'+name+'</h2><p>'+esc(desc)+'</p><div class="math">'+esc(formula)+'</div><p><strong>常见问法</strong>　'+esc(task)+'</p><p><strong>解题步骤</strong>　'+esc(how)+'</p><p class="warn"><strong>易错点</strong>　'+esc(pit)+'</p><div class="recs"><strong>推荐先练</strong>　'+(ids.length?ids.map(q=>'<button onclick="focusQ(\''+q.id+'\')">'+esc(P[q.p][0])+' · '+q.n+'</button>').join(' '):(other&&mode===0?'当前筛选下暂无完整题目。<button onclick="switchUnit(\''+other.zone+'\','+u+')">切换到'+({cq:'重庆大学',hit:'主库',ppt:'课件'})[other.zone]+'同类题 →</button>':'当前筛选下暂无完整题目'))+'</div></section>'
}
function rank(q){return (q.w?5:q.a.length?3:0)+(exam(q)?4:0)+(['深圳','本部'].includes(P[q.p][1])?3:0)+(q.k==='证明'?1:0)}
function switchUnit(z,j){zone=z;includeCQ=false;clearFilters();pick(units[j][0],j)}
let shown=[]
function focusQ(id){let j=shown.findIndex(q=>q.id===id);if(j<0)return;page=Math.floor(j/8);list();let el=$('q'+id);el.scrollIntoView({block:'start'});el.classList.add('focus')}
function list(){
 let a=zonePool().filter(q=>(mode!=2||fav.has(q.id))&&(!school||school===P[q.p][1])&&(!source||source===q.p)&&(!kind||kind===q.k)&&(!word||[q.s,q.t,P[q.p][0],q.n,...q.tags.map(j=>units[j]?.[1]),...groupOf(q).map(i=>groups[i])].join(' ').toLowerCase().includes(word.trim().toLowerCase()))&&(sort!='ans'||q.w||q.a.length)&&(sort!='full'||(!q.miss&&q.k!='方法复习'))&&(sort!='todo'||q.miss))
 let button=(h,j,n,c)=>'<button class="'+(g===h&&u===j?'on':'')+'" onclick="pick('+h+','+j+')">'+n+'<small>'+c+'</small></button>'
 $('menu').innerHTML='<h3>考纲目录</h3>'+button(-1,-1,'全部记录',a.length)+groups.map((name,h)=>{
 if(!outside&&h===11)return ''
 let sub=a.filter(q=>groupOf(q).includes(h))
 return '<details '+(h===g?'open':'')+'><summary>'+name+' <small>'+sub.length+'</small></summary>'+button(h,-1,'本类全部',sub.length)+units.map(([parent,title],j)=>parent!==h?'':button(h,j,title,sub.filter(q=>q.tags.includes(j)).length)).join('')+'</details>'
 }).join('')+'<p class="muted">一题可有多个标签。大类和列表按题目去重。</p>'
 a=a.filter(q=>u>=0?q.tags.includes(u):g<0||groupOf(q).includes(g))
 if(sort==='hot')a.sort((x,y)=>Number(x.miss)-Number(y.miss)||rate(y).sum-rate(x).sum)
 shown=a
 let last=Math.max(0,Math.ceil(a.length/8)-1);page=Math.min(page,last)
 let pn='<div class="row pages"><b>'+a.length+' 条</b><small>含例题、题号与方法页</small><button class="push" '+(!page?'disabled':'')+' onclick="turn(-1)">上一页</button>'+(page+1)+' / '+(last+1)+'<button '+(page==last?'disabled':'')+' onclick="turn(1)">下一页</button></div>'
 let hidden=mode===2?Q.filter(q=>fav.has(q.id)&&inZone(q)&&q.out&&!outside).length:0
 $('results').innerHTML=(hidden?'<p class="warn">有 '+hidden+' 条收藏位于考纲外，勾选“显示考纲外”可查看。</p>':'')+(g>=0?'<div class="crumb">'+groups[g]+(u>=0?'　/　'+units[u][1]:'')+'</div>':'')+guide(a)+pn+(a.length?a.slice(page*8,page*8+8).map(card).join('')+(last?pn:''):'<div class="panel">当前筛选下没有记录。可清空筛选或切换题库。</div>')+'<div class="foot">按当前小类统计考频。未选小类时按首个标签统计。合计至少 3 卷标为优先练。试题不完整的条目不计入考频。</div>'
}

