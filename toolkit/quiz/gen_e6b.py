import sys,os; sys.path.insert(0,'.')
from qlib import *; from lib2 import *
KEEP={"I","Syd","Jack","Mina","Tom","Mr."}
def lwx(s): w=s.split(' ',1); return (w[0] if w[0] in KEEP else w[0].lower())+(' '+w[1] if len(w)>1 else '')
TM=["Yesterday","Last week","Last night","Two days ago"]
# ---------- sets A / B : To + v (n) is/was C ----------
def mkTo(R0,RULE,ST,CON,seed,outd,mode):
    rows=[dict(vb=a,rest=b,be=c,adj=d,kor=e,i=i) for i,(a,b,c,d,e) in enumerate(R0)]
    def ph(r): return f"To {r['vb']} {r['rest']}".strip()
    def ok(r): return f"{ph(r)} {r['be']} {r['adj']}."
    OB={'is':'are','was':'were'}
    def wrs(r):
        vb,rest,be,adj=r['vb'],r['rest'],r['be'],r['adj']
        return [f"To {ingp(vb)} {rest} {be} {adj}.",f"To {sp(vb)} {rest} {be} {adj}.",f"To {vb} {rest} {OB[be]} {adj}.",f"To {vb} {rest} {adj}.",
                f"For {vb} {rest} {be} {adj}.",f"That {vb} {rest} {be} {adj}.",f"To {vb} {rest} to {be} {adj}.",f"To to {vb} {rest} {be} {adj}."]
    def blank(r):
        if r['i']%2==0: return f"빈칸에 알맞은 것은?\n____ {r['vb']} {r['rest']} {r['be']} {r['adj']}.","To",["For","That","At","Of"]
        return f"빈칸에 알맞은 것은?\nTo {r['vb']} {r['rest']} ____ {r['adj']}.",r['be'],[OB[r['be']],"be" if r['be']!='be' else "am","to"]+(["are"] if False else ["being"])
    TR=[dict(vb=a,rest=b,bp='was',bn='is',adj=d,kor=e) for (a,b,c,d,e) in R0[:12]]
    def tok(r,t): return f"{t}, to {r['vb']} {r['rest']} {r['bp']} {r['adj']}."
    def twrs(r,t): 
        vb,rest=r['vb'],r['rest']
        return [f"{t}, to {vb} {rest} {r['bn']} {r['adj']}.",f"{t}, to {ingp(vb)} {rest} {r['bp']} {r['adj']}.",f"{t}, to {vb} {rest} were {r['adj']}.",f"{t}, to {vb} {rest} {r['adj']}.",
                f"{t}, for {vb} {rest} {r['bp']} {r['adj']}.",f"{t}, that {vb} {rest} {r['bp']} {r['adj']}.",f"{t}, to {sp(vb)} {rest} {r['bp']} {r['adj']}.",f"{t}, to to {vb} {rest} {r['bp']} {r['adj']}."]
    def t2(r,t,j):
        k=j%2
        if k==0: return f"{t}, to {ingp(r['vb'])} {r['rest']} {r['bn']} {r['adj']}.",tok(r,t),'시제 + to 뒤 동사 형태'
        return f"{t}, to {r['vb']} {r['rest']} were {r['adj']}.",tok(r,t),'be동사 일치'
    OKS=set(ok(r) for r in rows)|set(tok(r,t) for r in TR for t in TM)
    cfg=dict(OKS=OKS,rows=rows,ok=ok,wrs=wrs,kor=lambda r:r['kor'],blank=blank,RULE=RULE,ST=ST,CON=CON,KEEP=KEEP,TROWS=TR,tok=tok,twrs=twrs,TM=TM,t2=t2)
    full=compose(cfg,seed=seed)[:145]
    os.makedirs(outd,exist_ok=True); finish(full,outd); print(outd,len(full))
# set A rows: 24
A0=[("play","games","is","fun","게임을 하는 것은 재미있다."),("make","a friend","is","hard","친구를 사귀는 것은 어렵다."),("help","the girl","is","not good","그 소녀를 돕는 것은 좋지 않다."),
("read","books","is","useful","책을 읽는 것은 유용하다."),("ride","a bike","was","exciting","자전거를 타는 것은 신났다."),("learn","English","is","important","영어를 배우는 것은 중요하다."),
("swim","in the sea","was","dangerous","바다에서 수영하는 것은 위험했다."),("clean","the room","is","easy","방을 청소하는 것은 쉽다."),("watch","TV","was","boring","TV를 보는 것은 지루했다."),
("drink","water","is","healthy","물을 마시는 것은 건강에 좋다."),("sing","a song","was","fun","노래를 부르는 것은 재미있었다."),("climb","a tree","is","difficult","나무에 오르는 것은 어렵다."),
("take","a walk","is","good","산책을 하는 것은 좋다."),("write","a letter","was","hard","편지를 쓰는 것은 어려웠다."),("eat","vegetables","is","important","채소를 먹는 것은 중요하다."),
("use","a phone","is","easy","전화기를 사용하는 것은 쉽다."),("meet","new friends","was","exciting","새 친구를 만나는 것은 신났다."),("cook","dinner","is","fun","저녁을 요리하는 것은 재미있다."),
("draw","a picture","was","easy","그림을 그리는 것은 쉬웠다."),("fix","a bike","is","difficult","자전거를 고치는 것은 어렵다."),("walk","the dog","is","good","개를 산책시키는 것은 좋다."),
("jump","rope","was","fun","줄넘기를 하는 것은 재미있었다."),("visit","Jeju","is","exciting","제주를 방문하는 것은 신난다."),("save","money","was","important","돈을 저축하는 것은 중요했다.")]
STA=[("동사원형 앞에 to를 붙이면 to + ⓥ가 돼요.",1,"to + ⓥ"),("to + ⓥ는 ⓝ(명사) · ⓐ(형용사) · ⓓ(부사) 역할을 할 수 있어요.",1,"to + ⓥ = ⓝ / ⓐ / ⓓ 역할"),
("to + ⓥ의 ⓥ는 의미가 있어요.",1,"ⓥ의 의미는 있음"),("to + ⓥ의 ⓥ는 항상 원형이에요.",1,"to + 동사원형"),("'To play games is fun.'은 '게임을 하는 것은 재미있다.'라는 뜻이에요.",1,"To play games = 게임을 하는 것"),
("'Syd plays games.'의 plays를 to play로 바꾸면 '게임을 하는 것'이 돼요.",1,"ⓥ → to + ⓥ"),("'To make a friend is hard.'에서 To make a friend는 S 자리예요.",1,"to + ⓥ가 S 자리"),
("to + ⓥ 뒤의 내용은 생략할 수도 있어요.",1,"뒤는 생략 가능 ( )"),("'To help the girl is not good.'은 '그 소녀를 돕는 것은 좋지 않다.'라는 뜻이에요.",1,"to help the girl = 그 소녀를 돕는 것"),
("to + ⓥ의 ⓥ는 주어에 따라 -s를 붙여요.",0,"항상 원형"),("'To plays games is fun.'은 맞는 문장이에요.",0,"to + 동사원형: To play games"),("to + ⓥ는 ⓝ 역할만 할 수 있어요.",0,"ⓝ / ⓐ / ⓓ 모두 가능"),
("'To make a friend is hard.'의 To make a friend는 '친구를 사귀기 위해서'라는 뜻이에요.",0,"친구를 사귀는 것 (S 자리)"),("to + ⓥ의 ⓥ는 의미가 없어요.",0,"ⓥ의 의미는 있음"),("'To help the girl' 앞에 for를 붙여 'For help the girl is not good.'이라고 써도 돼요.",0,"To help the girl")]
CONA=[("to + ⓥ가 할 수 있는 역할이 아닌 것은?","ⓒon (접속사)",["ⓝ (명사)","ⓐ (형용사)","ⓓ (부사)"],"to + ⓥ = ⓝ / ⓐ / ⓓ"),
("'To play games is fun.'에서 To play games의 해석은?","게임을 하는 것",["게임을 하기 위해서","게임을 하는 사람","게임이었던"],"to + ⓥ (ⓝ) = ~하는 것"),
("'Jack helps the girl.'을 'to + ⓥ'로 바꾼 것은?","To help the girl",["To helps the girl","To helping the girl","For help the girl"],"to + 동사원형"),
("to + ⓥ에서 ⓥ의 모양은?","동사원형",["ⓥ-s","ⓥ-ing","ⓥ-ed"],"항상 원형"),
("'To make a friend is hard.'에서 S 자리에 있는 것은?","To make a friend",["is","hard","a friend"],"to + ⓥ가 S"),
("다음 중 알맞은 문장은?","To read books is useful.",["To reads books is useful.","To reading books is useful.","To read books useful."],"To + 원형 + be + C"),
("to + ⓥ 뒤에 오는 말은 어떻게 할 수 있을까요?","생략할 수 있다",["반드시 써야 한다","-ing를 붙인다","대문자로 쓴다"],"뒤는 생략 가능 ( )"),
("'To help the girl is not good.'의 is not good은?","be ⓥ + C",["S","O","P"],"be ⓥ + C (a)"),
("빈칸에 알맞은 것은? '____ ride a bike was exciting.'","To",["For","That","At","Of"],"To ride a bike = 자전거를 타는 것"),
("'Syd makes a friend.'의 makes a friend를 S 자리로 보낼 때 알맞은 것은?","To make a friend",["To makes a friend","To making a friend","Make a friend to"],"to + 원형")]
mkTo(A0,"to + ⓥ (ⓝ)가 S 자리에 오면 '~하는 것은'이라고 해석해요",STA,CONA,1131,'e6b_a','A')
# ---------- set B ----------
B0=[("find","a key","is","difficult","열쇠를 찾는 것은 어렵다."),("earn","money","is","so hard","돈을 버는 것은 정말 어렵다."),("help","my mom","was","good","엄마를 돕는 것은 좋았다."),
("use","a phone quietly","is","important","전화기를 조용히 사용하는 것은 중요하다."),("play","the guitar","was","exciting","기타를 치는 것은 신났다."),("keep","a diary","is","hard","일기를 쓰는 것은 어렵다."),
("get","up early","is","not easy","일찍 일어나는 것은 쉽지 않다."),("make","a cake","was","fun","케이크를 만드는 것은 재미있었다."),("lose","weight","is","difficult","살을 빼는 것은 어렵다."),
("catch","a fish","was","exciting","물고기를 잡는 것은 신났다."),("buy","a house","is","hard","집을 사는 것은 어렵다."),("speak","English","is","important","영어를 말하는 것은 중요하다."),
("train","a dog","was","difficult","개를 훈련시키는 것은 어려웠다."),("wash","the dishes","is","boring","설거지를 하는 것은 지루하다."),("fly","a kite","was","fun","연을 날리는 것은 재미있었다."),
("pass","the test","is","hard","시험에 통과하는 것은 어렵다."),("grow","tomatoes","was","interesting","토마토를 키우는 것은 흥미로웠다."),("solve","the quiz","is","not easy","퀴즈를 푸는 것은 쉽지 않다."),
("build","a robot","was","exciting","로봇을 만드는 것은 신났다."),("read","a long book","is","hard","긴 책을 읽는 것은 어렵다."),("clean","the park","was","good","공원을 청소하는 것은 좋았다."),
("paint","a wall","is","difficult","벽을 칠하는 것은 어렵다."),("plant","a tree","was","good","나무를 심는 것은 좋았다."),("cross","the river","is","dangerous","강을 건너는 것은 위험하다.")]
STB=[("to + ⓥ(ⓝ)가 S 자리에 오면 뒤의 be ⓥ는 단수예요.",1,"행동은 셀 수 없다 → be ⓥ 단수"),("'To find a key is difficult.'의 is는 단수 be ⓥ예요.",1,"to find a key = 하나의 행동 → is"),
("ⓝ의 역할은 이름 · 직업 · 수 관련 표현이에요.",1,"ⓝ = 이름 / 직업 / 수 관련 표현"),("'To earn money is so hard.'는 '돈을 버는 것은 정말 어렵다.'라는 뜻이에요.",1,"to earn money = 돈을 버는 것"),
("S 위치에 있는 to + ⓥ 뒤 ⓝ(목적어)은 생략할 수 있어요.",1,"뒤의 ⓝ 생략 가능"),("'To help my mom was good.'은 과거 이야기라서 was를 써요.",1,"과거 → was"),
("to + ⓥ - S 자리 문장은 'to + ⓥ + be ⓥ + C(ⓐ)' 모양이에요.",1,"to + ⓥ + be ⓥ + C"),("'To play the guitar was exciting.'은 '기타를 치는 것은 신났다.'라는 뜻이에요.",1,"to play the guitar = 기타를 치는 것"),
("'To use a phone quietly is important.'의 to use는 원형을 쓴 거예요.",1,"to + 동사원형"),("'To find a key are difficult.'처럼 are를 써요.",0,"단수 → is"),("to + ⓥ가 S이면 be ⓥ는 복수로 써요.",0,"단수"),
("'To earn money is so hard.'에서 hard는 ⓝ(명사)예요.",0,"hard = C (ⓐ)"),("'To help my mom were good.'에서 were는 알맞아요.",0,"was (단수, 과거)"),
("'To use a phone quietly is important.'은 '전화기를 조용히 사용하기 위해서'라는 뜻이에요.",0,"전화기를 조용히 사용하는 것은 (S 자리)"),("'To plays the guitar was exciting.'은 맞는 문장이에요.",0,"to + 원형: To play")]
CONB=[("to + ⓥ가 S일 때 be ⓥ는?","단수 (is / was)",["복수 (are / were)","항상 am","항상 be"],"행동은 셀 수 없다 → 단수"),
("'To find a key is difficult.'의 해석은?","열쇠를 찾는 것은 어렵다.",["열쇠를 찾기 위해서 어렵다.","열쇠는 어렵게 찾았다.","열쇠를 찾는 사람은 어렵다."],"to find a key = 열쇠를 찾는 것"),
("ⓝ의 역할이 아닌 것은?","동작 꾸미기",["이름","직업","수 관련 표현"],"ⓝ = 이름 / 직업 / 수 관련 표현"),
("'To help my mom was good.'에서 was를 쓴 이유는?","과거 + 단수 S",["복수 S라서","to 때문에","C가 명사라서"],"과거, 단수 → was"),
("'To earn money is so hard.'에서 C(ⓐ)는?","so hard",["To earn","money","is"],"be ⓥ + C"),
("S 위치에 있는 to + ⓥ 형태는?","to + ⓥ + (ⓝ) + be ⓥ + C(ⓐ)",["be ⓥ + to + ⓥ","C + to + ⓥ + be ⓥ","to + ⓥ + Con"],"S 자리 모양"),
("다음 중 알맞은 문장은?","To play the guitar was exciting.",["To play the guitar were exciting.","To plays the guitar was exciting.","To playing the guitar was exciting."],"단수 was + to 원형"),
("to + ⓥ 뒤의 ⓝ은 어떻게 할 수 있나요?","생략할 수 있다",["반드시 써야 한다","복수로 바꾼다","앞으로 보낸다"],"생략 가능 ( )"),
("빈칸에 알맞은 것은? 'To use a phone quietly ____ important.'","is",["are","am","be"],"to + ⓥ → 단수 is"),
("빈칸에 알맞은 것은? 'To ____ money is so hard.'","earn",["earns","earning","earned"],"to + 동사원형")]
mkTo(B0,"to + ⓥ (ⓝ)가 S 자리일 때 be ⓥ는 단수예요",STB,CONB,1132,'e6b_b','B')
