# 중1B 12/31 <Do / Does / Did> — 205문항 (2지35·3지35·4지45·5지45·서술형45)
import re
src=open('/home/claude/bank145/gen.py').read(); exec(src[:src.index("G='/home/claude/eoeun-e6b/a/'")])
TAR.update({'4':45,'5':45,'w':45}); b=B([],12311); R=random.Random(1231)
NM={'I','Syd','Jack','Mina','Tom','Sara'}
low=lambda s:s if s in NM else s[0].lower()+s[1:]
BL='빈칸에 알맞은 것은?\n'; KO='우리말에 알맞은 영어 문장은?\n'
HR='m.v 뒤의 ⓥ 는 원형이에요'; HS='ⓢ 와 때를 보고 골라요'; HK='우리말 뜻을 보아요'; HF='모양을 떠올려요'
# ⓢ 단수 원형 과거 3단 ing 나머지 | 우리말 주어 목적어 어간 현재 과거
M=[("Syd",1,"study","studied","studies","studying","English hard","Syd는","영어를","열심히 공부하","열심히 공부한다","열심히 공부했다"),
("I",0,"clean","cleaned","cleans","cleaning","my table","나는","나의 탁자를","청소하","청소한다","청소했다"),
("You",0,"find","found","finds","finding","a key","너는","열쇠를","찾","찾는다","찾았다"),
("Syd",1,"teach","taught","teaches","teaching","students","Syd는","학생들을","가르치","가르친다","가르쳤다"),
("The man",1,"finish","finished","finishes","finishing","the work","그 남자는","그 일을","끝내","끝낸다","끝냈다"),
("She",1,"like","liked","likes","liking","cats","그녀는","고양이를","좋아하","좋아한다","좋아했다"),
("They",0,"play","played","plays","playing","soccer","그들은","축구를","하","한다","했다"),
("We",0,"eat","ate","eats","eating","pizza","우리는","피자를","먹","먹는다","먹었다"),
("Jack",1,"write","wrote","writes","writing","a letter","Jack은","편지를","쓰","쓴다","썼다"),
("The girl",1,"drink","drank","drinks","drinking","milk","그 소녀는","우유를","마시","마신다","마셨다"),
("My mom",1,"cook","cooked","cooks","cooking","pasta","나의 엄마는","파스타를","요리하","요리한다","요리했다"),
("The students",0,"visit","visited","visits","visiting","the museum","그 학생들은","그 박물관을","방문하","방문한다","방문했다")]
D=("do","did","does","doing"); H_=("하","한다","했다"); DH=("다하","다한다","다했다")
N=[("I",0,*D,"my job","나는","나의 일을",*H_),("Syd",1,*D,"his homework","Syd는","그의 숙제를",*H_),("She",1,*D,"her job","그녀는","그녀의 일을",*H_),("You",0,*D,"your best","너는","최선을",*DH),
("Sara",1,*D,"her work","Sara는","그녀의 일을",*H_),("Jack",1,*D,"a play","Jack은","연극을",*H_),("They",0,*D,"the dishes","그들은","설거지를",*H_),("We",0,*D,"our homework","우리는","우리의 숙제를",*H_),
("The man",1,*D,"his duty","그 남자는","그의 의무를",*DH),("Mina",1,*D,"the dishes","미나는","설거지를",*H_),("The boys",0,*D,"their homework","그 소년들은","그들의 숙제를",*H_),("Tom",1,*D,"his best","Tom은","최선을",*DH)]
ax=lambda t,p:'did' if p else ('does' if t[1] else 'do'); sw=lambda t:'do' if t[1] else 'does'
em=lambda t,p:f"{t[0]} {ax(t,p)} {t[2]} {t[6]}."; qs=lambda t,p:f"{ax(t,p).capitalize()} {low(t[0])} {t[2]} {t[6]}?"; ng=lambda t,p:f"{t[0]} {ax(t,p)}n't {t[2]} {t[6]}."; pl=lambda t,p:f"{t[0]} {t[3] if p else (t[4] if t[1] else t[2])} {t[6]}."
kp=lambda t,p:f"{t[7]} {t[8]} {t[11] if p else t[10]}."; ke=lambda t,p:f"{t[7]} {t[8]} 정말 {t[11] if p else t[10]}."; kq=lambda t,p:f"{t[7]} {t[8]} {t[11][:-1] if p else t[9]}니?"; kn=lambda t,p:f"{t[7]} {t[8]} {t[9]}지 {'않았다' if p else '않는다'}."
re_="강조: ⓢ + do / does / did + ⓥ(원형)"; rq="의문: Do / Does / Did + ⓢ + ⓥ(원형) + ?"; rn="부정: ⓢ + do / does / did + not + ⓥ(원형)"; rv="일반 ⓥ: ⓢ + do / does / did + ⓝ ⇒ 'ⓝ를 하다'"
bad=lambda t,p:t[3] if p else t[4]   # 원형이 아닌 꼴
be=lambda t,p:('was' if p else 'am') if t[0]=='I' else (('was' if p else 'is') if t[1] else ('were' if p else 'are'))
def sx(t,p): return "did ⇒ 과거" if p else (f"{t[0]} ⇒ does" if t[1] else f"{t[0]} ⇒ do")
def wq(t,p): s,v,r=low(t[0]),t[2],t[6]; A=ax(t,p).capitalize(); return [f"{A} {s} {bad(t,p)} {r}?",f"{be(t,p).capitalize()} {s} {v} {r}?",f"{A} {v} {s} {r}?",f"{sw(t).capitalize()} {s} {v} {r}?"]
def wn(t,p): s,v,r=t[0],t[2],t[6]; A=ax(t,p); return [f"{s} {A}n't {bad(t,p)} {r}.",f"{s} {be(t,p)}n't {v} {r}.",f"{s} not {A} {v} {r}.",f"{s} {sw(t)}n't {v} {r}."]
def we(t,p): s,v,r=t[0],t[2],t[6]; A=ax(t,p); return [f"{s} {A} {bad(t,p)} {r}.",f"{s} {be(t,p)} {v} {r}.",f"{s} {v} {A} {r}.",f"{s} {sw(t)} {v} {r}."]
MQ=[t for t in M if t[0] not in('I','We')]; NQ=[t for t in N if t[0] not in('I','We')]
# ---------- 2지 35
for i,t in enumerate(M[:8]): p=i%2; b.put(f"{BL}{t[0]} {ax(t,p)} ___ {t[6]}.\n({ke(t,p)})",t[2],[bad(t,p) if p or t[1] else t[5]],f"{em(t,p)} → {re_}",HR)
for i,t in enumerate(MQ[:4]+NQ[:3]): p=(i%3==0); b.put(f"{BL}___ {low(t[0])} {t[2]} {t[6]}?\n({kq(t,p)})",ax(t,p).capitalize(),[(sw(t) if not p else ('does' if t[1] else 'do')).capitalize()],f"{qs(t,p)} → {sx(t,p)}",HS)
for i,t in enumerate(M[4:8]+N[4:7]): p=(i%2==0); b.put(f"{BL}{t[0]} ___ {t[2]} {t[6]}.\n({kn(t,p)})",ax(t,p)+"n't",[(sw(t) if not p else ('does' if t[1] else 'do'))+"n't"],f"{ng(t,p)} → {sx(t,p)}",HS)
OX=[("m.v 로 쓰인 do / does / did 는 뜻이 없어요.",True,"m.v + ⓥ ⇒ 뜻이 X"),("일반 ⓥ do 는 'ⓝ를 하다' 라는 뜻이에요.",True,rv),("평서문에서 do / does / did 를 ⓥ 앞에 쓰면 ⓥ 를 강조해요.",True,re_),
("의문문에서 ⓢ 뒤의 ⓥ 는 원형이에요.",True,rq),("didn't 뒤의 ⓥ 는 과거로 써요.",False,"didn't + ⓥ(원형)"),("'Does Syd teaches students?' 는 맞는 문장이에요.",False,"Does 뒤 ⓥ 는 원형 → Does Syd teach students?"),
("'I did clean my table.' 은 맞는 문장이에요.",True,"did + clean(원형) ⇒ clean 을 강조"),("'Sara didn't her work.' 는 맞는 문장이에요.",False,"일반 ⓥ do 가 빠졌어요 → Sara didn't do her work."),
("'Did you do your best?' 에서 do 는 일반 ⓥ 예요.",True,"Did = m.v / do = 일반 ⓥ"),("'Syd does his homework.' 에서 does 는 뜻이 없어요.",False,"does = 일반 ⓥ ⇒ 'ⓝ를 하다'"),
("doesn't 는 does + not 이에요.",True,"does + not = doesn't"),("'She don't like cats.' 는 맞는 문장이에요.",False,"She ⇒ doesn't → She doesn't like cats."),("m.v do 로 강조할 때 뒤의 ⓥ 자리에 do 를 또 써요.",False,"강조의 ⓥ 자리에는 do 사용 X")]
for q,v,e in OX: b.ox(q,v,e)
# ---------- 3지 35
for i,t in enumerate(NQ[:8]): p=i%2; b.put(f"{BL}{ax(t,p).capitalize()} {low(t[0])} ___ {t[6]}?\n({kq(t,p)})",'do',['does','did'],f"{qs(t,p)} → ⓢ 뒤 일반 ⓥ 는 원형 do",HR)
AX=['do','does','did']
for i,t in enumerate(MQ[4:10]): p=(i%3==1); a=ax(t,p); b.put(f"{BL}___ {low(t[0])} {t[2]} {t[6]}?\n({kq(t,p)})",a.capitalize(),[x.capitalize() for x in AX if x!=a],f"{qs(t,p)} → {sx(t,p)}",HS)
for i,t in enumerate([M[0],M[1],M[8],N[5],N[7],N[9]]): p=(i%3==2); a=ax(t,p); b.put(f"{BL}{t[0]} ___ {t[2]} {t[6]}.\n({kn(t,p)})",a+"n't",[x+"n't" for x in AX if x!=a],f"{ng(t,p)} → {sx(t,p)}",HS)
for s,w,r in [("I did my job.",'did','일반 ⓥ'),("I did clean my table.",'did','m.v'),("Does Syd teach students?",'Does','m.v'),("Syd does his homework.",'does','일반 ⓥ'),("They do play soccer.",'do','m.v')]:
    b.put(f"다음 문장의 {w} 는 무엇일까요?\n{s}",r,['m.v' if r!='m.v' else '일반 ⓥ','be ⓥ'],f"{s} → {w} = {r} "+("(뒤에 ⓥ 가 있어요)" if r=='m.v' else "(뒤에 ⓝ 이 있어요 ⇒ 'ⓝ를 하다')"),'바로 뒤가 ⓥ 인지 ⓝ 인지 보아요')
b.put("ⓥ 를 강조하는 문장의 모양은?","ⓢ + do / does / did + ⓥ",["do / does / did + ⓢ + ⓥ","ⓢ + ⓥ + do / does / did"],re_,HF)
b.put("m.v do 의 의문문 모양은?","Do / Does / Did + ⓢ + ⓥ + ?",["ⓢ + Do / Does / Did + ⓥ + ?","Do / Does / Did + ⓥ + ⓢ + ?"],rq,HF)
b.put("m.v do 의 부정문 모양은?","ⓢ + do / does / did + not + ⓥ",["ⓢ + not + do / does / did + ⓥ","ⓢ + do / does / did + ⓥ + not"],rn,HF)
b.put("일반 ⓥ do 의 부정문 모양은?","ⓢ + do / does / did + not + do + ⓝ",["ⓢ + do / does / did + not + ⓝ","ⓢ + not + do + ⓝ"],"일반 ⓥ do 의 부정: ⓢ + do / does / did + not + do(원형) + ⓝ",HF)
b.put("일반 ⓥ do 의 의문문 모양은?","Do / Does / Did + ⓢ + do + ⓝ + ?",["Do / Does / Did + ⓢ + ⓝ + ?","ⓢ + do + ⓝ + do + ?"],"일반 ⓥ do 의 의문: Do / Does / Did + ⓢ + do(원형) + ⓝ + ?",HF)
b.put("did not 의 줄임말은?","didn't",["don't","doesn't"],"did + not = didn't",HF)
b.put("'최선을 다하다' 는 영어로?","do + 소유격 + best",["do + best + 소유격","소유격 + do + best"],"do + 소유격 + best ⇒ do your best",HF)
b.put("do (일반 ⓥ) 뒤에 올 수 있는 ⓝ 은?","my homework",["a key","a letter"],"do + homework ⇒ 숙제를 하다 / find a key · write a letter","'~를 하다' 가 되는지 보아요")
b.put("do (일반 ⓥ) 뒤에 올 수 있는 ⓝ 은?","a play",["milk","students"],"do + a play ⇒ 연극을 하다 / drink milk · teach students","'~를 하다' 가 되는지 보아요")
b.put("일반 ⓥ do 의 뜻은?","ⓝ를 하다",["ⓝ를 강조하다","뜻이 없다"],rv,HK)
# ---------- 4지 45
for i,t in enumerate([M[0],M[1],M[4],M[5],M[8],M[9]]): p=i%2; b.put(f"{KO}({ke(t,p)})",em(t,p),[we(t,p)[0],we(t,p)[1],we(t,p)[3 if (t[0]!='I') else 2]] if not(p) else we(t,p)[:3],f"{em(t,p)} → {re_}",HK)
def w3(L,i): return [x for j,x in enumerate(L) if j!=i]
for i,t in enumerate([M[2],M[3],M[6],M[9],M[11],N[2],N[3],N[1],N[6],N[8]]): p=(i%2==0); L=wq(t,p); b.put(f"{KO}({kq(t,p)})",qs(t,p),w3(L,[1,2,3][i%3] if i!=0 else 2),f"{qs(t,p)} → {rq} / {sx(t,p)}",HK)
for i,t in enumerate([M[4],M[5],M[7],M[8],M[10],M[2],N[4],N[5],N[0],N[6],N[10],N[11]]): p=(i%2==0); L=wn(t,p); b.put(f"{KO}({kn(t,p)})",ng(t,p),w3(L,[1,2,3][i%3]),f"{ng(t,p)} → {rn} / {sx(t,p)}",HK)
for t,p,w in [(N[0],1,["I did do job my.","I was my job.","I done my job."]),(N[1],0,["Syd do his homework.","Syd is his homework.","Syd doing his homework."]),(N[8],1,["The man does his duty.","The man was his duty.","The man didn't do his duty."]),(N[10],0,["The boys does their homework.","The boys are their homework.","The boys don't do their homework."])]: b.put(f"{KO}({kp(t,p)})",pl(t,p),w,f"{pl(t,p)} → {rv}",HK)
b.put(f"문장의 뜻으로 알맞은 것은?\n{em(M[10],0)}",ke(M[10],0),[kn(M[10],0),kq(M[10],0),kn(M[10],1)],f"{em(M[10],0)} → does 가 cook 을 강조",HK)
b.put(f"문장의 뜻으로 알맞은 것은?\n{qs(N[2],0)}",kq(N[2],0),[kq(N[2],1),kp(N[2],0),kn(N[2],0)],f"{qs(N[2],0)} → Does = m.v (뜻이 X) / do = 일반 ⓥ",HK)
b.put(f"문장의 뜻으로 알맞은 것은?\n{ng(N[5],0)}",kn(N[5],0),[kp(N[5],0),kn(N[5],1),kq(N[5],0)],f"{ng(N[5],0)} → doesn't = m.v / do = 일반 ⓥ",HK)
for s,r,o,g in [("Did you found a key?","found",["Did","you","a key"],qs(M[2],1)),("The man didn't finished the work.","finished",["The man","didn't","the work"],ng(M[4],1)),("Syd does studies English hard.","studies",["Syd","does","English"],em(M[0],0)),("Does she does her job?","does her job 의 does",["Does she 의 Does","she","her"],qs(N[2],0)),("Jack don't do a play.","don't",["Jack","do","a play"],ng(N[5],0))]: b.put(f"틀린 부분은?\n{s}",r,o,f"{s} → {g}",'모양을 하나씩 확인해요')
for s1,k1,s2,k2,a,w in [("___ you find a key?",kq(M[2],1),"I ___ my job.",kp(N[0],1),'did',['do','does','was']),("___ Syd teach students?",kq(M[3],0),"Mina ___ the dishes.",kp(N[9],0),'does',['do','did','is']),("___ they play soccer?",kq(M[6],0),"We ___ our homework.",kp(N[7],0),'do',['does','did','are']),
 ("Tom didn't ___ his best.",kn(N[11],1),"Does she ___ her job?",kq(N[2],0),'do',['does','did','done']),("Jack ___ write a letter.",ke(M[8],1),"The boys ___ their homework.",kp(N[10],1),'did',['do','does','were'])]:
    b.put(f"빈칸에 공통으로 들어갈 말은? (대문자·소문자는 상관없어요)\n{s1} ({k1})\n{s2} ({k2})",a,w,f"{s1.replace('___',a.capitalize() if s1.startswith('_') else a)} / {s2.replace('___',a)}",HK)
# ---------- 5지 45
BADS={"Syd does studies English hard.":em(M[0],0),"I did cleaned my table.":em(M[1],1),"Did you found a key?":qs(M[2],1),"Does Syd teaches students?":qs(M[3],0),"The man didn't finished the work.":ng(M[4],1),"She doesn't likes cats.":ng(M[5],0),
"Does they play soccer?":qs(M[6],0),"We doesn't eat pizza.":ng(M[7],0),"Jack did wrote a letter.":em(M[8],1),"Do the girl drink milk?":qs(M[9],0),"My mom don't cook pasta.":ng(M[10],0),"Did the students visited the museum?":qs(M[11],1),
"Did she did her job?":qs(N[2],1),"Did you your best?":qs(N[3],1),"Sara didn't her work.":ng(N[4],1),"Jack doesn't does a play.":ng(N[5],0),"Do Mina do the dishes?":qs(N[9],0),"They didn't did the dishes.":ng(N[6],1),
"The man don't do his duty.":ng(N[8],0),"Does Tom does his best?":qs(N[11],0),"The boys doesn't do their homework.":ng(N[10],0),"Syd not does his homework.":ng(N[1],0),"Did drink the girl milk?":qs(M[9],1),"We not did eat pizza.":ng(M[7],1)}
def why(w):
    r=BADS[w]
    if r.endswith('?'): return rq
    return rn if "n't" in r else re_
BK=list(BADS)
GD=[em(t,p) for t in M for p in(0,1)]+[qs(t,p) for t in MQ+NQ for p in(0,1)]+[ng(t,p) for t in M+N for p in(0,1)]+[pl(t,p) for t in N for p in(0,1)]
def pick(L,k,av=()):
    out=[];sub=set()
    for x in R.sample(L,len(L)):
        core=re.sub(r'\W','',x.split()[-1])
        if x in av or core in sub: continue
        out.append(x);sub.add(core)
        if len(out)==k:break
    return out
for w in BK[::2]: b.put('다음 중 틀린 문장은?',w,pick(GD,4,(BADS[w],)),f"{w} → {BADS[w]}  ({why(w)})",'모양이 틀린 문장을 찾아요')
for g in [em(M[6],0),qs(M[8],1),ng(M[9],1),pl(N[4],1),qs(N[8],0),ng(N[3],0),em(M[10],1),qs(N[10],1),ng(M[3],0),pl(N[9],0)]:
    ws=pick(BK,4,(g,)); b.put('다음 중 맞는 문장은?',g,ws,f"{g} → 맞는 문장 · 나머지는 모양이 틀렸어요: "+' / '.join(f"{x} → {BADS[x]}" for x in ws[:2])+" …",'모양이 맞는 문장을 찾아요')
for k in [2,3,1,4,3,2,4,1]:
    ws=pick(BK,5-k); L=pick(GD,k,tuple(BADS[x] for x in ws))+ws; R.shuffle(L)
    b.put('다음 중 맞는 문장은 모두 몇 개일까요?\n'+'\n'.join('· '+x for x in L),f'{k}개',[f'{m}개' for m in range(1,6) if m!=k],'틀린 문장: '+' / '.join(f"{x} → {BADS[x]}" for x in L if x in BADS),'한 문장씩 모양을 확인해요')
PQ='(A), (B) 에 알맞은 말끼리 짝지은 것은?\n'
for s,a,w,e in [(f"(A) you find a key? ({kq(M[2],1)})\n(B) Syd teach students? ({kq(M[3],0)})",'Did - Does',['Do - Does','Did - Do','Does - Did','Do - Did'],'찾았니 ⇒ 과거 Did / Syd · 현재 ⇒ Does'),
(f"Syd does (A) English hard.\nThe man didn't (B) the work.",'study - finish',['studies - finish','study - finished','studies - finished','studying - finish'],'m.v 뒤 ⓥ 는 모두 원형'),
(f"Does she (A) her job?\nSyd (B) his homework. ({kp(N[1],0)})",'do - does',['does - do','do - do','does - does','did - does'],'의문문의 일반 ⓥ 는 원형 do / Syd · 현재 ⇒ does'),
(f"Sara (A) do her work. ({kn(N[4],1)})\nWe (B) eat pizza. ({kn(M[7],0)})","didn't - don't",["doesn't - don't","didn't - doesn't","don't - didn't","doesn't - didn't"],"하지 않았다 ⇒ didn't / We · 현재 ⇒ don't"),
(f"I (A) my job. ({kp(N[0],1)})\nJack doesn't (B) a play.",'did - do',['did - does','do - does','does - do','did - did'],"했다 ⇒ did / doesn't 뒤 ⓥ 는 원형 do")]: b.put(PQ+s,a,w,e,HF)
PM=[em(M[1],1),qs(M[3],0),ng(M[4],1),em(M[0],0),qs(M[2],1),ng(M[5],0),em(M[6],0),qs(M[9],1)]; PN=[pl(N[0],1),pl(N[1],0),pl(N[6],0),pl(N[8],1),pl(N[5],1),pl(N[9],0)]
for j in range(3): b.put("do / does / did 가 일반 ⓥ (ⓝ를 하다) 로 쓰인 것은?",PN[j],[PM[(j*2+k)%8] for k in range(4)],f"{PN[j]} → 뒤에 ⓝ 이 와요 ⇒ 'ⓝ를 하다'",'바로 뒤가 ⓥ 인지 ⓝ 인지 보아요')
for j in range(3): b.put("do / does / did 가 m.v 로 쓰인 것은?",PM[j],[PN[(j+k)%6] for k in range(4)],f"{PM[j]} → ⓥ 와 함께 써요 ⇒ m.v (뜻이 X)",'ⓥ 가 따로 있는 문장을 찾아요')
b.put("빈칸에 들어갈 수 없는 것은?\nSyd does ___.","studies English",["his homework","his best","the dishes","his job"],"m.v does 뒤 ⓥ 는 원형 → Syd does study English.",HR)
b.put("빈칸에 들어갈 수 없는 것은?\nDid you ___?","found a key",["do your best","clean the table","eat pizza","write a letter"],"Did 뒤 ⓥ 는 원형 → Did you find a key?",HR)
b.put("빈칸에 들어갈 수 없는 것은?\n___ doesn't do the dishes.","They",["She","Jack","My mom","The man"],"They ⇒ don't","ⓢ 가 단수인지 보아요")
b.put("빈칸에 들어갈 수 없는 것은?\nDo ___ play soccer?","Syd",["you","they","the students","the boys"],"Syd (단수) ⇒ Does","ⓢ 가 단수인지 보아요")
# ---------- 서술형 45
def nt(s):
    o=[s]
    for x,z in (("don't",'do not'),("doesn't",'does not'),("didn't",'did not')):
        if x in s:o.append(s.replace(x,z))
    return o
def uniq(L): return list(dict.fromkeys(L))
pst=lambda s:re.sub(r"\b(does|do)n't\b","didn't",s,count=1) if "n't" in s else re.sub(r'^(Does|Do)\b','Did',s) if s.endswith('?') else s
ALT={"Syd does studies English hard.":["Syd studies English hard.","Syd did study English hard."],"I did cleaned my table.":["I cleaned my table."],"Did you found a key?":["Have you found a key?"],"Does Syd teaches students?":["Did Syd teach students?"],"The man didn't finished the work.":["The man hadn't finished the work.","The man hasn't finished the work."],
"Jack did wrote a letter.":["Jack wrote a letter."],"Did the students visited the museum?":["Have the students visited the museum?"],"Did you your best?":["Did you do your best?"],"Did drink the girl milk?":["Did the girl drink milk?"],"Do the girl drink milk?":["Do the girls drink milk?"],"The boys doesn't do their homework.":[],
"She doesn't likes cats.":["She likes cats."],"The man don't do his duty.":[],"We not did eat pizza.":[],"Syd not does his homework.":[]}
for w in BK:
    A=nt(BADS[w])+ALT.get(w,[]); g=BADS[w]
    if "n't" in g and "didn't" not in g: A+=nt(pst(g))
    elif g.endswith('?') and not g.startswith('Did'): A.append(pst(g))
    b.w(w,uniq(A),f"{w} → {g}  ({why(w)})")
def order(s,k,ch,e):
    q=ch[:]
    while q==ch: R.shuffle(q)
    b.w(f"다음 우리말에 맞게 [ ] 안의 말을 모두 써서 영어 문장으로 쓰세요. ( )\n({k})\n[ {' / '.join(q)} ]",[s],f"{s} → {e}")
O=[(em(M[4],1),ke(M[4],1),re_),(em(M[3],0),ke(M[3],0),re_),(em(M[9],1),ke(M[9],1),re_),(qs(M[8],1),kq(M[8],1),rq),(qs(M[10],0),kq(M[10],0),rq),(qs(N[4],1),kq(N[4],1),rq),(qs(N[8],1),kq(N[8],1),rq),(qs(N[3],0),kq(N[3],0),rq),(ng(M[11],1),kn(M[11],1),rn),(ng(M[6],0),kn(M[6],0),rn),(ng(N[0],1),kn(N[0],1),rn),(ng(N[2],0),kn(N[2],0),rn)]
for s,k,e in O:
    x=s[:-1]
    for a in ('The man','the man','The girl','My mom','my mom','The students','a letter','the work','the museum','his duty','your best','my job','her job','her work','her homework'): x=x.replace(a,a.replace(' ','_'))
    ch=[(w if w.split('_')[0] in NM else w[0].lower()+w[1:]).replace('_',' ') for w in x.split()]; order(s,k,ch,e)
for t,p in [(M[3],0),(M[8],1),(N[1],0)]: b.w(f"다음 문장을 의문문으로 바꿔 쓰세요. ( )\n{pl(t,p)}",[qs(t,p)],f"{qs(t,p)} → {rq}")
for t,p in [(M[4],1),(N[9],0),(N[7],1)]: b.w(f"다음 문장을 부정문으로 바꿔 쓰세요. ( )\n{pl(t,p)}",nt(ng(t,p)),f"{ng(t,p)} → {rn}")
for t,p in [(M[1],1),(M[5],0),(M[7],1)]: b.w(f"do / does / did 를 넣어 ⓥ 를 강조하는 문장으로 바꿔 쓰세요. ( )\n{pl(t,p)}",[em(t,p)],f"{em(t,p)} → {re_}")
b.out('/home/claude/m1231/q/items')
