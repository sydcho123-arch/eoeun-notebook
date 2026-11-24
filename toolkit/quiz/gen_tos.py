import sys,os; sys.path.insert(0,'.')
from qlib import *; from lib2 import *
KEEP={"I","Syd","Tom","Mina","Jisu","Anna","Eva","Mom","Dad"}
def cap(s): return s[0].upper()+s[1:]
def lwx(s): w=s.split(' ',1); return (w[0] if w[0] in KEEP else w[0].lower())+(' '+w[1] if len(w)>1 else '')
R0=[("enter college","I had to study math hard","대학에 들어가기 위해서 나는 수학을 열심히 공부해야 했다."),
("be healthy","Syd ate some food","건강해지기 위해서 Syd는 음식을 좀 먹었다."),
("find treasures","he needs a map","보물을 찾기 위해서 그는 지도가 필요하다."),
("make new friends","he should be kind","새 친구를 사귀기 위해서 그는 친절해야 한다."),
("buy a house","I earned a lot of money","집을 사기 위해서 나는 많은 돈을 벌었다."),
("clean the car","Syd bought a mop","차를 청소하기 위해서 Syd는 걸레를 샀다."),
("catch the bus","she ran fast","버스를 잡기 위해서 그녀는 빨리 달렸다."),
("pass the test","they studied every night","시험에 통과하기 위해서 그들은 매일 밤 공부했다."),
("see the stars","we went to the hill","별을 보기 위해서 우리는 언덕에 갔다."),
("buy some bread","Mina went to the store","빵을 사기 위해서 미나는 가게에 갔다."),
("keep fit","Tom exercises every day","건강을 유지하기 위해서 Tom은 매일 운동한다."),
("save money","I don't buy snacks","돈을 모으기 위해서 나는 간식을 사지 않는다."),
("win the game","our team practiced hard","경기에서 이기기 위해서 우리 팀은 열심히 연습했다."),
("learn English","Jisu watches English videos","영어를 배우기 위해서 지수는 영어 영상을 본다."),
("wake up early","he sets an alarm","일찍 일어나기 위해서 그는 알람을 맞춘다."),
("get a good seat","we arrived early","좋은 자리를 얻기 위해서 우리는 일찍 도착했다."),
("help the old man","Anna carried his bag","그 노인을 돕기 위해서 Anna는 그의 가방을 들어 주었다."),
("make a cake","Mom bought eggs and butter","케이크를 만들기 위해서 엄마는 달걀과 버터를 샀다."),
("cross the river","they built a bridge","강을 건너기 위해서 그들은 다리를 만들었다."),
("read the book","I went to the library","그 책을 읽기 위해서 나는 도서관에 갔다."),
("send a letter","Dad visited the post office","편지를 보내기 위해서 아빠는 우체국에 가셨다."),
("lose weight","she walks every morning","살을 빼기 위해서 그녀는 매일 아침 걷는다."),
("take a photo","Eva used her phone","사진을 찍기 위해서 Eva는 핸드폰을 사용했다."),
("fix the bike","he borrowed a tool","자전거를 고치기 위해서 그는 공구를 빌렸다.")]
rows=[dict(inf=a,main=b,kor=c,form=i%4) for i,(a,b,c) in enumerate(R0)]
PF=['To','To','In order to','In order to']
def build(prefix,inf,main,form_front):
    if form_front: return f"{prefix} {inf}, {lwx(main)}."
    return f"{cap(main)} {prefix.lower()} {inf}." if prefix else f"{cap(main)} {inf}."
def allforms(inf,main): return [build('To',inf,main,1),build('To',inf,main,0).replace('To','To',1),build('In order to',inf,main,1),build('In order to',inf,main,0)]
def ok(r):
    f=r['form']; front=f in (0,2); return build('To' if f<2 else 'In order to',r['inf'],r['main'],front)
def v7(r):
    inf,main,f=r['inf'],r['main'],r['form']; front=f in (0,2); base='To' if f<2 else 'In order to'
    def b(prefix,i2=None):
        i2=i2 or inf
        if front: return (f"{prefix} {i2}, {lwx(main)}." if prefix else f"{i2[0].upper()+i2[1:]}, {lwx(main)}.")
        return f"{cap(main)} {prefix.lower()} {i2}." if prefix else f"{cap(main)} {i2}."
    return [b(''),b(base,ingp(inf)),b('For'),b('So'),b('In order'),b('In order for'),b(base,sp(inf))]
wrs=v7
def blank(r):
    inf,main,f=r['inf'],r['main'],r['form']; front=f in (0,2)
    if f<2: c='To' if front else 'to'; w=['For','So','In order'] + ['In order for']
    else: c='In order to' if front else 'in order to'; w=['In order','In order for','For','So']
    if not front: w=[x.lower() for x in w]
    st=f"빈칸에 알맞은 것은?\n____ {inf}, {lwx(main)}." if front else f"빈칸에 알맞은 것은?\n{cap(main)} ____ {inf}."
    return st,c,w
RULE="to + ⓥ (ad) / In order to + ⓥ = 문장 전체를 꾸며 '~하기 위해서'(목적)"
ST=[("to + ⓥ (ad)는 문장 전체를 꾸며 '~하기 위해서(목적)'라는 뜻으로 쓸 수 있어요.",1,"문장 전체 수식 = ~하기 위해서"),
("'To enter college, I had to study math hard.'는 '대학에 들어가기 위해서 나는 수학을 열심히 공부해야 했다.'라는 뜻이에요.",1,"To enter college = 대학에 들어가기 위해서"),
("'In order to + ⓥ'는 'to + ⓥ'처럼 '~하기 위해서'라는 뜻이에요.",1,"in order to = ~하기 위해서"),
("목적의 to + ⓥ (ad)는 문장 앞으로도 뒤로도 옮겨 쓸 수 있어요.",1,"이동 사용 가능"),
("'Syd ate some food to be healthy.'에서 to be healthy는 문장 전체를 꾸며요.",1,"Syd ate some food 전체를 수식"),
("'I earned a lot of money in order to buy a house.'는 맞는 문장이에요.",1,"in order to + 동사원형"),
("'In order to make new friends, he should be kind.'는 맞는 문장이에요.",1,"In order to + 동사원형, S + V"),
("목적의 to + ⓥ (ad)를 문장 뒤로 옮길 때는 콤마(,)를 쓰지 않아요.",1,"뒤로 가면 콤마 ✗"),
("'To find treasures, he needs a map.'에서 to find treasures는 '보물을 찾기 위해서'라는 뜻이에요.",1,"to find = 찾기 위해서"),
("to 뒤에는 동사원형을 써요.",1,"to + 동사원형"),
("'To entering college, I had to study.'처럼 to 뒤에 -ing를 써도 돼요.",0,"to 뒤는 동사원형 → To enter"),
("'In order make new friends'처럼 in order 뒤에 to를 빼도 돼요.",0,"in order to 로 써요"),
("'For enter college'처럼 for + 동사원형으로 목적을 나타낼 수 있어요.",0,"목적은 to + 동사원형 / in order to + 동사원형"),
("목적의 to + ⓥ (ad)는 문장 앞에만 쓸 수 있고 뒤로 옮길 수 없어요.",0,"뒤로도 옮길 수 있어요"),
("목적의 to + ⓥ (ad)가 있어야만 문장이 완성돼요.",0,"수식어라 없어도 문장이 돼요"),
("'in order to buy a house'는 '집을 샀기 때문에'라는 뜻이에요.",0,"집을 사기 위해서")]
CON=[("'Syd ate some food to be healthy.'에서 to be healthy가 꾸미는 것은?","문장 전체 (Syd ate some food)",["food만","Syd만","ate만"],"목적의 to + ⓥ는 문장 전체를 수식"),
("'To find treasures, he needs a map.'의 해석으로 알맞은 것은?","보물을 찾기 위해서 그는 지도가 필요하다.",["보물을 찾아서 그는 지도를 샀다.","보물은 그의 지도가 필요하다.","그는 지도를 찾기 위해서 보물이 필요하다.","보물을 찾는 그는 지도다."],"To find treasures = 보물을 찾기 위해서"),
("'~하기 위해서'(목적)와 같은 뜻으로 to + ⓥ 대신 쓸 수 있는 것은?","in order to + ⓥ",["for + ⓥ","so + ⓥ","in order + ⓥ","to + ⓥing"],"in order to + 동사원형"),
("빈칸에 알맞은 것은? 'I earned a lot of money ____ buy a house.'","in order to",["in order","in order for","for","so"],"in order to + 동사원형"),
("'Syd bought a mop to clean the car.'에서 to clean the car를 문장 앞으로 보낸 문장은?","To clean the car, Syd bought a mop.",["To clean the car Syd, bought a mop.","Syd bought, to clean the car a mop.","To cleaning the car, Syd bought a mop.","For clean the car, Syd bought a mop."],"To + ⓥ, S + V."),
("'In order to make new friends, he should be kind.'에서 In order to make new friends의 뜻은?","새 친구를 사귀기 위해서",["새 친구를 사귀어서 기쁜","새 친구들 때문에","새 친구를 사귀는 것은","새 친구를 사귄 후에"],"in order to = ~하기 위해서"),
("목적(~하기 위해서)의 to 뒤에 오는 동사의 형태는?","동사원형",["-ing형","과거형","-s형","과거분사형"],"to + 동사원형"),
("목적의 to + ⓥ (ad)를 문장 뒤로 옮길 때 알맞은 쓰기 방법은?","콤마(,) 없이 문장 뒤에 써요",["콤마(,)를 꼭 써요","to를 빼고 써요","문장 맨 앞에서만 써요","for로 바꿔 써요"],"뒤로 가면 콤마 ✗"),
("다음 중 문장 전체를 꾸며 '~하기 위해서'로 해석하는 문장은?","Syd bought a mop to clean the car.",["I am glad to see you.","They are sad to break the window.","She was surprised to meet a mayor.","Syd is happy to play games."],"나머지는 감정 형용사 ⓐ를 꾸며 '~해서'"),
("'I went to the library to read the book.'에서 to read the book의 해석은?","그 책을 읽기 위해서",["그 책을 읽어서 기쁜","그 책을 읽는","그 책을 읽은 후에","그 책 때문에"],"to read the book = 읽기 위해서")]
T0=[("enter college","I studied math hard","I study math hard","I studyed math hard","대학에 들어가기 위해서 나는 수학을 열심히 공부했다."),
("be healthy","Syd ate some food","Syd eats some food","Syd eated some food","건강해지기 위해서 Syd는 음식을 좀 먹었다."),
("catch the bus","she ran fast","she runs fast","she runned fast","버스를 잡기 위해서 그녀는 빨리 달렸다."),
("buy some bread","Mina went to the store","Mina goes to the store","Mina goed to the store","빵을 사기 위해서 미나는 가게에 갔다."),
("pass the test","they studied every night","they study every night","they studyed every night","시험에 통과하기 위해서 그들은 매일 밤 공부했다."),
("see the stars","we went to the hill","we go to the hill","we goed to the hill","별을 보기 위해서 우리는 언덕에 갔다."),
("clean the car","Syd bought a mop","Syd buys a mop","Syd buyed a mop","차를 청소하기 위해서 Syd는 걸레를 샀다."),
("win the game","our team practiced hard","our team practices hard","our team practiceed hard","경기에서 이기기 위해서 우리 팀은 열심히 연습했다."),
("get a good seat","we came early","we come early","we comed early","좋은 자리를 얻기 위해서 우리는 일찍 왔다."),
("make a cake","Mom bought eggs and butter","Mom buys eggs and butter","Mom buyed eggs and butter","케이크를 만들기 위해서 엄마는 달걀과 버터를 샀다."),
("read the book","I went to the library","I go to the library","I goed to the library","그 책을 읽기 위해서 나는 도서관에 갔다."),
("take a photo","Eva used her phone","Eva uses her phone","Eva useed her phone","사진을 찍기 위해서 Eva는 핸드폰을 사용했다.")]
TROWS=[dict(inf=a,pa=b,pr=c,wp=d,kor=e) for a,b,c,d,e in T0]
TM=["Yesterday","Last week","Last night","Two days ago"]
def tok(r,t): return f"{t}, {lwx(r['pa'])} to {r['inf']}."
def twrs(r,t):
    i=r['inf']
    return [f"{t}, {lwx(r['pr'])} to {i}.",f"{t}, {lwx(r['pa'])} {i}.",f"{t}, {lwx(r['pa'])} to {ingp(i)}.",f"{t}, {lwx(r['pa'])} for {i}.",
            f"{t}, {lwx(r['wp'])} to {i}.",f"{t}, {lwx(r['pr'])} {i}.",f"{t}, {lwx(r['pa'])} in order {i}.",f"{t}, {lwx(r['pa'])} to {sp(i)}."]
def t2(r,t,j):
    i=r['inf']; k=j%3
    if k==0: return f"{t}, {lwx(r['pr'])} to {ingp(i)}.",tok(r,t),'시제 + to 뒤 동사 형태'
    if k==1: return f"{t}, {lwx(r['wp'])} {i}.",tok(r,t),'과거형 철자 + to 빠짐'
    return f"{t}, {lwx(r['pr'])} for {i}.",tok(r,t),'시제 + for → to'
OKS=set()
for r in rows:
    inf,main=r['inf'],r['main']
    for pf,fr in [('To',1),('To',0),('In order to',1),('In order to',0)]: OKS.add(build(pf,inf,main,fr))
OKS|=set(tok(r,t) for r in TROWS for t in TM)
cfg=dict(OKS=OKS,rows=rows,ok=ok,wrs=wrs,kor=lambda r:r['kor'],blank=blank,RULE=RULE,ST=ST,CON=CON,KEEP=KEEP,TROWS=TROWS,tok=tok,twrs=twrs,TM=TM,t2=t2)
full=compose(cfg,seed=1120)
os.makedirs('tos',exist_ok=True); finish(full,'tos')
print(sum(1 for i in full if i.get('H') and not i.get('T')),sum(1 for i in full if i.get('T')))
