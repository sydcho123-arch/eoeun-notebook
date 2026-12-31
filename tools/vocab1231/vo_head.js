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
