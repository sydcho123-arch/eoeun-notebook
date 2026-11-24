import sys,os; sys.path.insert(0,'.')
from qlib import *; from lib2 import *
KEEP={"I","Syd","Tom","Mina","Jisu","Anna","Jack","Ben","Lily","Jane"}
def lwx(s): w=s.split(' ',1); return (w[0] if w[0] in KEEP else w[0].lower())+(' '+w[1] if len(w)>1 else '')
# ---- K1 시제 일치 (and/or + 과거 = 과거)
K1=[("Syd","wanted","wants","to drive a car","or","slept","sleep","sleeps","sleeping","on the bed","Syd는 차를 운전하고 싶었거나 침대에서 잤다."),
("Mina","made","makes","a cake","and","took","take","takes","taking","a rest","미나는 케이크를 만들었고 휴식을 취했다."),
("Tom","bought","buys","a table","or","sold","sell","sells","selling","a computer","Tom은 탁자를 샀거나 컴퓨터를 팔았다."),
("Jisu","drew","draws","a picture","and","wrote","write","writes","writing","a letter","지수는 그림을 그렸고 편지를 썼다."),
("Anna","cleaned","cleans","the room","and","opened","open","opens","opening","the window","Anna는 방을 청소했고 창문을 열었다."),
("Jack","found","finds","a key","or","lost","lose","loses","losing","a pen","Jack은 열쇠를 찾았거나 펜을 잃어버렸다."),
("Ben","baked","bakes","some bread","and","ate","eat","eats","eating","it","Ben은 빵을 구웠고 그것을 먹었다."),
("Lily","visited","visits","her uncle","and","met","meet","meets","meeting","her friend","Lily는 삼촌을 방문했고 친구를 만났다.")]
# ---- K2 콤마 (but / so)
K2=[("My father bought a dog","but","I hated it",["I hates it","I hating it","I to hate it","me hated it"],"아버지는 개를 샀지만, 나는 그것을 싫어했다."),
("Syd found a wallet","but","he didn’t use the money",["he didn’t used the money","he didn’t uses the money","he don’t use the money","him didn’t use the money"],"Syd는 지갑을 찾았지만, 그는 그 돈을 쓰지 않았다."),
("Mina studied hard","but","she got a bad score",["she gotted a bad score","she getting a bad score","she to get a bad score","her got a bad score"],"미나는 열심히 공부했지만, 나쁜 점수를 받았다."),
("Tom invited Jane","but","she didn’t come",["she didn’t came","she didn’t comes","she don’t come","her didn’t come"],"Tom은 Jane을 초대했지만, 그녀는 오지 않았다."),
("Syd hates animals","so","he doesn’t buy a dog",["he doesn’t buys a dog","he doesn’t bought a dog","he don’t buy a dog","him doesn’t buy a dog"],"Syd는 동물을 싫어해서, 그는 개를 사지 않는다."),
("Mina was tired","so","she went to bed early",["she goed to bed early","she going to bed early","she to go to bed early","her went to bed early"],"미나는 피곤해서, 일찍 잠자리에 들었다."),
("It rained a lot","so","we stayed home",["we staying home","we stays home","we to stay home","us stayed home"],"비가 많이 와서, 우리는 집에 머물렀다."),
("Jack missed the bus","so","he came to school late",["he comed to school late","he coming to school late","he to come to school late","him came to school late"],"Jack은 버스를 놓쳐서, 학교에 늦게 왔다.")]
# ---- K3 m.v + 원형
K3=[("Syd","should","open","opens","opened","the door","clean","cleans","cleaned","cleaning","the room","Syd는 문을 열고 방을 청소해야 한다."),
("Mina","must","wash","washes","washed","her hands","eat","eats","ate","eating","dinner","미나는 손을 씻고 저녁을 먹어야 한다."),
("Tom","can","play","plays","played","the piano","sing","sings","sang","singing","songs","Tom은 피아노를 치고 노래를 부를 수 있다."),
("Jisu","will","buy","buys","bought","a bag","visit","visits","visited","visiting","her aunt","지수는 가방을 사고 이모를 방문할 것이다."),
("Anna","may","borrow","borrows","borrowed","my pen","return","returns","returned","returning","it","Anna는 내 펜을 빌리고 그것을 돌려줄지도 모른다.")]
# ---- K4 v-ing
K4=[("Syd","enjoys","raise","raises","raised","raising","a dog","write","writing","a letter","Syd는 개를 키우는 것과 편지를 쓰는 것을 즐긴다."),
("Mina","practices","play","plays","played","playing","the guitar","sing","singing","songs","미나는 기타를 치는 것과 노래를 부르는 것을 연습한다."),
("Tom","avoids","eat","eats","ate","eating","fast food","drink","drinking","soda","Tom은 패스트푸드를 먹는 것과 탄산음료를 마시는 것을 피한다."),
("Jisu","keeps","take","takes","took","taking","pictures","share","sharing","them","지수는 사진을 찍는 것과 그것들을 공유하는 것을 계속한다."),
("Anna","finishes","clean","cleans","cleaned","cleaning","the room","wash","washing","the dishes","Anna는 방을 청소하는 것과 설거지하는 것을 끝낸다.")]
# ---- K5 to + v
K5=[("Syd","loves","study","studies","studying","","play","plays","played","playing","games","Syd는 공부하는 것과 게임하는 것을 아주 좋아한다."),
("Mina","wants","learn","learns","learning","English","travel","travels","traveled","traveling","abroad","미나는 영어를 배우고 해외여행을 가고 싶어 한다."),
("Tom","hopes","buy","buys","buying","a car","visit","visits","visited","visiting","Jeju","Tom은 차를 사고 제주도를 방문하기를 바란다."),
("Jisu","needs","sleep","sleeps","sleeping","early","wake","wakes","woke","waking","up early","지수는 일찍 자고 일찍 일어날 필요가 있다."),
("Anna","plans","cook","cooks","cooking","dinner","watch","watches","watched","watching","a movie","Anna는 저녁을 요리하고 영화를 볼 계획이다.")]
# ---- K6 수일치
K6=[("Syd","draws","draw","a picture","drinks","drink","drank","drinking","water","Syd는 그림을 그리고 물을 마신다."),
("Mina","cooks","cook","dinner","washes","wash","washed","washing","the dishes","미나는 저녁을 요리하고 설거지를 한다."),
("Tom","plays","play","soccer","eats","eat","ate","eating","pizza","Tom은 축구를 하고 피자를 먹는다."),
("Jisu","reads","read","a book","writes","write","wrote","writing","a note","지수는 책을 읽고 메모를 쓴다."),
("Anna","walks","walk","her dog","feeds","feed","fed","feeding","her cat","Anna는 개를 산책시키고 고양이에게 먹이를 준다.")]
def J(*p): return ' '.join(x for x in p if x)
kinds=[('K1',K1),('K2',K2),('K3',K3),('K4',K4),('K5',K5),('K6',K6)]
rows=[]; mx=max(len(k) for _,k in kinds)
for i in range(mx):
    for n,k in kinds:
        if i<len(k): rows.append(dict(k=n,d=k[i]))
CONJ=['and','or','but','so','because']
def ok(r):
    d=r['d']; k=r['k']
    if k=='K1': S,v1,_,r1,c,v2,_,_,_,r2,_=d; return f"{S} {v1} {r1} {c} {v2} {r2}."
    if k=='K2': A,c,B,_,_=d; return f"{A}, {c} {B}."
    if k=='K3': S,m,a,_,_,r1,b,_,_,_,r2,_=d; return f"{S} {m} {a} {r1} and {b} {r2}."
    if k=='K4': S,v,a,_,_,ai,r1,b,bi,r2,_=d; return f"{S} {v} {ai} {r1} and {bi} {r2}."
    if k=='K5': S,v,a,_,_,b,_,_,_,r2,_=d; return f"{S} {v} to {a} and {b} {r2}." if False else None
def okf(r):
    d=r['d']; k=r['k']
    if k=='K5':
        S,v,a,a_s,a_i,r1,b,b_s,b_ed,b_i,r2,_=d
        return J(S,v,"to",a,r1,"and",b,r2)+"."
    if k=='K6':
        S,v1,v1b,o1,v2,v2b,v2ed,v2i,o2,_=d; return f"{S} {v1} {o1} and {v2} {o2}."
    return ok_orig(r)
def wrs(r):
    d=r['d']; k=r['k']
    if k=='K1':
        S,v1,v1p,r1,c,v2,v2b,v2s,v2i,r2,_=d
        return [f"{S} {v1} {r1} {c} {v2b} {r2}.",f"{S} {v1} {r1} {c} {v2s} {r2}.",f"{S} {v1} {r1} {c} {v2i} {r2}.",f"{S} {v1} {r1} {c} to {v2b} {r2}.",
                f"{S} {v1} {r1} {c} will {v2b} {r2}.",f"{S} {v1} {r1} {c} must {v2b} {r2}.",f"{S} {v1p} {r1} {c} {v2} {r2}."]
    if k=='K2':
        A,c,B,al,_=d
        return [f"{A} {c} {B}.",f"{A} {c}, {B}.",f"{A}, {c}, {B}."]+[f"{A}, {c} {x}." for x in al]
    if k=='K3':
        S,m,a,a_s,a_ed,r1,b,b_s,b_ed,b_i,r2,_=d
        return [f"{S} {m} {a} {r1} and {b_s} {r2}.",f"{S} {m} {a} {r1} and {b_ed} {r2}.",f"{S} {m} {a} {r1} and {b_i} {r2}.",f"{S} {m} {a} {r1} and to {b} {r2}.",
                f"{S} {m} {a_s} {r1} and {b} {r2}.",f"{S} {m} {a_ed} {r1} and {b} {r2}.",f"{S} {m} to {a} {r1} and {b} {r2}."]
    if k=='K4':
        S,v,a,a_s,a_ed,ai,r1,b,bi,r2,_=d
        return [f"{S} {v} {ai} {r1} and {b} {r2}.",f"{S} {v} {ai} {r1} and to {b} {r2}.",f"{S} {v} {a} {r1} and {bi} {r2}.",f"{S} {v} to {a} {r1} and {bi} {r2}.",
                f"{S} {v} {a_s} {r1} and {bi} {r2}.",f"{S} {v} {a_ed} {r1} and {bi} {r2}.",f"{S} {v} {a} {r1} and {b} {r2}."]
    if k=='K5':
        S,v,a,a_s,a_i,r1,b,b_s,b_ed,b_i,r2,_=d
        return [J(S,v,"to",a,r1,"and",b_s,r2)+".",J(S,v,"to",a,r1,"and",b_ed,r2)+".",J(S,v,"to",a,r1,"and",b_i,r2)+".",J(S,v,"to",a,r1,"and will",b,r2)+".",
                J(S,v,a,r1,"and",b,r2)+".",J(S,v,"to",a_s,r1,"and",b,r2)+".",J(S,v,a_i,r1,"and",b,r2)+"."]
    if k=='K6':
        S,v1,v1b,o1,v2,v2b,v2ed,v2i,o2,_=d
        return [f"{S} {v1} {o1} and {v2b} {o2}.",f"{S} {v1} {o1} and {v2ed} {o2}.",f"{S} {v1} {o1} and {v2i} {o2}.",f"{S} {v1} {o1} and to {v2b} {o2}.",
                f"{S} {v1b} {o1} and {v2} {o2}.",f"{S} {v1} {o1} and will {v2b} {o2}.",f"{S} {v1b} {o1} and {v2b} {o2}."][:7]
def kor(r): return r['d'][-1]
def blank(r):
    d=r['d']; k=r['k']
    if k=='K1':
        S,v1,v1p,r1,c,v2,v2b,v2s,v2i,r2,_=d
        return f"빈칸에 알맞은 것은?\n{S} {v1} {r1} {c} ____ {r2}.",v2,[v2b,v2s,v2i,"to "+v2b]
    if k=='K2':
        A,c,B,al,kk=d
        return f"빈칸에 알맞은 Con은?\n{A}, ____ {B}.\n({kk})",c,[x for x in CONJ if x!=c][:4]
    if k=='K3':
        S,m,a,a_s,a_ed,r1,b,b_s,b_ed,b_i,r2,_=d
        return f"빈칸에 알맞은 것은?\n{S} {m} {a} {r1} and ____ {r2}.",b,[b_s,b_ed,b_i,"to "+b]
    if k=='K4':
        S,v,a,a_s,a_ed,ai,r1,b,bi,r2,_=d
        return f"빈칸에 알맞은 것은?\n{S} {v} {ai} {r1} and ____ {r2}.",bi,[b,"to "+b,"be "+bi,"been "+bi]
    if k=='K5':
        S,v,a,a_s,a_i,r1,b,b_s,b_ed,b_i,r2,_=d
        return "빈칸에 알맞은 것은?\n"+J(S,v,"to",a,r1,"and ____",r2)+".",b,[b_s,b_ed,b_i,"will "+b]
    if k=='K6':
        S,v1,v1b,o1,v2,v2b,v2ed,v2i,o2,_=d
        return f"빈칸에 알맞은 것은?\n{S} {v1} {o1} and ____ {o2}.",v2,[v2b,v2ed,v2i,"to "+v2b]
ok_orig=ok
def ok(r): return okf(r)
RULE="등위 Con 은 같은 문법끼리 연결 (시제·수일치·원형·-ing 일치), S + V 가 다 나오면 콤마 ( , )"
ST=[("and 는 추가(더하다)를 나타내는 등위 Con 이에요.",1,"and ⇒ 추가"),
("or 는 선택(둘 중 하나)을 나타내는 등위 Con 이에요.",1,"or ⇒ 선택"),
("but 은 반전(반대 내용)을 나타내는 등위 Con 이에요.",1,"but ⇒ 반전"),
("so 는 결과(그래서)를 나타내는 등위 Con 이에요.",1,"so ⇒ 결과"),
("같은 단어는 앞에서부터 생략할 수 있어요. (예: Syd likes to eat pizza and bread.)",1,"같은 단어는 앞에서부터 생략"),
("등위 Con 의 양쪽 문장의 시제는 같아야 해요.",1,"양쪽 문장의 시제는 동일"),
("등위 Con 뒤에 S + V 가 다 나오면 콤마(,)를 꼭 써요.",1,"S + V 가 다 나오면 콤마 필수"),
("'Syd should open the door and clean the room.'에서 clean 은 원형이에요.",1,"m.v 뒤 v 는 원형 → and 뒤 v 도 원형"),
("'Syd enjoys raising a dog and writing a letter.'는 알맞은 문장이에요.",1,"v-ing and v-ing 로 같은 형태 연결"),
("'Syd loves to study and play games.'는 알맞은 문장이에요.",1,"to + v and (to) + 원형"),
("'My father bought a dog, but I hated it.'에서 콤마(,)는 꼭 있어야 해요.",1,"but 뒤에 S + V → 콤마 필수"),
("등위 Con 은 같은 문법끼리 연결해요.",1,"같은 문법은 연결한다"),
("so 는 반전(반대)을 나타내는 등위 Con 이에요.",0,"so ⇒ 결과 (반전은 but)"),
("or 는 결과를 나타내는 등위 Con 이에요.",0,"or ⇒ 선택 (결과는 so)"),
("but 은 추가(더하다)를 나타내는 등위 Con 이에요.",0,"but ⇒ 반전 (추가는 and)"),
("'Syd wanted to drive a car or sleep on the bed.'는 알맞은 문장이에요.",0,"wanted(과거) = slept(과거) 로 시제 일치"),
("등위 Con 뒤에 S + V 가 다 나와도 콤마는 쓰지 않아요.",0,"S + V 가 다 나오면 콤마 필수"),
("'Syd should open the door and cleans the room.'은 알맞은 문장이에요.",0,"m.v 뒤 → and 뒤 v 도 원형 (clean)"),
("'Syd enjoys raising a dog and write a letter.'는 알맞은 문장이에요.",0,"-ing and -ing (writing)"),
("'Syd loves to study and plays games.'는 알맞은 문장이에요.",0,"to + v and (to) + 원형 (play)")]
CON=[("'추가(더하다)'를 나타내는 등위 Con 은?","and",["or","but","so","because","when"],"and ⇒ 추가"),
("'선택(둘 중 하나)'을 나타내는 등위 Con 은?","or",["and","but","so","because","when"],"or ⇒ 선택"),
("'반전(반대)'을 나타내는 등위 Con 은?","but",["and","or","so","because","when"],"but ⇒ 반전"),
("'결과(그래서)'를 나타내는 등위 Con 은?","so",["and","or","but","because","when"],"so ⇒ 결과"),
("등위 Con 뒤에 S + V 가 다 나올 때 Con 앞에 꼭 필요한 것은?","콤마 ( , )",["마침표 ( . )","느낌표 ( ! )","물음표 ( ? )","아무것도 필요 없음"],"S + V 가 다 나오면 콤마 필수"),
("'Syd likes to eat pizza and (  ) bread.'에서 생략된 말은?","he likes to eat",["he likes","to eat","eats bread","he eats"],"같은 단어는 앞에서부터 생략 → (he)(likes)(to)(eat)"),
("'S + m.v + v + and + ?'에서 ? 자리 v 의 형태는?","동사원형",["v-s 형","v-ed 형","v-ing 형","to + v"],"m.v 뒤 v 는 원형 → and 뒤 v 도 원형"),
("'S + V + v-ing + and + ?'에서 ? 자리에 알맞은 형태는?","v-ing",["동사원형","v-s 형","v-ed 형","to + v"],"-ing and -ing 같은 형태 연결"),
("'S + V + to + v + and + (to) + ?'에서 ? 자리 v 의 형태는?","동사원형",["v-s 형","v-ed 형","v-ing 형","will + v"],"to + v and (to) + 원형"),
("'Syd draws a picture and drinks water.'에서 drinks 에 s 가 붙은 이유는?","S 와 수일치",["시제 일치","원형을 써야 해서","-ing 와 같은 형태라서","콤마 때문에"],"S + V + and + V → 수일치 (draws = drinks)")]
TROWS=[dict(S=d[0],v1=d[1],v1p=d[2],r1=d[3],c=d[4],v2=d[5],v2b=d[6],v2s=d[7],v2i=d[8],r2=d[9],kor=d[10]) for d in K1]
TM=["Yesterday","Last week","Last night","Two days ago"]
def tok(r,t): return f"{t}, {lwx(r['S'])} {r['v1']} {r['r1']} {r['c']} {r['v2']} {r['r2']}."
def twrs(r,t):
    S=lwx(r['S']);c=r['c']
    return [f"{t}, {S} {r['v1']} {r['r1']} {c} {r['v2b']} {r['r2']}.",f"{t}, {S} {r['v1']} {r['r1']} {c} {r['v2s']} {r['r2']}.",f"{t}, {S} {r['v1']} {r['r1']} {c} {r['v2i']} {r['r2']}.",
            f"{t}, {S} {r['v1']} {r['r1']} {c} to {r['v2b']} {r['r2']}.",f"{t}, {S} {r['v1p']} {r['r1']} {c} {r['v2']} {r['r2']}.",f"{t}, {S} {r['v1p']} {r['r1']} {c} {r['v2s']} {r['r2']}.",
            f"{t}, {S} {r['v1']} {r['r1']} {c} will {r['v2b']} {r['r2']}."]
def t2(r,t,j):
    S=lwx(r['S']);c=r['c']; k=j%3
    if k==0: return f"{t}, {S} {r['v1p']} {r['r1']} {c} {r['v2b']} {r['r2']}.",tok(r,t),'v1 시제 + v2 원형'
    if k==1: return f"{t}, {S} {r['v1p']} {r['r1']} {c} {r['v2s']} {r['r2']}.",tok(r,t),'두 동사 모두 과거로'
    return f"{t}, {S} {r['v1p']} {r['r1']} {c} {r['v2i']} {r['r2']}.",tok(r,t),'v1 시제 + v2 -ing'
OKS=set(ok(r) for r in rows)|set(tok(dict(S=d[0],v1=d[1],r1=d[3],c=d[4],v2=d[5],r2=d[9]),t) for d in K1 for t in TM)
# 모든 wrs 가 OKS 와 겹치지 않는지
for r in rows:
    w=wrs(r); assert len(w)>=7 and len(set(w))==len(w),(r,w)
    for x in w: assert x not in OKS,(x)
cfg=dict(OKS=OKS,rows=rows,ok=ok,wrs=wrs,kor=kor,blank=blank,RULE=RULE,ST=ST,CON=CON,KEEP=KEEP,TROWS=TROWS,tok=tok,twrs=twrs,TM=TM,t2=t2)
full=compose(cfg,seed=1123)
os.makedirs('dcon',exist_ok=True); finish(full,'dcon')
print(sum(1 for i in full if i.get('H') and not i.get('T')),sum(1 for i in full if i.get('T')),len(rows))
