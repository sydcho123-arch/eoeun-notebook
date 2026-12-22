import json,random
from collections import Counter
TAR={'2':35,'3':35,'4':25,'5':25,'w':25}
class B:
    def __init__(s,old,seed):
        s.R=random.Random(seed); s.old=json.loads(json.dumps(old,ensure_ascii=False).replace('____','___')); s.L=[]; s.pos={2:Counter(),3:Counter(),4:Counter(),5:Counter()}; s.last=[]
    def put(s,q,c,wr,e,h):
        n=len(wr)+1; assert len({x.lower() for x in [c]+wr})==n,(q,c,wr)
        ks=list(range(n)); s.R.shuffle(ks); ks.sort(key=lambda k:s.pos[n][k])
        k=next((k for k in ks if not(len(s.last)>=2 and s.last[-1]==k==s.last[-2])),ks[0])
        s.pos[n][k]+=1; s.last.append(k); wr=wr[:]; s.R.shuffle(wr); wr.insert(k,c)
        s.L.append({'q':q,'o':wr,'a':k,'e':e,'h':h})
    def ox(s,q,t,e): s.L.append({'q':q,'o':['O 맞아요','X 틀려요'],'a':0 if t else 1,'e':e,'h':'맞는 말일까요?'})
    def w(s,q,ans,e): s.L.append({'q':q,'w':1,'o':[],'a':0,'ans':ans,'e':e})
    def out(s,fn):
        al=s.old+s.L; k=lambda x:'w' if x.get('w') else str(len(x['o']))
        c=Counter(map(k,al)); print(fn,len(al),dict(c),'위치',{n:dict(v) for n,v in s.pos.items()})
        assert dict(c)==TAR,c
        ks=[(x['q'],tuple(sorted(x['o']))) for x in al]; d=[a for a,v in Counter(ks).items() if v>1]; assert not d,d
        for x in al:
            assert '____' not in x['q']
            if x.get('w'): assert x['q'] not in x['ans'] and x['ans']
            else: assert 0<=x['a']<len(x['o'])
        json.dump(al,open(fn+'.json','w'),ensure_ascii=False)
        with open(fn+'.txt','w') as f:
            for i,x in enumerate(s.L):
                q=x['q'].replace('\n',' / '); f.write(f"{'W ' if x.get('w') else ''}{q} :: "+(str(x['ans']) if x.get('w') else ' | '.join(('*' if j==x['a'] else '')+y for j,y in enumerate(x['o'])))+f"   <{x['e']}>\n")
G='/home/claude/eoeun-e6b/a/'
BL='빈칸에 알맞은 것은?\n'; KO='우리말에 알맞은 영어 문장은?\n'; MG='다음 두 문장을 하나로 합친 문장은?\n'
# ================= A: 초6B 12/18  ⓝ + to + ⓥ
b=B(json.load(open(G+'fdfc4fb7baec2f9c8a319e06dbe267aa.json')),181)
U={'car':'drive','truck':'drive','book':'read','novel':'read','water':'drink','milk':'drink','food':'eat','phone':'use','game':'play'}
WR={'car':['read','eat','drink'],'truck':['drink','read','eat'],'book':['drive','eat','drink'],'novel':['eat','drink','drive'],'water':['read','drive','play'],'milk':['play','read','drive'],'food':['drive','read','play'],'phone':['drink','eat','drive'],'game':['drive','drink','eat']}
ING={'drive':'driving','play':'playing','drink':'drinking','eat':'eating','read':'reading','use':'using'}
S=[("Mina wants","a book","book","미나는 읽을 책을 원한다.","Mina reads a book"),("My dad bought","a car","car","나의 아빠는 운전할 차를 샀다.","My dad drove a car"),
("We need","water","water","우리는 마실 물이 필요하다.","We drink water"),("The boy has","a game","game","그 소년은 할 게임이 있다.","The boy plays a game"),
("She made","food","food","그녀는 먹을 음식을 만들었다.","She ate food"),("They have","a truck","truck","그들은 운전할 트럭이 있다.","They drive a truck"),
("He borrowed","a novel","novel","그는 읽을 소설을 빌렸다.","He read a novel"),("The baby needs","milk","milk","그 아기는 마실 우유가 필요하다.","The baby drinks milk"),
("Syd needs","a phone","phone","Syd는 쓸 전화기가 필요하다.","Syd uses a phone"),("My mom brought","water","water","나의 엄마는 마실 물을 가져왔다.","My mom drank water"),
("I found","a novel","novel","나는 읽을 소설을 찾았다.","I read a novel"),("The girl wants","a phone","phone","그 소녀는 쓸 전화기를 원한다.","The girl uses a phone"),
("Ben needs","a truck","truck","벤은 운전할 트럭이 필요하다.","Ben drives a truck"),("We have","food","food","우리는 먹을 음식이 있다.","We eat food"),
("She bought","a book","book","그녀는 읽을 책을 샀다.","She read a book"),("Jack has","a car","car","잭은 운전할 차가 있다.","Jack drives a car"),
("Tom wants","a game","game","톰은 할 게임을 원한다.","Tom plays a game"),("The man bought","milk","milk","그 남자는 마실 우유를 샀다.","The man drank milk")]
F=lambda t:f"{t[0]} {t[1]} to {U[t[2]]}."
E=lambda t:f"{F(t)} → {t[2]} 의 용도 ⇒ {U[t[2]]}"
H1='ⓝ의 용도가 ⓥ가 돼요'; H2='ⓝ + to + ⓥ 모양이에요'
for i,t in enumerate(S[:14]):
    v=U[t[2]]; b.put(f"{BL}{t[0]} {t[1]} ___.\n({t[3]})",'to '+v,['to '+WR[t[2]][i%3] if i%2 else v],E(t),H1 if i%2 else H2)
for n in ['truck','novel','milk']: b.put(f"{n} 의 용도 ⇒ ⓥ 는?",U[n],[WR[n][1]],f"{n} 의 용도 ⇒ {U[n]}",'ⓝ의 용도를 떠올려요')
b.ox('to + ⓥ (ⓐ) 는 ⓝ 을 뒤에서 앞으로 꾸며요.',True,'ⓝ + to + ⓥ (ⓐ) ⇒ 뒤에서 앞으로 수식')
b.ox('to + ⓥ (ⓐ) 는 ⓝ 앞에 써요.',False,'ⓝ + to + ⓥ (ⓐ) ⇒ ⓝ 뒤에 써요')
b.ox("'I have water drink.' 은 맞는 문장이에요.",False,'ⓝ + to + ⓥ → I have water to drink.')
b.ox('phone 의 용도는 use 예요.',True,'phone 의 용도 ⇒ use')
for i,t in enumerate(S[4:18]):
    v=U[t[2]]; b.put(f"{BL}{t[0]} {t[1]} ___.\n({t[3]})",'to '+v,['to '+WR[t[2]][(i+1)%3],'to '+ING[v]],E(t),H1)
ART={'car':'a car','truck':'a truck','book':'a book','novel':'a novel','water':'water','milk':'milk','food':'food','phone':'a phone','game':'a game'}
for pre,v,c,ws,k in [('I have','drink','milk',['book','phone'],'나는 마실 우유가 있다.'),('She needs','read','novel',['water','car'],'그녀는 읽을 소설이 필요하다.'),('He wants','drive','truck',['milk','book'],'그는 운전할 트럭을 원한다.'),('They bought','eat','food',['game','car'],'그들은 먹을 음식을 샀다.'),('Syd has','play','game',['water','novel'],'Syd는 할 게임이 있다.'),('We found','use','phone',['milk','food'],'우리는 쓸 전화기를 찾았다.'),('Mina brought','drink','water',['truck','game'],'미나는 마실 물을 가져왔다.')]:
    b.put(f"{BL}{pre} ___ to {v}.\n({k})",ART[c],[ART[x] for x in ws],f"{pre} {ART[c]} to {v}. → 용도가 {v} 인 ⓝ ⇒ {c}",'to 뒤의 ⓥ를 봐요')
def wrs(t,n):
    v=U[t[2]]; p=f"{t[0]} {t[1]}"
    return [f"{p} to {WR[t[2]][0]}.",f"{p} to {ING[v]}.",f"{p} {v}.",f"{p} {v} to.",][:n]
for t in S[:6]: b.put(f"{MG}{t[0]} {t[1]}.\n{t[4]}.",F(t),wrs(t,3),E(t),H2)
for t in S[6:13]: b.put(f"{KO}({t[3]})",F(t),wrs(t,3),E(t),'우리말 뜻을 보아요')
for t in S[13:18]+[S[0]]: b.put(f"{KO}({t[3]})",F(t),wrs(t,4),E(t),'우리말 뜻을 보아요')
for t in S[6:10]: b.put(f"{MG}{t[0]} {t[1]}.\n{t[4]}.",F(t),wrs(t,4),E(t),H2)
for g,bad,x in [((0,1,2,3),7,'drive'),((4,5,6,8),12,'drink'),((9,10,11,12),14,'eat'),((13,15,16,17),6,'play')]:
    t=S[bad]; s=f"{t[0]} {t[1]} to {x}."; b.put('다음 중 틀린 문장은?',s,[F(S[i]) for i in g],f"{s} → {t[2]} 의 용도는 {U[t[2]]} 이므로 to {U[t[2]]}",'뜻이 어색한 문장을 찾아요')
P='다음 중 용도 ⇒ ⓥ 의 짝이 알맞은 것은?'
for c,ws in [('novel - read',['novel - eat','water - drive','game - use','milk - read']),('food - eat',['food - play','car - drink','phone - eat','truck - read']),('car - drive',['car - use to','milk - eat to','novel - play','water - read'])]:
    ws=[x.replace(' to','') for x in ws]; ws=[x if x!='car - use' else 'car - drink' for x in ws]; b.put(P,c,ws,c.replace(' - ',' 의 용도 ⇒ '),'용도 표를 떠올려요')
for t in S[4:9]: b.w(f"{t[0]} {t[1]} ( ).\n({t[3]})\n( ) 안에 알맞은 말을 쓰세요. [ {U[t[2]]} ]",['to '+U[t[2]]],E(t))
for t,m in zip(S[9:15],['ing','no','ing','no','s','ing']):
    v=U[t[2]]; bad=f"{t[0]} {t[1]} "+{'ing':'to '+ING[v],'no':v,'s':'to '+v+'s'}[m]+'.'; b.w(bad,[F(t)],f"{bad} → {F(t)}  (ⓝ + to + ⓥ 원형)")
for t in S[1:4]: b.w(f"다음 두 문장을 하나의 문장으로 합쳐 쓰세요. ( )\n{t[0]} {t[1]}.\n{t[4]}.",[F(t)],E(t))
for t in S[15:18]:
    s1=t[0].rsplit(' ',1); b.w(f"다음 우리말에 맞게 영어 문장으로 쓰세요. ( )\n({t[3]})\n[ {s1[0]} / {s1[1]} / {t[1]} / {U[t[2]]} ]",[F(t)],E(t))
b.out('a1218')
# ================= B: 초6B 12/21  ⓝ + to + ⓥ + ⓟ
b=B(json.load(open(G+'8aa6561c09202317f619da30d55178d1.json')),211)
VP={'chair':('sit','on'),'sofa':('sit','on'),'bed':('sleep','on'),'pen':('write','with'),'mop':('clean','with'),'friend':('talk','to'),'house':('live','in')}
BAD={'sit':['with','to'],'sleep':['with','to'],'write':['on','to'],'clean':['on','to'],'talk':['on','in'],'live':['with','to']}
S=[("Mina needs","a chair","chair","미나는 앉을 의자가 필요하다.","Mina sits on a chair"),("My mom bought","a sofa","sofa","나의 엄마는 앉을 소파를 샀다.","My mom sat on a sofa"),
("The baby needs","a bed","bed","그 아기는 잘 침대가 필요하다.","The baby sleeps on a bed"),("Syd has","a pen","pen","Syd는 쓸 펜이 있다.","Syd writes with a pen"),
("He bought","a mop","mop","그는 청소할 대걸레를 샀다.","He cleaned with a mop"),("I want","a friend","friend","나는 이야기할 친구를 원한다.","I talk to a friend"),
("They need","a house","house","그들은 살 집이 필요하다.","They live in a house"),("The girl found","a chair","chair","그 소녀는 앉을 의자를 찾았다.","The girl sat on a chair"),
("We want","a house","house","우리는 살 집을 원한다.","We live in a house"),("Jack needs","a pen","pen","잭은 쓸 펜이 필요하다.","Jack writes with a pen"),
("She has","a friend","friend","그녀는 이야기할 친구가 있다.","She talks to a friend"),("My dad found","a mop","mop","나의 아빠는 청소할 대걸레를 찾았다.","My dad cleaned with a mop"),
("Ben wants","a bed","bed","벤은 잘 침대를 원한다.","Ben sleeps on a bed"),("We have","a sofa","sofa","우리는 앉을 소파가 있다.","We sit on a sofa"),
("Tom built","a house","house","톰은 살 집을 지었다.","Tom lived in a house"),("The boy has","a pen","pen","그 소년은 쓸 펜이 있다.","The boy writes with a pen"),
("The man bought","a bed","bed","그 남자는 잘 침대를 샀다.","The man slept on a bed"),("Mina found","a friend","friend","미나는 이야기할 친구를 찾았다.","Mina talked to a friend")]
tv=lambda t:"to %s %s"%VP[t[2]]
F=lambda t:f"{t[0]} {t[1]} {tv(t)}."
E=lambda t:f"{F(t)} → {t[2]} ⇒ "+"%s %s"%VP[t[2]]
H1='끝에 ⓟ가 붙어요'; H2='ⓞ + to + ⓥ + ⓟ 모양이에요'
for i,t in enumerate(S[:14]):
    v,p=VP[t[2]]
    if i%2: b.put(f"{BL}{t[0]} {t[1]} to {v} ___.\n({t[3]})",p,[BAD[v][1]],E(t),H1)
    else: b.put(f"{BL}{t[0]} {t[1]} ___.\n({t[3]})",tv(t),['to '+v],E(t),H1)
b.put('sofa 의 용도 ⇒ ⓥ + ⓟ 는?','sit on',['sit with'],'sofa ⇒ sit on','용도 표를 떠올려요')
b.put('친구와 「놀다」 ⇒ ⓥ + ⓟ 는?\nfriend ⇒ ___','play with',['play on'],'friend ⇒ talk to / play with','용도 표를 떠올려요')
b.ox("'I have a bed to sleep.' 는 끝에 on 이 필요해요.",True,'bed ⇒ sleep on → I have a bed to sleep on.')
b.ox('to + ⓥ + ⓟ 에서 ⓟ 는 to 바로 뒤에 써요.',False,'to + ⓥ + ⓟ → ⓟ 는 맨 끝에 써요')
b.ox('mop 의 용도는 clean with 예요.',True,'mop ⇒ clean with')
b.ox('chair 와 sofa 는 용도가 같아요.',True,'chair, sofa ⇒ sit on')
b.ox('friend 의 용도는 talk on 이에요.',False,'friend ⇒ talk to / play with')
for i,t in enumerate(S[:13]):
    v,p=VP[t[2]]
    if i%2==0: b.put(f"{BL}{t[0]} {t[1]} to {v} ___.\n({t[3]})",p,BAD[v][:],E(t),H1)
    else: b.put(f"{BL}{t[0]} {t[1]} ___.\n({t[3]})",tv(t),[f"to {v}",f"to {p} {v}"],E(t),H2)
for pre,c,ws,k in [('I have','pen',['chair','house'],'나는 쓸 펜이 있다.'),('We need','house',['mop','pen'],'우리는 살 집이 필요하다.'),('She found','friend',['bed','mop'],'그녀는 이야기할 친구를 찾았다.'),('He wants','bed',['pen','friend'],'그는 잘 침대를 원한다.'),('Syd bought','mop',['friend','house'],'Syd는 청소할 대걸레를 샀다.'),('They have','sofa',['pen','mop'],'그들은 앉을 소파가 있다.')]:
    x="%s %s"%VP[c]; b.put(f"{BL}{pre} ___ to {x}.\n({k})",'a '+c,['a '+y for y in ws],f"{pre} a {c} to {x}. → 용도가 {x} 인 ⓝ ⇒ {c}",'to 뒤의 ⓥ + ⓟ를 봐요')
b.put('두 문장을 하나로 합칠 때 to write 뒤에 꼭 남겨야 하는 것은?\nI have a pen. + I write with a pen.','with',['a pen','I'],'I have a pen to write with. → 끝에 ⓟ(with)','(2)번 모양을 떠올려요')
b.put('friend 의 용도가 아닌 것은?','sit on',['talk to','play with'],'friend ⇒ talk to / play with','용도 표를 떠올려요')
def wrs(t,n):
    v,p=VP[t[2]]; q=f"{t[0]} {t[1]}"; return [f"{q} to {v}.",f"{q} to {v} {BAD[v][0]}.",f"{q} {v} {p}.",f"{q} to {p} {v}."][:n] if p!='to' else [f"{q} to {v}.",f"{q} to {v} {BAD[v][0]}.",f"{q} {v} {p}.",f"{q} to to {v}."][:n]
for t in S[:6]: b.put(f"{MG}{t[0]} {t[1]}.\n{t[4]}.",F(t),wrs(t,3),E(t),H2)
for t in S[6:13]: b.put(f"{KO}({t[3]})",F(t),wrs(t,3),E(t),H2)
for t in S[13:18]+[S[3]]: b.put(f"{KO}({t[3]})",F(t),wrs(t,4),E(t),H2)
for t in [S[6],S[7],S[9],S[11]]: b.put(f"{MG}{t[0]} {t[1]}.\n{t[4]}.",F(t),wrs(t,4),E(t),H2)
for g,bad,x in [((0,1,2,3),6,'with'),((4,5,6,7),9,'on'),((8,9,10,11),12,'with'),((12,13,14,15),17,'in')]:
    t=S[bad]; s=f"{t[0]} {t[1]} to {VP[t[2]][0]} {x}."; b.put('다음 중 틀린 문장은?',s,[F(S[i]) for i in g],f"{s} → {t[2]} ⇒ "+"%s %s"%VP[t[2]],'ⓟ가 어색한 문장을 찾아요')
P='다음 중 ⓝ 과 「ⓥ + ⓟ」 의 짝이 알맞은 것은?'
for c,ws in [('house - live in',['house - sit on','pen - talk to','bed - write with','chair - live in']),('pen - write with',['pen - write to','sofa - clean with','mop - sleep on','friend - sit on']),('sofa - sit on',['sofa - talk to','house - clean with','bed - play with','mop - write with'])]:
    b.put(P,c,ws,c.replace(' - ',' ⇒ '),'용도 표를 떠올려요')
for t in S[3:8]: b.w(f"{t[0]} {t[1]} ( ).\n({t[3]})\n( ) 안에 알맞은 말을 쓰세요. [ {VP[t[2]][0]} / {VP[t[2]][1]} ]",[tv(t)],E(t))
for t,m in zip([S[0],S[2],S[9],S[8],S[11],S[12]],['no','ing','p','no','p','no']):
    v,p=VP[t[2]]; bad=f"{t[0]} {t[1]} to "+{'no':v,'ing':f"{v}ing {p}",'p':f"{v} {BAD[v][0]}"}[m]+'.'; b.w(bad,[F(t)],f"{bad} → {F(t)}  ({t[2]} ⇒ {v} {p})")
for t in [S[1],S[10],S[14]]: b.w(f"다음 두 문장을 하나의 문장으로 합쳐 쓰세요. ( )\n{t[0]} {t[1]}.\n{t[4]}.",[F(t)],E(t))
for t in [S[13],S[15],S[16]]:
    s1=t[0].rsplit(' ',1); b.w(f"다음 우리말에 맞게 영어 문장으로 쓰세요. ( )\n({t[3]})\n[ {s1[0]} / {s1[1]} / {t[1]} / {VP[t[2]][0]} / {VP[t[2]][1]} ]",[F(t)],E(t))
b.out('b1221')
# ================= C: 초5B 12/22  Be ⓥ / 일반 ⓥ
b=B(json.load(open('/home/claude/e5b1222/q/items_1222.json')),221)
HB='ⓢ가 단수인지 복수인지 봐요'; HV='do / does / did 뒤의 ⓥ는 원형이에요'; HM='ⓢ와 시제를 확인해요'
PR=[("He","is","a teacher","그는 선생님이다."),("You","are","smart","너는 똑똑하다."),("We","are","students","우리는 학생들이다."),("They","are","happy","그들은 행복하다."),("It","is","a car","그것은 자동차이다."),("My friend","is","sick","나의 친구는 아프다."),("The boys","are","hungry","그 소년들은 배고프다."),("Mina","is","a student","미나는 학생이다."),("I","am","a student","나는 학생이다."),("The dogs","are","sick","그 개들은 아프다."),("The girl","is","happy","그 소녀는 행복하다."),("I","am","smart","나는 똑똑하다.")]
PA=[("I","was","sick","나는 아팠다."),("The man","was","happy","그 남자는 행복했다."),("The girls","were","students","그 소녀들은 학생들이었다."),("My friends","were","hungry","나의 친구들은 배고팠다."),("The dog","was","sick","그 개는 아팠다."),("The teachers","were","happy","그 선생님들은 행복했다."),("Syd","was","hungry","Syd는 배고팠다."),("The boys","were","sick","그 소년들은 아팠다.")]
why={'am':'I ⇒ am','are':'You, We, They, 복수 ⓝs ⇒ are','is':'He, She, It, 단수 ⓝ ⇒ is','was':'과거 · I / 단수 ⓝ ⇒ was','were':'과거 · 복수 ⓝs ⇒ were'}
f=lambda t:f"{t[0]} {t[1]} {t[2]}."; e=lambda t:f"{f(t)} → {why[t[1]]}"
alt={'am':'is','is':'are','are':'is','was':'were','were':'was'}
bl=lambda t:f"{BL}{t[0]} ___ {t[2]}.\n({t[3]})"
for t in PR[:6]+PA[:4]: b.put(bl(t),t[1],[alt[t[1]]],e(t),HB)
# 일반ⓥ: (ⓢ, do형, ⓥ, 나머지, 3인칭형, 부정 우리말, 의문 우리말)
G=[("She","does","eat","fish","eats","그녀는 생선을 먹지 않는다.","그녀는 생선을 먹니?"),("He","does","want","a pen","wants","그는 펜을 원하지 않는다.","그는 펜을 원하니?"),
("They","do","live","here","lives","그들은 여기에 살지 않는다.","그들은 여기에 사니?"),("We","do","study","math","studies","우리는 수학을 공부하지 않는다.",None),
("I","do","need","a chair","needs","나는 의자가 필요하지 않다.",None),("Mina","does","play","soccer","plays","미나는 축구를 하지 않는다.","미나는 축구를 하니?"),
("The boys","do","work","hard","works","그 소년들은 열심히 일하지 않는다.","그 소년들은 열심히 일하니?"),("Syd","does","read","a book","reads","Syd는 책을 읽지 않는다.","Syd는 책을 읽니?"),
("You","do","drink","milk","drinks","너는 우유를 마시지 않는다.","너는 우유를 마시니?"),("The girl","does","work","hard","works","그 소녀는 열심히 일하지 않는다.","그 소녀는 열심히 일하니?")]
od={'do':'does','does':'do'}; C=lambda x:x[0].upper()+x[1:]
low=lambda s:s if s in('I','Mina','Syd') else s[0].lower()+s[1:]
nf=lambda g:f"{g[0]} {g[1]}n't {g[2]} {g[3]}."; qf=lambda g:f"{C(g[1])} {low(g[0])} {g[2]} {g[3]}?"
en=lambda g:f"{nf(g)} → {g[0]} ⇒ {g[1]}n't + ⓥ 원형"; eq=lambda g:f"{qf(g)} → {C(g[1])} + ⓢ + ⓥ 원형 + ?"
for g in [G[0],G[2],G[5],G[6]]: b.put(f"{BL}{g[0]} ___ {g[2]} {g[3]}.\n({g[5]})",g[1]+"n't",[od[g[1]]+"n't"],en(g),HB)
for g in [G[1],G[2],G[7],G[8]]: b.put(f"{BL}___ {low(g[0])} {g[2]} {g[3]}?\n({g[6]})",C(g[1]),[C(od[g[1]])],eq(g),HB)
b.ox('일반ⓥ 의 의문문은 Do / Does / Did 로 시작해요.',True,'의문 ⇒ Do / Does / Did + ⓢ + ⓥ + ?')
b.ox('beⓥ 의 부정은 don\'t 를 써요.',False,'beⓥ 의 부정 ⇒ beⓥ + not')
b.ox("were 는 단수 ⓝ 과 함께 써요.",False,'were ⇒ 복수 ⓝs / was ⇒ I, 단수 ⓝ')
for t in PR[4:11]: b.put(bl(t),t[1],[x for x in('am','are','is') if x!=t[1]],e(t),HB)
pres={'was':'is','were':'are'}
for t in PA[4:8]: b.put(bl(t),t[1],[alt[t[1]],pres[t[1]]],e(t),HM)
for g in [G[1],G[3],G[4],G[7]]: b.put(f"{BL}{g[0]} ___ {g[2]} {g[3]}.\n({g[5]})",g[1]+"n't",[od[g[1]]+"n't",{'I':'am not','We':"aren't"}.get(g[0],"isn't")],en(g),HB)
ING={'eat':'eating','live':'living','play':'playing','want':'wanting','read':'reading','work':'working'}
for g in [G[0],G[5]]: b.put(f"{BL}{g[0]} {g[1]}n't ___ {g[3]}.\n({g[5]})",g[2],[g[4],ING[g[2]]],en(g),HV)
g=G[1]; b.put(f"{BL}Does he ___ a pen?\n({g[6]})",'want',['wants','wanting'],eq(g),HV)
for q,c,ws,x in [("Do they live here?","Yes, they do.",["Yes, they are.","Yes, they does."],'Do 로 물으면 ⇒ Yes, ⓢ + do'),("Does Mina play soccer?","Yes, she does.",["Yes, she do.","Yes, she is."],'Does 로 물으면 ⇒ Yes, ⓢ + does'),("Do you need a chair?","No, I don't.",["No, I doesn't.","No, I'm not."],"Do 로 물으면 ⇒ No, ⓢ + don't")]: b.put('알맞은 대답은?\n'+q,c,ws,x,'물어본 말로 대답해요')
def bw(t,n):
    r=[f"{t[0]} {x} {t[2]}." for x in ('am','is','are','was','were') if x!=t[1]]
    if t[1] in('was','were'): r=[f"{t[0]} {alt[t[1]]} {t[2]}.",f"{t[0]} {pres[t[1]] if t[0]!='I' else 'am'} {t[2]}.",f"{t[0]} did {t[2]}.",f"{t[0]} did not {t[2]}."]
    else: r=[f"{t[0]} {alt[t[1]]} {t[2]}.",f"{t[0]} {'do' if t[1]!='is' else 'does'} {t[2]}.",f"{t[0]} {'were' if t[1]=='is' else 'was'} {t[2]}." if t[1]!='am' else f"{t[0]} are {t[2]}.",f"{t[0]} not {t[2]}."]
    return r[:n]
def nw(g,n):
    a=g[1]; bv={'I':'am','We':'are','They':'are','You':'are','The boys':'are'}.get(g[0],'is')
    return [f"{g[0]} {od[a]}n't {g[2]} {g[3]}.",f"{g[0]} {a}n't {g[4]} {g[3]}.",f"{g[0]} {bv} not {g[2]} {g[3]}.",f"{g[0]} not {g[2]} {g[3]}."][:n]
def qw(g,n):
    a=g[1]; bv={'They':'Are','You':'Are','The boys':'Are'}.get(g[0],'Is'); s=low(g[0])
    return [f"{C(od[a])} {s} {g[2]} {g[3]}?",f"{C(a)} {s} {g[4]} {g[3]}?",f"{bv} {s} {g[2]} {g[3]}?",f"{C(a)} {g[2]} {s} {g[3]}?"][:n]
for t in [PR[2],PR[8],PA[2],PA[4]]: b.put(f"{KO}({t[3]})",f(t),bw(t,3),e(t),HM)
for g in [G[0],G[3],G[8]]: b.put(f"{KO}({g[5]})",nf(g),nw(g,3),en(g),HV)
for g in [G[2],G[5],G[7],G[9]]: b.put(f"{KO}({g[6]})",qf(g),qw(g,3),eq(g),HV)
def odd(c,ws,x): b.put('다음 중 틀린 문장은?',c,ws,x,HB)
odd("The boys is hungry.",["He is a teacher.","You are smart.","The dog was sick."],'The boys(복수) ⇒ are')
odd("Mina don't play soccer.",["They don't live here.","He doesn't want a pen.","I don't need a chair."],"Mina(단수) ⇒ doesn't")
for t in [PR[6],PR[10],PA[5],PA[6]]: b.put(f"{KO}({t[3]})",f(t),bw(t,4),e(t),HM)
for g in [G[1],G[4],G[6],G[7]]: b.put(f"{KO}({g[5]})",nf(g),nw(g,4),en(g),HV)
for g in [G[0],G[1],G[6],G[8]]: b.put(f"{KO}({g[6]})",qf(g),qw(g,4),eq(g),HV)
odd("The teachers was happy.",["The girls were students.","I was sick.","They are happy.","It is a car."],'The teachers(복수), 과거 ⇒ were')
odd("Does they live here?",["Does he want a pen?","Do you drink milk?","Does Syd read a book?","Do the boys work hard?"],'they ⇒ Do')
odd("She doesn't eats fish.",["We don't study math.","I don't need a chair.","The girl doesn't work hard.","You don't drink milk."],"doesn't 뒤 ⇒ ⓥ 원형 eat")
odd("I are a student.",["Mina is a student.","We are students.","My friend is sick.","The man was happy."],'I ⇒ am')
odd("Did the man worked hard?",["Did Syd study English?","Does the girl work hard?","Do they live here?","Did you want a chair?"],'Did 뒤 ⇒ ⓥ 원형 work')
for bad,ans,x in [("He are a teacher.",["He is a teacher.","He was a teacher."],'He ⇒ is'),("We is students.",["We are students.","We were students."],'We ⇒ are'),("The girls was students.",["The girls were students.","The girls are students."],'복수 ⓝs, 과거 ⇒ were'),("I is hungry.",["I am hungry.","I was hungry."],'I ⇒ am'),
 ("Mina don't play soccer.",["Mina doesn't play soccer.","Mina didn't play soccer."],"Mina(단수) ⇒ doesn't"),("She doesn't eats fish.",["She doesn't eat fish."],"doesn't 뒤 ⇒ ⓥ 원형 eat"),("Does they live here?",["Do they live here?","Did they live here?"],'they ⇒ Do'),("Does he wants a pen?",["Does he want a pen?"],'Does 뒤 ⇒ ⓥ 원형 want'),("Did Syd studied English?",["Did Syd study English?"],'Did 뒤 ⇒ ⓥ 원형 study')]: b.w(bad,ans,f"{bad} → {ans[0]}  ({x})")
b.w("My friends ( ) hungry.\n(나의 친구들은 배고팠다.)\n( ) 안에 알맞은 beⓥ 를 쓰세요.",['were'],'My friends were hungry. → 복수 ⓝs, 과거 ⇒ were')
b.w("The man ( ) happy.\n(그 남자는 행복했다.)\n( ) 안에 알맞은 beⓥ 를 쓰세요.",['was'],'The man was happy. → 단수 ⓝ, 과거 ⇒ was')
b.w("A: Do they live here?\nB: No, they ( ).\n( ) 안에 알맞은 말을 쓰세요.",["don't"],"Do 로 물으면 ⇒ No, they don't.")
b.w("A: Does Syd read a book?\nB: No, he ( ).\n( ) 안에 알맞은 말을 쓰세요.",["doesn't"],"Does 로 물으면 ⇒ No, he doesn't.")
b.w("다음 문장을 부정문으로 바꿔 쓰세요. ( )\nThey live here.",["They don't live here."],"부정 ⇒ ⓢ + don't + ⓥ 원형")
b.w("다음 문장을 부정문으로 바꿔 쓰세요. ( )\nHe wants a pen.",["He doesn't want a pen."],"부정 ⇒ ⓢ + doesn't + ⓥ 원형")
b.w("다음 문장을 의문문으로 바꿔 쓰세요. ( )\nMina plays soccer.",["Does Mina play soccer?"],"의문 ⇒ Does + ⓢ + ⓥ 원형 + ?")
b.w("다음 문장을 의문문으로 바꿔 쓰세요. ( )\nYou drink milk.",["Do you drink milk?"],"의문 ⇒ Do + ⓢ + ⓥ + ?")
b.out('c1222')
