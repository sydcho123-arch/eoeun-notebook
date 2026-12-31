/* ===== VOCAB31 2026-12-31 17:32 선생님: 📗 단어 — 교과서 본문·리스닝 단어 문제 (과마다 300: 객관식 250·주관식 50) · 한 번에 20문제(18+2) · 점수·보상은 문제 풀기와 같음
   학년: 새 초6 = 중1 교과서 · 새 중1 = 중1·중2 · 새 중2 = 중2 (중3은 교과서가 나오면) · 단어 오답노트는 따로(200개부터, 보상은 문법별 종합테스트와 같음, id zg-vo번호)
   🔴 선생님이 열라고 할 때까지 학생 반에 넣지 말 것 */
var VO_L=/*VOL*/[]/*END*/,VO_B={};
var VO_G=(function(){var c=typeof CLASS_LABEL!=="undefined"?CLASS_LABEL:"";return /^초5/.test(c)?[1]:/^초6/.test(c)?[1,2]:/^중1/.test(c)?[2]:[1,2]})();/* 반 이름은 저장 이름(옛 학년) 그대로라서 한 학년씩 올려 정함 */
function voBank(k){if(VO_B[k])return VO_B[k];var L=VO_L.filter(function(x){return "vo-"+x.g+"-"+x.l===k})[0];if(!L)return[];try{var x=new XMLHttpRequest();x.open("GET",L.src,false);x.send();var A=JSON.parse(x.responseText);A.forEach(function(it,i){it.vo=1;it.__r=k+":"+i;it.q=it.q.replace(/\{\{/g,"‘").replace(/\}\}/g,"’").replace(/_{4,}/g,"___");it.o=(it.o||[]).map(function(t){return t.replace(/\{\{/g,"‘").replace(/\}\}/g,"’")})});return VO_B[k]=A}catch(e){return[]}}
function voSet(L){return{id:"vo-"+L.g+"-"+L.l,vo:1,title:"중"+L.g+" Lesson "+L.l+" 단어",sub:L.t+" · 객관식 18 · 주관식 2",items:[]}}
var VO_N=[["PG",3],["S",3],["A",2],["R",2],["DE",2],["X",2],["T",2],["B",2],["W",2]],VO_X={P:"과거형 · p.p.",G:"-ing형",S:"비슷한 말",A:"반대말",R:"단어 관계",D:"영영풀이",E:"영영풀이",X:"영영풀이 짝 찾기",T:"빈칸 · 교과서 문장",B:"빈칸",W:"✍️ 주관식"},VO_T={P:30,G:30,S:35,A:30,R:45,D:40,E:50,X:60,T:40,B:40,W:50};
function voDraw(S){var B=voBank(S.id),key="vos:"+S.id,seen=[];try{seen=JSON.parse(localStorage.getItem(key)||"[]")}catch(e){}var P=[];
 VO_N.forEach(function(k){var all=[];B.forEach(function(it,i){if(k[0].indexOf(it.x)>=0)all.push(i)});var p=shuf(all.filter(function(i){return seen.indexOf(i)<0})).slice(0,k[1]);if(p.length<k[1]){seen=seen.filter(function(i){return all.indexOf(i)<0||p.indexOf(i)>=0});p=p.concat(shuf(all.filter(function(i){return p.indexOf(i)<0})).slice(0,k[1]-p.length))}seen=seen.concat(p);P.push(p)});
 try{localStorage.setItem(key,JSON.stringify(seen))}catch(e){}
 var out=P[0].concat(shuf([].concat.apply([],P.slice(1,8)))).concat(P[8]),D={};for(var p in S)D[p]=S[p];D.items=out.map(function(i){return B[i]});D.__src=S;return D}
function voNz(s){try{s=String(s).normalize("NFKC")}catch(e){s=String(s)}return s.toLowerCase().replace(/[^a-z0-9]/g,"")}
function voOk(it,v){v=voNz(v);return !!v&&it.ans.some(function(a){return voNz(a)===v})}
function voTx(el,s){el.textContent="";String(s).split(/(‘[^’]*’)/).forEach(function(p){if(/^‘/.test(p)){var u=document.createElement("u");u.className="vou";u.textContent=p.slice(1,-1);el.appendChild(u)}else if(p)el.appendChild(document.createTextNode(p))})}
function voShow(it,h,r,nx){var B=$q("qzbody");function mk(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
 h.textContent="";h.appendChild(mk("span","qlv",VO_X[it.x]||"단어"));h.appendChild(mk("span","qatt",(hrec(cur.id).c+1)+"번째 도전"));
 var L=it.q.split("\n"),hd=mk("div","",L.length>1?L[0]:"");hd.style.cssText="font-size:15px;font-weight:700;line-height:1.5;color:var(--muted);margin:2px 0 6px";
 var q=mk("div","qq"+(it.q.length>40?" sm":"")),body=L.length>1?L.slice(1).join("\n"):L[0];q.style.whiteSpace="pre-line";voTx(q,body);
 function fin(ok,to,pick){if(locked)return false;locked=true;tmStop();if(ok)score++;else wrong.push(items[idx]);beep(ok);r.className="qr "+(ok?"ok":"bad");r.textContent="";
  r.appendChild(mk("b","",ok?"정답입니다! 🎉":to?"⏰ 시간 초과! 틀린 것으로 처리돼요":"오답입니다 😢"));if(!ok){var a=mk("span","");voTx(a,"정답: "+(it.w?it.ans[0]:it.x==="X"?it.o[it.a].split(" : ")[0]:it.o[it.a]));a.style.fontWeight="800";r.appendChild(a)}r.appendChild(mk("span","",(ok?"":"💡 ")+it.e));
  nx.style.display="block";try{nx.scrollIntoView({block:"nearest"})}catch(e){}if(ok||to)startCd(nx);return true}
 var tm=mk("div","qtm"),trk=mk("span","trk");trk.appendChild(document.createElement("i"));tm.append(trk,document.createElement("b"));
 nx.addEventListener("click",function(){if(idx+1<items.length){idx++;show()}else finish()});
 if(it.w){var ta=document.createElement("input");ta.type="text";ta.className="qwta";ta.placeholder="영어 단어를 쓰세요";ta.spellcheck=false;ta.autocomplete="off";ta.setAttribute("autocapitalize","off");ta.setAttribute("autocorrect","off");ta.setAttribute("enterkeyhint","done");
  var sb=mk("button","qsub","제출하기");sb.type="button";sb.style.display="block";var end=function(ok,to){if(fin(ok,to)){ta.disabled=true;sb.style.display="none";ta.classList.add(ok?"good":"bad")}};
  sb.addEventListener("click",function(){if(locked||sb.__w)return;if(!voNz(ta.value)){try{ta.focus()}catch(e){}return}sb.__w=1;try{ta.blur()}catch(e){}setTimeout(function(){sb.__w=0;if(!locked)end(voOk(it,ta.value),false)},150)});
  ta.addEventListener("keydown",function(e){if(e.key==="Enter"){e.preventDefault();sb.click()}});B.append(tm,h,hd,q,ta,sb,r,nx);tmStart(it.TL||VO_T.W,tm,function(){end(false,true)});return}
 var od=shuf(it.o.map(function(x,i){return i})),ob=mk("div","qo");
 function paint(){[].forEach.call(ob.children,function(x,k){x.disabled=true;if(od[k]===it.a)x.classList.add("good")});if(body.indexOf("___")>=0){voTx(q,body.replace("___","‘"+it.o[it.a]+"’"))}}
 od.forEach(function(oi){var b=mk("button",it.o.some(function(t){return t.length>16})?"lg":"");b.type="button";if(it.x==="X"){var xs=it.o[oi].indexOf(" : ");b.className="lg vox";b.appendChild(mk("b","",it.o[oi].slice(0,xs)));b.appendChild(mk("span","",it.o[oi].slice(xs+3)))}else voTx(b,it.o[oi]);b.addEventListener("click",function(){var ok=oi===it.a;if(!fin(ok,false))return;paint();if(!ok)b.classList.add("bad")});ob.appendChild(b)});
 B.append(tm,h,hd,q,ob,r,nx);tmStart(it.TL||VO_T[it.x]||40,tm,function(){if(fin(false,true))paint()})}
function voRow(t,ic,extra){var r=rec(t.id),bt=document.createElement("button");bt.type="button";bt.className="qtrow zt"+(r?" done":"");var b=document.createElement("b");b.style.cssText="display:flex;align-items:center;gap:8px";var tt=document.createElement("span");tt.textContent=ic+" "+t.title;tt.style.cssText="flex:1;min-width:0";b.appendChild(tt);if(extra){var bg=document.createElement("span");bg.textContent=extra;bg.style.cssText="flex:none;font-size:12px;font-weight:700;line-height:1.5;color:var(--accent);background:var(--soft);border-radius:999px;padding:0 8px;white-space:nowrap";b.appendChild(bg)}
 var sm=document.createElement("small");smset(sm,t,r);bt.append(b,sm);bt.addEventListener("click",function(){openQz(t)});var w=document.createElement("div");w.className="qtw";w.appendChild(bt);histBlock(t).forEach(function(y){w.appendChild(y)});return w}
var voG=0,voM=0;
function voRender(){var box=document.getElementById("vobox");if(!box)return;box.textContent="";var W=vnSt(),has=!!(W&&W.k),bar=document.createElement("div");bar.className="chips";bar.style.cssText="flex-wrap:wrap;margin-bottom:12px";if(VO_G.indexOf(voG)<0)voG=VO_G[0];
 function chip(t,on,f){var b=document.createElement("button");b.type="button";b.className="chip";b.textContent=t;b.setAttribute("aria-pressed",String(on));b.addEventListener("click",function(){f();voRender()});bar.appendChild(b)}
 VO_G.forEach(function(g){chip("📗 중"+g+" 교과서",!voM&&voG===g,function(){voG=g;voM=0})});if(has)chip("📕 단어 오답노트",!!voM,function(){voM=1});else voM=0;box.appendChild(bar);
 if(voM){vnRender(box);return}
 var info=document.createElement("div");info.className="ztinfo";info.innerHTML="한 번에 <b>20문제</b> (객관식 18 · 주관식 2) · <b>16개 이상</b> 맞으면 통과";box.appendChild(info);
 VO_L.filter(function(x){return x.g===voG}).forEach(function(L){box.appendChild(voRow(voSet(L),"📗"))});
 if(!VO_L.some(function(x){return x.g===voG})){var e=document.createElement("div");e.className="ztinfo";e.textContent="준비 중이에요.";box.appendChild(e)}
 if(W&&!W.k){var e2=document.createElement("div");e2.className="ztinfo";e2.textContent="틀린 단어 문제가 200개 모이면 「📕 단어 오답노트」가 열려요 · 지금 "+Math.min(200,vnParse(W.w).length)+" / 200개";box.appendChild(e2)}}
var VN_FIRST=200,VN_SEC=100,VN_MAX=3;
function vnSt(){try{var s=window.__CHX&&window.__CHX.st&&window.__CHX.st();if(!s)return null;if(!s.vn||typeof s.vn!=="object")s.vn={w:"",s:[],k:0,c:0};if(!Array.isArray(s.vn.s))s.vn.s=[];return s.vn}catch(e){return null}}
function vnParse(t){var r=[];String(t||"").split(";").forEach(function(p){var i=p.indexOf(":");if(i<1)return;var id=p.slice(0,i);p.slice(i+1).split(".").forEach(function(x){if(x!=="")r.push(id+":"+x)})});return r}
function vnSer(a){var o=[],last="";a.forEach(function(r){var i=r.indexOf(":"),id=r.slice(0,i),x=r.slice(i+1);if(id===last)o[o.length-1]+="."+x;else{o.push(id+":"+x);last=id}});return o.join(";")}
function vnPool(id){return voBank(id)}
function vnItem(ref){var i=ref.indexOf(":");return vnPool(ref.slice(0,i))[+ref.slice(i+1)]||null}
function vnRef(it){return it&&!it.__v&&it.__r||null}
function vnMark(m,i,n){var a=String(m||"").split("");while(a.length<Math.ceil(n/4))a.push("0");var q=i>>2;a[q]=(parseInt(a[q],16)|(1<<(i&3))).toString(16);return a.join("")}
function vnHas(m,i){var c=String(m||"").charAt(i>>2);return c?!!(parseInt(c,16)&(1<<(i&3))):false}
function vnCount(m){var n=0;String(m||"").split("").forEach(function(c){for(var v=parseInt(c,16)||0;v;v>>=1)n+=v&1});return n}
function vnSave(){try{window.__CHX.sv()}catch(e){}}
function vnWord(it){if(!it)return"";var m=String(it.x==="E"?it.q.split(" ")[1]:it.w?it.ans[0]:it.o[it.a]);return m.split(" : ")[0].split(" - ")[0].toLowerCase()}
function vnSort(a){return a.map(function(r){var i=r.indexOf(":");return[r.slice(0,i),r.slice(i+1),r]}).sort(function(x,y){return x[0]<y[0]?-1:x[0]>y[0]?1:(+x[1]||0)-(+y[1]||0)}).map(function(x){return x[2]})}
function vnGrow(W){var A=vnParse(W.w),made=[];if(!W.k&&A.length<VN_FIRST)return made;while(A.length>=VN_SEC&&W.s.length<VN_MAX){W.k=(W.k||0)+1;W.s.push([W.k,vnSer(vnSort(A.splice(0,VN_SEC)))/* 같은 세트끼리 모아 QR을 작게 */,""]);made.push(W.k)}
 if(A.length>VN_SEC&&W.s.length>=VN_MAX)A=A.slice(-VN_SEC);W.w=vnSer(A);return made}
/* 한 판이 끝나는 순간(마지막 문제 답을 고른 때) 기록 */
function vnCommit(S){qzSnapClr();/* 기록이 끝난 판을 「이어 풀기」로 한 번 더 기록하지 않게 */if(!S||!(S.vo||S.vn))return;var W=vnSt();if(!W)return;var n=S.items.length,bad={};wrong.forEach(function(i){bad[i]=1});
 if(S.vn){var sec=W.s.filter(function(x){return x[0]===S.vn})[0];if(sec){var L=vnParse(sec[1]);S.items.forEach(function(it,i){if(bad[i])return;var p=L.indexOf(vnRef(it,S)||"");if(p>=0)sec[2]=vnMark(sec[2],p,L.length)});
   if(isUnb(S.id)){W.s=W.s.filter(function(x){return x[0]!==S.vn});W.c=(W.c||0)+1;S.__gone=1;try{localStorage.removeItem("zts:"+S.id)}catch(e){}}}}
 var made=[];if(score*2>=n){var A=vnParse(W.w),H=Object.create(null);A.forEach(function(r){H[r]=1});W.s.forEach(function(x){vnParse(x[1]).forEach(function(r){H[r]=1})});
  wrong.forEach(function(i){var r=vnRef(S.items[i],S);if(!r||H[r])return;H[r]=1;A.push(r)});W.w=vnSer(A)}
 made=vnGrow(W);vnSave();vnBtn();
 if(made.length)setTimeout(function(){try{window.__CHX.toast(made[0]===1?"📕 단어 오답노트가 열렸어요! 단어 → 단어 오답노트":"📕 단어 오답노트 섹터 "+made.join(" · ")+"이(가) 새로 생겼어요!",true)}catch(e){}},3200)}
/* 25문제 고르기 */
function vnDraw(S){var W=vnSt(),sec=W&&W.s.filter(function(x){return x[0]===S.vn})[0],L=sec?vnParse(sec[1]):[],key="zts:"+S.id,seen=[];try{seen=JSON.parse(localStorage.getItem(key)||"[]")}catch(e){}
 var IN=Object.create(null);L.forEach(function(r){IN[r]=1});var used=Object.create(null),out=[];
 function put(it,src,v){var k=String(it.q)+"|"+(it.o||[]).join("/");if(used[k])return false;used[k]=1;var o=Object.assign({},it);if(v)o.__v=1;if(o.w&&(o.H||o.T))o.TL=o.T?95:60;out.push([o,src]);return true}
 function sn(r){return seen.indexOf(r)>=0}
 var idx=shuf(L.map(function(r,i){return i}));idx=idx.filter(function(i){return !vnHas(sec[2],i)}).concat(idx.filter(function(i){return vnHas(sec[2],i)}));
 var base=[];idx.forEach(function(i){if(base.length>=10)return;var it=vnItem(L[i]);if(it&&put(it,L[i]))base.push(L[i])});
 /* 변형 문제 먼저(선생님 앱에 넣어 둔 것), 없으면 같은 필기의 비슷한 문제 */
 var from=base.concat(idx.map(function(i){return L[i]}).filter(function(r){return base.indexOf(r)<0})),kinds=["5","5","5","5","w"],ki=0,add=0,VB=window.VNVAR||{};
 from.forEach(function(r){if(add>=9)return;var V=(VB[r]||[]).map(function(v,j){return[v,r+"~"+j]});V=shuf(V.filter(function(x){return !sn(x[1])})).concat(shuf(V.filter(function(x){return sn(x[1])})));if(V.length&&put(V[0][0],V[0][1],1))add++});
 for(var pass=0;pass<3&&add<15;pass++)for(var f=0;f<from.length&&add<15;f++){var id=from[f].slice(0,from[f].indexOf(":")),k=kinds[ki%5],P=vnPool(id),C=[];
  for(var i=0;i<P.length;i++){if((P[i].w?"w":"5")!==k&&pass<2)continue;var r2=P[i].__r;if(IN[r2]||(pass<1&&sn(r2)))continue;C.push([P[i],r2])}
  C=shuf(C);var BW=vnWord(vnItem(from[f]));C=C.filter(function(x){return vnWord(x[0])===BW}).concat(C.filter(function(x){return vnWord(x[0])!==BW&&BW&&(" "+x[0].q+" "+x[0].o.join(" ")+" ").toLowerCase().indexOf(BW)>=0})).concat(C.filter(function(x){return vnWord(x[0])!==BW&&!(BW&&(" "+x[0].q+" "+x[0].o.join(" ")+" ").toLowerCase().indexOf(BW)>=0)}));for(var c=0;c<C.length;c++)if(put(C[c][0],C[c][1])){add++;ki++;break}}
 idx.forEach(function(i){if(out.length>=25)return;var it=vnItem(L[i]);if(it)put(it,L[i])});
 out=shuf(out).slice(0,25);out=out.filter(function(x){return !x[0].w}).concat(out.filter(function(x){return x[0].w}));
 seen=seen.concat(out.map(function(x){return x[1]}).filter(function(r){return !IN[r]&&!sn(r)})).slice(-240);try{localStorage.setItem(key,JSON.stringify(seen))}catch(e){}
 var D={};for(var p in S)if(p!=="__gone")D[p]=S[p];D.items=out.map(function(x){return x[0]});D.__src=S;return D}
function vnSet(x){var L=vnParse(x[1]);return{id:"zg-vo"+x[0],zt:1,zg:1,vn:x[0],title:"단어 오답노트 섹터 "+x[0],sub:"다시 맞힌 문제 "+vnCount(x[2])+" / "+L.length,items:[]}}
function vnBtn(){}
function vnRender(box){var W=vnSt()||{w:"",s:[],k:0},h=document.createElement("div");h.className="kh";h.textContent="📕 단어 오답노트 · 내가 틀렸던 단어 모음";box.appendChild(h);
 var info=document.createElement("div");info.className="ztinfo";info.innerHTML="한 번에 <b>25문제</b> (틀렸던 문제 10 · 비슷한 문제 15) · <b>18개 이상</b> 맞으면 통과 · <b>PERFECT 5번</b>이면 이 문제들이 오답노트에서 사라져요!";box.appendChild(info);
 W.s.forEach(function(x){var t=vnSet(x);box.appendChild(voRow(t,"📕","PERFECT "+Math.min(5,lrec(t.id).filter(function(e){return grade(e.s,e.n)==="perfect"}).length)+" / 5"))});
 var e=document.createElement("div");e.className="ztinfo";var n=vnParse(W.w).length;e.textContent=(W.s.length?"":"지금 남은 단어 오답노트가 없어요. 잘했어요! 👏 ")+(W.s.length>=VN_MAX?"오답노트를 하나 끝내면 다음 섹터가 열려요 · ":"")+"다음 섹터까지 "+Math.min(n,VN_SEC)+" / "+VN_SEC+"개"+(W.c?" · 지금까지 끝낸 섹터 "+W.c+"개":"");box.appendChild(e)}
