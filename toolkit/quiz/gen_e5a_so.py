import json,random
R=random.Random(1123)
P=[
("Syd","he","hates animals","doesn’t buy a dog","Syd는","그는","동물을 싫어해서","동물을 싫어하기 때문에","개를 사지 않는다"),
("Mina","she","liked to play games","bought a new computer","미나는","그녀는","게임하는 것을 좋아해서","게임하는 것을 좋아했기 때문에","새 컴퓨터를 샀다"),
("Jack","he","studied English hard","got a good score","잭은","그는","영어를 열심히 공부해서","영어를 열심히 공부했기 때문에","좋은 점수를 받았다"),
("Jane","she","felt hungry","made a sandwich","제인은","그녀는","배가 고파서","배가 고팠기 때문에","샌드위치를 만들었다"),
("Tom","he","missed the bus","came to school late","톰은","그는","버스를 놓쳐서","버스를 놓쳤기 때문에","학교에 늦게 왔다"),
("Mia","she","loved to travel to Jeju","worked very hard","미아는","그녀는","제주도로 여행 가는 것을 좋아해서","제주도로 여행 가는 것을 좋아했기 때문에","매우 열심히 일했다"),
("Sam","he","hoped to win the contest","practiced for a long time","샘은","그는","대회에서 이기기를 바라서","대회에서 이기기를 바랐기 때문에","오랫동안 연습했다"),
("Emma","she","had a cold","stayed home","엠마는","그녀는","감기에 걸려서","감기에 걸렸기 때문에","집에 머물렀다"),
("Ben","he","lost his key","couldn’t open the door","벤은","그는","열쇠를 잃어버려서","열쇠를 잃어버렸기 때문에","문을 열 수 없었다"),
("Lily","she","needed some money","sold her old bike","릴리는","그녀는","돈이 필요해서","돈이 필요했기 때문에","낡은 자전거를 팔았다"),
("Kevin","he","forgot his umbrella","got wet","케빈은","그는","우산을 잊어버려서","우산을 잊어버렸기 때문에","젖었다"),
("Sara","she","liked the movie","watched it twice","사라는","그녀는","그 영화를 좋아해서","그 영화를 좋아했기 때문에","그것을 두 번 봤다"),
("Leo","he","broke his phone","bought a new one","레오는","그는","휴대폰을 망가뜨려서","휴대폰을 망가뜨렸기 때문에","새것을 샀다"),
("Grace","she","enjoyed cooking","made dinner for us","그레이스는","그녀는","요리를 즐겨서","요리를 즐겼기 때문에","우리에게 저녁을 만들어 주었다"),
("Peter","he","woke up late","skipped breakfast","피터는","그는","늦게 일어나서","늦게 일어났기 때문에","아침을 걸렀다"),
("Yuna","she","found a puppy","took it home","유나는","그녀는","강아지를 발견해서","강아지를 발견했기 때문에","그것을 집에 데려갔다"),
("Chris","he","hated carrots","didn’t eat them","크리스는","그는","당근을 싫어해서","당근을 싫어했기 때문에","그것들을 먹지 않았다"),
("Nora","she","wanted to help her mom","cleaned the kitchen","노라는","그녀는","엄마를 돕고 싶어서","엄마를 돕고 싶었기 때문에","부엌을 청소했다"),
("Jake","he","lost the game","felt sad","제이크는","그는","경기에 져서","경기에 졌기 때문에","슬픔을 느꼈다"),
("Ella","she","saved some money","bought a bag","엘라는","그녀는","돈을 모아서","돈을 모았기 때문에","가방을 샀다"),
("Max","he","liked soccer","played it every day","맥스는","그는","축구를 좋아해서","축구를 좋아했기 때문에","매일 그것을 했다"),
("Hana","she","heard a loud noise","ran outside","하나는","그녀는","큰 소리를 들어서","큰 소리를 들었기 때문에","밖으로 뛰어나갔다"),
("Andy","he","wanted to speak another language","studied English hard","앤디는","그는","다른 언어를 말하고 싶어서","다른 언어를 말하고 싶었기 때문에","영어를 열심히 공부했다"),
("Rose","she","had a test","studied all night","로즈는","그녀는","시험이 있어서","시험이 있었기 때문에","밤새 공부했다"),
]
def so(r): return f"{r[0]} {r[2]}, so {r[1]} {r[3]}."
def bf(r): return f"Because {r[0]} {r[2]}, {r[1]} {r[3]}."
def be(r): return f"{r[0]} {r[3]} because {r[1]} {r[2]}."
def ksc(r,t): return f"{r[4]} {r[6] if t=='so' else r[7]}, {r[5]} {r[8]}."
# wrongs
def so_nc(r): return f"{r[0]} {r[2]} so {r[1]} {r[3]}."
def bf_nc(r): return f"Because {r[0]} {r[2]} {r[1]} {r[3]}."
def bf_so(r): return f"Because {r[0]} {r[2]}, so {r[1]} {r[3]}."
def so_front(r): return f"So {r[0]} {r[2]}, {r[1]} {r[3]}."
def be_rev(r): return f"{r[0]} {r[2]} because {r[1]} {r[3]}."
def so_rev(r): return f"{r[0]} {r[3]}, so {r[1]} {r[2]}."
def bf_rev(r): return f"Because {r[0]} {r[3]}, {r[1]} {r[2]}."
OKS=set()
for r in P: OKS|={so(r),bf(r),be(r)}
def put(lst,q,c,wr,e,h='알맞은 것을 골라요'):
    n=len(wr)+1; k=put.cnt.get(n,0)%n; put.cnt[n]=put.cnt.get(n,0)+1
    o=list(wr); o.insert(k,c); lst.append({'q':q,'o':o,'a':k,'e':e,'h':h})
put.cnt={}
OX=['O 맞아요','X 틀려요']
def ox(lst,q,t,e,h='맞는 말일까요?'): lst.append({'q':q,'o':OX,'a':0 if t else 1,'e':e,'h':h})
RS='so ⇒ 결과 : 원인 문장 , so + S + V (결과)'
RB='because ⇒ 이유 : 결과 문장 because + S + V (이유)'
RF='Because + S + V (이유) , S + V (결과) — 앞에 오면 콤마'
QOK='다음 중 어법상 알맞은 문장은?'; QBAD='다음 중 어법상 틀린 문장은?'
# ===== 2지 35
B2=[]
for r in P[:8]: put(B2,f"빈칸에 알맞은 Con은?\n{r[0]} {r[2]}, ____ {r[1]} {r[3]}.","so",["because"],f"{so(r)} → 결과 ⇒ so",'앞이 이유 · 뒤가 결과')
for r in P[8:16]: put(B2,f"빈칸에 알맞은 Con은?\n{r[0]} {r[3]} ____ {r[1]} {r[2]}.","because",["so"],f"{be(r)} → 이유 ⇒ because",'뒤가 이유')
for r in P[16:22]: put(B2,f"빈칸에 알맞은 Con은?\n____ {r[0]} {r[2]}, {r[1]} {r[3]}.","Because",["So"],f"{bf(r)} → 이유 문장 앞 ⇒ Because",'앞 문장이 이유')
for s,t,e in [("so 는 결과 (그래서, 그러므로) 를 나타낸다.",1,"so ⇒ 결과 (그래서, 그러므로)"),
("because 는 이유 (~때문에) 를 나타낸다.",1,"because ⇒ 이유 (~때문에)"),
("so 는 이유를 나타내는 Con 이다.",0,"so ⇒ 결과 (이유는 because)"),
("because 는 결과를 나타내는 Con 이다.",0,"because ⇒ 이유 (결과는 so)"),
("so 는 등위 Con 이고 because 는 일반 Con 이다.",1,"so ⇒ 등위 Con / because ⇒ 일반 Con")]: ox(B2,s,t,e)
OXS=[(so(P[0]),1,RS),(so_nc(P[1]),0,f"{so(P[1])} ← 등위 Con 뒤에 S + V 가 나오면 콤마(,)를 사용"),
(bf(P[2]),1,RF),(bf_nc(P[3]),0,f"{bf(P[3])} ← Because 문장 뒤에는 콤마(,)"),
(be(P[4]),1,RB),(bf_so(P[5]),0,f"{bf(P[5])} ← Because 와 so 를 함께 쓰지 않는다"),
(so_front(P[6]),0,f"{so(P[6])} ← so 는 두 문장 사이(콤마 뒤)에 쓴다"),(be(P[7]),1,RB)]
for s,t,e in OXS: ox(B2,f'다음 문장은 어법상 알맞을까요?\n{s}',t,e if t else e)
B2=B2[:35]
# ===== 3지 35
B3=[]
for r in P[8:16]: put(B3,f"빈칸에 알맞은 Con은?\n{r[0]} {r[2]}, ____ {r[1]} {r[3]}.","so",["because","or"],f"{so(r)} → 결과 ⇒ so",'앞이 이유 · 뒤가 결과')
for r in P[:8]: put(B3,f"빈칸에 알맞은 Con은?\n{r[0]} {r[3]} ____ {r[1]} {r[2]}.","because",["so","or"],f"{be(r)} → 이유 ⇒ because",'뒤가 이유')
for r in P[0:6]: put(B3,f"빈칸에 알맞은 Con은?\n____ {r[0]} {r[2]}, {r[1]} {r[3]}.","Because",["So","Or"],f"{bf(r)} → 이유 문장 앞 ⇒ Because",'앞 문장이 이유')
put(B3,'so 의 뜻은?','그래서, 그러므로',['~때문에','그리고'],'so ⇒ 결과 (그래서, 그러므로)',None)
put(B3,'because 의 뜻은?','~때문에',['그래서, 그러므로','그러나'],'because ⇒ 이유 (~때문에)',None)
put(B3,'다음 중 결과를 나타내는 Con 은?','so',['because','that'],'so ⇒ 결과',None)
for i,r in enumerate(P[:5]): put(B3,QOK,so(r),[so_nc(r),so_rev(r)],f"{so(r)} → {RS}",None)
for i,r in enumerate(P[5:10]): put(B3,QOK,bf(r),[bf_nc(r),bf_so(r)],f"{bf(r)} → {RF}",None)
B3=B3[:35]
# ===== 4지 25
B4=[]
for r in P[10:15]: put(B4,QOK,so(r),[so_nc(r),so_front(r),so_rev(r)],f"{so(r)} → {RS}",None)
for r in P[15:20]: put(B4,QOK,bf(r),[bf_nc(r),bf_so(r),bf_rev(r)],f"{bf(r)} → {RF}",None)
for r in P[1:6]: put(B4,QOK,be(r),[be_rev(r),f"{r[0]} {r[3]}, because {r[1]} {r[2]}.",f"{r[0]} {r[3]} so {r[1]} {r[2]}."],f"{be(r)} → {RB}",None)
for i,r in enumerate(P[6:16]):
    t='so' if i%2==0 else 'because'
    c=so(r) if t=='so' else bf(r)
    w=[so_nc(r),so_rev(r),so_front(r)] if t=='so' else [bf_nc(r),bf_so(r),bf_rev(r)]
    put(B4,f'"{ksc(r,t)}"\n에 알맞은 영어 문장은?',c,w,f"{c} → {ksc(r,t)}",None)
B4=B4[:25]
# ===== 5지 25
B5=[]
for i in range(10):
    r=P[i]; oth=[so(P[10+i]),bf(P[11+i]),be(P[12+i]),so(P[13+i])]
    bad=[so_nc(r),bf_nc(r),bf_so(r),so_front(r),be_rev(r),so_nc(r),bf_nc(r),bf_so(r),so_front(r),be_rev(r)][i]
    bad=[so_nc,bf_nc,bf_so,so_front,be_rev][i%5](r)
    put(B5,QBAD,bad,oth,f"{bad} → 틀려요. 알맞은 문장: {[so,bf,bf,so,be][i%5](r)}",'틀린 문장을 하나 골라요')
for i in range(8):
    r=P[10+i]; c=[so,bf,be][i%3](r)
    oth=[so_nc(P[i]),bf_nc(P[i+1]),bf_so(P[i+2]),so_front(P[i+3])]
    put(B5,QOK,c,oth,f"{c} → {[RS,RF,RB][i%3]}",None)
for i in range(4):
    r=P[14+i]
    oth=[so(P[i]),bf(P[i+1]),so(P[i+2]),bf(P[i+3])]
    put(B5,'다음 중 빈칸에 because 가 알맞은 문장은?\n(앞 ____ 뒤 : 이유가 뒤에 있는 문장)',f"{r[0]} {r[3]} ____ {r[1]} {r[2]}.",[f"{p[0]} {p[2]}, ____ {p[1]} {p[3]}." for p in P[i:i+4]],f"{be(r)} → 이유 ⇒ because (나머지는 so)",'뒤가 이유인 문장을 골라요')
for i in range(3):
    r=P[18+i]
    put(B5,'다음 중 빈칸에 so 가 알맞은 문장은?\n(앞 : 이유 , ____ 뒤 : 결과)',f"{r[0]} {r[2]}, ____ {r[1]} {r[3]}.",[f"{p[0]} {p[3]} ____ {p[1]} {p[2]}." for p in P[i:i+4]],f"{so(r)} → 결과 ⇒ so (나머지는 because)",'뒤가 결과인 문장을 골라요')
B5=B5[:25]
# ===== 서술형 25
W=[]
def wq(s,a,why):
    a=a if isinstance(a,list) else [a]
    W.append({'q':f'{s}\n(틀린 곳을 고쳐 쓰세요)','w':1,'o':[],'a':0,'ans':a,'e':f'{s} → 알맞은 문장: {a[0]}  ({why})'})
for r in P[:8]: wq(so_nc(r),so(r),'등위 Con 뒤에 S + V 가 나오면 콤마')
for r in P[8:13]: wq(bf_nc(r),bf(r),'Because 문장 뒤에는 콤마')
for r in P[13:17]: wq(bf_so(r),bf(r),'Because 와 so 는 함께 쓰지 않음')
for r in P[17:22]: wq(be_rev(r),[be(r),so(r)],'이유 ⇒ because / 결과 ⇒ so')
for r in P[22:24]: wq(so_front(r),so(r),'so 는 두 문장 사이')
W=W[:23]
for r in P[19:21]: wq(so_nc(r),so(r),'등위 Con 뒤에 S + V 가 나오면 콤마')
full=B2+B3+B4+B5+W
print(len(B2),len(B3),len(B4),len(B5),len(W),len(full))
assert (len(B2),len(B3),len(B4),len(B5),len(W))==(35,35,25,25,25),'counts'
from collections import Counter
qs=[it['q'] for it in full]
print([q for q,c in Counter(qs).items() if c>1])
for it in full:
    if it.get('w'): continue
    assert len(set(it['o']))==len(it['o']),it
    sent=[o for o in it['o'] if o.endswith('.') and o.isascii() and len(o)>25 and '____' not in o]
    if sent and '틀린' in it['q'].split('\n')[0]:
        for k,o in enumerate(it['o']): assert (k==it['a'])==(o not in OKS),(it['q'],o)
    elif sent and '알맞은' in it['q'].split('\n')[0] and '영어' not in it['q']:
        for k,o in enumerate(it['o']): assert (k==it['a'])==(o in OKS),(it['q'],o)
    elif sent:
        assert it['o'][it['a']] in OKS,it
for it in full:
    if it.get('w'): assert all(a in OKS for a in it['ans']) and it['q'].split('\n')[0] not in OKS,it
json.dump(full,open('bank.json','w'),ensure_ascii=False)
open('blind.txt','w').write('\n'.join(f"[{i}] {it['q']}\n"+''.join(f"  {j}) {o}\n" for j,o in enumerate(it['o'])) for i,it in enumerate(full)))
print('ok')
