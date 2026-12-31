# 초6A 12/31 <의무의 m.v - must> — 145문항
import json,random
src=open('/home/claude/bank145/gen.py').read(); exec(src[:src.index("G='/home/claude/eoeun-e6b/a/'")])
b=B([],1231)
low=lambda s:s if s in('I','Syd','Jack','Mina','Ben','Tom','Jane') else s[0].lower()+s[1:]
BL='빈칸에 알맞은 것은?\n'; KO='우리말에 알맞은 영어 문장은?\n'
HR='m.v 뒤의 ⓥ는 원형이에요'; HB='be ⓥ 의 원형은 be 예요'; HF='모양을 떠올려요'; HK='우리말 뜻을 보아요'; HN='not 은 must 바로 뒤에 써요'
F={k:(s,g) for k,s,g in [x.split(',') for x in 'raise,raises,raising|keep,keeps,keeping|break,breaks,breaking|study,studies,studying|push,pushes,pushing|touch,touches,touching|clean,cleans,cleaning|wash,washes,washing|wear,wears,wearing|drive,drives,driving|finish,finishes,finishing|close,closes,closing|fix,fixes,fixing|read,reads,reading|take,takes,taking|help,helps,helping'.split('|')]}
# 확신: ⓢ, ⓒ, 종류, be, 뜻
C=[("He","a student","n","is","그는 학생임에 틀림없다."),("He","smart","a","is","그는 똑똑함에 틀림없다."),("Syd","a teacher","n","is","Syd는 선생님임에 틀림없다."),("Syd","stupid","a","is","Syd는 어리석음에 틀림없다."),("She","a doctor","n","is","그녀는 의사임에 틀림없다."),("They","tired","a","are","그들은 피곤함에 틀림없다."),("The man","rich","a","is","그 남자는 부유함에 틀림없다."),("Mina","a singer","n","is","미나는 가수임에 틀림없다."),("The boys","hungry","a","are","그 소년들은 배고픔에 틀림없다."),("Jack","sick","a","is","잭은 아픔에 틀림없다."),("My uncle","a cook","n","is","나의 삼촌은 요리사임에 틀림없다."),("You","sad","a","are","너는 슬픔에 틀림없다.")]
# 의무 부정(be)
N=[("Syd","rude","is","Syd는 무례하면 안 된다."),("She","dirty","is","그녀는 더러우면 안 된다."),("You","late","are","너는 늦으면 안 된다."),("The students","noisy","are","그 학생들은 시끄러우면 안 된다."),("Jack","lazy","is","잭은 게으르면 안 된다."),("We","angry","are","우리는 화내면 안 된다."),("The room","dirty","is","그 방은 더러우면 안 된다."),("The boy","rude","is","그 소년은 무례하면 안 된다.")]
# 일반 ⓥ: ⓢ, ⓥ, 나머지, 평서, 의문, 부정
V=[("Syd","raise","a dog","Syd는 개를 키워야 한다.","Syd는 개를 키워야 하니?","Syd는 개를 키우면 안 된다."),("I","keep","the rule","나는 그 규칙을 지켜야 한다.","나는 그 규칙을 지켜야 하니?","나는 그 규칙을 지키면 안 된다."),("He","break","a car","그는 차를 부숴야 한다.","그는 차를 부숴야 하니?","그는 차를 부수면 안 된다."),("Jane","study","English","제인은 영어를 공부해야 한다.","제인은 영어를 공부해야 하니?","제인은 영어를 공부하면 안 된다."),
("They","push","a button","그들은 버튼을 눌러야 한다.","그들은 버튼을 눌러야 하니?","그들은 버튼을 누르면 안 된다."),("The man","touch","a tiger","그 남자는 호랑이를 만져야 한다.","그 남자는 호랑이를 만져야 하니?","그 남자는 호랑이를 만지면 안 된다."),("Mina","clean","the room","미나는 그 방을 청소해야 한다.","미나는 그 방을 청소해야 하니?","미나는 그 방을 청소하면 안 된다."),("Jack","wash","the dishes","잭은 그 접시들을 씻어야 한다.","잭은 그 접시들을 씻어야 하니?","잭은 그 접시들을 씻으면 안 된다."),
("We","wear","a cap","우리는 모자를 써야 한다.","우리는 모자를 써야 하니?","우리는 모자를 쓰면 안 된다."),("She","drive","a truck","그녀는 트럭을 운전해야 한다.","그녀는 트럭을 운전해야 하니?","그녀는 트럭을 운전하면 안 된다."),("You","finish","the work","너는 그 일을 끝내야 한다.","너는 그 일을 끝내야 하니?","너는 그 일을 끝내면 안 된다."),("The boys","close","the door","그 소년들은 그 문을 닫아야 한다.","그 소년들은 그 문을 닫아야 하니?","그 소년들은 그 문을 닫으면 안 된다."),
("My dad","fix","the car","나의 아빠는 그 차를 고쳐야 한다.","나의 아빠는 그 차를 고쳐야 하니?","나의 아빠는 그 차를 고치면 안 된다."),("Ben","read","the book","벤은 그 책을 읽어야 한다.","벤은 그 책을 읽어야 하니?","벤은 그 책을 읽으면 안 된다."),("The girl","take","the bus","그 소녀는 그 버스를 타야 한다.","그 소녀는 그 버스를 타야 하니?","그 소녀는 그 버스를 타면 안 된다."),("Tom","help","his mom","톰은 그의 엄마를 도와야 한다.","톰은 그의 엄마를 도와야 하니?","톰은 그의 엄마를 도우면 안 된다.")]
PL=('I','You','We','They','The boys','The students'); do=lambda s:'do' if s in PL else 'does'
c=lambda t:f"{t[0]} must be {t[1]}."; n=lambda t:f"{t[0]} must not be {t[1]}."; v=lambda t:f"{t[0]} must {t[1]} {t[2]}."; q=lambda t:f"Must {low(t[0])} {t[1]} {t[2]}?"; x=lambda t:f"{t[0]} must not {t[1]} {t[2]}."
rc='ⓢ + must + be ⓥ + ⓒ(ⓝ / ⓐ) ⇒ 확신'; rn='ⓢ + must + not + be ⓥ + ⓒ(ⓐ) ⇒ 의무'; rv='ⓢ + must + ⓥ(원형) ⇒ 의무'; rq='Must + ⓢ + ⓥ(원형) + ? ⇒ 의무'; rx='ⓢ + must + not + ⓥ(원형) ⇒ 의무'
# ---------- 2지 35
for i,t in enumerate(V[:2]+V[6:11]): b.put(f"{BL}{t[0]} must ___ {t[2]}.\n({t[3]})",t[1],[F[t[1]][i%2]],f"{v(t)} → {rv}",HR)
for t in C[:5]: b.put(f"{BL}{t[0]} must ___ {t[1]}.\n({t[4]})",'be',[t[3]],f"{c(t)} → {rc}",HB)
for i,t in enumerate(V[2:4]+V[11:13]): b.put(f"{BL}Must {low(t[0])} ___ {t[2]}?\n({t[4]})",t[1],[F[t[1]][i%2]],f"{q(t)} → {rq}",HR)
for t in V[4:6]: b.put(f"{BL}{t[0]} ___ {t[1]} {t[2]}.\n({t[5]})",'must not',['not must'],f"{x(t)} → {rx}",HN)
for t in (V[13],V[15]): b.put(f"{BL}{t[0]} ___ {t[1]} {t[2]}.\n({t[5]})",'must not',['must'],f"{x(t)} → must not ⇒ ~하면 안 된다",HK)
for t in (V[14],V[9],V[8]): b.put(f"{BL}___ {low(t[0])} {t[1]} {t[2]}?\n({t[4]})",'Must',['Be' if t[0]=='We' else 'Is'],f"{q(t)} → {rq}",HF)
MQ='다음 문장에서 must 의 뜻은?\n'
def mean(s,k,a,wr): b.put(f"{MQ}{s}\n({k})",a,wr,{'확신':'must + be ⓥ + ⓒ : ~임에 틀림없다 ⇒ 확신','의무':'~해야 한다 / ~하면 안 된다 ⇒ 의무'}[a],HK)
mean(c(C[0]),C[0][4],'확신',['의무']); mean(v(V[1]),V[1][3],'의무',['확신']); mean(c(C[5]),C[5][4],'확신',['의무']); mean(x(V[5]),V[5][5],'의무',['확신'])
b.ox('must + be ⓥ + ⓒ 의 평서문은 확신 (~임에 틀림없다) 을 나타내요.',True,'ⓢ + must + be ⓥ + ⓒ ⇒ 확신')
b.ox('must + 일반 ⓥ 는 의무 (~해야 한다) 를 나타내요.',True,'ⓢ + must + ⓥ(원형) ⇒ 의무')
b.ox('must + not + be ⓥ + ⓒ 는 의무 (~하면 안 된다) 를 나타내요.',True,'ⓢ + must + not + be ⓥ + ⓒ(ⓐ) ⇒ 의무')
b.ox('must 뒤의 ⓥ 는 ⓢ 에 따라 s 를 붙여요.',False,'must 는 m.v ⇒ 뒤의 ⓥ 는 항상 원형')
b.ox("'He must is a student.' 는 맞는 문장이에요.",False,'must 뒤는 원형 be → He must be a student.')
b.ox("'She must not be dirty.' 는 맞는 문장이에요.",True,'ⓢ + must + not + be ⓥ + ⓒ(ⓐ)')
b.ox("'They not must push a button.' 은 맞는 문장이에요.",False,'not 은 must 뒤 → They must not push a button.')
b.ox("'Must Jane study English?' 는 맞는 문장이에요.",True,'Must + ⓢ + ⓥ(원형) + ?')
# ---------- 3지 35
for t in V[6:10]+V[14:16]: b.put(f"{BL}{t[0]} ___ {t[1]} {t[2]}.\n({t[5]})",'must not',['not must',f"{do(t[0])}n't must"],f"{x(t)} → {rx}",HN)
for t in N[:5]: b.put(f"{BL}{t[0]} ___ {t[1]}.\n({t[3]})",'must not be',['not must be',f'must not {t[2]}'],f"{n(t)} → {rn}",HN)
for t in V[3:5]+V[7:8]+V[9:10]+V[12:14]: s=low(t[0]); b.put(f"{BL}___ {t[2]}?\n({t[4]})",f"Must {s} {t[1]}",[f"Must {s} {F[t[1]][0]}",f"{do(t[0]).capitalize()} {s} must {t[1]}"],f"{q(t)} → {rq}",HF)
for t in V[2:4]+V[11:15]: b.put(f"{BL}{t[0]} must ___ {t[2]}.\n({t[3]})",t[1],list(F[t[1]]),f"{v(t)} → {rv}",HR)
for t in C[6:10]: b.put(f"{BL}{t[0]} must ___ {t[1]}.\n({t[4]})",'be',[t[3],'being'],f"{c(t)} → {rc}",HB)
for s,k,a in [(c(C[2]),C[2][4],'확신'),(v(V[0]),V[0][3],'의무'),(n(N[0]),N[0][3],'의무'),(q(V[2]),V[2][4],'의무'),(c(C[9]),C[9][4],'확신')]: mean(s,k,a,[y for y in ('확신','의무','능력') if y!=a])
b.put('must + be ⓥ + ⓒ (평서) 를 우리말로 하면?','~임에 틀림없다',['~할 수 있다','~이곤 했다'],'must + be ⓥ + ⓒ ⇒ 확신 (~임에 틀림없다)',HK)
b.put('must 뒤에 오는 일반 ⓥ 의 모양은?','원형',['ⓥ-ing','to + ⓥ'],'m.v + ⓥ(원형)',HR)
b.put('must 부정문에서 not 의 자리는?','must 바로 뒤',['must 바로 앞','문장 맨 앞'],'ⓢ + must + not + ⓥ(원형)',HN)
# ---------- 4지 25 (+5지)
def wc(t): return [f"{t[0]} must {t[3]} {t[1]}.",f"{t[0]} must {t[1]}.",f"{t[0]} must to be {t[1]}.",f"{t[0]} be must {t[1]}."]
def wn(t): return [f"{t[0]} not must be {t[1]}.",f"{t[0]} must not {t[2]} {t[1]}.",f"{t[0]} must not {t[1]}.",f"{t[0]} {do(t[0])}n't must be {t[1]}."]
def wv(t): return [f"{t[0]} must {F[t[1]][0]} {t[2]}.",f"{t[0]} must to {t[1]} {t[2]}.",f"{t[0]} must {F[t[1]][1]} {t[2]}.",f"{t[0]} {t[1]} must {t[2]}."]
def wq(t): s=low(t[0]); return [f"Must {s} {F[t[1]][0]} {t[2]}?",f"{do(t[0]).capitalize()} {s} must {t[1]} {t[2]}?",f"Must {s} to {t[1]} {t[2]}?",f"Must {t[1]} {s} {t[2]}?"]
def wx(t): return [f"{t[0]} not must {t[1]} {t[2]}.",f"{t[0]} must not {F[t[1]][0]} {t[2]}.",f"{t[0]} must not to {t[1]} {t[2]}.",f"{t[0]} {do(t[0])}n't must {t[1]} {t[2]}."]
rot=lambda L,i:[L[(i+j)%4] for j in range(3)]
i=0
for T,f,w,k,r in [(C[:1]+C[2:4]+C[7:8]+C[8:9],c,wc,4,rc),(N[1:3]+N[4:6],n,wn,3,rn),(V[0:1]+V[1:2]+V[7:8]+V[10:11]+V[12:13],v,wv,3,rv),(V[2:3]+V[3:4]+V[8:9]+V[14:15]+V[15:16],q,wq,4,rq),(V[4:6]+V[9:10]+V[11:12]+V[13:14]+V[6:7],x,wx,5,rx)]:
    for t in T: b.put(f"{KO}({t[k]})",f(t),rot(w(t),i),f"{f(t)} → {r}",HK); i+=1
# ---------- 5지 25
FX={"He must is smart.":"must be smart","Jane must studies English.":"must study","Must he to break a car?":"Must he break","They not must push a button.":"must not push","Syd must not rude.":"must not be rude","Does Mina must clean the room?":"Must Mina clean","The girl must taking the bus.":"must take","You must not are late.":"must not be late","Tom must to help his mom.":"must help","We don't must wear a cap.":"must not wear"}
CNT=[(["He must be a student.","Jane must studies English.","Must he break a car?","They not must push a button.","She must not be dirty."],3),(["He must is smart.","Must he to break a car?","Syd must not rude.","The girl must taking the bus.","I must keep the rule."],1),(["Syd must raise a dog.","Must Jane study English?","The man must not touch a tiger.","You must not are late.","Jack must be sick."],4),(["Does Mina must clean the room?","Syd must be a teacher.","Tom must to help his mom.","They must be tired.","We don't must wear a cap."],2)]
for K,k in CNT:
    assert sum(y not in FX for y in K)==k
    b.put('다음 중 맞는 문장은 모두 몇 개일까요?\n'+'\n'.join('· '+y for y in K),f'{k}개',[f'{m}개' for m in range(1,6) if m!=k],'틀린 문장: '+' / '.join(f"{y} → {FX[y]}" for y in K if y in FX),'한 문장씩 모양을 확인해요')
PQ='(A), (B) 에 알맞은 말끼리 짝지은 것은?\n'
b.put(PQ+"Syd must (A) a teacher.\nSyd must (B) a dog.",'be - raise',['is - raise','be - raises','is - raises','being - raising'],'must + be ⓥ + ⓒ / must + ⓥ(원형)',HR)
b.put(PQ+"Must he (A) a car?\nHe must not (B) a car.",'break - break',['breaks - break','break - breaks','to break - break','breaking - breaking'],'must 뒤 ⓥ 는 원형',HR)
b.put('must 의 뜻끼리 짝지은 것은?\n(A) The man must be rich.\n(B) The man must keep the rule.','확신 - 의무',['의무 - 확신','확신 - 확신','의무 - 의무','능력 - 의무'],'must + be ⓥ + ⓒ ⇒ 확신 / must + ⓥ(원형) ⇒ 의무','be ⓥ 인지 일반 ⓥ 인지 보아요')
b.put(f"{KO}({C[10][4]})",c(C[10]),wc(C[10]),f"{c(C[10])} → {rc}",HK)
b.put(f"{KO}({N[3][3]})",n(N[3]),wn(N[3]),f"{n(N[3])} → {rn}",HK)
b.put(f"{KO}({V[13][3]})",v(V[13]),wv(V[13]),f"{v(V[13])} → {rv}",HK)
b.put(f"{KO}({V[10][4]})",q(V[10]),wq(V[10]),f"{q(V[10])} → {rq}",HK)
b.put(f"{KO}({V[12][5]})",x(V[12]),wx(V[12]),f"{x(V[12])} → {rx}",HK)
R=[c(C[0]),v(V[1]),q(V[3]),x(V[4]),n(N[1]),c(C[6]),v(V[8]),q(V[11]),x(V[5]),c(C[3]),n(N[5]),v(V[15]),q(V[14]),x(V[7]),c(C[11]),v(V[9]),n(N[6]),q(V[6]),x(V[0]),c(C[7]),v(V[4])]
bads=[("The boys must are hungry.",c(C[8]),rc),("Ben must reads the book.",v(V[13]),rv),("Must my dad fixes the car?",q(V[12]),rq),("Jack not must be lazy.",n(N[4]),rn),("She must not drives a truck.",x(V[9]),rx),("You must to finish the work.",v(V[10]),rv),("Do you must wash the dishes?","Must you wash the dishes?",rq),("My uncle must a cook.",c(C[10]),rc)]
for i,(w,r,why) in enumerate(bads):
    pool=[y for y in R if y!=r]; b.put('다음 중 틀린 문장은?',w,[pool[(i*5+j*3)%len(pool)] for j in range(4)],f"{w} → {r}  ({why})",'모양이 틀린 문장을 찾아요')
W=[y for t in C[:3] for y in wc(t)]+[y for t in V[6:9] for y in wv(t)]+[y for t in V[2:5] for y in wq(t)]+[y for t in V[9:12] for y in wx(t)]+[y for t in N[:2] for y in wn(t)]
for i,(g,why) in enumerate([(c(C[4]),rc),(v(V[7]),rv),(q(V[13]),rq),(x(V[14]),rx),(n(N[7]),rn)]): b.put('다음 중 맞는 문장은?',g,[W[(i*7+j*13)%len(W)] for j in range(4)],f"{g} → {why}",'모양이 맞는 문장을 찾아요')
# ---------- 서술형 25
M=lambda *a:list(dict.fromkeys([z for s in a for z in ([s,s.replace('must not',"mustn't")] if 'must not' in s else [s])]))
b.w("Syd must ( ) a dog.\n(Syd는 개를 키워야 한다.)\n( ) 안에 알맞은 말을 쓰세요. [ raises ]",['raise'],f"{v(V[0])} → {rv}")
b.w("He must ( ) a student.\n(그는 학생임에 틀림없다.)\n( ) 안에 알맞은 말을 쓰세요. [ is ]",['be'],f"{c(C[0])} → {rc}")
b.w("( ) Jane study English?\n(제인은 영어를 공부해야 하니?)\n( ) 안에 알맞은 m.v 를 쓰세요. [ must / used to ]",['Must'],f"{q(V[3])} → {rq}")
b.w("They must ( ) push a button.\n(그들은 버튼을 누르면 안 된다.)\n( ) 안에 알맞은 말을 쓰세요.",['not'],f"{x(V[4])} → {rx}")
b.w("Syd must ( ) rude.\n(Syd는 무례하면 안 된다.)\n( ) 안에 알맞은 두 단어를 쓰세요.",['not be'],f"{n(N[0])} → {rn}")
b.w("Must the girl ( ) the bus?\n(그 소녀는 그 버스를 타야 하니?)\n( ) 안에 알맞은 말을 쓰세요. [ takes ]",['take'],f"{q(V[14])} → {rq}")
for w,a,why in [("Jack must washes the dishes.",[v(V[7]),"Jack washes the dishes."],rv),("I must to keep the rule.",[v(V[1]),"I have to keep the rule."],rv),("The man must is rich.",[c(C[6]),"The man is rich."],rc),("They must tired.",[c(C[5]),"They are tired."],rc),("Must she drives a truck?",[q(V[9]),"Does she drive a truck?","Does she have to drive a truck?"],rq),("Do they must close the door?",["Must they close the door?","Do they have to close the door?"],rq),("Must he to break a car?",[q(V[2]),"Does he have to break a car?"],rq),("Mina not must clean the room.",M(x(V[6])),rx),("The man must not touches a tiger.",M(x(V[5])),rx),("She must not is dirty.",M(n(N[1])),rn),("We must not angry.",M(n(N[5])),rn)]: b.w(w,a,f"{w} → {a[0]}  ({why})")
b.w("다음 문장을 의문문으로 바꿔 쓰세요. ( )\nBen must read the book.",[q(V[13])],f"{q(V[13])} → {rq}")
b.w("다음 문장을 의문문으로 바꿔 쓰세요. ( )\nMy dad must fix the car.",[q(V[12]),"Must your dad fix the car?"],f"{q(V[12])} → {rq}")
b.w("다음 문장을 부정문으로 바꿔 쓰세요. ( )\nThe boys must close the door.",M(x(V[11])),f"{x(V[11])} → {rx}")
b.w("다음 문장을 부정문으로 바꿔 쓰세요. ( )\nTom must help his mom.",M(x(V[15])),f"{x(V[15])} → {rx}")
for k,ws,a,why in [("Syd는 선생님임에 틀림없다.","a teacher / be / Syd / must",[c(C[2])],rc),("너는 늦으면 안 된다.","not / late / you / must / be",M(n(N[2])),rn),("우리는 모자를 써야 한다.","wear / must / a cap / we",[v(V[8])],rv),("그들은 버튼을 눌러야 하니?","push / they / a button / must",[q(V[4])],rq)]: b.w(f"다음 우리말에 맞게 영어 문장으로 쓰세요. ( )\n({k})\n[ {ws} ]",a,f"{a[0]} → {why}")
print(Counter('w' if y.get('w') else len(y['o']) for y in b.L)); b.out('/home/claude/g1231/q/items')
