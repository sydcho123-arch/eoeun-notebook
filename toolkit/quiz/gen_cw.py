import sys,os; sys.path.insert(0,'.')
from qlib import *; from lib2 import *
KEEP={"I","Syd","Tom","Mina","Jisu","Anna","Eva","Sam","Dad","Mr."}
def lwx(s): w=s.split(' ',1); return (w[0] if w[0] in KEEP else w[0].lower())+(' '+w[1] if len(w)>1 else '')
def cap(s): return s[0].upper()+s[1:]
# kind, s1, v1 (past / was+ing), v1g, v1w(present), rest1, s2, v2, v2g, v2w, rest2, kor
R0=[
('when',"Syd","got","getting","gets","up early","His mom","cooked","cooking","cooks","food","Syd가 일찍 일어났을 때, 그의 엄마는 음식을 요리했다."),
('when',"I","read","reading","reads","books","She","cleaned","cleaning","cleans","the car","내가 책을 읽었을 때, 그녀는 차를 청소했다."),
('when',"I","slept","sleeping","sleep","on the bed","They","met","meeting","meet","her","내가 침대에서 잤을 때, 그들은 그녀를 만났다."),
('when',"Tom","came","coming","comes","home","His dad","made","making","makes","dinner","Tom이 집에 왔을 때, 그의 아빠는 저녁을 만들었다."),
('when',"Mina","opened","opening","opens","the door","The dog","barked","barking","barks","loudly","미나가 문을 열었을 때, 그 개는 크게 짖었다."),
('when',"We","arrived","arriving","arrive","at the station","The train","left","leaving","leaves","","우리가 역에 도착했을 때, 기차는 떠났다."),
('when',"Jisu","called","calling","calls","me","I","played","playing","play","the piano","지수가 나에게 전화했을 때, 나는 피아노를 쳤다."),
('when',"The baby","woke","waking","wakes","up","My sister","cried","crying","cries","","아기가 깼을 때, 내 여동생은 울었다."),
('while',"Syd","was drinking","drinking","is drinking","tea","His son","played","playing","plays","games","Syd가 차를 마시고 있는 동안, 그의 아들은 게임을 했다."),
('while',"A man","was washing","washing","is washing","the dishes","She","was writing","writing","is writing","a letter","한 남자가 설거지를 하고 있는 동안, 그녀는 편지를 쓰고 있었다."),
('while',"My father","was watching","watching","is watching","TV","I","was studying","studying","am studying","history","내 아버지가 TV를 보고 계신 동안, 나는 역사를 공부하고 있었다."),
('while',"Anna","was cooking","cooking","is cooking","dinner","Her brother","was playing","playing","is playing","soccer","Anna가 저녁을 요리하고 있는 동안, 그녀의 남동생은 축구를 하고 있었다."),
('while',"We","were walking","walking","are walking","in the park","It","began","beginning","begins","to rain","우리가 공원에서 걷고 있는 동안, 비가 오기 시작했다."),
('while',"Tom","was sleeping","sleeping","is sleeping","","His mom","was cleaning","cleaning","is cleaning","the room","Tom이 자고 있는 동안, 그의 엄마는 방을 청소하고 있었다."),
('while',"She","was reading","reading","is reading","a book","He","was listening","listening","is listening","to music","그녀가 책을 읽고 있는 동안, 그는 음악을 듣고 있었다."),
('while',"I","was singing","singing","am singing","a song","My dad","was driving","driving","is driving","a car","내가 노래를 부르고 있는 동안, 아빠는 운전을 하고 계셨다."),
('while',"Mina","was taking","taking","is taking","a shower","Her son","was doing","doing","is doing","his homework","미나가 샤워를 하고 있는 동안, 그녀의 아들은 숙제를 하고 있었다."),
('during',"the vacation","Syd","traveled","traveling","travels","to Japan","","","","","휴가 동안, Syd는 일본으로 여행했다."),
('during',"the party","She","was driving","driving","is driving","a car","","","","","파티 동안, 그녀는 차를 운전하고 있었다."),
('during',"the class","Tom","slept","sleeping","sleeps","well","","","","","수업 동안, Tom은 잘 잤다."),
('during',"the winter","We","stayed","staying","stay","in Daejeon","","","","","겨울 동안, 우리는 대전에 머물렀다."),
('during',"the meeting","My boss","was talking","talking","is talking","on the phone","","","","","회의 동안, 내 상사는 전화 통화를 하고 있었다."),
('during',"the trip","Jisu","took","taking","takes","many pictures","","","","","여행 동안, 지수는 사진을 많이 찍었다."),
('during',"the concert","Eva","was dancing","dancing","is dancing","with her friends","","","","","콘서트 동안, Eva는 친구들과 춤을 추고 있었다."),
('during',"the lunch time","Sam","read","reading","reads","a magazine","","","","","점심시간 동안, Sam은 잡지를 읽었다."),
]
rows=[]
for i,t in enumerate(R0):
    if t[0]=='during':
        k,n,s,v,vg,vw,rest,_,_,_,_,kor=t; rows.append(dict(k=k,n=n,s=s,v=v,vg=vg,vw=vw,rest=rest,kor=kor,i=i))
    else:
        k,s1,v1,v1g,v1w,r1,s2,v2,v2g,v2w,r2,kor=t; rows.append(dict(k=k,s1=s1,v1=v1,v1g=v1g,v1w=v1w,r1=r1,s2=s2,v2=v2,v2g=v2g,v2w=v2w,r2=r2,kor=kor,i=i))
def J(*a): return ' '.join(x for x in a if x)
def cl(s,v,r): return J(s,v,r)
def main_first(Con,r,v1x=None,v2x=None,s1x=None,sw=None):
    pass
def SW(r): return r['i'] in (2,10)
def asm(r,Con,v1=None,v2=None,swap=None,to=False):
    swap=SW(r) if swap is None else swap
    c=J(lwx(r['s1']),v1 or r['v1'],r['r1']); m=J(r['s2'],v2 or r['v2'],r['r2'])
    if Con=='during' and False: pass
    cc=f"{Con} to" if to else Con
    if swap: return f"{cap(m)} {cc} {c}."
    return f"{cap(cc)} {c}, {lwx(m)}."
def okd(r):
    if r['k']=='during': return f"During {r['n']}, {lwx(J(r['s'],r['v'],r['rest']))}."
    return asm(r,r['k'])
def alt(r):
    if r['k']=='during': return f"{cap(J(r['s'],r['v'],r['rest']))} during {r['n']}."
    return asm(r,r['k'],swap=not SW(r))
def wrs(r):
    if r['k']=='during':
        n,s,v,vg,vw,rest=r['n'],r['s'],r['v'],r['vg'],r['vw'],r['rest']; m=lwx(J(s,v,rest)); mg=lwx(J(s,vg,rest)); mw=lwx(J(s,vw,rest))
        return [f"While {n}, {m}.",f"When {n}, {m}.",f"During {n}, {mg}.",f"During to {n}, {m}.",f"During {n}, {mw}.",f"Of {n}, {m}.",f"During {n}, {lwx(J(s,'did '+vg,rest))}.",f"For during {n}, {m}."]
    k=r['k']
    return [asm(r,k,v1=r['v1g']),asm(r,k,v2=r['v2g']),asm(r,'during'),asm(r,'that'),asm(r,k,v1=r['v1w']),asm(r,k,v2=r['v2w']),asm(r,k,to=True),asm(r,'in '+k)]
def blank(r):
    if r['k']=='during':
        c=J(r['s'],r['v'],r['rest']); return f"빈칸에 알맞은 것은?\n____ {r['n']}, {lwx(c)}.","During",["While","When","Of"]
    c=J(r['s1'],r['v1'],r['r1']); m=lwx(J(r['s2'],r['v2'],r['r2']))
    if r['k']=='when': return f"빈칸에 알맞은 것은?\n____ {c}, {m}.","When",["During","Of","To"]
    return f"빈칸에 알맞은 것은?\n____ {c}, {m}.","While",["During","Of","To"]
RULE="when (시간 Con, 과거) · while (행동 기간, 과거 / 과거진행) · during (P) + n"
ST=[("when은 시간 Con으로, 뒤에 S + V (과거)가 와요.",1,"when = 시간 Con"),
("while은 행동(기간)을 나타내는 Con이에요.",1,"while = 행동 ( 기간 ) Con"),
("while 뒤에는 과거진행시제 (was / were + V-ing)를 쓸 수 있어요.",1,"while + S + be V-ing"),
("during 뒤에는 명사(n)가 와요.",1,"during + n ( P )"),
("during은 상황의 시간을 나타내는 P(전치사)예요.",1,"during = P"),
("'Con + S + V , S + V' 문장은 'S + V + Con + S + V' 로 바꿔 쓸 수 있어요.",1,"Con 문장 위치 이동 가능"),
("'During the vacation, Syd traveled to Japan.'의 During은 while로 바꿔 쓸 수 없어요.",1,"P → while 변경 불가"),
("'When Syd got up early, his mom cooked food.'에서 두 동사 모두 과거예요.",1,"got, cooked = 과거"),
("while은 과거시제와 과거진행시제를 둘 다 쓸 수 있어요.",1,"while + 과거 / 과거진행"),
("during 뒤에는 S + V (문장)가 와요.",0,"during + n 만 가능 (S + V 불가)"),
("'During the party, she was driving a car.'의 During은 while로 바꿀 수 있어요.",0,"P → while 변경 불가"),
("when은 상황의 시간(P)을 나타내는 전치사예요.",0,"when = 시간 Con"),
("while 뒤에는 명사(n)만 올 수 있어요.",0,"while + S + V"),
("'When I read books, she cleaned the car.'에서 when은 P예요.",0,"when = Con"),
("Con 문장 + Main 문장에서 Con 은 문장 가운데에는 쓸 수 없어요.",0,"S + V + Con + S + V 도 가능")]
CON=[("'While Syd was drinking tea, his son played games.'에서 Con은?","While",["Syd","tea","games"],"while = Con"),
("'During the vacation, Syd traveled to Japan.'에서 During의 품사는?","P (전치사)",["Con","V","S"],"during = P"),
("when의 뜻으로 알맞은 것은?","시간 Con (~할 때)",["행동 기간 P","장소 Con","이유 Con"],"when = 시간 Con"),
("while은 어떤 Con일까요?","행동 ( 기간 )",["장소","이유","조건"],"while = 행동 ( 기간 )"),
("'I was studying history while my father was watching TV.'의 while 뒤 시제는?","과거진행",["현재","미래","현재완료"],"while + was watching"),
("during 뒤에 오는 것은?","n (명사)",["S + V","V-ing 동사만","to + v"],"during + n"),
("'___ the party, she was driving a car.' 빈칸에 알맞은 것은?","During",["While","When","That"],"the party = n → during"),
("'___ Syd got up early, his mom cooked food.' 빈칸에 알맞은 것은?","When",["During","Of","To"],"S + V 가 뒤에 → Con (when)"),
("while + S + ( ) , S + ( ) 의 괄호에 들어갈 수 있는 시제는?","과거 / 과거진행",["현재완료","미래","과거완료"],"while + 과거 / 과거진행"),
("'During the vacation, Syd traveled to Japan.'를 while로 바꿀 수 있을까요?","바꿀 수 없다 (P)",["바꿀 수 있다","when으로만 가능","and로 가능"],"P → while 변경 불가")]
# T rows (time marker front, past): kind, s1, v1, v1g, v1w, r1, s2, v2, v2g, v2w, r2, kor
T0=[('when',"Syd","got","getting","gets","up early","his mom","cooked","cooking","cooks","food","Syd가 일찍 일어났을 때, 그의 엄마는 음식을 요리했다."),
('when',"I","slept","sleeping","sleep","on the bed","they","met","meeting","meet","her","내가 침대에서 잤을 때, 그들은 그녀를 만났다."),
('when',"Tom","came","coming","comes","home","his dad","made","making","makes","dinner","Tom이 집에 왔을 때, 그의 아빠는 저녁을 만들었다."),
('when',"Mina","opened","opening","opens","the door","the dog","barked","barking","barks","loudly","미나가 문을 열었을 때, 그 개는 크게 짖었다."),
('while',"Syd","was drinking","drinking","is drinking","tea","his son","played","playing","plays","games","Syd가 차를 마시고 있는 동안, 그의 아들은 게임을 했다."),
('while',"my father","was watching","watching","is watching","TV","I","was studying","studying","am studying","history","내 아버지가 TV를 보고 계신 동안, 나는 역사를 공부하고 있었다."),
('while',"Anna","was cooking","cooking","is cooking","dinner","her brother","was playing","playing","is playing","soccer","Anna가 저녁을 요리하고 있는 동안, 그녀의 남동생은 축구를 하고 있었다."),
('while',"Tom","was sleeping","sleeping","is sleeping","","his mom","was cleaning","cleaning","is cleaning","the room","Tom이 자고 있는 동안, 그의 엄마는 방을 청소하고 있었다."),
('while',"she","was reading","reading","is reading","a book","he","was listening","listening","is listening","to music","그녀가 책을 읽고 있는 동안, 그는 음악을 듣고 있었다."),
('while',"Mina","was taking","taking","is taking","a shower","her son","was doing","doing","is doing","his homework","미나가 샤워를 하고 있는 동안, 그녀의 아들은 숙제를 하고 있었다."),
('when',"Jisu","called","calling","calls","me","I","played","playing","play","the piano","지수가 나에게 전화했을 때, 나는 피아노를 쳤다."),
('while',"we","were walking","walking","are walking","in the park","it","began","beginning","begins","to rain","우리가 공원에서 걷고 있는 동안, 비가 오기 시작했다.")]
TROWS=[dict(k=a,s1=b,v1=c,v1g=d,v1w=e,r1=f,s2=g,v2=h,v2g=i,v2w=j,r2=k,kor=l) for a,b,c,d,e,f,g,h,i,j,k,l in T0]
TM=["Yesterday","Last week","Last night","Two days ago"]
def tcl(r,t,v1=None,v2=None,Con=None,to=False):
    Con=Con or r['k']; c=J(lwx(r['s1']),v1 or r['v1'],r['r1']); m=J(r['s2'],v2 or r['v2'],r['r2'])
    return f"{t}, {Con}{' to' if to else ''} {c}, {lwx(m)}."
def tok(r,t): return tcl(r,t)
def twrs(r,t):
    return [tcl(r,t,v1=r['v1w']),tcl(r,t,v2=r['v2w']),tcl(r,t,Con='during'),tcl(r,t,v1=r['v1g']),tcl(r,t,v2=r['v2g']),tcl(r,t,Con='that'),tcl(r,t,to=True),f"{t}, in {r['k']} {J(lwx(r['s1']),r['v1'],r['r1'])}, {lwx(J(r['s2'],r['v2'],r['r2']))}."]
def t2(r,t,j):
    k=j%3
    if k==0: return tcl(r,t,v1=r['v1w'],v2=r['v2w']),tok(r,t),'과거 + 과거'
    if k==1: return tcl(r,t,Con='during',v2=r['v2w']),tok(r,t),'during → Con + 시제'
    return tcl(r,t,v1=r['v1g'],v2=r['v2g']),tok(r,t),'be V-ing 형태 + 시제'
OKS=set()
for r in rows: OKS.add(okd(r)); OKS.add(alt(r))
OKS|=set(tok(r,t) for r in TROWS for t in TM)
cfg=dict(OKS=OKS,rows=rows,ok=okd,wrs=wrs,kor=lambda r:r['kor'],blank=blank,RULE=RULE,ST=ST,CON=CON,KEEP=KEEP,TROWS=TROWS,tok=tok,twrs=twrs,TM=TM,t2=t2)
full=compose(cfg,seed=1120)
os.makedirs('cw',exist_ok=True); finish(full,'cw')
print(sum(1 for i in full if i.get('H') and not i.get('T')),sum(1 for i in full if i.get('T')))
