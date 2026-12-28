# 중1B 12/28 <F.ad> 빈도부사 — 205문항
import re
src=open('/home/claude/bank145/gen.py').read(); exec(src[:src.index("G='/home/claude/eoeun-e6b/a/'")])
TAR.update({'4':45,'5':45,'w':45}); b=B([],122817)
BL='빈칸에 알맞은 것은?\n'; KO='우리말에 알맞은 영어 문장은?\n'
HP='F.ad 자리를 떠올려요'; HK='우리말 뜻을 보아요'; HN='ⓢ 와 ⓥ 의 수일치를 확인해요'; HO='m.v 가 있으면 ⓥ 는 원형'; HG='Positive / Negative 를 나눠 보아요'
MEAN={'always':'항상','usually':'보통','often':'자주','frequently':'빈번히','sometimes':'가끔','occasionally':'아주 가끔'}
RARE=['hardly','seldom','rarely','barely']; NEV=['never','not ever']; STR={'always','never','hardly','barely'}
r1='be ⓥ 뒤: ⓢ + be ⓥ + F.ad + C(ⓐ)'; r2='일반 ⓥ 앞: ⓢ + F.ad + ⓥ(수일치) + O'; r3='m.v 뒤: ⓢ + m.v + F.ad + ⓥ(원형)'; rn='Negative F.ad 에는 not 이 포함 → not 을 같이 쓰지 않아요'
# be ⓥ
E=[("Syd","is","always","sick","Syd는 항상 아프다."),("I","am","hardly","foolish","나는 거의 어리석지 않다."),("We","are","sometimes","happy","우리는 가끔 행복하다."),("The boy","is","never","late","그 소년은 절대 늦지 않는다."),
("My friends","are","often","busy","나의 친구들은 자주 바쁘다."),("She","is","usually","quiet","그녀는 보통 조용하다."),("They","are","rarely","angry","그들은 거의 화나지 않는다."),("Jack","is","always","kind","Jack은 항상 친절하다."),
("The dogs","are","never","dirty","그 개들은 절대 더럽지 않다."),("I","am","always","hungry","나는 항상 배고프다."),("The room","is","seldom","clean","그 방은 거의 깨끗하지 않다."),("You","are","never","boring","너는 절대 지루하지 않다.")]
# 일반 ⓥ : ⓢ ad 알맞은ⓥ 다른꼴 ing O
V=[("He","seldom","studies","study","studying","math","그는 수학을 거의 공부하지 않는다."),("The girl","often","meets","meet","meeting","her friend","그 소녀는 자주 그녀의 친구를 만난다."),("My friends","never","learn","learns","learning","science","나의 친구들은 절대 과학을 배우지 않는다."),
("She","always","drinks","drink","drinking","milk","그녀는 항상 우유를 마신다."),("They","usually","play","plays","playing","soccer","그들은 보통 축구를 한다."),("Jack","hardly","eats","eat","eating","carrots","Jack은 당근을 거의 먹지 않는다."),
("We","sometimes","watch","watches","watching","a movie","우리는 가끔 영화를 본다."),("My mom","always","cooks","cook","cooking","dinner","나의 엄마는 항상 저녁을 요리한다."),("The boys","rarely","clean","cleans","cleaning","the room","그 소년들은 그 방을 거의 청소하지 않는다."),
("Mina","never","tells","tell","telling","a lie","미나는 절대 거짓말을 하지 않는다."),("I","frequently","use","uses","using","a computer","나는 빈번히 컴퓨터를 사용한다."),("His brother","occasionally","writes","write","writing","a letter","그의 남동생은 아주 가끔 편지를 쓴다."),("The students","always","read","reads","reading","books","그 학생들은 항상 책을 읽는다.")]
# m.v : ⓢ m.v ad ⓥ -s ing O
M=[("I","can","occasionally","climb","climbs","climbing","a tree","나는 아주 가끔 나무에 올라갈 수 있다."),("She","should","rarely","read","reads","reading","comic books","그녀는 만화책을 거의 읽지 않아야 한다."),("Syd","must","always","teach","teaches","teaching","students well","Syd는 항상 학생들을 잘 가르쳐야 한다."),
("You","should","never","touch","touches","touching","the box","너는 절대 그 상자를 만지지 않아야 한다."),("He","must","always","wear","wears","wearing","a hat","그는 항상 모자를 써야 한다."),("We","can","sometimes","play","plays","playing","games","우리는 가끔 게임을 할 수 있다."),
("Tom","can","hardly","speak","speaks","speaking","English","Tom은 영어를 거의 말할 수 없다."),("The boy","must","never","open","opens","opening","the door","그 소년은 절대 그 문을 열지 않아야 한다."),("They","should","always","help","helps","helping","the old man","그들은 항상 그 노인을 도와야 한다."),("My dad","can","often","fix","fixes","fixing","a car","나의 아빠는 자주 차를 고칠 수 있다.")]
e=lambda t:f"{t[0]} {t[1]} {t[2]} {t[3]}."; v=lambda t:f"{t[0]} {t[1]} {t[2]} {t[5]}."; m=lambda t:f"{t[0]} {t[1]} {t[2]} {t[3]} {t[6]}."
def we(t): s,be,ad,a=t[:4]; x={'is':'are','are':'is','am':'is'}[be]; return [f"{s} {ad} {be} {a}.",f"{s} {x} {ad} {a}.",f"{s} {a} {be} {ad}.",f"{s} {ad} {a}."]
def wv(t): s,ad,g,o,i,O=t[:6]; return [f"{s} {g} {ad} {O}.",f"{s} {ad} {o} {O}.",f"{s} {ad} {i} {O}.",f"{s} {'am' if s=='I' else 'is' if g.endswith('s') else 'are'} {ad} {g} {O}."]
def wm(t): s,mv,ad,g,o,i,O=t[:7]; return [f"{s} {mv} {g} {ad} {O}.",f"{s} {mv} {ad} {o} {O}.",f"{s} {mv} {ad} to {g} {O}.",f"{s} {mv} {ad} {i} {O}."]
# ---------- 2지 35
for w,p in [('always',1),('seldom',0),('frequently',1),('barely',0),('occasionally',1),('never',0)]: b.put(f"'{w}' 는 어느 쪽일까요?",'Positive' if p else 'Negative',['Negative' if p else 'Positive'],f"{w} ⇒ "+(f"Positive ({MEAN[w]})" if p else f"Negative ({'절대 안 함' if w=='never' else '거의 ⓥ 안 한다'})"),HG)
for t in (E[0],E[1],E[3],E[7],E[8]): b.put(f"{BL}{t[0]} ___ {t[3]}.\n({t[4]})",f"{t[1]} {t[2]}",[f"{t[2]} {t[1]}"],f"{e(t)} → {r1}",HP)
for t in (V[0],V[1],V[5],V[7],V[9]): b.put(f"{BL}{t[0]} ___ {t[5]}.\n({t[6]})",f"{t[1]} {t[2]}",[f"{t[2]} {t[1]}"],f"{v(t)} → {r2}",HP)
for t in (M[0],M[1],M[4],M[8]): b.put(f"{BL}{t[0]} ___ {t[6]}.\n({t[7]})",f"{t[1]} {t[2]} {t[3]}",[f"{t[1]} {t[3]} {t[2]}"],f"{m(t)} → {r3}",HP)
for t in (V[2],V[3],V[4],V[8],V[12]): b.put(f"{BL}{t[0]} {t[1]} ___ {t[5]}.\n({t[6]})",t[2],[t[3]],f"{v(t)} → ⓢ 와 ⓥ 수일치",HN)
b.ox('F.ad 는 Frequency adverb, 빈도부사예요.',True,'F.ad ⇒ Frequency adverb ⇒ 빈도부사')
b.ox('F.ad 는 ⓢ 가 ⓥ 의 행동을 얼마나 자주 하는지 말할 때 써요.',True,'주관적으로 얼마나 자주 하는지 말할 때 사용')
b.ox('F.ad 는 be ⓥ 앞에 써요.',False,r1)
b.ox('F.ad 는 일반 ⓥ 앞에 써요.',True,r2)
b.ox('F.ad 는 m.v 뒤, ⓥ 앞에 써요.',True,r3)
b.ox('Negative F.ad 는 not 과 같이 쓸 수 있어요.',False,rn)
b.ox('hardly 와 seldom 은 뜻이 같아요.',True,'hardly / seldom / rarely / barely ⇒ 거의 ⓥ 안 한다')
b.ox("'He seldom study math.' 는 맞는 문장이에요.",False,'He 는 단수 → He seldom studies math.')
b.ox("'She should rarely read comic books.' 는 맞는 문장이에요.",True,r3)
b.ox('never 는 「거의 안 한다」 라는 뜻이에요.',False,'never ⇒ 절대 안 함')
# ---------- 3지 35
for w,x in [('always',['often','never']),('usually',['always','hardly']),('often',['always','seldom']),('frequently',['usually','rarely']),('sometimes',['always','never']),('occasionally',['always','usually'])]: b.put(f"'{MEAN[w]}' 의 뜻을 가진 F.ad 는?",w,x,f"{w} - {MEAN[w]}",HK)
for w,x in [('always',['보통','가끔']),('usually',['항상','절대 안 함']),('often',['항상','거의 ⓥ 안 한다']),('frequently',['항상','아주 가끔']),('sometimes',['항상','보통']),('occasionally',['항상','빈번히'])]: b.put(f"'{w}' 의 뜻은?",MEAN[w],x,f"{w} - {MEAN[w]}",HK)
for w in RARE+NEV: b.put(f"'{w}' 의 뜻은?",'절대 안 함' if w in NEV else '거의 ⓥ 안 한다',['거의 ⓥ 안 한다' if w in NEV else '절대 안 함','항상'],f"{w} ⇒ "+('절대 안 함' if w in NEV else '거의 ⓥ 안 한다'),HG)
for t in (E[2],E[4],E[5],E[9],E[10]): b.put(f"{BL}{t[0]} ___ {t[2]} {t[3]}.\n({t[4]})",t[1],[x for x in ('is','am','are') if x!=t[1]],f"{e(t)} → ⓢ 에 맞는 be ⓥ + F.ad",HN)
for t in (V[0],V[5],V[6],V[7],V[11]): b.put(f"{BL}{t[0]} {t[1]} ___ {t[5]}.\n({t[6]})",t[2],[t[3],t[4]],f"{v(t)} → ⓢ 와 ⓥ 수일치",HN)
for t in (M[0],M[2],M[3],M[6],M[7]): b.put(f"{BL}{t[0]} {t[1]} {t[2]} ___ {t[6]}.\n({t[7]})",t[3],[t[4],t[5]],f"{m(t)} → {r3}",HO)
b.put('일반 ⓥ 문장에서 F.ad 의 자리는?','일반 ⓥ 앞',['문장 맨 뒤','ⓥ 와 O 사이'],r2,HP)
b.put('Negative F.ad 와 같이 쓸 수 없는 말은?','not',['be ⓥ','m.v'],rn,HG)
# ---------- 4지 45
for t in E[:8]: b.put(f"{KO}({t[4]})",e(t),we(t)[:3],f"{e(t)} → {r1}",HK)
for t in V[:10]: b.put(f"{KO}({t[6]})",v(t),wv(t)[:3],f"{v(t)} → {r2}",HK)
for t in M[:8]: b.put(f"{KO}({t[7]})",m(t),wm(t)[:3],f"{m(t)} → {r3}",HK)
MS=[(e(E[0]),E[0][4],["Syd는 가끔 아프다.","Syd는 거의 아프지 않다.","Syd는 절대 아프지 않다."]),(e(E[6]),E[6][4],["그들은 항상 화가 난다.","그들은 자주 화가 난다.","그들은 가끔 화가 난다."]),(v(V[2]),V[2][6],["나의 친구들은 항상 과학을 배운다.","나의 친구들은 과학을 거의 배우지 않는다.","나의 친구들은 가끔 과학을 배운다."]),
(v(V[4]),V[4][6],["그들은 항상 축구를 한다.","그들은 거의 축구를 하지 않는다.","그들은 절대 축구를 하지 않는다."]),(m(M[1]),M[1][7],["그녀는 만화책을 항상 읽어야 한다.","그녀는 만화책을 자주 읽어야 한다.","그녀는 만화책을 가끔 읽어야 한다."]),(m(M[5]),M[5][7],["우리는 항상 게임을 할 수 있다.","우리는 거의 게임을 할 수 없다.","우리는 절대 게임을 할 수 없다."])]
for s,k,w in MS: b.put(f"문장의 뜻으로 알맞은 것은?\n{s}",k,w,f"{s} → {k}",HK)
PS=[("always","( A ) Syd ( B ) is ( C ) sick ( D ).",'C',e(E[0]),r1),("never","( A ) The boy ( B ) is ( C ) late ( D ).",'C',e(E[3]),r1),("never","My ( A ) friends ( B ) learn ( C ) science ( D ).",'B',v(V[2]),r2),("hardly","( A ) Jack ( B ) eats ( C ) carrots ( D ).",'B',v(V[5]),r2),("always","Syd must ( A ) teach ( B ) students ( C ) well ( D ).",'A',m(M[2]),r3),("never","You should ( A ) touch ( B ) the ( C ) box ( D ).",'A',m(M[3]),r3)]
for w,s,a,f,r in PS: b.put(f"'{w}' 가 들어갈 자리는?\n{s}",f"( {a} )",[f"( {x} )" for x in 'ABCD' if x!=a],f"{f} → {r}",HP)
for a,o in [('never',['always','often','usually']),('sometimes',['hardly','rarely','seldom']),('barely',['frequently','sometimes','occasionally']),('usually',['never','barely','not ever'])]: b.put('나머지 셋과 종류(Positive / Negative)가 다른 하나는?',a,o,f"{a} ⇒ {'Positive' if a in MEAN else 'Negative'} · 나머지는 {'Negative' if a in MEAN else 'Positive'}",HG)
b.put('F.ad 가 들어간 be ⓥ 문장의 모양은?','ⓢ + be ⓥ + F.ad + C(ⓐ)',['ⓢ + F.ad + be ⓥ + C(ⓐ)','ⓢ + be ⓥ + C(ⓐ) + F.ad','F.ad + be ⓥ + ⓢ + C(ⓐ)'],r1,HP)
b.put('F.ad 가 들어간 일반 ⓥ 문장의 모양은?','ⓢ + F.ad + ⓥ + O',['ⓢ + ⓥ + F.ad + O','ⓢ + ⓥ + O + F.ad','ⓥ + F.ad + ⓢ + O'],r2,HP)
b.put('F.ad 가 들어간 m.v 문장의 모양은?','ⓢ + m.v + F.ad + ⓥ(원형)',['ⓢ + m.v + ⓥ(원형) + F.ad','ⓢ + F.ad + ⓥ(원형) + m.v','m.v + F.ad + ⓢ + ⓥ(원형)'],r3,HP)
# ---------- 5지 45
BADS={"Syd always is sick.":(e(E[0]),r1),"I hardly am foolish.":(e(E[1]),r1),"The boy never is late.":(e(E[3]),r1),"They is rarely angry.":(e(E[6]),'They ⇒ are'),"Jack are always kind.":(e(E[7]),'Jack ⇒ is'),"The dogs dirty are never.":(e(E[8]),r1),
"He studies seldom math.":(v(V[0]),r2),"The girl often meet her friend.":(v(V[1]),'수일치: The girl ⇒ meets'),"My friends never learns science.":(v(V[2]),'수일치: My friends ⇒ learn'),"She drinks always milk.":(v(V[3]),r2),"Jack hardly eating carrots.":(v(V[5]),r2),"My mom cooks always dinner.":(v(V[7]),r2),"The boys clean rarely the room.":(v(V[8]),r2),"Mina doesn't never tell a lie.":(v(V[9]),rn),
"I can climb occasionally a tree.":(m(M[0]),r3),"She should rarely reads comic books.":(m(M[1]),r3),"Syd must always to teach students well.":(m(M[2]),r3),"You shouldn't never touch the box.":(m(M[3]),rn),"He must always wears a hat.":(m(M[4]),r3),"Tom can hardly speaking English.":(m(M[6]),r3),"The boy must open never the door.":(m(M[7]),r3),"They should help always the old man.":(m(M[8]),r3)}
BK=list(BADS); GD=[e(t) for t in E]+[v(t) for t in V]+[m(t) for t in M]; R=random.Random(28)
def pick(L,k,av=()):
    out=[];sub=set()
    for x in R.sample(L,len(L)):
        c=x.split()[-1]
        if x in av or c in sub: continue
        out.append(x);sub.add(c)
        if len(out)==k:break
    return out
for w in BK[::2]+[BK[13]]: b.put('다음 중 틀린 문장은?',w,pick(GD,4,(BADS[w][0],)),f"{w} → {BADS[w][0]}  ({BADS[w][1]})",'F.ad 자리와 ⓥ 모양을 확인해요')
for g,r in [(e(E[5]),r1),(v(V[6]),r2),(m(M[5]),r3),(e(E[11]),r1),(v(V[10]),r2),(m(M[9]),r3),(v(V[12]),r2),(e(E[10]),r1),(v(V[11]),r2)]:
    ws=pick(BK,4,()); b.put('다음 중 맞는 문장은?',g,ws,f"{g} → {r} · 틀린 문장: "+' / '.join(f"{x} → {BADS[x][0]}" for x in ws),'F.ad 자리와 ⓥ 모양을 확인해요')
for k in [3,2,4,1,2,3,1,4]:
    ws=pick(BK,5-k); L=pick(GD,k,tuple(BADS[x][0] for x in ws))+ws; R.shuffle(L)
    b.put('다음 중 맞는 문장은 모두 몇 개일까요?\n'+'\n'.join('· '+x for x in L),f'{k}개',[f'{n}개' for n in range(1,6) if n!=k],'틀린 문장: '+' / '.join(f"{x} → {BADS[x][0]}" for x in L if x in BADS),'한 문장씩 확인해요')
PQ='(A), (B) 에 알맞은 말끼리 짝지은 것은?\n'
for s,a,w,x in [("He seldom (A) math.\nShe should rarely (B) comic books.",'studies - read',['study - read','studies - reads','study - reads','studying - reading'],'일반 ⓥ 는 수일치 / m.v 뒤 ⓥ 는 원형'),
("The girl often (A) her friend.\nMy friends never (B) science.",'meets - learn',['meet - learn','meets - learns','meet - learns','meeting - learning'],'ⓢ 와 ⓥ 수일치: The girl ⇒ meets / My friends ⇒ learn'),
("Syd (A) sick. (Syd는 항상 아프다.)\nShe (B) milk. (그녀는 항상 우유를 마신다.)",'is always - always drinks',['always is - always drinks','is always - drinks always','always is - drinks always','is always - always drink'],'be ⓥ 뒤 / 일반 ⓥ 앞'),
("They (A) rarely angry.\nJack (B) always kind.",'are - is',['is - are','are - are','is - is','am - is'],'They ⇒ are / Jack ⇒ is'),
("Tom can hardly (A) English.\nMina never (B) a lie.",'speak - tells',['speaks - tells','speak - tell','speaks - tell','speaking - telling'],'m.v 뒤 ⓥ 는 원형 / Mina ⇒ tells')]: b.put(PQ+s,a,w,x,'ⓢ 와 m.v 를 먼저 찾아요')
for t in (V[8],V[9]): 
    alt=f"{t[0]} {'don’t' if False else ('doesn'+chr(39)+'t' if t[2].endswith('s') else 'don'+chr(39)+'t')} {t[1]} {t[3] if t[2].endswith('s') else t[2]} {t[5]}."
    b.put(f"{KO}({t[6]})",v(t),wv(t)[:3]+[alt],f"{v(t)} → {r2} · {rn}",HK)
for t in (M[8],M[9]): b.put(f"{KO}({t[7]})",m(t),wm(t),f"{m(t)} → {r3}",HK)
for t in (E[8],): b.put(f"{KO}({t[4]})",e(t),we(t),f"{e(t)} → {r1}",HK)
AL=['always','usually','often','never','sometimes']
for w in ('hardly','rarely'): b.put(f"'{w}' 와 뜻이 같은 F.ad 는?",'seldom' if w=='hardly' else 'barely',[x for x in AL if x!='sometimes'],'hardly / seldom / rarely / barely ⇒ 거의 ⓥ 안 한다',HG)
for w in ('hardly','never','seldom'): b.put(f"다음 중 not 을 같이 쓸 수 없는 F.ad 는?",w,{'hardly':['always','usually','often','frequently'],'never':['always','often','usually','sometimes'],'seldom':['always','frequently','usually','occasionally']}[w],f"{w} ⇒ Negative · {rn}",HG)
b.put("빈칸에 들어갈 수 없는 것은?\nHe ___ studies math.","doesn't",['always','often','seldom','never'],"doesn't 뒤 ⓥ 는 원형이라 studies 와 같이 쓸 수 없어요",HP)
# ---------- 서술형 45
AL2={"The girl often meet her friend.":["The girl often met her friend."],"Jack hardly eating carrots.":["Jack hardly ate carrots.","Jack is hardly eating carrots."],"Mina doesn't never tell a lie.":["Mina doesn't tell a lie.","Mina doesn't ever tell a lie.","Mina does not tell a lie.","Mina does not ever tell a lie."],"You shouldn't never touch the box.":["You shouldn't touch the box.","You shouldn't ever touch the box.","You should not touch the box.","You should not ever touch the box."],
"She should rarely reads comic books.":["She rarely reads comic books."],"He must always wears a hat.":["He always wears a hat."],"They is rarely angry.":["They were rarely angry."],"Jack are always kind.":["Jack was always kind."],"My friends never learns science.":["My friends never learned science.","My friend never learns science."],"I can climb occasionally a tree.":["I can climb a tree occasionally.","I occasionally can climb a tree.","Occasionally, I can climb a tree."],"He studies seldom math.":["He seldom studied math.","He studies math seldom."],"The boys clean rarely the room.":["The boys clean the room rarely."],"She drinks always milk.":["She drinks milk always."],"My mom cooks always dinner.":["My mom cooks dinner always."],"The dogs dirty are never.":["The dogs are never dirty."]}
for w in BK: g,r=BADS[w]; b.w(w,[g]+[x for x in AL2.get(w,[]) if x!=g],f"{w} → {g}  ({r})")
for w in ('always','usually','often','sometimes'): b.w(f"'{MEAN[w]}' 을 뜻하는 F.ad 를 영어로 쓰세요. ( )".replace("'보통' 을","'보통' 을").replace("'자주' 을","'자주' 를"),[w]+({'often':['frequently'],'sometimes':['occasionally']}.get(w,[])),f"{w} - {MEAN[w]}")
b.w("'절대 안 함' 을 뜻하는 F.ad 를 영어로 쓰세요. ( )\n[ n 으로 시작하는 한 단어 또는 두 단어 ]",['never','not ever'],'never / not ever ⇒ 절대 안 함')
P='( ) 안에 알맞은 말을 쓰세요. '
b.w(f"He seldom ( ) math.\n(그는 수학을 거의 공부하지 않는다.)\n{P}[ study ]",['studies'],f"{v(V[0])} → He 는 단수 ⇒ studies")
b.w(f"The girl often ( ) her friend.\n(그 소녀는 자주 그녀의 친구를 만난다.)\n{P}[ meet ]",['meets'],f"{v(V[1])} → The girl 은 단수 ⇒ meets")
b.w(f"She should rarely ( ) comic books.\n(그녀는 만화책을 거의 읽지 않아야 한다.)\n{P}[ reads ]",['read'],f"{m(M[1])} → {r3}")
b.w(f"We ( ) sometimes happy.\n(우리는 가끔 행복하다.)\n{P}[ be ⓥ ]",['are'],f"{e(E[2])} → We ⇒ are")
b.w(f"I am ( ) foolish.\n(나는 거의 어리석지 않다.)\n{P}[ h 로 시작 ]",['hardly'],f"{e(E[1])} → hardly ⇒ 거의 ~ 않다")
OR="다음 우리말에 맞게 영어 문장으로 쓰세요. ( )\n"
for t,o,f,r in [(E[3],"never / is / late / The boy",e,r1),(E[9],"hungry / always / I / am",e,r1),(V[3],"always / milk / She / drinks",v,r2),(V[5],"eats / Jack / carrots / hardly",v,r2),(M[2],"must / students / always / Syd / teach / well",m,r3),(M[7],"open / The boy / never / the door / must",m,r3)]:
    k=t[{4:0}.get(0,-1)]; b.w(f"{OR}({k})\n[ {o} ]",[f(t)],f"{f(t)} → {r}")
for t,h,f,r in [(E[0],"always / sick",e,r1),(E[8],"the dogs / never / dirty",e,r1),(V[2],"my friends / never / learn / science",v,r2),(V[7],"my mom / always / cook / dinner",v,r2),(M[3],"should / never / touch / the box",m,r3),(M[4],"must / always / wear / a hat",m,r3)]:
    b.w(f"다음 우리말을 영어로 쓰세요. ( )\n({t[-1]})\n[ {h} ]",[f(t)],f"{f(t)} → {r}")
b.w("F.ad 를 알맞은 자리에 넣어 문장을 다시 쓰세요. ( )\nThey help the old man. [ always ]",["They always help the old man.","They help the old man always."],f"They always help the old man. → {r2}")
print(Counter('w' if x.get('w') else len(x['o']) for x in b.L))
b.out('/home/claude/b1228/q/items')
