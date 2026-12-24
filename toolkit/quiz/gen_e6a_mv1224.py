# 초6A 12/24 <m.v> may / will / be going to — 145문항
import json,random
src=open('/home/claude/bank145/gen.py').read(); exec(src[:src.index("G='/home/claude/eoeun-e6b/a/'")])
b=B([],1224); C1=lambda x:x[0].upper()+x[1:]
low=lambda s:s if s in('I','Syd','Jack','Mina','Ben','Tom') else s[0].lower()+s[1:]
BL='빈칸에 알맞은 것은?\n'; KO='우리말에 알맞은 영어 문장은?\n'
HR='m.v 뒤의 ⓥ는 원형이에요'; HB='ⓢ에 맞는 be ⓥ를 골라요'; HT='be going to + ⓥ(원형)'; HK='우리말 뜻을 보아요'; HF='모양을 떠올려요'
F={k:(s,g) for k,s,g in [x.split(',') for x in 'open,opens,opening|use,uses,using|enter,enters,entering|sit,sits,sitting|eat,eats,eating|watch,watches,watching|take,takes,taking|study,studies,studying|set,sets,setting|teach,teaches,teaching|cook,cooks,cooking|like,likes,liking|know,knows,knowing|buy,buys,buying|help,helps,helping|attend,attends,attending|touch,touches,touching|clean,cleans,cleaning|drive,drives,driving|read,reads,reading|call,calls,calling|fix,fixes,fixing|meet,meets,meeting|make,makes,making|visit,visits,visiting|carry,carries,carrying|wash,washes,washing|close,closes,closing|drink,drinks,drinking|play,plays,playing'.split('|')]}
# 허가: ⓥ, 나머지, 평서, 부정
PY=[("open","the door","너는 그 문을 열어도 된다.","너는 그 문을 열면 안 된다."),("enter","the house","너는 그 집에 들어가도 된다.","너는 그 집에 들어가면 안 된다."),("use","my computer","너는 내 컴퓨터를 써도 된다.","너는 내 컴퓨터를 쓰면 안 된다."),("eat","the cake","너는 그 케이크를 먹어도 된다.","너는 그 케이크를 먹으면 안 된다."),("take","this bag","너는 이 가방을 가져가도 된다.","너는 이 가방을 가져가면 안 된다."),("play","games","너는 게임을 해도 된다.","너는 게임을 하면 안 된다.")]
PI=[("use","this card","제가 이 카드를 사용해도 되나요?"),("open","the window","제가 그 창문을 열어도 되나요?"),("sit","here","제가 여기에 앉아도 되나요?"),("read","this book","제가 이 책을 읽어도 되나요?"),("drink","this water","제가 이 물을 마셔도 되나요?"),("watch","TV","제가 TV를 봐도 되나요?")]
# 추측: ⓢ, ⓥ, 나머지, 평서, 부정
G=[("He","study","science hard","그는 아마도 과학을 열심히 공부할 것이다.","그는 아마도 과학을 열심히 공부하지 않을 것이다."),("Jack","set","the table","잭은 아마도 상을 차릴 것이다.","잭은 아마도 상을 차리지 않을 것이다."),("Syd","teach","his daughter","Syd는 아마도 그의 딸을 가르칠 것이다.","Syd는 아마도 그의 딸을 가르치지 않을 것이다."),("Her mom","cook","food well","그녀의 엄마는 아마도 음식을 잘 요리할 것이다.","그녀의 엄마는 아마도 음식을 잘 요리하지 않을 것이다."),
("Mina","like","the movie","미나는 아마도 그 영화를 좋아할 것이다.","미나는 아마도 그 영화를 좋아하지 않을 것이다."),("The girl","know","the answer","그 소녀는 아마도 그 답을 알 것이다.","그 소녀는 아마도 그 답을 모를 것이다."),("My dad","buy","a car","나의 아빠는 아마도 차를 살 것이다.","나의 아빠는 아마도 차를 사지 않을 것이다."),("Ben","play","soccer","벤은 아마도 축구를 할 것이다.","벤은 아마도 축구를 하지 않을 것이다.")]
# will: ⓢ, ⓥ, 나머지, 평서, 의문, 부정
L=[("Syd","help","her friend","Syd는 그녀의 친구를 도울 것이다.","Syd는 그녀의 친구를 도울 거니?","Syd는 그녀의 친구를 돕지 않을 것이다."),("You","attend","the class","너는 그 수업에 참석할 것이다.","너는 그 수업에 참석할 거니?","너는 그 수업에 참석하지 않을 것이다."),("He","touch","a cat","그는 고양이를 만질 것이다.","그는 고양이를 만질 거니?","그는 고양이를 만지지 않을 것이다."),("Jack","clean","the room","잭은 그 방을 청소할 것이다.","잭은 그 방을 청소할 거니?","잭은 그 방을 청소하지 않을 것이다."),
("She","drive","a truck","그녀는 트럭을 운전할 것이다.","그녀는 트럭을 운전할 거니?","그녀는 트럭을 운전하지 않을 것이다."),("They","watch","TV","그들은 TV를 볼 것이다.","그들은 TV를 볼 거니?","그들은 TV를 보지 않을 것이다."),("Mina","call","him","미나는 그에게 전화할 것이다.","미나는 그에게 전화할 거니?","미나는 그에게 전화하지 않을 것이다."),("The boy","close","the window","그 소년은 그 창문을 닫을 것이다.","그 소년은 그 창문을 닫을 거니?","그 소년은 그 창문을 닫지 않을 것이다.")]
# be going to: ⓢ, be, ⓥ, 나머지, 평서, 의문, 부정
E=[("I","am","fix","a truck","나는 트럭을 고칠 것이다.",None,"나는 트럭을 고치지 않을 것이다."),("You","are","meet","her","너는 그녀를 만날 것이다.","너는 그녀를 만날 거니?","너는 그녀를 만나지 않을 것이다."),("She","is","sit","here","그녀는 여기에 앉을 것이다.","그녀는 여기에 앉을 거니?","그녀는 여기에 앉지 않을 것이다."),("They","are","visit","the park","그들은 그 공원을 방문할 것이다.","그들은 그 공원을 방문할 거니?","그들은 그 공원을 방문하지 않을 것이다."),("Jack","is","make","a cake","잭은 케이크를 만들 것이다.","잭은 케이크를 만들 거니?","잭은 케이크를 만들지 않을 것이다."),
("We","are","carry","the boxes","우리는 그 상자들을 나를 것이다.",None,"우리는 그 상자들을 나르지 않을 것이다."),("My mom","is","buy","a bag","나의 엄마는 가방을 살 것이다.",None,"나의 엄마는 가방을 사지 않을 것이다."),("The boys","are","wash","the car","그 소년들은 그 차를 씻을 것이다.","그 소년들은 그 차를 씻을 거니?","그 소년들은 그 차를 씻지 않을 것이다."),("I","am","read","a book","나는 책을 읽을 것이다.",None,"나는 책을 읽지 않을 것이다."),("Mina","is","study","English","미나는 영어를 공부할 것이다.","미나는 영어를 공부할 거니?","미나는 영어를 공부하지 않을 것이다."),
("My friends","are","play","soccer","나의 친구들은 축구를 할 것이다.",None,"나의 친구들은 축구를 하지 않을 것이다."),("He","is","clean","the house","그는 그 집을 청소할 것이다.","그는 그 집을 청소할 거니?","그는 그 집을 청소하지 않을 것이다.")]
WH={'am':'I ⇒ am','are':'You, We, They, 복수 ⓝs ⇒ are','is':'He, She, 단수 ⇒ is'}; X={'am':'is','are':'is','is':'are'}; OP={'am':['are','is'],'are':['am','is'],'is':['am','are']}
m=lambda t,w:f"{t[0]} {w} {t[1]} {t[2]}."; Y=lambda v,n=0:f"You may {'not ' if n else ''}{v[0]} {v[1]}."; Q=lambda v:f"May I {v[0]} {v[1]}?"
wq_=lambda t:f"Will {low(t[0])} {t[1]} {t[2]}?"
e=lambda t:f"{t[0]} {t[1]} going to {t[2]} {t[3]}."; en=lambda t:f"{t[0]} {t[1]} not going to {t[2]} {t[3]}."; eq=lambda t:f"{C1(t[1])} {low(t[0])} going to {t[2]} {t[3]}?"
rm='ⓢ + may + ⓥ(원형)'; rmn='ⓢ + may + not + ⓥ(원형)'; rmq='May + I + ⓥ(원형) + ?'; rw='ⓢ + will + ⓥ(원형)'; rwn='ⓢ + will + not (= won\'t) + ⓥ(원형)'; rwq='Will + ⓢ + ⓥ(원형) + ?'; re_='ⓢ + be ⓥ + going + to + ⓥ(원형)'; ren='ⓢ + be ⓥ + not + going + to + ⓥ(원형)'; req='Be ⓥ + ⓢ + going + to + ⓥ(원형) + ?'
# 2지 35
for i,t in enumerate(G): b.put(f"{BL}{t[0]} may ___ {t[2]}.\n({t[3]})",t[1],[F[t[1]][i%2]],f"{m(t,'may')} → {rm}",HR)
for v in PI[:4]: b.put(f"{BL}___ I {v[0]} {v[1]}?\n({v[2]})",'May',['Am'],f"{Q(v)} → 허가 의문: {rmq}",HF)
for i,t in enumerate(L[:7]): b.put(f"{BL}{t[0]} will ___ {t[2]}.\n({t[3]})",t[1],[F[t[1]][(i+1)%2]],f"{m(t,'will')} → {rw}",HR)
for t in E[:7]: b.put(f"{BL}{t[0]} ___ going to {t[2]} {t[3]}.\n({t[4]})",t[1],[X[t[1]]],f"{e(t)} → {WH[t[1]]}",HB)
b.ox('may 는 허가와 추측을 나타내요.',True,'may ⇒ 허가 / 추측 (아마도)')
b.ox('will 은 no plan (즉흥적) 미래를 나타내요.',True,'will ⇒ no plan (즉흥적) (의지 ↑)')
b.ox('be going to 는 no plan (즉흥적) 미래를 나타내요.',False,'be going to ⇒ planned (계획적)')
b.ox("will not 을 줄이면 won't 예요.",True,"will not ⇒ won't")
b.ox("'He may studies science hard.' 는 맞는 문장이에요.",False,'may 뒤 ⓥ 는 원형 → He may study science hard.')
b.ox("'She is going to sits here.' 는 맞는 문장이에요.",False,'be going to 뒤 ⓥ 는 원형 → She is going to sit here.')
b.ox('be going to 의 be ⓥ 는 am / are / is 를 ⓢ 에 맞춰 써요.',True,'be ⓥ ⇒ am / are / is')
b.ox("'You not may enter the house.' 는 맞는 문장이에요.",False,'not 은 may 뒤 → You may not enter the house.')
b.ox("is not 을 줄이면 isn't 예요.",True,"is not ⇒ isn't · are not ⇒ aren't")
# 3지 35
for t in G[:6]: b.put(f"{BL}{t[0]} ___ {t[1]} {t[2]}.\n({t[4]})",'may not',['not may',"doesn't may"],f"{m(t,'may not')} → {rmn}",HF)
for t in L[:5]: b.put(f"{BL}{t[0]} ___ {t[1]} {t[2]}.\n({t[5]})","won't",['not will',"isn't"] if t[0]!='You' else ['not will',"aren't"],f"{m(t,chr(119)+'on'+chr(39)+'t')} → {rwn}",HF)
for t in E[4:11]: b.put(f"{BL}{t[0]} ___ going to {t[2]} {t[3]}.\n({t[4]})",t[1],OP[t[1]],f"{e(t)} → {WH[t[1]]}",HB)
for t in E[:5]: b.put(f"{BL}{t[0]} {t[1]} not going ___ {t[3]}.\n({t[6]})",'to '+t[2],['to '+F[t[2]][0],'to '+F[t[2]][1]],f"{en(t)} → {ren}",HT)
for s,k,a in [("You may open the door.","너는 그 문을 열어도 된다.",'허가'),("He may study science hard.","그는 아마도 과학을 열심히 공부할 것이다.",'추측'),("May I use this card?","제가 이 카드를 사용해도 되나요?",'허가'),("Jack may set the table.","잭은 아마도 상을 차릴 것이다.",'추측'),("You may not enter the house.","너는 그 집에 들어가면 안 된다.",'허가'),("Syd may not teach his daughter.","Syd는 아마도 그의 딸을 가르치지 않을 것이다.",'추측')]:
    b.put(f"다음 문장에서 may 의 뜻은?\n{s}\n({k})",a,[x for x in ('허가','추측','능력') if x!=a],{'허가':'~해도 된다 / 되나요? / 하면 안 된다 ⇒ 허가','추측':'아마도 ~ ⇒ 추측'}[a],HK)
b.put('planned (계획적) 미래를 나타내는 것은?','be going to',['will','may'],'be going to ⇒ planned (계획적)',HF)
b.put('no plan (즉흥적) 미래를 나타내는 것은?','will',['be going to','may'],'will ⇒ no plan (즉흥적) (의지 ↑)',HF)
b.put("추측의 may 를 우리말로 하면?",'아마도',['반드시','항상'],'may (추측) ⇒ 아마도',HF)
b.put('are not 을 줄인 것은?',"aren't",["isn't","won't"],"are not ⇒ aren't",HF)
b.put('줄여 쓰지 않고 그대로 쓰는 것은?','am not',['is not','will not'],"am not ⇒ am not · is not ⇒ isn't · will not ⇒ won't",HF)
b.put('may, will 뒤에 오는 ⓥ 의 모양은?','원형',['ⓥ-ing','to + ⓥ'],'m.v + ⓥ(원형)',HR)
# 4지 25
def wm(S_,v,o,w): return [f"{S_} {w} {F[v][0]} {o}.",f"{S_} {w} to {v} {o}.",f"{S_} {w} {F[v][1]} {o}.",f"{S_} {'are' if S_ in('You','They') else 'is'} {w} {v} {o}."]
def wn(S_,v,o,w): return [f"{S_} not {w} {v} {o}.",f"{S_} {w} not to {v} {o}.",f"{S_} {w} not {F[v][0]} {o}.",f"{S_} {'do' if S_ in('You','They') else 'does'} not {w} {v} {o}."]
def wqq(S_,v,o,w): return [f"{w} {S_} {F[v][1]} {o}?",f"{w} {S_} to {v} {o}?",f"{w} {v} {S_} {o}?",f"{'Do' if S_ in('you','they','I') else 'Does'} {S_} {w.lower()} {v} {o}?"]
def we(t): return [f"{t[0]} {t[1]} going {t[2]} {t[3]}.",f"{t[0]} {X[t[1]]} going to {t[2]} {t[3]}.",f"{t[0]} {t[1]} going to {F[t[2]][1]} {t[3]}.",f"{t[0]} going to {t[2]} {t[3]}."]
def weq(t): return [f"{C1(t[1])} {low(t[0])} going {t[2]} {t[3]}?",f"{C1(X[t[1]])} {low(t[0])} going to {t[2]} {t[3]}?",f"{'Do' if t[1]=='are' else 'Does'} {low(t[0])} going to {t[2]} {t[3]}?",f"{C1(t[1])} going {low(t[0])} to {t[2]} {t[3]}?"]
def wen(t): return [f"{t[0]} not {t[1]} going to {t[2]} {t[3]}.",f"{t[0]} {t[1]} not going {t[2]} {t[3]}.",f"{t[0]} {t[1]} not going to {F[t[2]][1]} {t[3]}.",f"{t[0]} {X[t[1]]} not going to {t[2]} {t[3]}."]
for v in PY[:2]: b.put(f"{KO}({v[2]})",Y(v),wm('You',v[0],v[1],'may')[:3],f"{Y(v)} → 허가 평서: You + may + ⓥ(원형)",HK)
for v in PY[2:4]: b.put(f"{KO}({v[3]})",Y(v,1),wn('You',v[0],v[1],'may')[:3],f"{Y(v,1)} → 허가 부정: You + may + not + ⓥ(원형)",HK)
for v in PI[1:4]: b.put(f"{KO}({v[2]})",Q(v),wqq('I',v[0],v[1],'May')[:3],f"{Q(v)} → 허가 의문: {rmq}",HK)
for t in (G[0],G[1],G[4]): b.put(f"{KO}({t[3]})",m(t,'may'),wm(t[0],t[1],t[2],'may')[:3],f"{m(t,'may')} → 추측 평서: {rm}",HK)
for t in (G[2],G[3]): b.put(f"{KO}({t[4]})",m(t,'may not'),wn(t[0],t[1],t[2],'may')[:3],f"{m(t,'may not')} → 추측 부정: {rmn}",HK)
for t in (L[0],L[3]): b.put(f"{KO}({t[3]})",m(t,'will'),wm(t[0],t[1],t[2],'will')[:3],f"{m(t,'will')} → {rw}",HK)
for t in (L[1],L[4],L[5]): b.put(f"{KO}({t[4]})",wq_(t),wqq(low(t[0]),t[1],t[2],'Will')[:3],f"{wq_(t)} → {rwq}",HK)
for t in (L[2],L[6]): b.put(f"{KO}({t[5]})",m(t,"won't"),wn(t[0],t[1],t[2],'will')[:3],f"{m(t,chr(119)+'on'+chr(39)+'t')} → {rwn}",HK)
for t in (E[0],E[3]): b.put(f"{KO}({t[4]})",e(t),we(t)[:3],f"{e(t)} → {re_}",HK)
for t in (E[1],E[4]): b.put(f"{KO}({t[5]})",eq(t),weq(t)[:3],f"{eq(t)} → {req}",HK)
for t in (E[2],E[5]): b.put(f"{KO}({t[6]})",en(t),wen(t)[:3],f"{en(t)} → {ren}",HK)
# 5지 25
FX={"He may studies science hard.":"may study","I am going fix a truck.":"going to fix","You not may enter the house.":"may not enter","Will you to attend the class?":"Will you attend","She are going to sit here.":"She is","Jack will cleans the room.":"will clean","Does he going to clean the house?":"Is he going to","May I using this card?":"May I use","They going to visit the park.":"are going to","Mina will not calls him.":"will not call","We are going to carrying the boxes.":"going to carry"}
CNT=[(["You may open the door.","He may studies science hard.","Will you attend the class?","I am going fix a truck.","She isn't going to sit here."],3),(["You not may enter the house.","Will you to attend the class?","Her mom may not cook food well.","She are going to sit here.","Jack will cleans the room."],1),(["May I use this card?","He won't touch a cat.","Are you going to meet her?","Does he going to clean the house?","Jack may set the table."],4),(["May I using this card?","They going to visit the park.","Syd will help her friend.","Mina will not calls him.","I am not going to read a book."],2)]
for K,k in CNT:
    assert sum(x not in FX for x in K)==k
    b.put('다음 중 맞는 문장은 모두 몇 개일까요?\n'+'\n'.join('· '+x for x in K),f'{k}개',[f'{n}개' for n in range(1,6) if n!=k],'틀린 문장: '+' / '.join(f"{x} → {FX[x]}" for x in K if x in FX),'한 문장씩 모양을 확인해요')
PQ='(A), (B) 에 알맞은 말끼리 짝지은 것은?\n'
b.put(PQ+"He will (A) a cat.\nHe is going (B) a cat.",'touch - to touch',['touches - to touch','touch - touch','to touch - to touch','touching - touching'],'will + ⓥ(원형) / be going to + ⓥ(원형)','will 과 be going to 뒤를 비교해요')
b.put(PQ+"I (A) going to fix a truck.\nThe boys (B) going to wash the car.",'am - are',['is - are','am - is','are - is','are - am'],'I ⇒ am / The boys (복수) ⇒ are',HB)
b.put(PQ+"May I (A) here?\nShe may not (B) here.",'sit - sit',['sit - sits','to sit - sit','sits - sits','sitting - sit'],'may 뒤 ⓥ 는 원형',HR)
for t in (E[6],E[7]): b.put(f"{KO}({t[4]})",e(t),we(t),f"{e(t)} → {re_}",HK)
b.put(f"{KO}({E[9][6]})",en(E[9]),wen(E[9]),f"{en(E[9])} → {ren}",HK)
b.put(f"{KO}({L[7][5]})",m(L[7],"will not"),wn(*L[7][:3],'will'),f"{m(L[7],'will not')} → {rwn}",HK)
b.put(f"{KO}({G[6][4]})",m(G[6],"may not"),wn(*G[6][:3],'may'),f"{m(G[6],'may not')} → 추측 부정: {rmn}",HK)
R=[Y(PY[0]),Q(PI[0]),Y(PY[1],1),m(G[0],'may'),m(G[2],'may not'),m(L[0],'will'),wq_(L[1]),m(L[2],"won't"),e(E[0]),eq(E[1]),en(E[2]),e(E[3]),m(G[1],'may'),wq_(L[4]),m(L[3],'will not'),eq(E[4]),e(E[7]),m(G[3],'may not'),Q(PI[2]),m(L[6],'will'),en(E[8]),e(E[11])]
bads=[("Mina may likes the movie.",m(G[4],'may'),rm),("Jack will to clean the room.",m(L[3],'will'),rw),("Will she drives a truck?",wq_(L[4]),rwq),("They is going to visit the park.",e(E[3]),WH['are']),("My mom is going buy a bag.",e(E[6]),re_),("Ben not may play soccer.",m(G[7],'may not'),rmn),("Does Jack going to make a cake?",eq(E[4]),req),("May I to open the window?",Q(PI[1]),rmq)]
for i,(w,r,why) in enumerate(bads):
    pool=[x for x in R if x!=r]; b.put('다음 중 틀린 문장은?',w,[pool[(i*5+j*3)%len(pool)] for j in range(4)],f"{w} → {r}  ({why})",'모양이 틀린 문장을 찾아요')
W=[x for t in G[:3] for x in wm(*t[:3],'may')[:3]]+[x for t in L[3:6] for x in wn(*t[:3],'will')[:3]]+[x for t in E[:5] for x in we(t)]
goods=[(Q(PI[4]),'허가 의문: '+rmq),(m(L[7],"won't"),rwn),(eq(E[9]),req),(m(G[5],'may not'),'추측 부정: '+rmn),(en(E[10]),ren)]
for i,(g,why) in enumerate(goods): b.put('다음 중 맞는 문장은?',g,[W[(i*7+j*10+j)%len(W)] for j in range(4)],f"{g} → {why}",'모양이 맞는 문장을 찾아요')
# 서술형 25
def var(*ss):
    o=list(ss)
    for x,y in [("will not","won't"),("won't","will not"),("is not","isn't"),("are not","aren't"),("I am","I'm"),("He is","He's"),("She is","She's"),("They are","They're"),("You are","You're"),("We are","We're"),("He will","He'll"),("She will","She'll"),("They will","They'll"),("You will","You'll")]:
        for s in list(o):
            if x in s and (r:=s.replace(x,y,1)) not in o: o.append(r)
    return o
b.w("He may ( ) science hard.\n(그는 아마도 과학을 열심히 공부할 것이다.)\n( ) 안에 알맞은 말을 쓰세요. [ studies ]",['study'],'He may study science hard. → '+rm)
b.w("( ) I use this card?\n(제가 이 카드를 사용해도 되나요?)\n( ) 안에 알맞은 m.v 를 쓰세요. [ may / will ]",['May'],'May I use this card? → 허가 의문: '+rmq)
b.w("He will not touch a cat.\n( ) 안에 will not 을 줄여 쓰세요.",["won't"],"will not ⇒ won't")
for t in (E[0],E[7],E[6]): b.w(f"{t[0]} ( ) going to {t[2]} {t[3]}.\n({t[4]})\n( ) 안에 알맞은 be ⓥ 를 쓰세요. [ am / are / is ]",[t[1]],f"{e(t)} → {WH[t[1]]}")
b.w("She is not going ( ) here.\n(그녀는 여기에 앉지 않을 것이다.)\n( ) 안에 알맞은 말을 쓰세요. [ sit ]",['to sit'],'She is not going to sit here. → '+ren)
fix=[("Jack may sets the table.",["Jack may set the table.","Jack sets the table."],rm),("You may to eat the cake.",["You may eat the cake."],'허가 평서: You + may + ⓥ(원형)'),("Syd not may teach his daughter.",["Syd may not teach his daughter."],rmn),("May I reading this book?",["May I read this book?"],rmq),
("Mina will calls him.",var("Mina will call him.")+["Mina calls him."],rw),("Will they to watch TV?",["Will they watch TV?"],rwq),("She not will drive a truck.",var("She will not drive a truck."),rwn),
("I is going to read a book.",var("I am going to read a book.")+["I was going to read a book."],WH['am']),("They are going visit the park.",var("They are going to visit the park."),re_),("My friends is going to play soccer.",["My friends are going to play soccer.","My friend is going to play soccer.","My friends were going to play soccer."],WH['are']),
("Do you going to meet her?",["Are you going to meet her?"],req)]
for w,a,why in fix: b.w(w,a,f"{w} → {a[0]}  ({why})")
b.w("다음 문장을 의문문으로 바꿔 쓰세요. ( )\nYou will attend the class.",["Will you attend the class?"],'Will you attend the class? → '+rwq)
b.w("다음 문장을 의문문으로 바꿔 쓰세요. ( )\nHe is going to clean the house.",["Is he going to clean the house?"],'Is he going to clean the house? → '+req)
b.w("다음 문장을 부정문으로 바꿔 쓰세요. ( )\nHer mom may cook food well.",["Her mom may not cook food well."],'Her mom may not cook food well. → '+rmn)
b.w("다음 문장을 부정문으로 바꿔 쓰세요. ( )\nWe are going to carry the boxes.",["We are not going to carry the boxes.","We aren't going to carry the boxes.","We're not going to carry the boxes."],'We are not going to carry the boxes. → '+ren)
b.w("다음 우리말에 맞게 영어 문장으로 쓰세요. ( )\n(너는 그 집에 들어가면 안 된다.)\n[ may / you / enter / not / the house ]",["You may not enter the house."],'You may not enter the house. → 허가 부정')
b.w("다음 우리말에 맞게 영어 문장으로 쓰세요. ( )\n(Syd는 그녀의 친구를 도울 것이다.)\n[ help / Syd / will / her friend ]",["Syd will help her friend."],'Syd will help her friend. → '+rw)
b.w("다음 우리말에 맞게 영어 문장으로 쓰세요. ( )\n(나는 트럭을 고칠 것이다.)\n[ going / am / I / a truck / to / fix ]",["I am going to fix a truck."],'I am going to fix a truck. → '+re_)
print(Counter('w' if x.get('w') else len(x['o']) for x in b.L)); b.out('/home/claude/e6a1224/q/items')
