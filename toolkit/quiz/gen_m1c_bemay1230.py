# 중1C 12/30 ② be able to ③ May — 205문항 (2지35·3지35·4지45·5지45·서술형45)
import re
src=open('/home/claude/bank145/gen.py').read(); exec(src[:src.index("G='/home/claude/eoeun-e6b/a/'")])
TAR.update({'4':45,'5':45,'w':45}); b=B([],12301)
NM={'I','Syd','Jack','Mina','Ben','Mia','Tom','Jane'}
low=lambda s:s if s in NM else s[0].lower()+s[1:]
BL='빈칸에 알맞은 것은?\n'; KO='우리말에 알맞은 영어 문장은?\n'
HB='ⓢ 에 맞는 beⓥ 를 골라요'; HR='ⓥ 는 원형이에요'; HK='우리말 뜻을 보아요'; HF='모양을 떠올려요'
F=dict(x.split(':') for x in 'drive:drives,driving throw:throws,throwing make:makes,making find:finds,finding use:uses,using break:breaks,breaking study:studies,studying speak:speaks,speaking clean:cleans,cleaning work:works,working read:reads,reading fix:fixes,fixing swim:swims,swimming carry:carries,carrying cook:cooks,cooking catch:catches,catching write:writes,writing climb:climbs,climbing open:opens,opening eat:eats,eating use:uses,using touch:touches,touching sit:sits,sitting play:plays,playing go:goes,going close:closes,closing like:likes,liking know:knows,knowing live:lives,living come:comes,coming watch:watches,watching'.split()); F={k:v.split(',') for k,v in F.items()}
# be able to: ⓢ be ⓥ 나머지 우리말
A=[("I","am","drive","my bus","나는 나의 버스를 운전할 수"),("We","are","throw","a basketball","우리는 농구공을 던질 수"),("You","are","make","a table","너는 탁자를 만들 수"),("Syd","is","find","treasures","Syd는 보물을 찾을 수"),
("She","is","use","this tool","그녀는 이 도구를 사용할 수"),("The people","are","break","stones","그 사람들은 돌을 깰 수"),("Jack","is","fix","the bike","Jack은 그 자전거를 고칠 수"),("They","are","swim","in the sea","그들은 바다에서 수영할 수"),
("The boy","is","carry","the box","그 소년은 그 상자를 나를 수"),("My mom","is","cook","pasta","나의 엄마는 파스타를 요리할 수"),("Ben","is","catch","the ball","Ben은 그 공을 잡을 수"),("The students","are","write","a letter","그 학생들은 편지를 쓸 수"),
("He","is","climb","the tree","그는 그 나무에 올라갈 수"),("The girls","are","read","the book","그 소녀들은 그 책을 읽을 수")]
be_not={'am':'am not','are':"aren't",'is':"isn't"}
a_=lambda t:f"{t[0]} {t[1]} able to {t[2]} {t[3]}."; aq=lambda t:f"{t[1].capitalize()} {low(t[0])} able to {t[2]} {t[3]}?"; an=lambda t:f"{t[0]} {be_not[t[1]]} able to {t[2]} {t[3]}."
k0=lambda t:t[4]+' 있다.'; kq=lambda t:t[4]+' 있니?'; kn=lambda t:t[4]+' 없다.'
QA=[t for t in A if t[0] not in('I','We')]
other=lambda x:{'am':['is','are'],'are':['is','am'],'is':['are','am']}[x]
# 허가
PY=[("study","math here","너는 여기에서 수학을 공부해도 된다.","너는 여기에서 수학을 공부하면 안 된다."),("clean","the robots","너는 그 로봇들을 청소해도 된다.","너는 그 로봇들을 청소하면 안 된다."),("open","the door","너는 그 문을 열어도 된다.","너는 그 문을 열면 안 된다."),
("eat","this cake","너는 이 케이크를 먹어도 된다.","너는 이 케이크를 먹으면 안 된다."),("touch","the cat","너는 그 고양이를 만져도 된다.","너는 그 고양이를 만지면 안 된다."),("sit","on the chair","너는 그 의자에 앉아도 된다.","너는 그 의자에 앉으면 안 된다."),("play","the game","너는 그 게임을 해도 된다.","너는 그 게임을 하면 안 된다.")]
PI=[("speak","English","제가 영어를 말해도 되나요?"),("use","your phone","제가 당신의 전화기를 써도 되나요?"),("go","home","제가 집에 가도 되나요?"),("close","the window","제가 그 창문을 닫아도 되나요?"),("read","your book","제가 당신의 책을 읽어도 되나요?"),("watch","TV","제가 TV를 봐도 되나요?")]
# 추측
G_=[("Syd","be","kind","Syd는 아마 친절할 것이다.","Syd는 아마 친절하지 않을 것이다."),("The girl","work","hard","그 소녀는 아마 열심히 일할 것이다.","그 소녀는 아마 열심히 일하지 않을 것이다."),("He","like","pizza","그는 아마 피자를 좋아할 것이다.","그는 아마 피자를 좋아하지 않을 것이다."),
("Mina","know","the answer","미나는 아마 그 답을 알 것이다.","미나는 아마 그 답을 알지 못할 것이다."),("The man","be","a teacher","그 남자는 아마 선생님일 것이다.","그 남자는 아마 선생님이 아닐 것이다."),("Tom","live","in Seoul","Tom은 아마 서울에 살 것이다.","Tom은 아마 서울에 살지 않을 것이다."),("She","come","to the party","그녀는 아마 그 파티에 올 것이다.","그녀는 아마 그 파티에 오지 않을 것이다."),("The boys","be","hungry","그 소년들은 아마 배고플 것이다.","그 소년들은 아마 배고프지 않을 것이다.")]
FS=lambda s,v:({'be':['are' if s=='The boys' else 'is','being']}.get(v) or F[v])
y=lambda t:f"You may {t[0]} {t[1]}."; yn=lambda t:f"You may not {t[0]} {t[1]}."; i_=lambda t:f"May I {t[0]} {t[1]}?"
m_=lambda t:f"{t[0]} may {t[1]} {t[2]}."; mn=lambda t:f"{t[0]} may not {t[1]} {t[2]}."
rs="ⓢ + beⓥ + able + to + ⓥ(원형)"; rq="beⓥ + ⓢ + able + to + ⓥ(원형) + ?"; rn="ⓢ + beⓥ + not + able + to + ⓥ(원형)"
rp="허가 평서: You + may + ⓥ(원형)"; ri="허가 의문: May + I + ⓥ(원형) + ?"; rpn="허가 부정: You + may + not + ⓥ(원형)"; rg="추측 평서: ⓢ + may + ⓥ(원형)"; rgn="추측 부정: ⓢ + may + not + ⓥ(원형)"
# 틀린 모양
def wa(t): s,e,v,r=t[:4]; return [f"{s} {e} able {v} {r}.",f"{s} {e} able to {F[v][1]} {r}.",f"{s} {other(e)[0]} able to {v} {r}.",f"{s} {e} able to {F[v][0]} {r}."]
def wq(t): s,e,v,r=low(t[0]),*t[1:4]; o=other(e)[0].capitalize(); return [f"{o} {s} able to {v} {r}?",f"{e.capitalize()} {s} able {v} {r}?",f"{e.capitalize()} able {s} to {v} {r}?",f"{e.capitalize()} {s} able to {F[v][0]} {r}?"]
def wn(t): s,e,v,r=t[:4]; return [f"{s} not {e} able to {v} {r}.",f"{s} {be_not[e]} able {v} {r}.",f"{s} {be_not[other(e)[0]]} able to {v} {r}.",f"{s} {be_not[e]} able to {F[v][1]} {r}."]
# ---------- 2지 35
for i,t in enumerate(A[:7]): b.put(f"{BL}{t[0]} {t[1]} able to ___ {t[3]}.\n({k0(t)})",t[2],[F[t[2]][i%2]],f"{a_(t)} → {rs}",HR)
for t in A[7:12]: b.put(f"{BL}{t[0]} ___ able to {t[2]} {t[3]}.\n({k0(t)})",t[1],[other(t[1])[0]],f"{a_(t)} → {t[0]} 뒤 beⓥ 는 {t[1]}",HB)
for i,t in enumerate(PY[:4]): b.put(f"{BL}You may ___ {t[1]}.\n({t[2]})",t[0],['to '+t[0] if i%2 else F[t[0]][1]],f"{y(t)} → {rp}",HR)
for i,t in enumerate(G_[1:4]): b.put(f"{BL}{t[0]} may not ___ {t[2]}.\n({t[4]})",t[1],[F[t[1]][i%2]],f"{mn(t)} → {rgn}",HR)
for t in (A[4],A[5],A[12]): b.put(f"{BL}{t[0]} ___ able to {t[2]} {t[3]}.\n({kn(t)})",be_not[t[1]],[t[1]],f"{an(t)} → ~할 수 없다 ⇒ {be_not[t[1]]} able to",HK)
OX=[("be able to 는 '능력' 의 뜻이에요.",True,"beⓥ + able + to + ⓥ ⇒ '능력'"),("can 은 formal, be able to 는 informal 이에요.",False,'Can ⇒ informal / be able to ⇒ formal'),("능력의 can 과 be able to 는 의미상 차이가 없어요.",True,'의미상 차이는 X'),
("be able to 뒤의 ⓥ 는 원형이에요.",True,rs),("be able to 의 의문문은 beⓥ 를 맨 앞에 써요.",True,rq),("'I is able to drive my bus.' 는 맞는 문장이에요.",False,'I 뒤 beⓥ 는 am → I am able to drive my bus.'),
("'Is Syd able to find treasures?' 는 맞는 문장이에요.",True,rq),("'She isn't able to uses this tool.' 는 맞는 문장이에요.",False,"to 뒤 ⓥ 는 원형 → She isn't able to use this tool."),
("may 에는 허가와 추측의 뜻이 있어요.",True,'May ⇒ 허가 / 추측'),("추측의 may 는 '~아마' 라는 뜻이에요.",True,"추측 ⇒ '~아마'"),("may 의 부정은 not 을 may 앞에 써요.",False,'may + not 순서예요'),
("'Syd may is kind.' 는 맞는 문장이에요.",False,'may 뒤 ⓥ 는 원형 → Syd may be kind.'),("'May I speak English?' 는 '제가 영어를 말해도 되나요?' 라는 뜻이에요.",True,'May + I ⇒ 허가를 물어봐요')]
for q,v,e in OX: b.ox(q,v,e)
# ---------- 3지 35
for t in A[:8]: b.put(f"{BL}{t[0]} ___ able to {t[2]} {t[3]}.\n({k0(t)})",t[1],other(t[1]),f"{a_(t)} → {t[0]} 뒤 beⓥ 는 {t[1]}",HB)
for t in QA[1:7]: b.put(f"{BL}{t[1].capitalize()} {low(t[0])} able to ___ {t[3]}?\n({kq(t)})",t[2],list(F[t[2]]),f"{aq(t)} → {rq}",HR)
for t in A[9:12]: b.put(f"{BL}{t[0]} {t[1]} ___ {t[2]} {t[3]}.\n({k0(t)})",'able to',['able','to able'],f"{a_(t)} → {rs}",HF)
for t in PI[:3]: b.put(f"{BL}___ I {t[0]} {t[1]}?\n({t[2]})",'May',['Am','Is'],f"{i_(t)} → {ri}",HF)
for i,t in enumerate(PY[1:4]): b.put(f"{BL}You ___ {t[0]} {t[1]}.\n({t[3]})",'may not',['not may',["don't may","aren't may"][i%2]],f"{yn(t)} → {rpn}",HF)
MN=[(y(PY[0]),PY[0][2],'허가'),(i_(PI[0]),PI[0][2],'허가'),(yn(PY[1]),PY[1][3],'허가'),(m_(G_[0]),G_[0][3],'추측'),(mn(G_[1]),G_[1][4],'추측')]
for s,k,m in MN: b.put(f"may 의 뜻은?\n{s}\n({k})",m,['추측' if m=='허가' else '허가','능력'],f"{k} → {m}",HK)
b.put("be able to 의 평서문 모양은?","ⓢ + beⓥ + able + to + ⓥ",["ⓢ + able + beⓥ + to + ⓥ","ⓢ + beⓥ + to + able + ⓥ"],rs,HF)
b.put("be able to 의 부정문 모양은?","ⓢ + beⓥ + not + able + to + ⓥ",["ⓢ + not + beⓥ + able + to + ⓥ","ⓢ + beⓥ + able + to + ⓥ + not"],rn,HF)
b.put("허가를 나타내는 may 의 의문문 모양은?","May + I + ⓥ + ?",["I + may + ⓥ + ?","May + ⓥ + I + ?"],ri,HF)
b.put("추측을 나타내는 may 의 부정문 모양은?","ⓢ + may + not + ⓥ",["ⓢ + not + may + ⓥ","ⓢ + may + ⓥ + not"],rgn,HF)
b.put("be able to 의 느낌은?","formal",["informal","과거"],"beⓥ + able + to + ⓥ ⇒ formal",HF)
b.put("be able to 의 뜻은?","능력",["허가","추측"],"beⓥ + able + to + ⓥ ⇒ '능력'",HF)
b.put("추측의 may 에 알맞은 우리말은?","~아마",["~해야 한다","~하는 중이다"],"추측 ⇒ '~아마'",HF)
# ---------- 4지 45
for i,t in enumerate(A[:8]): b.put(f"{KO}({k0(t)})",a_(t),[x for j,x in enumerate(wa(t)) if j!=i%4],f"{a_(t)} → {rs}",HK)
for i,t in enumerate(QA[:7]): b.put(f"{KO}({kq(t)})",aq(t),[x for j,x in enumerate(wq(t)) if j!=i%4],f"{aq(t)} → {rq}",HK)
for i,t in enumerate([A[k] for k in (0,3,4,5,8,11,13)]): b.put(f"{KO}({kn(t)})",an(t),[x for j,x in enumerate(wn(t)) if j!=i%4],f"{an(t)} → {rn}",HK)
for t in PI: b.put(f"{KO}({t[2]})",i_(t),[f"Am I may {t[0]} {t[1]}?",f"May I {F[t[0]][1]} {t[1]}?",f"May {t[0]} I {t[1]}?"],f"{i_(t)} → {ri}",HK)
for t in PY[:3]: b.put(f"{KO}({t[2]})",y(t),[yn(t),f"You may to {t[0]} {t[1]}.",f"You may {F[t[0]][1]} {t[1]}."],f"{y(t)} → {rp}",HK)
for t in PY[3:6]: b.put(f"{KO}({t[3]})",yn(t),[y(t),f"You not may {t[0]} {t[1]}.",f"You may not {F[t[0]][1]} {t[1]}."],f"{yn(t)} → {rpn}",HK)
for t in G_[:3]: b.put(f"{KO}({t[3]})",m_(t),[mn(t),f"{t[0]} may {FS(t[0],t[1])[0]} {t[2]}.",f"{t[0]} may to {t[1]} {t[2]}."],f"{m_(t)} → {rg}",HK)
MK=[(aq(A[8]),kq(A[8]),["그 소년은 그 상자를 날랐니?","그 소년은 그 상자를 날라야 하니?",kn(A[8])]),(an(A[9]),kn(A[9]),[k0(A[9]),"나의 엄마는 파스타를 요리하지 않았다.","나의 엄마는 파스타를 요리해야 한다."]),(m_(G_[3]),G_[3][3],[G_[3][4],"미나는 그 답을 알고 있었다.","미나는 그 답을 알아야 한다."])]
for s,k,w in MK: b.put(f"문장의 뜻으로 알맞은 것은?\n{s}",k,w,f"{s} → {k}",HK)
for s,r,o,g in ((("She is able to using this tool."),"using",["She","is able","this tool"],a_(A[4])),("The people isn't able to break stones.","isn't",["The people","able to","break"],an(A[5])),("Mina may knows the answer.","knows",["Mina","may","the answer"],m_(G_[3]))):
    b.put(f"틀린 부분은?\n{s}",r,o,f"{s} → {g}",'모양을 하나씩 확인해요')
b.put("'Jack can fix the bike.' 와 뜻이 같은 문장은?",a_(A[6]),[an(A[6]),"Jack may not fix the bike.",aq(A[6])],"능력의 can = be able to (의미상 차이는 X)",HF)
b.put("May 의 두 가지 뜻으로 알맞은 것은?","허가 / 추측",["허가 / 과거","능력 / 과거","능력 / 미래"],"May ⇒ 허가 / 추측",HF)
# ---------- 5지 45
BADS={"I is able to drive my bus.":a_(A[0]),"We are able throw a basketball.":a_(A[1]),"Is you able to make a table?":aq(A[2]),"Syd is able to finds treasures.":a_(A[3]),"She not is able to use this tool.":an(A[4]),"The people are able to breaking stones.":a_(A[5]),
"Does Jack able to fix the bike?":aq(A[6]),"They is able to swim in the sea.":a_(A[7]),"The boy able to carry the box.":a_(A[8]),"My mom isn't able cook pasta.":an(A[9]),"Is Ben able to catches the ball?":aq(A[10]),"The students isn't able to write a letter.":an(A[11]),"Is able he to climb the tree?":aq(A[12]),
"You may studying math here.":y(PY[0]),"You not may clean the robots.":yn(PY[1]),"You may to open the door.":y(PY[2]),"May speak I English?":i_(PI[0]),"May I using your phone?":i_(PI[1]),"Am I may go home?":i_(PI[2]),
"Syd may is kind.":m_(G_[0]),"The girl may not works hard.":mn(G_[1]),"He may to like pizza.":m_(G_[2]),"Mina may knows the answer.":m_(G_[3]),"The man may not is a teacher.":mn(G_[4])}
def why(w):
    r=BADS[w]
    if 'able' in r: return rq if r.endswith('?') else (rn if ("n't" in r or ' not ' in r) else rs)
    if r.startswith('May'): return ri
    if r.startswith('You'): return rpn if ' not ' in r else rp
    return rgn if ' not ' in r else rg
BK=list(BADS)
GD=[a_(t) for t in A]+[aq(t) for t in QA]+[an(t) for t in A]+[y(t) for t in PY]+[yn(t) for t in PY]+[i_(t) for t in PI]+[m_(t) for t in G_]+[mn(t) for t in G_]
R=random.Random(78)
def pick(L,k,av=()):
    out=[];sub=set()
    for x in R.sample(L,len(L)):
        core=re.sub(r'\W','',x.split()[-1])
        if x in av or core in sub: continue
        out.append(x);sub.add(core)
        if len(out)==k:break
    return out
for w in BK[::2]: b.put('다음 중 틀린 문장은?',w,pick(GD,4,(BADS[w],)),f"{w} → {BADS[w]}  ({why(w)})",'모양이 틀린 문장을 찾아요')
for g in [aq(A[13]),yn(PY[5]),a_(A[12]),i_(PI[4]),mn(G_[6]),m_(G_[7]),an(A[10]),y(PY[3]),aq(A[9]),m_(G_[5])]:
    ws=pick(BK,4,(g,)); b.put('다음 중 맞는 문장은?',g,ws,f"{g} → 맞는 문장 · 나머지는 모양이 틀렸어요: "+' / '.join(f"{x} → {BADS[x]}" for x in ws[:2])+" …",'모양이 맞는 문장을 찾아요')
for k in [2,3,1,4,3,2,4,1]:
    ws=pick(BK,5-k); L=pick(GD,k,tuple(BADS[x] for x in ws))+ws; R.shuffle(L)
    b.put('다음 중 맞는 문장은 모두 몇 개일까요?\n'+'\n'.join('· '+x for x in L),f'{k}개',[f'{m}개' for m in range(1,6) if m!=k],'틀린 문장: '+' / '.join(f"{x} → {BADS[x]}" for x in L if x in BADS),'한 문장씩 모양을 확인해요')
PQ='(A), (B) 에 알맞은 말끼리 짝지은 것은?\n'
for s,a,w,e in [("I (A) able to drive my bus.\nWe (B) able to throw a basketball.",'am - are',['am - is','is - are','are - am','are - is'],'I ⇒ am / We ⇒ are'),
("(A) Syd able to find treasures?\n(B) you able to make a table?",'Is - Are',['Are - Is','Is - Am','Are - Are','Am - Is'],'Syd ⇒ Is / you ⇒ Are'),
("You may (A) math here.\nSyd may (B) kind.",'study - be',['studying - be','study - is','studies - is','to study - be'],'may 뒤 ⓥ 는 모두 원형'),
("She isn't able to (A) this tool.\nMay I (B) English?",'use - speak',['uses - speak','use - speaking','using - speak','uses - speaks'],'ⓥ 는 모두 원형'),
("The people (A) able to break stones. (그 사람들은 돌을 깰 수 없다.)\nJack (B) able to fix the bike. (Jack은 그 자전거를 고칠 수 있다.)","aren't - is",["isn't - is","are - isn't","aren't - are","isn't - are"],"The people ⇒ aren't / Jack ⇒ is")]: b.put(PQ+s,a,w,e,HF)
pg=[(y(PY[0]),PY[0][2]),(yn(PY[1]),PY[1][3]),(i_(PI[0]),PI[0][2]),(y(PY[4]),PY[4][2]),(i_(PI[3]),PI[3][2])]; gg=[(m_(G_[0]),G_[0][3]),(mn(G_[1]),G_[1][4]),(m_(G_[2]),G_[2][3]),(mn(G_[3]),G_[3][4]),(m_(G_[4]),G_[4][3])]
for j in range(3): b.put("may 가 '추측' 의 뜻으로 쓰인 것은?",f"{gg[j][0]} ({gg[j][1]})",[f"{x} ({z})" for i,(x,z) in enumerate(pg) if i!=j],f"{gg[j][1]} → 추측 '~아마'",HK)
for j in range(3): b.put("may 가 '허가' 의 뜻으로 쓰인 것은?",f"{pg[j][0]} ({pg[j][1]})",[f"{x} ({z})" for i,(x,z) in enumerate(gg) if i!=j],f"{pg[j][1]} → 허가",HK)
for t in (A[10],A[13]): b.put(f"{KO}({kq(t)})",aq(t),wq(t),f"{aq(t)} → {rq}",HK)
b.put(f"{KO}({kn(A[12])})",an(A[12]),wn(A[12]),f"{an(A[12])} → {rn}",HK)
b.put("빈칸에 들어갈 수 없는 것은?\nHe is able to ___.","fixes the bike",["drive a bus","find treasures","use this tool","swim in the sea"],"to 뒤 ⓥ 는 원형 → fix the bike",HR)
# ---------- 서술형 45
def nt(s):
    o=[s]
    for x,z in (("isn't",'is not'),("aren't",'are not')):
        if x in s:o.append(s.replace(x,z))
    if s.startswith('I am '): o.append("I'm "+s[5:])
    for h,z in (('She is ',"She's "),('He is ',"He's "),('We are ',"We're "),('They are ',"They're "),('You are ',"You're ")):
        for x in list(o):
            if x.startswith(h): o.append(z+x[len(h):])
    return o
def past(s): return [re.sub(r"\b(am|is)\b",'was',s,1).replace('are','were',1) if ' are ' in s else re.sub(r"\b(am|is)\b",'was',s,1)]
ALT={"I is able to drive my bus.":["I was able to drive my bus."],"Is you able to make a table?":["Were you able to make a table?"],"Does Jack able to fix the bike?":["Was Jack able to fix the bike?"],"They is able to swim in the sea.":["They were able to swim in the sea."],"The boy able to carry the box.":["The boy was able to carry the box."],"The students isn't able to write a letter.":["The students weren't able to write a letter.","The students were not able to write a letter.","The student isn't able to write a letter.","The student is not able to write a letter."],"She not is able to use this tool.":[],
"We are able throw a basketball.":["We can throw a basketball."],"You may studying math here.":["You are studying math here.","You may be studying math here."],"May I using your phone?":["Am I using your phone?"],"Am I may go home?":["Am I going home?"],"Syd may is kind.":["Syd is kind."],"The girl may not works hard.":["The girl works hard."],"Mina may knows the answer.":["Mina knows the answer."],"He may to like pizza.":["He likes pizza."],"The man may not is a teacher.":["The man is not a teacher.","The man isn't a teacher."],"The people are able to breaking stones.":["The people are breaking stones."]}
for w in BK: b.w(w,nt(BADS[w])+ALT.get(w,[]),f"{w} → {BADS[w]}  ({why(w)})")
P='( ) 안에 알맞은 말을 쓰세요. '
b.w(f"I ( ) able to drive my bus.\n(나는 나의 버스를 운전할 수 있다.)\n{P}[ be ]",['am'],f"{a_(A[0])} → I 뒤 beⓥ 는 am")
b.w(f"Is Syd able to ( ) treasures?\n(Syd는 보물을 찾을 수 있니?)\n{P}[ finds ]",['find'],f"{aq(A[3])} → {rq}")
b.w(f"The people ( ) able to break stones.\n(그 사람들은 돌을 깰 수 없다.)\n{P}[ be / not ]",["aren't",'are not'],f"{an(A[5])} → {rn}")
b.w(f"Syd may ( ) kind.\n(Syd는 아마 친절할 것이다.)\n{P}[ is ]",['be'],f"{m_(G_[0])} → {rg}")
for t in (A[4],A[6],A[1]): b.w(f"can 을 be able to 로 바꿔 쓰세요. ( )\n{t[0]} can {t[2]} {t[3]}.",nt(a_(t)),f"{a_(t)} → {rs}")
for t in (A[8],A[11]): b.w(f"다음 문장을 의문문으로 바꿔 쓰세요. ( )\n{a_(t)}",[aq(t)],f"{aq(t)} → {rq}")
for t in (A[12],A[7]): b.w(f"다음 문장을 부정문으로 바꿔 쓰세요. ( )\n{a_(t)}",nt(an(t)),f"{an(t)} → {rn}")
b.w(f"다음 문장을 부정문으로 바꿔 쓰세요. ( )\n{y(PY[3])}",[yn(PY[3])],f"{yn(PY[3])} → {rpn}")
for o,k,a,e in [("able / to / Are / make / you / a table / ?",kq(A[2]),[aq(A[2])],rq),("to / isn't / She / use / able / this tool",kn(A[4]),nt(an(A[4])),rn),("speak / I / May / English / ?",PI[0][2],[i_(PI[0])],ri),("not / the cat / may / You / touch",PY[4][3],[yn(PY[4])],rpn),("work / may / The girl / hard / not",G_[1][4],[mn(G_[1])],rgn)]: b.w(f"다음 우리말에 맞게 영어 문장으로 쓰세요. ( )\n({k})\n[ {o} ]",a,f"{a[0]} → {e}")
for k,a,h in [(k0(A[10]),nt(a_(A[10])),'be / able to / catch / the ball'),(PY[5][2],[y(PY[5])],'may / sit / on the chair'),(PI[2][2],[i_(PI[2])],'may / go / home'),(G_[5][3],[m_(G_[5])],'may / live / in Seoul')]: b.w(f"다음 우리말을 영어로 쓰세요. ( )\n({k})\n[ {h} ]",a,f"{a[0]} → ⓥ 는 원형")
print(Counter('w' if x.get('w') else len(x['o']) for x in b.L))
b.out('/home/claude/c1230/q/items')
