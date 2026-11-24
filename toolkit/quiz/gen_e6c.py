import sys,os; sys.path.insert(0,'.')
from qlib import *; from lib2 import *
KEEP={"I","Syd","Jack","Mina","Tom","Mr."}
TM=["Yesterday","Last week","Last night","Two days ago"]
R0=[("for","me","read","English books","is","hard","저는 영어책을 읽는 것이 어렵다."),
("for","him","make","a robot","is","difficult","그가 로봇을 만드는 것은 어렵다."),
("for","us","finish","the work","was","important","우리가 그 일을 끝내는 것은 중요했다."),
("for","Jack","ride","a bike","is","easy","잭이 자전거를 타는 것은 쉽다."),
("for","her","learn","math","was","hard","그녀가 수학을 배우는 것은 어려웠다."),
("for","them","use","the phone","is","possible","그들이 전화기를 사용하는 것은 가능하다."),
("for","Mina","sing","a song","was","fun","미나가 노래를 부르는 것은 재미있었다."),
("for","me","get","up early","is","not easy","내가 일찍 일어나는 것은 쉽지 않다."),
("for","you","pass","the test","is","important","네가 시험에 통과하는 것은 중요하다."),
("for","Tom","cook","dinner","was","easy","톰이 저녁을 요리하는 것은 쉬웠다."),
("for","him","climb","the tree","is","dangerous","그가 나무에 오르는 것은 위험하다."),
("for","us","wash","the dishes","was","boring","우리가 설거지를 하는 것은 지루했다."),
("of","her","help","the old man","was","kind","그 노인을 도와준 그녀는 친절했다."),
("of","Syd","give","me a gift","was","nice","나에게 선물을 준 Syd는 착했다."),
("of","him","spit","on the street","was","rude","길에 침을 뱉은 그는 무례했다."),
("of","the girl","get","100 scores","was","smart","100점을 받은 그 소녀는 똑똑했다."),
("of","Jack","say","that","was","foolish","그렇게 말한 잭은 어리석었다."),
("of","you","share","your lunch","is","generous","점심을 나눠 준 너는 너그럽다."),
("of","Mina","tell","a lie","was","bad","거짓말을 한 미나는 나빴다."),
("of","him","open","the door for me","was","polite","나에게 문을 열어 준 그는 예의 발랐다."),
("of","Tom","leave","the dog alone","was","cruel","개를 혼자 둔 톰은 잔인했다."),
("of","her","carry","my bag","was","kind","내 가방을 들어 준 그녀는 친절했다."),
("of","them","wait","for us","is","nice","우리를 기다려 준 그들은 착하다."),
("of","me","forget","her name","was","careless","그녀의 이름을 잊은 나는 부주의했다.")]
rows=[dict(pp=p,who=w,vb=v,rest=r,be=b,adj=a,kor=k,i=i) for i,(p,w,v,r,b,a,k) in enumerate(R0)]
OB={'is':'are','was':'were'}
def core(r,be=None,pp=None,vb=None): return f"it {be or r['be']} {r['adj']} {pp or r['pp']} {r['who']} to {vb or r['vb']} {r['rest']}."
def cap(s): return s[0].upper()+s[1:]
def ok(r): return cap(core(r))
def wrs(r):
    o="of" if r['pp']=="for" else "for"
    return [cap(core(r,pp=o)),cap(core(r,vb=ingp(r['vb']))),cap(core(r,vb=sp(r['vb']))),f"{r['who'][0].upper()+r['who'][1:]} {r['be']} {r['adj']} to {r['vb']} {r['rest']}." if False else f"That {r['be']} {r['adj']} {r['pp']} {r['who']} to {r['vb']} {r['rest']}.",
        cap(core(r,be=OB[r['be']])),cap(f"it {r['be']} {r['adj']} {r['who']} to {r['vb']} {r['rest']}."),f"It {r['be']} {r['adj']} {r['pp']} {r['who']} {r['vb']} {r['rest']}.",f"It {r['be']} {r['adj']} {r['pp']} {r['who']} to to {r['vb']} {r['rest']}."]
def blank(r):
    if r['i']%2==0:
        o="of" if r['pp']=="for" else "for"
        return f"빈칸에 알맞은 것은?\nIt {r['be']} {r['adj']} ____ {r['who']} to {r['vb']} {r['rest']}.",r['pp'],[o,"to","with","at"]
    return f"빈칸에 알맞은 것은?\n____ {r['be']} {r['adj']} {r['pp']} {r['who']} to {r['vb']} {r['rest']}.","It",["To","That","This","He"]
TR=[dict(pp=p,who=w,vb=v,rest=r,adj=a,kor=k,bp='was',bn='is') for (p,w,v,r,b,a,k) in R0[:12]]+[dict(pp=p,who=w,vb=v,rest=r,adj=a,kor=k,bp='was',bn='is') for (p,w,v,r,b,a,k) in R0[12:18]]
def tok(r,t): return f"{t}, it {r['bp']} {r['adj']} {r['pp']} {r['who']} to {r['vb']} {r['rest']}."
def twrs(r,t):
    o="of" if r['pp']=="for" else "for"
    return [f"{t}, it {r['bn']} {r['adj']} {r['pp']} {r['who']} to {r['vb']} {r['rest']}.",f"{t}, it {r['bp']} {r['adj']} {o} {r['who']} to {r['vb']} {r['rest']}.",f"{t}, it were {r['adj']} {r['pp']} {r['who']} to {r['vb']} {r['rest']}.",
            f"{t}, it {r['bp']} {r['adj']} {r['pp']} {r['who']} to {ingp(r['vb'])} {r['rest']}.",f"{t}, it {r['bp']} {r['adj']} {r['pp']} {r['who']} {r['vb']} {r['rest']}.",f"{t}, that {r['bp']} {r['adj']} {r['pp']} {r['who']} to {r['vb']} {r['rest']}.",
            f"{t}, it {r['bp']} {r['adj']} {r['who']} to {r['vb']} {r['rest']}.",f"{t}, it {r['bp']} {r['adj']} {r['pp']} {r['who']} to to {r['vb']} {r['rest']}."]
def t2(r,t,j):
    o="of" if r['pp']=="for" else "for"
    if j%2==0: return f"{t}, it {r['bn']} {r['adj']} {r['pp']} {r['who']} to {r['vb']} {r['rest']}.",tok(r,t),'시제 일치'
    return f"{t}, it {r['bp']} {r['adj']} {o} {r['who']} to {r['vb']} {r['rest']}.",tok(r,t),'for / of 구분'
OKS=set(ok(r) for r in rows)|set(tok(r,t) for r in TR for t in TM)
RULE="It + be ⓥ + C(ⓐ) + for / of + ⓝ + to + ⓥ (ⓝ)"
ST=[("It … to 구문에서 to + ⓥ는 뒤로 이동해요.",1,"S 자리 to + ⓥ → 뒤로 이동"),("S 자리의 to + ⓥ가 뒤로 가면 빈 S 자리에 It을 써요.",1,"It + be ⓥ + C(ⓐ) + to + ⓥ"),
("It … to 구문의 It은 해석하지 않아요.",1,"It은 뜻 X"),("C(ⓐ)가 기준이에요. C에 따라 for 또는 of를 정해요.",1,"C(ⓐ)가 기준"),
("'It is hard for me to read English books.'의 for me는 to read의 의미상의 S예요.",1,"for + ⓝ = 의미상의 S"),("easy, difficult, hard, important 같은 C(ⓐ) 뒤에는 for + ⓝ을 써요.",1,"일 / 상황 설명 C → for + ⓝ"),
("kind, nice, rude, smart 같은 사람의 성격 C(ⓐ) 뒤에는 of + ⓝ을 써요.",1,"성격 C → of + ⓝ"),("'It was kind of her to help the old man.'에서 of her는 의미상의 S예요.",1,"of her = to help의 S"),
("to + ⓥ 앞의 for/of + ⓝ은 생략할 수 있어요.",1,"( ) 생략 가능, 형식 X"),("의미상의 S는 to + ⓥ를 하는 사람(주체)을 나타내요.",1,"to + ⓥ의 주체"),
("'It is kind for her to help me.'는 맞는 문장이에요.",0,"kind → of her"),("'It is hard of me to read.'는 맞는 문장이에요.",0,"hard → for me"),("It … to 구문의 It은 '그것'이라고 해석해요.",0,"It은 해석하지 않음"),
("사람의 성격을 나타내는 C(ⓐ) 뒤에는 for + ⓝ을 써요.",0,"성격 C → of + ⓝ"),("'It is hard for me read English books.'처럼 to를 빼도 돼요.",0,"to + ⓥ 필요")]
CON=[("'It is important ____ you to pass the test.'에 알맞은 것은?","for",["of","to","with"],"important → for + ⓝ"),
("'It was kind ____ her to help the old man.'에 알맞은 것은?","of",["for","to","at"],"kind(성격) → of + ⓝ"),
("의미상의 S를 정하는 기준은?","C(ⓐ)",["S","O","be ⓥ"],"C(ⓐ)가 기준"),
("'It is hard for me to read English books.'에서 It의 해석은?","해석하지 않는다",["그것","이것","그는"],"It은 뜻 X"),
("다음 중 of를 쓰는 C(ⓐ)는?","rude",["easy","hard","important"],"성격 C → of"),
("다음 중 for를 쓰는 C(ⓐ)는?","difficult",["kind","smart","cruel"],"일/상황 C → for"),
("'To read English books is hard for me.'를 It … to 구문으로 바꾼 것은?","It is hard for me to read English books.",["It is hard to for me read English books.","To is hard for me read English books.","It is hard of me to read English books."],"S의 to + ⓥ를 뒤로, 빈자리에 It"),
("의미상의 S가 나타내는 것은?","to + ⓥ를 하는 사람",["be ⓥ를 하는 사람","C(ⓐ)의 뜻","문장의 해석"],"to + ⓥ의 주체"),
("'It was smart of her to get 100 scores.'에서 to get의 의미상의 S는?","her",["It","smart","100 scores"],"of her"),
("It … to 구문 모양으로 알맞은 것은?","It + be ⓥ + C(ⓐ) + to + ⓥ",["It + C + be ⓥ + to + ⓥ","to + ⓥ + It + be ⓥ","be ⓥ + It + C + to + ⓥ"],"It + be ⓥ + C + to + ⓥ")]
cfg=dict(OKS=OKS,rows=rows,ok=ok,wrs=wrs,kor=lambda r:r['kor'],blank=blank,RULE=RULE,ST=ST,CON=CON,KEEP=KEEP,TROWS=TR,tok=tok,twrs=twrs,TM=TM,t2=t2)
full=compose(cfg,seed=1133)[:145]
os.makedirs('e6b_c',exist_ok=True); finish(full,'e6b_c'); print(len(full))
