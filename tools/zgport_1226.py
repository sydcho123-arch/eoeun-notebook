# 12-26 13:39 선생님: 초6A·중1B·중1C 문법별 종합테스트 — 중1A 의 zg- 코드를 옮기고 묶음을 넣는다
# python3 zgport_1226.py <반> <원래 sets.js> <원래 game.js·index.html 폴더> <중1A sets.js(기준)> <나갈 폴더> <blob|gh>
import sys,re,json,hashlib,os
c,ss,gd,ref,dst,mode=sys.argv[1:7]
T=' · 4지선다 10 · 5지선다 10 · 서술형 5'
CFG={
'm1b':[('zg-to','to부정사 종합테스트','필기 3일','c3e53494623a50c776e4c249db42a8d5',['m1b-1112-12','m1b-1119-a','m1b-1119-b','m1b-1119-c'],'11/9 · 11/12 · 11/19'),
       ('zg-con','접속사 종합테스트','필기 3일','a822f5b5ef5fb627a1708b1fe0624af5',['m1b-1116-12','m1b-1116-13','m1b-1123-14','m1b-1126-a','m1b-1126-b'],'that · 등위 Con · when · while · after · before'),
       ('zg-mv','조동사 종합테스트','필기 4일','e7dceb8fe6e78503b9bc9c43236f0059',['m1b-1012-0','m1b-1019-2','m1b-1022-4','m1b-1026-5'],'의무 · 능력 · 허가 · used to · 부정문')],
'm1c':[('zg-to','to부정사 종합테스트','필기 4일','74e05a83182caeed470bdbdbfae6baef',['m1c-1113-5','m1c-1117-6','m1c-1117-8','m1c-1120-a','m1c-1124-a','m1c-1124-b'],'11/13 · 11/17 · 11/20 · 11/24'),
       ('zg-con','접속사 종합테스트','필기 4일','0ae6167da37cc527b5c206117ff43f05',['m1c-1120-b','m1c-1125-a','m1c-1125-b','m1c-1204-a','m1c-1223-1'],'that · 등위 Con · when · while · after · before')],
'e6a':[('zg-rp','관계대명사 종합테스트 ① 주격 · 목적격 · 소유격','필기 5일','81061723f3db1ccf35d919b712d414e0',['e6a-1015-4','e6a-1112-10','e6a-1117-11','e6a-1119-12','e6a-1124-13'],'who · which · whom · whose'),
       ('zg-what','관계대명사 종합테스트 ② What','필기 2일','389fbb7803c326da4bf288a1d08da72e',['e6a-1126-14','e6a-1126-15','e6a-1201-16'],'What ⓢ · What ⓞ'),
       ('zg-wh','의문사 종합테스트','필기 5일','0ef5194aac599ce44470f01d36eaee7c',['e6a-1020-5','e6a-1022-6','e6a-1027-7','e6a-1029-8','e6a-1103-9'],'Who · What · Which · Where · When · Why · How'),
       ('zg-form','4형식 · 5형식 종합테스트','필기 4일','7e92af510516e83b98cdc6980004d694',['e6a-1006-0','e6a-1008-1','e6a-1013-2','e6a-1015-3'],'4형식 · 5형식 · 사역 · 지각 V')]}[c]
s=open(ss,encoding='utf-8').read();R=open(ref,encoding='utf-8').read()
def one(t,a):
    assert t.count(a)==1,(a[:60],t.count(a));return t.index(a)
def rs(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a));s=s.replace(a,b)
assert 'ZGCFG' not in s
for i in [x for z in CFG for x in z[4]]: assert '"'+i+'"' in s,i
src=(lambda h:'/_blob/'+h) if mode=='blob' else (lambda h:'a/'+h+'.json')
cfg=[{'id':a,'title':t,'badge':b,'src':src(h),'sets':l,'open':1,'sub':u+T} for a,t,b,h,l,u in CFG]
line='/* 12-26 선생님: 📝 문법별 종합테스트 — 수업 문제(4지 80·5지 80·서술형 70까지) + 새 문제(4지 30·5지 30·서술형 20), 한 번에 25문제 · 등급은 종합테스트와 같음 · 보상은 문법별 값(20·30·45 / 170 · 게이지 35%) */\nwindow.ZGCFG='+json.dumps(cfg,ensure_ascii=False,separators=(',',':'))+';\n'
rs('function ztHash(t){',line+'function ztHash(t){')
i=one(R,' try{(window.ZGCFG||[]).forEach(');e='catch(e){console.warn("zg",e)}return ZT}';j=one(R,e)+len(e)
z=s.index('\nfunction drawZT(S)');assert s[:z].endswith('return ZT}');s=s[:z-len('return ZT}')]+'\n'+R[i:j]+s[z:]
rs(' var shown=0;T.slice().reverse().forEach(',' var shown=0;T.filter(function(t){return !t.zg}).slice().reverse().forEach(')
e='8회차까지 끝나면 종합테스트가 생겨요!";box.appendChild(e)}';k=one(R,e)+len(e);m=R.index('window.__ztList=',k)
rs(e+'}',e+R[k:m].rstrip('\n'))
g=open(gd+'/game.js',encoding='utf-8').read()
def rg(a,b):
    global g
    assert g.count(a)==1,(a[:70],g.count(a));g=g.replace(a,b)
rg("PQZ=[0,30,50,70];","PQZ=[0,30,50,70],ZG=/^zg-/.test(id||''),PQG=[0,20,30,45];/* 12-26 문법별 종합테스트(zg-) 보상 — 중1A 와 같음 */")
rg("var add=(ZT?PQZ:PQ)[nw]-(ZT?PQZ:PQ)[cur];","var PT=ZT?PQZ:ZG?PQG:PQ,add=PT[nw]-PT[cur];")
rg("LVH.quiz(cur,nw,ZT)}catch","LVH.quiz(cur,nw,ZT,ZG)}catch")
rg("?700:500):100,'👑 UNBELIEVABLE","?700:500):ZG?170:100,'👑 UNBELIEVABLE")
rg("window.__ztU=ZT;if(ZT)LVH.add(50,'UNBELIEVABLE');else if(/^zg-/.test(id||''))LVH.add(35","window.__ztU=ZT?1:ZG?'zg':0;if(ZT)LVH.add(50,'UNBELIEVABLE');else if(ZG)LVH.add(35")
rg("ZT?1:/^zg-/.test(id||'')?'zg':0)}","ZT?1:ZG?'zg':0)}")
rg("LVH.quiz=function(cur,nw){LVH.add(PCT[nw]-PCT[cur],","LVH.quiz=function(cur,nw,zg){var P=zg?[0,5,8,10]:PCT;LVH.add(P[nw]-P[cur],")
rg(":(zt==='zg'?100:zt?500:100))+'개를",":(zt==='zg'?170:zt?500:100))+'개를")
rg("apGain(window.__ztU?10:5,'UNBELIEVABLE 👑')","apGain(window.__ztU==='zg'?6:window.__ztU?10:5,'UNBELIEVABLE 👑')")
rg("LVH.quiz=function(cur,nw,zt){_q(cur,nw);","LVH.quiz=function(cur,nw,zt,zg){_q(cur,nw,zg);")
h=open(gd+'/index.html',encoding='utf-8').read()
for n,t in(('game',g),('sets',s)):
    v=hashlib.sha256(t.encode()).hexdigest()[:10];h,k=re.subn(n+r'\.js\?v=[0-9a-f]+',n+'.js?v='+v,h);assert k==1
os.makedirs(dst,exist_ok=True)
for n,t in(('game.js',g),('sets.js',s),('index.html',h)): open(dst+'/'+n,'w',encoding='utf-8').write(t)
print('ok',c,mode,[z[0] for z in CFG])
