import sys,os; sys.path.insert(0,'.')
from qlib import *; from lib2 import *
KEEP={"I","Syd","Tom","Mina","Jisu","Anna","Eva","Sam","Dad","Mr."}
def lwx(s): w=s.split(' ',1); return (w[0] if w[0] in KEEP else w[0].lower())+(' '+w[1] if len(w)>1 else '')
R0=[("I","thought","my girlfriend","was so nice","나는 내 여자친구가 아주 착하다고 생각했다."),("Syd","said","his son","sang a song well","Syd는 그의 아들이 노래를 잘 불렀다고 말했다."),
("They","suggest","the people","should clean the park","그들은 사람들이 공원을 청소해야 한다고 제안한다."),("She","understood","he","loved his dog","그녀는 그가 그의 개를 사랑한다는 것을 이해했다."),
("We","believe","our team","can win the game","우리는 우리 팀이 경기에서 이길 수 있다고 믿는다."),("Tom","knows","she","lives in Seoul","Tom은 그녀가 서울에 산다는 것을 안다."),
("Mina","realized","the box","was empty","미나는 그 상자가 비어 있다는 것을 깨달았다."),("My mom","agreed","I","should sleep early","엄마는 내가 일찍 자야 한다는 데 동의했다."),
("The boy","said","his dog","was sick","그 소년은 그의 개가 아프다고 말했다."),("I","know","this song","is popular","나는 이 노래가 인기 있다는 것을 안다."),
("Jisu","thinks","math","is difficult","지수는 수학이 어렵다고 생각한다."),("They","believed","the news","was true","그들은 그 소식이 사실이라고 믿었다."),
("Anna","said","her sister","likes pizza","Anna는 그녀의 언니가 피자를 좋아한다고 말했다."),("He","understands","the rule","is important","그는 그 규칙이 중요하다는 것을 이해한다."),
("We","realized","the shop","was closed","우리는 그 가게가 닫혔다는 것을 깨달았다."),("Mr. Kim","suggested","we","should read more books","김 선생님은 우리가 더 많은 책을 읽어야 한다고 제안했다."),
("Eva","thought","the movie","was boring","Eva는 그 영화가 지루하다고 생각했다."),("Sam","knew","his friend","was kind","Sam은 그의 친구가 친절하다는 것을 알았다."),
("They","say","the weather","will be nice","그들은 날씨가 좋을 것이라고 말한다."),("I","believe","my brother","can swim well","나는 내 남동생이 수영을 잘할 수 있다고 믿는다."),
("She","said","the test","was easy","그녀는 시험이 쉬웠다고 말했다."),("We","agreed","the plan","was great","우리는 그 계획이 훌륭하다는 데 동의했다."),
("Dad","knows","the way","is long","아빠는 그 길이 길다는 것을 아신다."),("Tom","said","his mom","made a cake","Tom은 그의 엄마가 케이크를 만들었다고 말했다.")]
rows=[dict(S=a,v=b,cs=c,cp=d,kor=e,i=i) for i,(a,b,c,d,e) in enumerate(R0)]
def ok(r): return f"{r['S']} {r['v']} that {r['cs']} {r['cp']}." if r['i']%2==0 else f"{r['S']} {r['v']} {r['cs']} {r['cp']}."
def wrs(r):
    S,v,cs,cp=r['S'],r['v'],r['cs'],r['cp']
    return [f"{S} that {v} {cs} {cp}.",f"{S} {v} what {cs} {cp}.",f"{S} {v} to {cs} {cp}.",f"{S} {v} which {cs} {cp}.",f"{S} {v} {cs} {cp} that.",f"That {S} {v} {cs} {cp}.",f"{S} {v} for {cs} {cp}.",f"{S} that {cs} {cp}."]
def blank(r): return f"빈칸에 알맞은 것은?\n{r['S']} {r['v']} ____ {r['cs']} {r['cp']}.","that",["what","to","which","for"]
RULE="S + V + (that) + S + V : that은 Con (생략 가능), 뒤에는 S + V (ⓞ ⓝ절)"
ST=[("Con은 S + V를 추가해 주는 단어예요.",1,"Con = S + V를 추가해 주는 단어"),
("'I thought that my girlfriend was so nice.'에서 that은 Con이에요.",1,"that = Con"),
("think, believe, know, say 같은 V 뒤에 that + S + V를 쓸 수 있어요.",1,"V3: S + V + (that) + S + V"),
("V3의 that은 생략할 수 있어요.",1,"(that) = 생략 가능"),
("that 뒤에는 S + V (절)가 와요.",1,"that + S + V"),
("'Syd said that his son sang a song well.'은 'Syd는 그의 아들이 노래를 잘 불렀다고 말했다.'라는 뜻이에요.",1,"said that ~ = ~라고 말했다"),
("that + S + V는 ⓞ(ⓝ절) 역할을 해요.",1,"ⓝ절 = O"),
("'She understood he loved his dog.'처럼 that을 빼도 같은 뜻이에요.",1,"that 생략 가능"),
("Con + S + V 문장은 Main 문장 앞에도 뒤에도 올 수 있어요.",1,"Con + S + V , S + V / S + V + Con + S + V"),
("that 뒤에는 V만 와도 돼요.",0,"that 뒤에는 S + V 가 와요"),
("'I thought that my girlfriend was so nice.'에서 that은 '그것'이라는 뜻의 명사예요.",0,"that = Con (접속사)"),
("V3에서 that은 반드시 써야 해요.",0,"생략 가능"),
("suggest, ask 뒤에는 that + S + V를 쓸 수 없어요.",0,"suggest, ask도 that + S + V 가능"),
("'I thought that my girlfriend was so nice.'의 that my girlfriend was so nice는 S(주어) 역할이에요.",0,"O (ⓝ절)"),
("'I that thought my girlfriend was so nice.'처럼 that을 S 바로 뒤에 써도 돼요.",0,"S + V + that + S + V 순서")]
CON=[("'I thought that my girlfriend was so nice.'에서 Con에 해당하는 것은?","that",["thought","my girlfriend","so nice"],"that = Con"),
("'Syd said (that) his son sang a song well.'의 해석은?","Syd는 그의 아들이 노래를 잘 불렀다고 말했다.",["Syd는 노래를 잘 부르는 아들이 있다고 말했다.","Syd의 아들은 그가 말했다.","Syd는 아들 때문에 노래를 잘 불렀다."],"said that ~ = ~라고 말했다"),
("다음 중 that + S + V를 뒤에 쓸 수 있는 V는?","believe",["sleep","run","jump","sit"],"believe(믿다) 뒤에 that절"),
("V3 : S + V + ( that ) + S + V 에서 괄호 ( )의 뜻은?","생략 가능",["반드시 써야 함","복수형","과거형"],"(that) 생략 가능"),
("that 뒤에 오는 문장(절)의 역할은?","O (ⓝ절, 목적어)",["S (주어)","C (보어)","P (전치사)"],"V3의 that절 = O"),
("'They suggest that the people should clean the park.'에서 that절 앞의 V는?","suggest",["the people","clean","park","should"],"suggest = V, that절 = O"),
("'She understood he loved his dog.'에서 생략된 것은?","that (Con)",["to","for","what","which"],"understood (that) he loved his dog"),
("'Con ⇒ ( ) 를 추가해 주는 단어'의 빈칸은?","S + V",["n + a","P + n","to + v","m.v + v"],"Con = S + V를 추가해 주는 단어"),
("다음 중 'S + V + that + S + V' 모양인 것은?","I know that this song is popular.",["I know a popular song.","She wants to know the answer.","Tom runs to the park.","We went to the zoo."],"that + S + V (this song is popular)"),
("빈칸에 알맞은 것은? 'She said ____ the test was easy.'","that",["what","to","for","which"],"said + that + S + V")]
T0=[("I","thought","thinked","my girlfriend","was so nice","were so nice","나는 내 여자친구가 아주 착하다고 생각했다."),("Syd","said","sayed","his son","sang a song well","sing a song well","Syd는 그의 아들이 노래를 잘 불렀다고 말했다."),
("She","understood","understanded","he","loved his dog","love his dog","그녀는 그가 그의 개를 사랑한다는 것을 이해했다."),("Mina","realized","realizeed","the box","was empty","were empty","미나는 그 상자가 비어 있다는 것을 깨달았다."),
("Sam","knew","knowed","his friend","was kind","were kind","Sam은 그의 친구가 친절하다는 것을 알았다."),("Tom","said","sayed","his mom","made a cake","maked a cake","Tom은 그의 엄마가 케이크를 만들었다고 말했다."),
("Eva","thought","thinked","the movie","was boring","were boring","Eva는 그 영화가 지루하다고 생각했다."),("We","heard","heared","the shop","was closed","were closed","우리는 그 가게가 닫혔다는 것을 들었다."),
("Dad","knew","knowed","the way","was long","were long","아빠는 그 길이 길다는 것을 아셨다."),("Jisu","thought","thinked","math","was difficult","were difficult","지수는 수학이 어렵다고 생각했다."),
("Mr. Kim","said","sayed","we","should read more books","should to read more books","김 선생님은 우리가 더 많은 책을 읽어야 한다고 말씀하셨다."),("The boy","said","sayed","his dog","was sick","were sick","그 소년은 그의 개가 아프다고 말했다.")]
TROWS=[dict(S=a,vp=b,vw=c,cs=d,cp=e,cw=f,kor=g) for a,b,c,d,e,f,g in T0]
TM=["Yesterday","Last week","Last night","Two days ago"]
def tok(r,t): return f"{t}, {lwx(r['S'])} {r['vp']} that {r['cs']} {r['cp']}."
def twrs(r,t):
    S=lwx(r['S']); vp,cs=r['vp'],r['cs']
    return [f"{t}, {S} {r['vw']} that {cs} {r['cp']}.",f"{t}, {S} {vp} that {cs} {r['cw']}.",f"{t}, {S} {vp} what {cs} {r['cp']}.",f"{t}, {S} {vp} to {cs} {r['cp']}.",
            f"{t}, {S} {vp} which {cs} {r['cp']}.",f"{t}, {S} {vp} {cs} {r['cp']} that.",f"{t}, {S} that {vp} {cs} {r['cp']}.",f"{t}, {S} {vp} for {cs} {r['cp']}."]
def t2(r,t,j):
    S=lwx(r['S']); vp,cs=r['vp'],r['cs']; k=j%3
    if k==0: return f"{t}, {S} {r['vw']} that {cs} {r['cw']}.",tok(r,t),'과거형 + 절 안 동사'
    if k==1: return f"{t}, {S} {r['vw']} what {cs} {r['cp']}.",tok(r,t),'과거형 + that → what'
    return f"{t}, {S} {vp} to {cs} {r['cw']}.",tok(r,t),'that → to + 절 안 동사'
OKS=set()
for a,b,c,d,e in R0: OKS.add(f"{a} {b} that {c} {d}."); OKS.add(f"{a} {b} {c} {d}.")
OKS|=set(tok(r,t) for r in TROWS for t in TM)
cfg=dict(OKS=OKS,rows=rows,ok=ok,wrs=wrs,kor=lambda r:r['kor'],blank=blank,RULE=RULE,ST=ST,CON=CON,KEEP=KEEP,TROWS=TROWS,tok=tok,twrs=twrs,TM=TM,t2=t2)
full=compose(cfg,seed=1123)
os.makedirs('that',exist_ok=True); finish(full,'that')
print(sum(1 for i in full if i.get('H') and not i.get('T')),sum(1 for i in full if i.get('T')))
