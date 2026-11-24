import sys,os; sys.path.insert(0,'.')
from qlib import *; from lib2 import *
KEEP={"I","Syd","Tom","Tom's","Mina","Jisu","Anna","Mr.","Mom"}
def lwx(s): w=s.split(' ',1); return (w[0] if w[0] in KEEP else w[0].lower())+(' '+w[1] if len(w)>1 else '')
A=[("Syd","90","Syd는 90세까지 살았다."),("She","45","그녀는 45세까지 살았다."),("My grandfather","100","할아버지는 100세까지 사셨다."),("The old man","95","그 노인은 95세까지 살았다."),
("Mr. Kim","80","김 선생님은 80세까지 사셨다."),("Her cat","20","그녀의 고양이는 20살까지 살았다."),("Tom's dog","15","Tom의 개는 15살까지 살았다."),("My grandmother","88","할머니는 88세까지 사셨다.")]
B=[("The man","doctor","그 남자는 자라서 의사가 되었다."),("My friend","lawyer","내 친구는 자라서 변호사가 되었다."),("Mina","teacher","미나는 자라서 선생님이 되었다."),("Tom","pilot","Tom은 자라서 조종사가 되었다."),
("The girl","nurse","그 소녀는 자라서 간호사가 되었다."),("Jisu","singer","지수는 자라서 가수가 되었다."),("My brother","chef","내 형은 자라서 요리사가 되었다."),("Anna","scientist","Anna는 자라서 과학자가 되었다.")]
C0=[("I","went","go","goed","to the library","borrow many books","나는 많은 책을 빌리기 위해서 도서관에 갔다."),("Syd","went","goes","goed","to the office","work with her","Syd는 그녀와 일하기 위해서 사무실에 갔다."),
("She","came","comes","comed","here","throw a party","그녀는 파티를 열기 위해서 여기에 왔다."),("The boy","came","comes","comed","to the class","meet his friend","그 소년은 친구를 만나기 위해서 교실에 왔다."),
("Mina","went","goes","goed","to the store","buy some bread","미나는 빵을 사기 위해서 가게에 갔다."),("We","went","go","goed","to the park","play soccer","우리는 축구를 하기 위해서 공원에 갔다."),
("He","came","comes","comed","to my house","see me","그는 나를 보기 위해서 우리 집에 왔다."),("Jisu","went","goes","goed","to the hospital","visit her uncle","지수는 삼촌을 방문하기 위해서 병원에 갔다."),
("Tom","went","goes","goed","to the beach","swim in the sea","Tom은 바다에서 수영하기 위해서 해변에 갔다."),("Anna","came","comes","comed","to my room","borrow my pen","Anna는 내 펜을 빌리기 위해서 내 방에 왔다."),
("They","went","go","goed","to the zoo","see the lions","그들은 사자를 보기 위해서 동물원에 갔다."),("Mom","came","comes","comed","to school","meet my teacher","엄마는 내 선생님을 만나기 위해서 학교에 오셨다.")]
rows=[dict(k='A',S=s,n=n,kor=k) for s,n,k in A]+[dict(k='B',S=s,n=n,kor=k) for s,n,k in B]+[dict(k='C',S=a,v=b,place=e,inf=f,kor=g) for a,b,c,d,e,f,g in C0[:8]]
def ok(r):
    if r['k']=='A': return f"{r['S']} lived to be {r['n']}."
    if r['k']=='B': return f"{r['S']} grew up to be a {r['n']}."
    return f"{r['S']} {r['v']} {r['place']} to {r['inf']}."
def wrs(r):
    S=r['S']
    if r['k']=='A':
        n=r['n']; return [f"{S} lived be {n}.",f"{S} lived to {n}.",f"{S} lived to being {n}.",f"{S} live to be {n}.",f"{S} lived for be {n}.",f"{S} lived to is {n}.",f"{S} lived to been {n}."]
    if r['k']=='B':
        j=r['n']; return [f"{S} grew up be a {j}.",f"{S} grew up to a {j}.",f"{S} grew up to being a {j}.",f"{S} grow up to be a {j}.",f"{S} grew up for be a {j}.",f"{S} grew up to is a {j}.",f"{S} grew up to be {j}."]
    v,p,i=r['v'],r['place'],r['inf']
    return [f"{S} {v} {p} {i}.",f"{S} {v} {p} to {ingp(i)}.",f"{S} {v} {p} for {i}.",f"{S} {v} {p} to {sp(i)}.",f"{S} {v} {p} so {i}.",f"{S} {v} {p} in order {i}.",f"{S} {v} {p} to to {i}."]
def blank(r):
    S=r['S']
    if r['k']=='A': return f"빈칸에 알맞은 것은?\n{S} lived ____ {r['n']}.","to be",["be","to being","to is","to been"]
    if r['k']=='B': return f"빈칸에 알맞은 것은?\n{S} grew up ____ a {r['n']}.","to be",["be","to being","for be","to is"]
    return f"빈칸에 알맞은 것은?\n{S} {r['v']} {r['place']} ____ {r['inf']}.","to",["for","so","in order","at"]
RULE="live·grow up + to be + ⓝ (나이·직업), go·come + to + ⓥ (목적 ~하기 위해서)"
ST=[("'live + to be + ⓝ'은 'ⓝ까지 살다'라는 뜻이고, ⓝ에는 나이가 와요.",1,"live to be + 나이"),
("'grow up + to be + ⓝ'은 '커서 ⓝ이 되다'라는 뜻이고, ⓝ에는 직업이 와요.",1,"grow up to be + 직업"),
("'Syd lived to be 90.'은 'Syd는 90세까지 살았다.'라는 뜻이에요.",1,"lived to be 90 = 90세까지 살았다"),
("'The man grew up to be a doctor.'에서 to be는 (ad)예요.",1,"to be = (ad)"),
("go, come 뒤의 to + ⓥ (ad)는 '~하기 위해서'(목적)라는 뜻이에요.",1,"go/come + to + ⓥ = 목적"),
("'I went to the library to borrow many books.'에서 첫 번째 to는 장소 앞 P(전치사)예요.",1,"to the library의 to = P"),
("'She came here to throw a party.'는 '그녀는 파티를 열기 위해서 여기에 왔다.'라는 뜻이에요.",1,"to throw a party = 파티를 열기 위해서"),
("관용 표현의 to be 뒤에는 명사(ⓝ)가 와요.",1,"to be + ⓝ"),
("to + ⓥ에서 to 뒤에는 동사원형을 써요.",1,"to + 동사원형"),
("'My friend grew up to be a lawyer.'는 '내 친구는 자라서 변호사가 되었다.'라는 뜻이에요.",1,"grew up to be a lawyer"),
("'Syd lived to be 90.'의 90은 직업을 나타내요.",0,"90은 나이"),
("'grow up to be + ⓝ'의 ⓝ에는 나이가 와요.",0,"직업이 와요"),
("'The boy came to the class to meet his friend.'의 to meet his friend는 '친구를 만나서 기쁜'이라는 뜻이에요.",0,"친구를 만나기 위해서(목적)"),
("'She lived to being 45.'처럼 to 뒤에 -ing를 써도 돼요.",0,"to be 로 써요"),
("'Syd went to the office to work with her.'에서 두 번째 to는 장소 앞 전치사 P예요.",0,"두 번째 to는 to work의 to ((ad))"),
("'grew up to be doctor'처럼 직업 앞에 a를 빼도 돼요.",0,"a doctor 로 써요")]
CON=[("'Syd lived to be 90.'에서 lived to be가 나타내는 의미는?","~까지 살다 (나이)",["~하기 위해서 (목적)","~이 되다 (직업)","~해서 기쁘다","~에 가다"],"live + to be + 나이"),
("'grew up to be a doctor'의 뜻은?","자라서 의사가 되었다",["의사를 만나러 갔다","의사가 되기 위해서 일어났다","의사까지 살았다"],"grow up to be = 커서 ~이 되다"),
("다음 중 직업을 나타내는 말은?","lawyer",["ninety","library","party"],"lawyer(변호사)는 직업"),
("'She came here to throw a party.'에서 to throw a party의 해석은?","파티를 열기 위해서",["파티를 열어서 기쁜","파티를 여는 것은","파티를 열었던"],"come + to + ⓥ = ~하기 위해서"),
("'I went to the library to borrow many books.'에서 (ad)에 해당하는 부분은?","to borrow many books",["to the library","I went","many books"],"to borrow many books = (ad), 목적"),
("'The boy came to the class to meet his friend.'에서 장소 앞 전치사 P에 해당하는 것은?","첫 번째 to (to the class)",["두 번째 to (to meet)","came","friend"],"to the class의 to가 P"),
("go, come과 함께 쓰는 to + ⓥ (ad)의 해석은?","~하기 위해서 (목적)",["~까지 살다","~해서 기쁘다","~이 되다","~했던 (과거)"],"go/come + to + ⓥ = 목적"),
("'live + to be + ⓝ'에서 ⓝ에 알맞은 것은?","나이",["직업","장소","취미","이름"],"live to be + 나이"),
("'grow up + to be + ⓝ'에서 ⓝ에 알맞은 것은?","직업",["나이","장소","날씨","이름"],"grow up to be + 직업"),
("빈칸에 알맞은 것은? 'My friend grew up ____ a lawyer.'","to be",["be","to being","for be","to is"],"grow up + to be + 직업")]
TROWS=[dict(S=a,pa=b,pr=c,wp=d,place=e,inf=f,kor=g) for a,b,c,d,e,f,g in C0]
TM=["Yesterday","Last week","Last night","Two days ago"]
def tok(r,t): return f"{t}, {lwx(r['S'])} {r['pa']} {r['place']} to {r['inf']}."
def twrs(r,t):
    S=lwx(r['S']);p,i=r['place'],r['inf']
    return [f"{t}, {S} {r['pr']} {p} to {i}.",f"{t}, {S} {r['wp']} {p} to {i}.",f"{t}, {S} {r['pa']} {p} {i}.",f"{t}, {S} {r['pa']} {p} to {ingp(i)}.",
            f"{t}, {S} {r['pa']} {p} for {i}.",f"{t}, {S} {r['pr']} {p} {i}.",f"{t}, {S} {r['pa']} {p} to {sp(i)}.",f"{t}, {S} {r['pa']} {p} so {i}."]
def t2(r,t,j):
    S=lwx(r['S']);p,i=r['place'],r['inf']; k=j%3
    if k==0: return f"{t}, {S} {r['pr']} {p} to {ingp(i)}.",tok(r,t),'시제 + to 뒤 동사 형태'
    if k==1: return f"{t}, {S} {r['wp']} {p} {i}.",tok(r,t),'과거형 철자 + to 빠짐'
    return f"{t}, {S} {r['pr']} {p} for {i}.",tok(r,t),'시제 + for → to'
OKS=set(ok(r) for r in rows)|set(tok(r,t) for r in TROWS for t in TM)|set(ok(dict(k='C',S=a,v=b,place=e,inf=f)) for a,b,c,d,e,f,g in C0)
cfg=dict(OKS=OKS,rows=rows,ok=ok,wrs=wrs,kor=lambda r:r['kor'],blank=blank,RULE=RULE,ST=ST,CON=CON,KEEP=KEEP,TROWS=TROWS,tok=tok,twrs=twrs,TM=TM,t2=t2)
full=compose(cfg,seed=1121)
os.makedirs('idi',exist_ok=True); finish(full,'idi')
print(sum(1 for i in full if i.get('H') and not i.get('T')),sum(1 for i in full if i.get('T')))
