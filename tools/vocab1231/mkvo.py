# vo.js 만들기: 오답노트(on.js)를 단어용(vn…)으로 바꿔 vo_head.js 뒤에 붙임
import re,os
H=os.path.dirname(os.path.abspath(__file__))
s=open(H+'/../ondap1231/on.js').read()
s=s[s.index('var ON_FIRST'):]
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
i=s.index('function onMap()');j=s.index('function onPool(');s=s[:i]+s[j:]
i=s.index('function onPool(');j=s.index('function onMark(')
s=s[:i]+'function onPool(id){return voBank(id)}\nfunction onItem(ref){var i=ref.indexOf(":");return onPool(ref.slice(0,i))[+ref.slice(i+1)]||null}\nfunction onRef(it){return it&&!it.__v&&it.__r||null}\n'+s[j:]
R('if(!S||S.sm)return;','if(!S||!(S.vo||S.vn))return;')
s=s.replace('S.on','S.vn').replace('s.wn','s.vn')
R('kinds=["4","5","w"]','kinds=["5","5","5","5","w"]');R('kinds[ki%3]','kinds[ki%5]')
R('if(ztKind(P[i])!==k&&pass<2)continue;if(P[i].m)continue;var r2=onMap()[onKey(P[i])]||id+":#"+i;','if((P[i].w?"w":"5")!==k&&pass<2)continue;var r2=P[i].__r;')
# 비슷한 문제 = 같은 단어가 들어간 문제 먼저
R('C=shuf(C);','C=shuf(C);var BW=onWord(onItem(from[f]));C=C.filter(function(x){return onWord(x[0])===BW}).concat(C.filter(function(x){return onWord(x[0])!==BW&&BW&&(" "+x[0].q+" "+x[0].o.join(" ")+" ").toLowerCase().indexOf(BW)>=0})).concat(C.filter(function(x){return onWord(x[0])!==BW&&!(BW&&(" "+x[0].q+" "+x[0].o.join(" ")+" ").toLowerCase().indexOf(BW)>=0)}));')
R('function onSort(','function onWord(it){if(!it)return"";var m=String(it.x==="E"?it.q.split(" ")[1]:it.w?it.ans[0]:it.o[it.a]);return m.split(" : ")[0].split(" - ")[0].toLowerCase()}\nfunction onSort(')
R('return{id:"zg-on"+x[0],zt:1,zg:1,on:x[0],title:"오답노트 문제 섹터 "','return{id:"zg-vo"+x[0],zt:1,zg:1,vn:x[0],title:"단어 오답노트 섹터 "')
i=s.index('function onBtn(');j=s.index('function onRender(');s=s[:i]+'function onBtn(){}\n'+s[j:]
i=s.index('(function(){var n=0;function go(){');s=s[:i]
R('"📕 오답노트가 열렸어요! 문제 풀기 → 오답노트":"📕 오답노트 문제 섹터 "','"📕 단어 오답노트가 열렸어요! 단어 → 단어 오답노트":"📕 단어 오답노트 섹터 "')
R('📕 오답노트 · 내가 틀렸던 문제 모음','📕 단어 오답노트 · 내가 틀렸던 단어 모음')
i=s.index(' W.s.forEach(function(x){var t=onSet(x),r=rec(t.id)');j=s.index(' var e=document.createElement("div");e.className="ztinfo";var n=');
s=s[:i]+' W.s.forEach(function(x){var t=onSet(x);box.appendChild(voRow(t,"📕","PERFECT "+Math.min(5,lrec(t.id).filter(function(e){return grade(e.s,e.n)==="perfect"}).length)+" / 5"))});\n'+s[j:]
R('지금 남은 오답노트가 없어요','지금 남은 단어 오답노트가 없어요')
s=re.sub(r'\bon(St|Parse|Ser|Key|Map|Pool|Item|Ref|Mark|Has|Count|Save|Sort|Grow|Commit|Draw|Set|Btn|Render|Word)\b',r'vn\1',s)
s=re.sub(r'\bON_',"VN_",s)
s=s.replace(',VN_MAP=null','').replace('window.ONVAR','window.VNVAR')
i=s.index('function vnKey(');j=s.index('\n',i);s=s[:i]+s[j+1:]
for w in ('SETS','ztBuild','ztHash','st.wn','zg-on','qm5','vnMap','ztKind'):assert w not in s,w
t=open(H+'/vo_head.js').read()+s
open(H+'/vo.js','w').write(t);print(len(t))
