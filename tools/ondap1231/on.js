/* ===== 2026-12-31 14:28 선생님: 📕 오답노트 — 틀린 문제가 200개 모이면 버튼이 생기고 100개씩 문제집(섹터)이 됨 · 한 번에 25문제(틀렸던 문제 10 + 변형·비슷한 문제 15)
   등급·보상은 문법별 종합테스트와 같음(id zg-on번호) · PERFECT 5번이면 그 문제집과 문제 100개가 사라짐 · 절반 이상 맞힌 판의 틀린 문제만 모음(일부러 틀리기 막기) · 한꺼번에 3개까지
   기록은 내 캐릭터 기록(st.wn)에 있어서 3중 저장·금요일 QR 백업에 같이 담김: w = 기다리는 문제 "세트:번호.번호;세트:번호", s = [[섹터 번호, 문제 100개, 다시 맞힌 표시]], k = 지금까지 만든 섹터 수, c = 끝낸 수 */
var ON_FIRST=200,ON_SEC=100,ON_MAX=3,ON_MAP=null;
function onSt(){try{var s=window.__CHX&&window.__CHX.st&&window.__CHX.st();if(!s)return null;if(!s.wn||typeof s.wn!=="object")s.wn={w:"",s:[],k:0,c:0};if(!Array.isArray(s.wn.s))s.wn.s=[];return s.wn}catch(e){return null}}
function onParse(t){var r=[];String(t||"").split(";").forEach(function(p){var i=p.indexOf(":");if(i<1)return;var id=p.slice(0,i);p.slice(i+1).split(".").forEach(function(x){if(x!=="")r.push(id+":"+x)})});return r}
function onSer(a){var o=[],last="";a.forEach(function(r){var i=r.indexOf(":"),id=r.slice(0,i),x=r.slice(i+1);if(id===last)o[o.length-1]+="."+x;else{o.push(id+":"+x);last=id}});return o.join(";")}
function onKey(it){return (it.w?"w":it.o?it.o.length:"")+"|"+it.q+"|"+(it.o||[]).join("/")}
function onMap(){if(ON_MAP)return ON_MAP;var M=Object.create(null);SETS.forEach(function(S){(S.items||[]).forEach(function(it,i){var k=onKey(it);if(!M[k])M[k]=S.id+":"+i})});return ON_MAP=M}
function onPool(id){var S=SETS.filter(function(x){return x.id===id})[0];if(S)return S.items||[];var T=ztBuild().filter(function(x){return x.id===id})[0];return T?T.items:[]}
function onItem(ref){var i=ref.indexOf(":"),x=ref.slice(i+1),P=onPool(ref.slice(0,i));if(x.charAt(0)!=="#")return P[+x]||null;x=x.slice(1);for(var k=0;k<P.length;k++)if(ztHash(onKey(P[k])).toString(36)===x)return P[k];return null}
function onRef(it,S){if(!it||it.__v)return null;var r=onMap()[onKey(it)];if(r)return r;return S.zt&&!S.on?S.id+":#"+ztHash(onKey(it)).toString(36):null}
function onMark(m,i,n){var a=String(m||"").split("");while(a.length<Math.ceil(n/4))a.push("0");var q=i>>2;a[q]=(parseInt(a[q],16)|(1<<(i&3))).toString(16);return a.join("")}
function onHas(m,i){var c=String(m||"").charAt(i>>2);return c?!!(parseInt(c,16)&(1<<(i&3))):false}
function onCount(m){var n=0;String(m||"").split("").forEach(function(c){for(var v=parseInt(c,16)||0;v;v>>=1)n+=v&1});return n}
function onSave(){try{window.__CHX.sv()}catch(e){}}
function onSort(a){return a.map(function(r){var i=r.indexOf(":");return[r.slice(0,i),r.slice(i+1),r]}).sort(function(x,y){return x[0]<y[0]?-1:x[0]>y[0]?1:(+x[1]||0)-(+y[1]||0)}).map(function(x){return x[2]})}
function onGrow(W){var A=onParse(W.w),made=[];if(!W.k&&A.length<ON_FIRST)return made;while(A.length>=ON_SEC&&W.s.length<ON_MAX){W.k=(W.k||0)+1;W.s.push([W.k,onSer(onSort(A.splice(0,ON_SEC)))/* 같은 세트끼리 모아 QR을 작게 */,""]);made.push(W.k)}
 if(A.length>ON_SEC&&W.s.length>=ON_MAX)A=A.slice(-ON_SEC);W.w=onSer(A);return made}
/* 한 판이 끝나는 순간(마지막 문제 답을 고른 때) 기록 */
function onCommit(S){qzSnapClr();/* 기록이 끝난 판을 「이어 풀기」로 한 번 더 기록하지 않게 */if(!S||S.sm)return;var W=onSt();if(!W)return;var n=S.items.length,bad={};wrong.forEach(function(i){bad[i]=1});
 if(S.on){var sec=W.s.filter(function(x){return x[0]===S.on})[0];if(sec){var L=onParse(sec[1]);S.items.forEach(function(it,i){if(bad[i])return;var p=L.indexOf(onRef(it,S)||"");if(p>=0)sec[2]=onMark(sec[2],p,L.length)});
   if(isUnb(S.id)){W.s=W.s.filter(function(x){return x[0]!==S.on});W.c=(W.c||0)+1;S.__gone=1;try{localStorage.removeItem("zts:"+S.id)}catch(e){}}}}
 var made=[];if(score*2>=n){var A=onParse(W.w),H=Object.create(null);A.forEach(function(r){H[r]=1});W.s.forEach(function(x){onParse(x[1]).forEach(function(r){H[r]=1})});
  wrong.forEach(function(i){var r=onRef(S.items[i],S);if(!r||H[r])return;H[r]=1;A.push(r)});W.w=onSer(A)}
 made=onGrow(W);onSave();onBtn();
 if(made.length)setTimeout(function(){try{window.__CHX.toast(made[0]===1?"📕 오답노트가 열렸어요! 문제 풀기 → 오답노트":"📕 오답노트 문제 섹터 "+made.join(" · ")+"이(가) 새로 생겼어요!",true)}catch(e){}},3200)}
/* 25문제 고르기 */
function onDraw(S){var W=onSt(),sec=W&&W.s.filter(function(x){return x[0]===S.on})[0],L=sec?onParse(sec[1]):[],key="zts:"+S.id,seen=[];try{seen=JSON.parse(localStorage.getItem(key)||"[]")}catch(e){}
 var IN=Object.create(null);L.forEach(function(r){IN[r]=1});var used=Object.create(null),out=[];
 function put(it,src,v){var k=String(it.q)+"|"+(it.o||[]).join("/");if(used[k])return false;used[k]=1;var o=Object.assign({},it);if(v)o.__v=1;if(o.w&&(o.H||o.T))o.TL=o.T?95:60;out.push([o,src]);return true}
 function sn(r){return seen.indexOf(r)>=0}
 var idx=shuf(L.map(function(r,i){return i}));idx=idx.filter(function(i){return !onHas(sec[2],i)}).concat(idx.filter(function(i){return onHas(sec[2],i)}));
 var base=[];idx.forEach(function(i){if(base.length>=10)return;var it=onItem(L[i]);if(it&&put(it,L[i]))base.push(L[i])});
 /* 변형 문제 먼저(선생님 앱에 넣어 둔 것), 없으면 같은 필기의 비슷한 문제 */
 var from=base.concat(idx.map(function(i){return L[i]}).filter(function(r){return base.indexOf(r)<0})),kinds=["4","5","w"],ki=0,add=0,VB=window.ONVAR||{};
 from.forEach(function(r){if(add>=9)return;var V=(VB[r]||[]).map(function(v,j){return[v,r+"~"+j]});V=shuf(V.filter(function(x){return !sn(x[1])})).concat(shuf(V.filter(function(x){return sn(x[1])})));if(V.length&&put(V[0][0],V[0][1],1))add++});
 for(var pass=0;pass<3&&add<15;pass++)for(var f=0;f<from.length&&add<15;f++){var id=from[f].slice(0,from[f].indexOf(":")),k=kinds[ki%3],P=onPool(id),C=[];
  for(var i=0;i<P.length;i++){if(ztKind(P[i])!==k&&pass<2)continue;if(P[i].m)continue;var r2=onMap()[onKey(P[i])]||id+":#"+i;if(IN[r2]||(pass<1&&sn(r2)))continue;C.push([P[i],r2])}
  C=shuf(C);for(var c=0;c<C.length;c++)if(put(C[c][0],C[c][1])){add++;ki++;break}}
 idx.forEach(function(i){if(out.length>=25)return;var it=onItem(L[i]);if(it)put(it,L[i])});
 out=shuf(out).slice(0,25);out=out.filter(function(x){return !x[0].w}).concat(out.filter(function(x){return x[0].w}));
 seen=seen.concat(out.map(function(x){return x[1]}).filter(function(r){return !IN[r]&&!sn(r)})).slice(-240);try{localStorage.setItem(key,JSON.stringify(seen))}catch(e){}
 var D={};for(var p in S)if(p!=="__gone")D[p]=S[p];D.items=out.map(function(x){return x[0]});D.__src=S;return D}
function onSet(x){var L=onParse(x[1]);return{id:"zg-on"+x[0],zt:1,zg:1,on:x[0],title:"오답노트 문제 섹터 "+x[0],sub:"다시 맞힌 문제 "+onCount(x[2])+" / "+L.length,items:[]}}
function onBtn(){var b=document.getElementById("qm5"),W=onSt(),on=!!(W&&W.k);if(!b){if(!on)return;var q4=document.getElementById("qm4");if(!q4)return;b=document.createElement("button");b.type="button";b.className="chip";b.id="qm5";b.textContent="📕 오답노트";b.setAttribute("aria-pressed","false");b.addEventListener("click",function(){qMode=5;tabRender()});q4.parentNode.insertBefore(b,q4.nextSibling)}b.hidden=!on;b.style.display=on?"":"none"}
function onRender(box){var W=onSt()||{w:"",s:[],k:0},h=document.createElement("div");h.className="kh";h.textContent="📕 오답노트 · 내가 틀렸던 문제 모음";box.appendChild(h);
 var info=document.createElement("div");info.className="ztinfo";info.innerHTML="한 번에 <b>25문제</b> (틀렸던 문제 10 · 비슷한 문제 15) · <b>18개 이상</b> 맞으면 통과 · <b>PERFECT 5번</b>이면 이 문제들이 오답노트에서 사라져요!";box.appendChild(info);
 W.s.forEach(function(x){var t=onSet(x),r=rec(t.id),bt=document.createElement("button");bt.type="button";bt.className="qtrow zt"+(r?" done":"");var b2=document.createElement("b");b2.style.cssText="display:flex;align-items:center;gap:8px";var tt=document.createElement("span");tt.textContent="📕 "+t.title;tt.style.cssText="flex:1;min-width:0";var bg=document.createElement("span");bg.textContent="PERFECT "+Math.min(5,lrec(t.id).filter(function(e){return grade(e.s,e.n)==="perfect"}).length)+" / 5";bg.style.cssText="flex:none;font-size:12px;font-weight:700;line-height:1.5;color:var(--accent);background:var(--soft);border-radius:999px;padding:0 8px;white-space:nowrap";b2.append(tt,bg);var sm=document.createElement("small");smset(sm,t,r);bt.append(b2,sm);bt.addEventListener("click",function(){openQz(t)});var w=document.createElement("div");w.className="qtw";w.appendChild(bt);histBlock(t).forEach(function(y){w.appendChild(y)});box.appendChild(w)});
 var e=document.createElement("div");e.className="ztinfo";var n=onParse(W.w).length;e.textContent=(W.s.length?"":"지금 남은 오답노트가 없어요. 잘했어요! 👏 ")+(W.s.length>=ON_MAX?"오답노트를 하나 끝내면 다음 섹터가 열려요 · ":"")+"다음 섹터까지 "+Math.min(n,ON_SEC)+" / "+ON_SEC+"개"+(W.c?" · 지금까지 끝낸 섹터 "+W.c+"개":"");box.appendChild(e)}
(function(){var n=0;function go(){n++;if(window.__CHX&&window.__CHX.st){try{onBtn()}catch(e){}if(n<12)setTimeout(go,1500)}else if(n<60)setTimeout(go,500)}setTimeout(go,300)})();
