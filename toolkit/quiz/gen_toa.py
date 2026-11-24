import sys; sys.path.insert(0,'.')
from qlib import *; from lib2 import *
KEEP={"I","Syd","Tom","Mina","Jisu","Sam","Anna","Mr.","Eva","Dad"}
R0=[("I","am","glad","see","you","나는 너를 만나서 기쁘다."),("Syd","is","happy","play","games","Syd는 게임을 해서 행복하다."),
("They","are","sad","break","the window","그들은 창문을 깨서 슬프다."),("She","was","surprised","meet","a mayor","그녀는 시장을 만나서 놀랐다."),
("Tom","is","excited","visit","Jeju","Tom은 제주에 가서 신이 난다."),("We","are","proud","win","the game","우리는 경기에서 이겨서 자랑스럽다."),
("Mina","was","happy","get","a gift","미나는 선물을 받아서 기뻤다."),("He","is","sorry","hear","the news","그는 그 소식을 들어서 유감이다."),
("The boys","were","glad","find","the dog","소년들은 개를 찾아서 기뻤다."),("My mom","is","pleased","see","my grades","엄마는 내 성적을 보고 기쁘시다."),
("Jisu","was","sad","leave","her friends","지수는 친구들을 떠나서 슬펐다."),("I","was","angry","lose","my key","나는 열쇠를 잃어버려서 화가 났다."),
("Sam","is","thankful","have","good friends","Sam은 좋은 친구들이 있어서 감사하다."),("You","are","lucky","meet","him","너는 그를 만나서 운이 좋다."),
("Anna","was","scared","see","a snake","Anna는 뱀을 봐서 무서웠다."),("The kids","are","happy","ride","bikes","아이들은 자전거를 타서 행복하다."),
("We","were","surprised","hear","the noise","우리는 그 소리를 듣고 놀랐다."),("Mr. Kim","is","glad","teach","us","김 선생님은 우리를 가르쳐서 기쁘시다."),
("I","am","sad","say","goodbye","나는 작별 인사를 해서 슬프다."),("Dad","was","happy","cook","dinner","아빠는 저녁을 요리해서 행복하셨다."),
("Eva","is","excited","join","the club","Eva는 동아리에 가입해서 신이 난다."),("They","were","proud","build","the house","그들은 집을 지어서 자랑스러웠다.")]
rows=[dict(S=a,be=b,adj=c,v=d,rest=e,kor=f) for a,b,c,d,e,f in R0]
WB={'am':'is','is':'are','are':'is','was':'were','were':'was'}
def ok(r): return f"{r['S']} {r['be']} {r['adj']} to {r['v']} {r['rest']}."
def wrs(r):
    S,be,adj,v,rest=r['S'],r['be'],r['adj'],r['v'],r['rest']
    return [f"{S} {be} {adj} {v} {rest}.",f"{S} {be} {adj} to {sform(v)} {rest}.",f"{S} {adj} to {v} {rest}.",
            f"{S} {WB[be]} {adj} to {v} {rest}.",f"{S} {be} {adj} for {v} {rest}.",f"{S} {be} {adj} to {ing(v)} {rest}.",f"{S} {be} {adj} that {v} {rest}."]
def blank(r):
    st=f"빈칸에 알맞은 것은?\n{r['S']} {r['be']} {r['adj']} ____ {r['rest']}."
    v=r['v']; return st,f"to {v}",[v,f"to {ing(v)}",f"for {v}",f"to {sform(v)}"]
RULE="ⓐ(감정 형용사) 뒤의 to + ⓥ (ad)는 ⓐ를 꾸며 '~해서'(이유·원인)"
ST=[("to + ⓥ (ad)가 ⓐ를 꾸며 줄 때는 '~해서'라고 해석해요.",1,"감정 형용사 뒤 to + ⓥ = ~해서"),
("glad, happy, sad, surprised 같은 감정 형용사 뒤에 to + ⓥ를 쓸 수 있어요.",1,"감정 형용사 + to + ⓥ"),
("'I am glad to see you.'의 to see는 glad를 꾸며요.",1,"to see you가 glad(ⓐ)를 수식"),
("to + ⓥ (ad)는 없어도 문장이 되는 꾸며 주는 말이에요.",1,"수식어는 빼도 문장이 성립"),
("'She was surprised to meet a mayor.'는 '그녀는 시장을 만나서 놀랐다.'라는 뜻이에요.",1,"surprised to meet = 만나서 놀랐다"),
("to 뒤에는 항상 동사원형을 써요.",1,"to + 동사원형"),
("'S + be + ⓐ + to + ⓥ'에는 be동사가 꼭 있어야 해요.",1,"be + ⓐ가 문장의 중심"),
("'Syd is happy to play games.'는 'Syd는 게임을 해서 행복하다.'라는 뜻이에요.",1,"happy to play games = 게임을 해서 행복"),
("'to + ⓥ'의 ⓥ에는 주어에 따라 -s를 붙여요.",0,"to 뒤는 항상 동사원형이에요 (to sees ✗)"),
("'I am glad to seeing you.'처럼 to 뒤에 -ing를 써도 돼요.",0,"to 뒤는 동사원형 → to see"),
("ⓐ 뒤의 to + ⓥ (ad)는 명사를 꾸며요.",0,"여기서는 형용사 ⓐ를 꾸며요"),
("감정 형용사 뒤의 to + ⓥ는 '~하기 위해서(목적)'로만 해석해요.",0,"이 경우는 '~해서(이유·원인)'"),
("'They are sad to break the window.'의 to break는 '깨기 위해서'라는 뜻이에요.",0,"깨서(이유) 슬프다"),
("'I glad to see you.'처럼 be동사를 빼도 맞는 문장이에요.",0,"be동사가 필요해요: I am glad ..."),
("to + ⓥ (ad)는 문장에 꼭 필요한 보어예요.",0,"보어는 ⓐ(glad 등), to + ⓥ는 수식어")]
CON=[("'I am glad to see you.'에서 to see you의 역할은?","형용사 glad를 꾸며요",["명사를 꾸며요","주어 역할을 해요","동사 am을 꾸며요","목적어 역할을 해요"],"to see you → glad(ⓐ)를 수식"),
("'Syd is happy to play games.'에서 to play games의 해석은?","게임을 해서",["게임을 하는","게임을 하는 것은","게임을 하면","게임을 했던"],"happy to play games → 게임을 해서 행복"),
("다음 중 to + ⓥ (ad)가 꾸며 줄 수 있는 감정 형용사는?","glad",["book","run","table","quickly"],"glad(기쁜)는 감정 형용사"),
("'S + be + ⓐ + to + ⓥ'에서 to 뒤에 오는 동사의 형태는?","동사원형",["-ing형","과거형","3인칭 단수형(-s)","과거분사형"],"to + 동사원형"),
("다음 중 감정 형용사가 아닌 것은?","tall",["glad","happy","sad","surprised"],"tall(키가 큰)은 감정이 아니에요"),
("'She was surprised to meet a mayor.'에서 '~해서'의 뜻을 나타내는 부분은?","to meet a mayor",["She was","surprised","a mayor","was surprised"],"to meet a mayor = (시장을) 만나서"),
("감정 형용사를 꾸미는 to + ⓥ (ad)의 알맞은 해석은?","~해서 (이유·원인)",["~하는 (명사 꾸밈)","~하는 것은 (주어 역할)","~하기 위해서 (목적)","~했던 (과거)"],"감정 형용사 + to + ⓥ → ~해서"),
("빈칸에 알맞은 형용사는? 'They are ____ to break the window.' (창문을 깨서 슬프다)","sad",["quick","tall","cold","heavy"],"깨서 슬프다 → sad"),
("'Syd is happy to play games.'에서 (ad)에 해당하는 부분은?","to play games",["Syd is","is happy","happy","Syd"],"to play games가 (ad)"),
("to + ⓥ (ad)를 빼도 문장이 완성되는 이유는?","꾸며 주는 말(수식어)이라서",["주어라서","목적어라서","동사라서","보어라서"],"수식어는 없어도 문장이 성립")]
# ---- T
P={"I":"am","Syd":"is","They":"are","She":"is","Tom":"is","We":"are","Mina":"is","The boys":"are","Jisu":"is","Anna":"is","Dad":"is"}
T0=[("I","was","glad","see","saw","you","나는 너를 만나서 기뻤다."),("Syd","was","happy","play","played","games","Syd는 게임을 해서 행복했다."),
("They","were","sad","break","broke","the window","그들은 창문을 깨서 슬펐다."),("She","was","surprised","meet","met","a mayor","그녀는 시장을 만나서 놀랐다."),
("Tom","was","excited","visit","visited","Jeju","Tom은 제주에 가서 신이 났다."),("We","were","proud","win","won","the game","우리는 경기에서 이겨서 자랑스러웠다."),
("Mina","was","happy","get","got","a gift","미나는 선물을 받아서 기뻤다."),("The boys","were","glad","find","found","the dog","소년들은 개를 찾아서 기뻤다."),
("Jisu","was","sad","leave","left","her friends","지수는 친구들을 떠나서 슬펐다."),("Anna","was","scared","see","saw","a snake","Anna는 뱀을 봐서 무서웠다."),
("I","was","angry","lose","lost","my key","나는 열쇠를 잃어버려서 화가 났다."),("Dad","was","happy","cook","cooked","dinner","아빠는 저녁을 요리해서 행복하셨다.")]
TROWS=[dict(S=a,bp=b,adj=c,v=d,pa=e,rest=f,kor=g,bn=P[a]) for a,b,c,d,e,f,g in T0]
TM=["yesterday","last week","last night","two days ago"]
def tok(r,t): return f"{r['S']} {r['bp']} {r['adj']} to {r['v']} {r['rest']} {t}."
def twrs(r,t):
    S,bp,bn,adj,v,pa,rest=r['S'],r['bp'],r['bn'],r['adj'],r['v'],r['pa'],r['rest']
    return [f"{S} {bn} {adj} to {v} {rest} {t}.",f"{S} {bp} {adj} to {pa} {rest} {t}.",f"{S} {WB[bp]} {adj} to {v} {rest} {t}.",
            f"{S} {bp} {adj} {v} {rest} {t}.",f"{S} {bp} {adj} to {ing(v)} {rest} {t}.",f"{S} {bn} {adj} to {pa} {rest} {t}.",
            f"{S} {adj} to {v} {rest} {t}.",f"{S} {bp} {adj} for {v} {rest} {t}."]
def t2(r,t,j):
    S,bp,bn,adj,v,pa,rest=r['S'],r['bp'],r['bn'],r['adj'],r['v'],r['pa'],r['rest']
    k=j%3
    if k==0: return f"{S} {bn} {adj} to {pa} {rest} {t}.",tok(r,t),'시제 + to 뒤 동사 형태'
    if k==1: return f"{S} {WB[bp]} {adj} {v} {rest} {t}.",tok(r,t),'be동사 일치 + to 빠짐'
    return f"{S} {bn} {adj} to {ing(v)} {rest} {t}.",tok(r,t),'시제 + to 뒤 동사 형태'
OKS=set(ok(r) for r in rows)|set(tok(r,t) for r in TROWS for t in TM)
cfg=dict(OKS=OKS,rows=rows,ok=ok,wrs=wrs,kor=lambda r:r['kor'],blank=blank,RULE=RULE,ST=ST,CON=CON,KEEP=KEEP,TROWS=TROWS,tok=tok,twrs=twrs,TM=TM,t2=t2)
full=compose(cfg)
finish(full,'/home/claude/work/m1b_q/toa'.rstrip('/')) if False else None
import os; os.makedirs('toa',exist_ok=True); finish(full,'toa')
print(sum(1 for i in full if i.get('H') and not i.get('T')),sum(1 for i in full if i.get('T')))
