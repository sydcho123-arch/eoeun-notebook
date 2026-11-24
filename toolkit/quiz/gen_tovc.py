import sys,os; sys.path.insert(0,'.')
from qlib import *; from lib2 import *
KEEP={"I","Syd","Syd's","Tom","Tom's","Mina","Mina's","Jisu","Jisu's","Anna","Anna's","Eva","Mr."}
def lwx(s): w=s.split(' ',1); return (w[0] if w[0] in KEEP else w[0].lower())+(' '+w[1] if len(w)>1 else '')
R0=[("My habit","is","bite","nails","내 습관은 손톱을 물어뜯는 것이다."),("Her idea","is","travel","to China","그녀의 생각은 중국으로 여행을 가는 것이다."),
("Syd's plan","is","take","a test","Syd의 계획은 시험을 보는 것이다."),("His hobby","was","play","the guitar","그의 취미는 기타를 치는 것이었다."),
("Our opinion","was","help","the poor","우리의 의견은 가난한 사람들을 돕는 것이었다."),("My dream","is","be","a doctor","내 꿈은 의사가 되는 것이다."),
("Their vision","was","build","a school","그들의 비전은 학교를 짓는 것이었다."),("Mina's plan","was","visit","Jeju","미나의 계획은 제주를 방문하는 것이었다."),
("Her hobby","is","collect","stamps","그녀의 취미는 우표를 모으는 것이다."),("Tom's habit","is","drink","water every morning","Tom의 습관은 매일 아침 물을 마시는 것이다."),
("My problem","is","wake up","early","내 문제는 일찍 일어나는 것이다."),("Jisu's dream","was","be","a singer","지수의 꿈은 가수가 되는 것이었다."),
("Our plan","is","go","camping","우리의 계획은 캠핑을 가는 것이다."),("His opinion","was","stop","the game","그의 의견은 게임을 멈추는 것이었다."),
("Syd's hobby","is","cook","pasta","Syd의 취미는 파스타를 요리하는 것이다."),("My idea","was","make","a robot","내 생각은 로봇을 만드는 것이었다."),
("Her vision","is","help","children","그녀의 비전은 아이들을 돕는 것이다."),("The problem","was","find","a key","그 문제는 열쇠를 찾는 것이었다."),
("Anna's habit","is","read","a book before bed","Anna의 습관은 자기 전에 책을 읽는 것이다."),("Our dream","is","travel","around the world","우리의 꿈은 세계 일주를 하는 것이다."),
("Their plan","was","open","a shop","그들의 계획은 가게를 여는 것이었다."),("My hobby","is","take","photos","내 취미는 사진을 찍는 것이다."),
("Eva's idea","was","paint","the wall","Eva의 생각은 벽을 칠하는 것이었다."),("His dream","is","become","a pilot","그의 꿈은 조종사가 되는 것이다.")]
rows=[dict(S=a,be=b,v=c,rest=d,kor=e,i=i) for i,(a,b,c,d,e) in enumerate(R0)]
WB={'is':'are','was':'were'}
def ok(r): return f"{r['S']} {r['be']} to {r['v']} {r['rest']}."
def wrs(r):
    S,be,v,rest=r['S'],r['be'],r['v'],r['rest']
    return [f"{S} {be} {v} {rest}.",f"{S} {be} to {ingp(v)} {rest}.",f"{S} {be} to {sp(v)} {rest}.",f"{S} to {v} {rest}.",
            f"{S} {WB[be]} to {v} {rest}.",f"{S} {be} for {v} {rest}.",f"{S} {be} that {v} {rest}."]
def blank(r):
    S,be,v,rest=r['S'],r['be'],r['v'],r['rest']
    if r['i']%2==0: return f"빈칸에 알맞은 것은?\n{S} {be} ____ {v} {rest}.","to",["for","of","that","at"]
    return f"빈칸에 알맞은 것은?\n{S} {be} ____ {rest}.",f"to {v}",[v,f"to {ingp(v)}",f"to {sp(v)}",f"for {v}"]
RULE="S가 추상·관념 ⓝ이면 C 자리에 to + ⓥ를 써요 (S = C, '~하는 것(이다)')"
ST=[("S가 habit, hobby, plan 같은 추상·관념 명사이면 C 자리에 to + ⓥ를 쓸 수 있어요.",1,"S = to + ⓥ (C)"),
("'My habit is to bite nails.'에서 My habit = to bite nails (S = C)예요.",1,"S = C 같은 대상"),
("'Her idea is to travel to China.'는 '그녀의 생각은 중국으로 여행을 가는 것이다.'라는 뜻이에요.",1,"to travel to China = 중국으로 여행을 가는 것"),
("to + ⓥ가 C 자리에 오면 '~하는 것(이다)'로 해석해요.",1,"C 자리의 to + ⓥ = ~하는 것"),
("vision, dream, idea, opinion, plan은 추상·관념 ⓝ이에요.",1,"추상·관념 ⓝ의 종류"),
("'His hobby was to play the guitar.'에서 to play the guitar는 C(ⓝ)예요.",1,"was 뒤 to + ⓥ = C"),
("be동사는 S의 시제에 맞춰 is 또는 was를 써요.",1,"현재 is / 과거 was"),
("to 뒤에는 동사원형을 써요.",1,"to + 동사원형"),
("'Our opinion was to help the poor.'는 '우리의 의견은 가난한 사람들을 돕는 것이었다.'라는 뜻이에요.",1,"to help the poor = 가난한 사람들을 돕는 것"),
("C 자리의 to + ⓥ는 S와 다른 대상이에요.",0,"S = C (같은 대상)"),
("'My habit is to biting nails.'처럼 to 뒤에 -ing를 써도 돼요.",0,"to 뒤는 동사원형"),
("'Syd's plan to take a test.'처럼 be동사 없이 써도 완전한 문장이에요.",0,"be동사 필요: Syd's plan is to take a test."),
("S가 사람 이름이어야만 to + ⓥ를 C 자리에 쓸 수 있어요.",0,"추상·관념 ⓝ이 S일 때 써요"),
("'His hobby was to play the guitar.'의 to play the guitar는 '기타를 치기 위해서'라는 목적이에요.",0,"~하는 것 (C)"),
("'My dream is to be a doctor.'에서 to be는 '의사가 되기 위해서'라는 목적이에요.",0,"의사가 되는 것 (C)")]
CON=[("'My habit is to bite nails.'에서 to bite nails의 역할은?","보어 C (ⓝ)",["주어 S","목적어 O","전치사 P","접속사 Con"],"be + to + ⓥ = C"),
("'Her idea is to travel to China.'의 해석은?","그녀의 생각은 중국으로 여행을 가는 것이다.",["그녀는 중국으로 여행을 가기 위해서 생각한다.","그녀의 생각은 중국에서 일하는 것이다.","그녀는 중국으로 여행을 가서 기쁘다."],"to travel to China = 중국으로 여행을 가는 것"),
("다음 중 추상·관념 ⓝ이 아닌 것은?","table",["plan","dream","habit","hobby"],"table(탁자)은 구체적인 물건"),
("S = to + ⓥ 문장에서 S와 to + ⓥ의 관계는?","같은 대상 (S = C)",["다른 대상 (S ≠ C)","주어와 목적어","원인과 결과"],"S = C"),
("'Syd's plan is to take a test.'에서 is의 역할은?","be ⓥ (S와 C를 이어줘요)",["일반동사","조동사","접속사"],"is = be ⓥ"),
("to + ⓥ가 C 자리에 올 때의 해석은?","~하는 것(이다)",["~하기 위해서 (목적)","~해서 기쁘다","~하는 사람","~했던"],"C 자리 to + ⓥ = ~하는 것"),
("다음 중 C 자리에 to + ⓥ를 쓸 수 있는 S는?","My hobby",["My dog","Her bag","The window","Tom's cat"],"추상·관념 ⓝ(hobby)이 S"),
("'His hobby was to play the guitar.'에서 was를 쓴 이유는?","과거의 이야기라서",["S가 복수라서","to 때문에","C가 형용사라서"],"과거 → was"),
("빈칸에 알맞은 것은? 'Her dream ____ to be a singer.' (그녀의 꿈은 가수가 되는 것이다.)","is",["are","be","to","were"],"Her dream (단수, 현재) → is"),
("빈칸에 알맞은 것은? 'My plan is ____ visit Jeju.'","to",["for","of","that","at"],"be + to + ⓥ")]
P={"My habit":"is","Her idea":"is","Syd's plan":"is","His hobby":"is","Our opinion":"is","My dream":"is","Their vision":"is","Mina's plan":"is","Her hobby":"is","Tom's habit":"is","My problem":"is","Jisu's dream":"is"}
T0=[r for r in R0 if r[0] in P][:12]
TROWS=[dict(S=a,bp='was',bn='is',v=c,rest=d,kor=e.replace('이다.','이었다.').replace('는 것이었다.','는 것이었다.')) for a,b,c,d,e in T0]
TM=["last year","last month","two years ago","last week"]
def tok(r,t): return f"{r['S']} {r['bp']} to {r['v']} {r['rest']} {t}."
def twrs(r,t):
    S,v,rest=r['S'],r['v'],r['rest']
    return [f"{S} {r['bn']} to {v} {rest} {t}.",f"{S} {r['bp']} {v} {rest} {t}.",f"{S} {r['bp']} to {ingp(v)} {rest} {t}.",f"{S} were to {v} {rest} {t}.",
            f"{S} {r['bp']} for {v} {rest} {t}.",f"{S} {r['bn']} {v} {rest} {t}.",f"{S} {r['bp']} to {sp(v)} {rest} {t}.",f"{S} to {v} {rest} {t}."]
def t2(r,t,j):
    S,v,rest=r['S'],r['v'],r['rest']; k=j%3
    if k==0: return f"{S} {r['bn']} to {ingp(v)} {rest} {t}.",tok(r,t),'시제 + to 뒤 동사 형태'
    if k==1: return f"{S} were {v} {rest} {t}.",tok(r,t),'be동사 일치 + to 빠짐'
    return f"{S} {r['bn']} for {v} {rest} {t}.",tok(r,t),'시제 + for → to'
OKS=set(ok(r) for r in rows)|set(tok(r,t) for r in TROWS for t in TM)
for a,b,c,d,e in R0: OKS.add(f"{a} {b} to {c} {d}.")
cfg=dict(OKS=OKS,rows=rows,ok=ok,wrs=wrs,kor=lambda r:r['kor'],blank=blank,RULE=RULE,ST=ST,CON=CON,KEEP=KEEP,TROWS=TROWS,tok=tok,twrs=twrs,TM=TM,t2=t2)
full=compose(cfg,seed=1122)
os.makedirs('tovc',exist_ok=True); finish(full,'tovc')
print(sum(1 for i in full if i.get('H') and not i.get('T')),sum(1 for i in full if i.get('T')))
