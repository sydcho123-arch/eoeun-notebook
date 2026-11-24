import json,random
R=random.Random(1123)
# be entries: (wh, aux, S, rest, ko)
BE=[
("When","is","your birthday","","네 생일은 언제니?"),
("When","is","the concert","","콘서트는 언제니?"),
("When","is","Mina's exam","","미나의 시험은 언제니?"),
("Where","is","the library","","도서관은 어디에 있니?"),
("Where","are","my shoes","","내 신발은 어디에 있니?"),
("Where","are","you","","너는 어디에 있니?"),
("Where","is","Jack","","잭은 어디에 있니?"),
("What","is","your name","","네 이름은 무엇이니?"),
("What","is","this","","이것은 무엇이니?"),
("What","are","those","","저것들은 무엇이니?"),
("What","is","your hobby","","네 취미는 무엇이니?"),
("How","is","the weather","","날씨는 어떠니?"),
("How","are","you","","어떻게 지내니?"),
("How","is","your mother","","너의 어머니는 어떠시니?"),
("How old","are","you","","너는 몇 살이니?"),
("When","is","the festival","","축제는 언제니?"),
("Where","is","the bus stop","","버스 정류장은 어디에 있니?"),
("What","is","your favorite color","","네가 가장 좋아하는 색은 무엇이니?"),
("How","is","your new school","","새 학교는 어떠니?"),
("When","are","the exams","","시험들은 언제니?"),
("Where","are","the children","","아이들은 어디에 있니?"),
("What","are","your plans","","네 계획은 무엇이니?"),
("How tall","is","Jack","","잭은 키가 얼마나 크니?"),
("When","is","the party","","파티는 언제니?"),
]
# do entries: (wh, aux, S, v, rest, ko, v_s_or_past)
DO=[
("Where","do","you","live","","너는 어디에 사니?","lives"),
("What","do","you","want","","너는 무엇을 원하니?","wants"),
("When","do","you","get up","","너는 언제 일어나니?","gets up"),
("How","do","you","go"," to school","너는 학교에 어떻게 가니?","goes"),
("Where","does","he","work","","그는 어디에서 일하니?","works"),
("What","does","she","eat","","그녀는 무엇을 먹니?","eats"),
("When","does","Mina","study","","미나는 언제 공부하니?","studies"),
("How","does","Jack","come"," here","잭은 여기에 어떻게 오니?","comes"),
("What","did","you","buy","","너는 무엇을 샀니?","bought"),
("When","did","they","leave","","그들은 언제 떠났니?","left"),
("Where","did","Tom","go","","톰은 어디에 갔니?","went"),
("How","did","she","make"," it","그녀는 그것을 어떻게 만들었니?","made"),
("What","do","they","drink","","그들은 무엇을 마시니?","drinks"),
("When","do","they","eat"," dinner","그들은 언제 저녁을 먹니?","eats"),
("Where","do","they","play"," soccer","그들은 어디서 축구를 하니?","plays"),
("What","does","your brother","like","","네 남동생은 무엇을 좋아하니?","likes"),
("How","does","she","get"," to school","그녀는 학교에 어떻게 가니?","gets"),
("Where","did","you","meet"," her","너는 그녀를 어디서 만났니?","met"),
("When","does","the class","start","","수업은 언제 시작하니?","starts"),
("What","did","he","say","","그는 무엇을 말했니?","said"),
("How","do","you","spell"," it","너는 그것의 철자를 어떻게 쓰니?","spells"),
("When","did","you","finish"," it","너는 그것을 언제 끝냈니?","finished"),
("Where","does","Syd","study","","Syd는 어디서 공부하니?","studies"),
("What","do","you","need","","너는 무엇이 필요하니?","needs"),
]
PL={"you","they","those","my shoes","the exams","the children","your plans"}
def isare(S): return "are" if S in PL else "is"
OKS=set(); ENT=[]
def bsent(e): return f"{e[0]} {e[1]} {e[2]}{e[3]}?"
def be_ok(e): return bsent(e)
def be_w1(e): return f"{e[0]} {e[2]} {e[1]}{e[3]}?"
def be_w2(e): return f"{e[0]} {'do' if e[1]=='are' else 'does'} {e[2]}{e[3]}?"
def be_w3(e): return f"{e[0]} {'is' if e[1]=='are' else 'are'} {e[2]}{e[3]}?"
def do_ok(e): return f"{e[0]} {e[1]} {e[2]} {e[3]}{e[4]}?"
def do_w1(e): return f"{e[0]} {e[2]} {e[3]}{e[4]}?"
def do_w2(e):
    return f"{e[0]} {e[1]} {e[2]} {e[6]}{e[4]}?"
def do_w3(e): return f"{e[0]} {isare(e[2])} {e[2]} {e[3]}{e[4]}?"
def do_w4(e): return f"{e[0]} {e[2]} {e[1]} {e[3]}{e[4]}?"
for e in BE: OKS.add(be_ok(e))
for e in DO: OKS.add(do_ok(e))
# do_w2 sanity: for 'they eat' present do_w2 would equal... check not in OKS
def ING(v):
    return {'get up':'getting up','get':'getting'}.get(v, v[:-1]+'ing' if v.endswith('e') else v+'ing')
def put(lst,q,c,wr,e,h='알맞은 것을 골라요'):
    n=len(wr)+1; k=put.cnt.get(n,0)%n; put.cnt[n]=put.cnt.get(n,0)+1
    o=list(wr); o.insert(k,c); lst.append({'q':q,'o':o,'a':k,'e':e,'h':h})
put.cnt={}
OX=['O 맞아요','X 틀려요']
def ox(lst,q,t,e,h='맞는 말일까요?'): lst.append({'q':q,'o':OX,'a':0 if t else 1,'e':e,'h':h})
RB='be v 의문문 ⇒ 의문사 + be v + S ?'
RD='일반 v 의문문 ⇒ 의문사 + do / does / did + S + v (원형) ?'
QOK='다음 중 어법상 알맞은 문장은?'; QBAD='다음 중 어법상 틀린 문장은?'
WHS=["When","Where","What","How"]
WHK={"When":"언제","Where":"어디서","What":"무엇","How":"어떻게"}
def blank_be(e): return f"____ {e[1]} {e[2]}{e[3]}?"
def blank_do(e): return f"____ {e[1]} {e[2]} {e[3]}{e[4]}?"
# ===== 2지 35
B2=[]
cand=[e for e in BE if e[0] in WHS]
for e in cand[:8]:
    c=e[0]; w=[x for x in WHS if x!=c][(len(B2))%3]
    put(B2,f"빈칸에 알맞은 의문사는?\n{blank_be(e)}\n({e[4]})",c,[w],f"{be_ok(e)} → {e[4]}",'우리말 뜻을 보아요')
for e in DO[:8]:
    put(B2,f"빈칸에 알맞은 말은?\n{e[0]} ____ {e[2]} {e[3]}{e[4]}?\n({e[5]})",e[1],[isare(e[2])],f"{do_ok(e)} → {RD}",'일반 v 가 있어요')
for e in BE[:5]:
    put(B2,f"빈칸에 알맞은 말은?\n{e[0]} ____ {e[2]}{e[3]}?\n({e[4]})",e[1],[('does' if e[1]=='is' else 'do')],f"{be_ok(e)} → {RB}",'v 가 없어요 → be v')
for s,t,x in [("be v 가 있는 의문문은 의문사 + be v + S 순서이다.",1,RB),
("일반 v 가 있는 의문문은 의문사 + do / does / did + S + v ( 원형 ) 순서이다.",1,RD),
("Where 는 '어디서' 라는 뜻이다.",1,"Where ⇒ 어디서"),
("When 은 '무엇' 이라는 뜻이다.",0,"When ⇒ 언제 (무엇은 What)"),
("일반 v 의문문에서 do / does / did 뒤의 v 는 과거형으로 쓴다.",0,"do / does / did 뒤에는 v ( 원형 )"),
("How 는 '어떻게' 라는 뜻이다.",1,"How ⇒ 어떻게")]: ox(B2,s,t,x)
for e in (BE[0],BE[3]): ox(B2,f"다음 문장은 어법상 알맞을까요?\n{be_ok(e)}",1,RB)
ox(B2,f"다음 문장은 어법상 알맞을까요?\n{be_w1(BE[7])}",0,f"{be_ok(BE[7])} ← be v 가 S 앞에 와요")
ox(B2,f"다음 문장은 어법상 알맞을까요?\n{be_w2(BE[11])}",0,f"{be_ok(BE[11])} ← 일반 v 가 없으면 be v")
ox(B2,f"다음 문장은 어법상 알맞을까요?\n{do_ok(DO[0])}",1,RD)
ox(B2,f"다음 문장은 어법상 알맞을까요?\n{do_w1(DO[1])}",0,f"{do_ok(DO[1])} ← do / does / did 가 필요해요")
ox(B2,f"다음 문장은 어법상 알맞을까요?\n{do_w2(DO[4])}",0,f"{do_ok(DO[4])} ← does 뒤에는 v ( 원형 )")
ox(B2,f"다음 문장은 어법상 알맞을까요?\n{do_ok(DO[8])}",1,RD)
B2=B2[:35]
# ===== 3지 35
B3=[]
for e in BE[8:18]:
    c=e[0].split()[0]; wr=[x for x in WHS if x!=c and not (e[0]=="How old")][:2] if e[0] not in("How old",) else ["What","When"]
    if e[0]=="How old": c="How"; wr=["What","When"]
    bl=f"____ {e[0].split()[1]+' ' if ' ' in e[0] else ''}{e[1]} {e[2]}{e[3]}?"
    put(B3,f"빈칸에 알맞은 의문사는?\n{bl}\n({e[4]})",c,wr,f"{be_ok(e)} → {e[4]}",'우리말 뜻을 보아요')
for e in DO[8:16]:
    others=['do','does','did','is','are']; 
    put(B3,f"빈칸에 알맞은 말은?\n{e[0]} ____ {e[2]} {e[3]}{e[4]}?\n({e[5]})",e[1],[x for x in ['do','does','did','is'] if x!=e[1] and not (x=='do' and e[1]=='does' and False)][:2] if False else [isare(e[2]),'does' if e[1]!='does' and e[2] not in PL and e[2] not in('you',) else 'did' if e[1]!='did' else 'do'],f"{do_ok(e)} → {RD}",'주어와 시제를 봐요')
for e in DO[:8]:
    put(B3,f"빈칸에 알맞은 말은?\n{e[0]} {e[1]} {e[2]} ____{e[4]}?\n({e[5]})",e[3],[e[6],ING(e[3])],f"{do_ok(e)} → {e[1]} 뒤에는 v ( 원형 )",'do / does / did 뒤를 봐요')
for w,x in [("When","언제"),("Where","어디서"),("What","무엇"),("How","어떻게")]:
    others={"언제":["어디서","무엇"],"어디서":["언제","어떻게"],"무엇":["어떻게","언제"],"어떻게":["무엇","어디서"]}[x]
    put(B3,f"{w} 의 뜻은?",x,others,f"{w} ⇒ {x}",None)
for e in BE[18:23]: put(B3,QOK,be_ok(e),[be_w1(e),be_w3(e)],f"{be_ok(e)} → {RB}",None)
B3=B3[:35]
# ===== 4지 25
B4=[]
for e in BE[:8]: put(B4,QOK,be_ok(e),[be_w1(e),be_w2(e),be_w3(e)],f"{be_ok(e)} → {RB}",None)
for e in DO[8:16]: put(B4,QOK,do_ok(e),[do_w1(e),do_w2(e),do_w3(e)],f"{do_ok(e)} → {RD}",None)
for e in BE[8:12]: put(B4,f'"{e[4]}"\n에 알맞은 영어 문장은?',be_ok(e),[be_w1(e),be_w2(e),be_w3(e)],f"{be_ok(e)} → {e[4]}",None)
for e in DO[16:21]: put(B4,f'"{e[5]}"\n에 알맞은 영어 문장은?',do_ok(e),[do_w1(e),do_w2(e),do_w4(e)],f"{do_ok(e)} → {e[5]}",None)
B4=B4[:25]
# ===== 5지 25
B5=[]
allok=[be_ok(e) for e in BE]+[do_ok(e) for e in DO]
bads=[]
for e in BE: bads+= [be_w1(e),be_w2(e),be_w3(e)]
for e in DO: bads+= [do_w1(e),do_w2(e),do_w3(e),do_w4(e)]
for i in range(10):
    if i%2==0:
        e=BE[i*2%24]; bad=[be_w1,be_w2,be_w3][i%3](e); oth=[be_ok(BE[(i*2+3+j*5)%24]) for j in range(2)]+[do_ok(DO[(i*3+j*7)%24]) for j in range(2)]
        rule=RB
    else:
        e=DO[i*2%24]; bad=[do_w1,do_w2,do_w3,do_w4][i%4](e); oth=[do_ok(DO[(i*2+3+j*5)%24]) for j in range(2)]+[be_ok(BE[(i*3+j*7)%24]) for j in range(2)]
        rule=RD
    put(B5,QBAD,bad,oth,f"{bad} → 틀려요. 알맞은 문장: {be_ok(e) if i%2==0 else do_ok(e)}",'틀린 문장을 하나 골라요')
for i in range(10):
    if i%2==0:
        e=BE[(i*2+1)%24]; c=be_ok(e); rule=RB
    else:
        e=DO[(i*2+1)%24]; c=do_ok(e); rule=RD
    oth=[be_w1(BE[(i+3)%24]),be_w2(BE[(i+8)%24]),do_w1(DO[(i+5)%24]),do_w2(DO[(i+11)%24])]
    put(B5,QOK,c,oth,f"{c} → {rule}",None)
for i in range(5):
    e=BE[12+i] if i%2==0 else DO[20+i]
    if i%2==0: c=be_ok(e); ko=e[4]; oth=[be_w1(e),be_w2(e),be_w3(e),do_ok(DO[i])]
    else: c=do_ok(e); ko=e[5]; oth=[do_w1(e),do_w2(e),do_w4(e),be_ok(BE[i])]
    put(B5,f'"{ko}"\n에 알맞은 영어 문장은?',c,oth,f"{c} → {ko}",None)
B5=B5[:25]
# ===== 서술형 25
W=[]
def wq(s,a,why):
    W.append({'q':f'{s}\n(틀린 곳을 고쳐 쓰세요)','w':1,'o':[],'a':0,'ans':[a],'e':f'{s} → 알맞은 문장: {a}  ({why})'})
for e in BE[:6]: wq(be_w1(e),be_ok(e),'be v 가 S 앞')
for e in BE[6:11]: wq(be_w2(e),be_ok(e),'일반 v 가 없으면 be v')
for e in BE[11:14]: wq(be_w3(e),be_ok(e),'S 에 맞는 be v')
for e in DO[:4]: wq(do_w1(e),do_ok(e),'do / does / did 필요')
for e in DO[4:8]: wq(do_w2(e),do_ok(e),'do / does / did 뒤 v ( 원형 )')
for e in DO[8:11]: wq(do_w4(e),do_ok(e),'의문사 + do / does / did + S')
W=W[:25]
full=B2+B3+B4+B5+W
print(len(B2),len(B3),len(B4),len(B5),len(W),len(full))
assert (len(B2),len(B3),len(B4),len(B5),len(W))==(35,35,25,25,25),'counts'
from collections import Counter
qs=[it['q'] for it in full]; d=[q for q,c in Counter(qs).items() if c>1]; print('dups',d)
for it in full:
    if it.get('w'): continue
    assert len(set(it['o']))==len(it['o']),it
    sent=[o for o in it['o'] if o.endswith('?') and len(o)>12 and '____' not in o]
    if sent and '틀린' in it['q'].split('\n')[0]:
        for k,o in enumerate(it['o']): assert (k==it['a'])==(o not in OKS),(it['q'],o)
    elif sent and '알맞은' in it['q'].split('\n')[0]:
        for k,o in enumerate(it['o']): assert (k==it['a'])==(o in OKS),(it['q'],o)
for it in full:
    if it.get('w'): assert all(a in OKS for a in it['ans']) and it['q'].split('\n')[0] not in OKS,it
json.dump(full,open('bank1.json','w'),ensure_ascii=False)
open('blind1.txt','w').write('\n'.join(f"[{i}] {it['q']}\n"+''.join(f"  {j}) {o}\n" for j,o in enumerate(it['o'])) for i,it in enumerate(full)))
print('ok')
