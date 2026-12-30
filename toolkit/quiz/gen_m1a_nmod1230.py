# 중1A 12/30 <ⓝ을 수식할 때> — 205문항. The boy cooking is ~ / To meet ~ is 도 맞는 말이라 오답으로 쓰지 않음
src=open('/home/claude/bank145/gen.py').read(); exec(src[:src.index("G='/home/claude/eoeun-e6b/a/'")])
TAR.update({'4':45,'5':45,'w':45}); b=B([],1230); R=random.Random(7)
BL='빈칸에 알맞은 것은?\n'; KO='우리말에 알맞은 영어 문장은?\n'
r1='ⓥ-ing(ⓐ) + ⓝ : 현재분사 ⇒ 수일치는 ⓝ'; r2='ⓥ-ing(ⓝ) 가 ⓢ : 동명사 ⇒ 셀 수 없음 ⇒ ⓥs'; r3='명칭 ⓥ-ing(ⓝ) + ⓝ : 동명사 ⇒ 수일치는 뒤의 ⓝ'
# det ing base s n be rest ko / 다른 수의 ⓝ
A=[("The","cooking","cook","cooks","boy","is","smart","요리하고 있는 그 소년은 똑똑하다.","boys"),("A","flying","fly","flies","bird","is","cute","날고 있는 새는 귀엽다.",""),("The","crying","cry","cries","babies","are","pretty","울고 있는 그 아기들은 예쁘다.","baby"),("The","dancing","dance","dances","girls","are","tall","춤추고 있는 그 소녀들은 키가 크다.","girl"),("The","sleeping","sleep","sleeps","dog","is","old","자고 있는 그 개는 나이가 많다.","dogs"),
("The","singing","sing","sings","men","are","famous","노래하고 있는 그 남자들은 유명하다.","man"),("The","barking","bark","barks","dogs","are","big","짖고 있는 그 개들은 크다.","dog"),("The","smiling","smile","smiles","woman","is","kind","웃고 있는 그 여자는 친절하다.","women"),("The","running","run","runs","children","are","happy","달리고 있는 그 아이들은 행복하다.","child"),("The","swimming","swim","swims","boy","is","strong","수영하고 있는 그 소년은 힘이 세다.","boys")]
Bn=[("","Meeting","Meet","Meets","Syd","is","important","Syd를 만나는 것은 중요하다."),("","Helping","Help","Helps","the people","is","nice","그 사람들을 돕는 것은 좋다."),("","Making","Make","Makes","trouble","is","not good for you","사고를 치는 것은 너에게 좋지 않다."),("","Reading","Read","Reads","the books","is","fun","그 책들을 읽는 것은 재미있다."),("","Cleaning","Clean","Cleans","the rooms","is","hard","그 방들을 청소하는 것은 힘들다."),
("","Eating","Eat","Eats","vegetables","is","good for you","채소를 먹는 것은 너에게 좋다."),("","Playing","Play","Plays","the games","is","exciting","그 게임들을 하는 것은 신난다."),("","Driving","Drive","Drives","a car","is","difficult","차를 운전하는 것은 어렵다."),("","Washing","Wash","Washes","the dishes","is","boring","그 접시들을 씻는 것은 지루하다."),("","Watching","Watch","Watches","the movies","is","interesting","그 영화들을 보는 것은 흥미롭다.")]
Cn=[("The","running","run","runs","shoes","are","dirty","그 운동화는 더럽다.","shoe"),("The","sleeping","sleep","sleeps","bag","is","expensive","그 침낭은 비싸다.","bags"),("The","living","live","lives","room","is","here","그 거실은 여기에 있다.","rooms"),("The","walking","walk","walks","stick","is","long","그 지팡이는 길다.","sticks"),("The","swimming","swim","swims","pool","is","deep","그 수영장은 깊다.","pools"),
("The","parking","park","parks","lot","is","full","그 주차장은 가득 찼다.","lots"),("The","sleeping","sleep","sleeps","bags","are","warm","그 침낭들은 따뜻하다.","bag"),("The","walking","walk","walks","sticks","are","light","그 지팡이들은 가볍다.","stick"),("The","swimming","swim","swims","pools","are","clean","그 수영장들은 깨끗하다.","pool"),("The","parking","park","parks","lots","are","small","그 주차장들은 작다.","lot")]
# 일반 ⓥ : head, 맞는 ⓥ, 틀린 ⓥ, rest, ko, 규칙, ⓥ-ing
G=[("The sleeping dog","looks","look","cute","자고 있는 그 개는 귀여워 보인다.",1),("The dancing girls","need","needs","water","춤추고 있는 그 소녀들은 물이 필요하다.",1),("The smiling woman","knows","know","Syd","웃고 있는 그 여자는 Syd를 안다.",1),("The crying babies","want","wants","milk","울고 있는 그 아기들은 우유를 원한다.",1),
("Reading the books","makes","make","me happy","그 책들을 읽는 것은 나를 행복하게 한다.",2),("Helping the people","makes","make","Syd happy","그 사람들을 돕는 것은 Syd를 행복하게 한다.",2),("Watching the movies","takes","take","two hours","그 영화들을 보는 것은 두 시간이 걸린다.",2),
("The running shoes","look","looks","new","그 운동화는 새것처럼 보인다.",3),("The swimming pool","opens","open","at nine","그 수영장은 아홉 시에 연다.",3),("The parking lots","close","closes","at ten","그 주차장들은 열 시에 닫는다.",3)]
ru=lambda t:r1 if t in A else r2 if t in Bn else r3
hd=lambda t:(t[0]+' ' if t[0] else '')+f"{t[1]} {t[4]}"; full=lambda t,v=None:f"{hd(t)} {v or t[5]} {t[6]}."; fl=lambda t:'is' if t[5]=='are' else 'are'
who=lambda t:t[1] if t in Bn else t[4]
ex=lambda t:f"{full(t)} → {ru(t)} ({who(t)})"
gf=lambda g,w=0:f"{g[0]} {g[2] if w else g[1]} {g[3]}."; gr=lambda g:(r1,r2,r3)[g[5]-1]
def wr(t): p=(t[0]+' ') if t[0] else ''; return [full(t,fl(t)),f"{p}{t[2] if t in Bn else t[3]} {t[4]} {t[5]} {t[6]}.",f"{hd(t)} {t[6]}."]
H=lambda t:'ⓥ-ing 가 ⓢ 인지 보아요' if t in Bn else 'ⓥ-ing 뒤의 ⓝ 을 보아요'
HX='수일치를 누가 하는지 보아요'; ALL=A+Bn+Cn
# 2지 35
for t in A[:6]+Bn[:6]+Cn[:6]: b.put(f"{BL}{hd(t)} ___ {t[6]}.\n({t[7]})",t[5],[fl(t)],ex(t),H(t))
for g in (G[0],G[1],G[4],G[7],G[8]): b.put(f"{BL}{g[0]} ___ {g[3]}.\n({g[4]})",g[1],[g[2]],f"{gf(g)} → {gr(g)}",HX)
for t in (A[0],Cn[1],A[4],Cn[0],A[8],Cn[2]): b.put(f"다음 문장의 {t[1]} 은 무엇일까요?\n{full(t)}",'현재분사 ⓐ' if t in A else '동명사 ⓝ',['동명사 ⓝ' if t in A else '현재분사 ⓐ'],f"{full(t)} → {ru(t)}",'그 행동을 하고 있는지, 이름(명칭)인지 보아요')
b.ox('ⓥ-ing (ⓐ) 는 뒤의 ⓝ 을 수식해요.',True,'ⓥ-ing (ⓐ) + ⓝ ⇒ 현재분사')
b.ox('ⓥ-ing (ⓝ) 가 ⓢ 자리에 오면 셀 수 없어서 ⓥs 를 써요.',True,r2)
b.ox("'Helping the people are nice.' 는 맞는 문장이에요.",False,'Helping (ⓝ) 이 ⓢ ⇒ Helping the people is nice.')
b.ox("'The sleeping bag' 은 자고 있는 가방이라는 뜻이에요.",False,'The sleeping bag ⇒ 명칭 (침낭)')
b.ox("'The crying babies' 에서 수일치는 babies 가 해요.",True,'수일치는 ⓝ 가 함 ⇒ babies ⇒ are')
b.ox("'The running shoes' 의 running 은 동명사예요.",True,r3)
# 3지 35
for t in A[6:]+Bn[6:]+Cn[6:]: b.put(f"{BL}{hd(t)} ___ {t[6]}.\n({t[7]})",t[5],[fl(t),'am'],ex(t),H(t))
for t in (A[0],A[2],A[4],A[7],A[8]): b.put(f"{BL}{t[0]} ___ {t[4]} {t[5]} {t[6]}.\n({t[7]})",t[1],[t[2],t[3]],f"{full(t)} → ⓥ-ing(ⓐ) 가 {t[4]} 을(를) 수식",'하고 있는 행동 ⇒ ⓥ-ing')
for t in (Bn[0],Bn[1],Bn[3],Bn[4],Bn[7]): b.put(f"{BL}___ {t[4]} {t[5]} {t[6]}.\n({t[7]})",t[1],[t[2],t[3]],f"{full(t)} → ⓥ-ing(ⓝ) 가 ⓢ 자리",'~하는 것 ⇒ ⓥ-ing')
for t in (A[0],A[3],Bn[1],Bn[3],Bn[4],Bn[6],Cn[0],Cn[8]): b.put(f"다음 문장에서 수일치를 하는 말은?\n{full(t)}",who(t),[t[4] if t in Bn else t[1],t[6]],ex(t),H(t))
for k,g,w in [('침낭','a sleeping bag',['a sleeping dog','a sleeping baby']),('운동화','running shoes',['running children','running dogs']),('거실','a living room',['a sleeping room','a parking lot']),('주차장','a parking lot',['a walking stick','a living room']),('지팡이','a walking stick',['a walking man','a walking dog'])]: b.put(f"'{k}'을(를) 영어로 하면?",g,w,f'{k} ⇒ {g} : 명칭 ⓥ-ing(ⓝ) + ⓝ','물건이나 장소의 이름이에요')
# 4지 45
for t in ALL: b.put(f"{KO}({t[7]})",full(t),wr(t),ex(t),H(t))
for g in G:
    W=g[0].split(); bad=f"{g[0]} {g[2] if not g[2].endswith('s') else g[1]}ing {g[3]}."
    bi={'look':'looking','need':'needing','know':'knowing','want':'wanting','make':'making','take':'taking','open':'opening','close':'closing'}[min(g[1],g[2],key=len)]
    b.put(f"{KO}({g[4]})",gf(g),[gf(g,1),f"{g[0]} {bi} {g[3]}.",f"{g[0]} {'are' if g[1].endswith('s') else 'is'} {min(g[1],g[2],key=len)} {g[3]}."],f"{gf(g)} → {gr(g)}",HX)
for c,w in [('the sleeping dog',['the sleeping bag','the walking stick','the living room']),('the running children',['the running shoes','the parking lot','the swimming pool']),('the swimming boy',['the swimming pool','the sleeping bag','the parking lot'])]: b.put('ⓥ-ing 가 현재분사(ⓐ)인 것은?',c,w,f'{c} ⇒ 그 행동을 하고 있는 ⓝ ⇒ 현재분사 · 나머지는 명칭(동명사)','그 행동을 직접 하고 있는 것을 찾아요')
for c,w in [('the walking stick',['the walking man','the singing girl','the flying bird']),('the living room',['the crying baby','the barking dog','the smiling woman'])]: b.put('ⓥ-ing 가 동명사(ⓝ)인 것은?',c,w,f'{c} ⇒ 명칭 ⇒ 동명사 · 나머지는 현재분사','물건이나 장소의 이름을 찾아요')
# 5지 45
GD=[(full(t),t[4],ru(t)) for t in ALL]+[(gf(g),g[0],gr(g)) for g in G]; BD=[(full(t,fl(t)),full(t),ru(t),who(t)) for t in ALL]+[(gf(g,1),gf(g),gr(g),g[0].split()[0] if g[5]==2 else g[0].split()[-1]) for g in G]
def pick(L,k,av,key):
    o=[]
    for x in R.sample(L,len(L)):
        if key(x) in av or key(x) in [key(y) for y in o]: continue
        o.append(x)
        if len(o)==k: return o
FX=lambda x:f"{x[0]} → {x[1]}"
for i in (0,12,20,33,5,14,23,36,8,17,26,30,39,2): w=BD[i]; b.put('다음 중 틀린 문장은?',w[0],[x[0] for x in pick(GD,4,(w[1],),lambda x:x[0])],f"{FX(w)}  ({w[2]} : {w[3]})",HX)
for i in (1,11,21,31,7,13,24,37,9,18,27,35):
    g=GD[i]; w=pick(BD,4,(g[0],),lambda x:x[1]); b.put('다음 중 맞는 문장은?',g[0],[x[0] for x in w],f"{g[0]} → {g[2]} · 틀린 문장: "+' / '.join(map(FX,w)),HX)
for k in (2,4,1,3,3,2,4,1):
    w=pick(BD,5-k,(),lambda x:x[1]); L=[x[0] for x in w]+[x[0] for x in pick(GD,k,[x[1] for x in w],lambda x:x[0])]; R.shuffle(L)
    b.put('다음 중 맞는 문장은 모두 몇 개일까요?\n'+'\n'.join('· '+x for x in L),f'{k}개',[f'{n}개' for n in range(1,6) if n!=k],'틀린 문장: '+' / '.join(map(FX,w)),'한 문장씩 확인해요')
PQ='(A), (B) 에 알맞은 말끼리 짝지은 것은?\n'
for (t,u) in ((A[2],Bn[0]),(Bn[3],Cn[0]),(Cn[1],A[5]),(A[4],Cn[7]),(Bn[4],Cn[3])):
    # 다섯 보기: is/are 네 짝 + am
    c=f"{t[5]} - {u[5]}"; o=[f"{x} - {y}" for x in('is','are') for y in('is','are')]; o.remove(c); o.append(f"am - {u[5]}")
    b.put(f"{PQ}{hd(t)} (A) {t[6]}.\n{hd(u)} (B) {u[6]}.",c,o,f"{full(t)} ({who(t)}) / {full(u)} ({who(u)})",HX)
for c,i in ((Cn[1],0),(Cn[0],1),(Cn[2],2)): b.put('ⓥ-ing 가 현재분사(ⓐ)가 아닌 문장은?',full(c),[full(A[(i*3+j*2)%10]) for j in range(4)],ex(c),'명칭인 것을 찾아요')
for c,i in ((A[0],0),(A[4],1),(A[8],2)): b.put('ⓥ-ing 가 동명사(ⓝ)가 아닌 문장은?',full(c),[full(Bn[i]),full(Bn[i+5]),full(Cn[i+3]),full(Cn[(i+6)])],ex(c),'그 행동을 하고 있는 ⓝ 이 있는 문장을 찾아요')
# 서술형 45
def fixans(t):
    p={'is':'was','are':'were'}; a=[full(t),full(t,p[t[5]])]
    if t in Bn: a+=[f"To {t[2].lower()} {t[4]} {v} {t[6]}." for v in('is','was')]
    elif t[8]: a+=[f"{t[0]} {t[1]} {t[8]} {v} {t[6]}." for v in (fl(t),p[fl(t)])]
    else: a+=[f"Flying birds {v} {t[6]}." for v in('are','were')]+[f"The flying bird {v} {t[6]}." for v in('is','was')]
    return a
for t in A[:9]+Bn[:9]+Cn[:6]: b.w(full(t,fl(t)),fixans(t),f"{full(t,fl(t))} → {ex(t)}")
PP='( ) 안에 알맞은 말을 쓰세요. '
for t in (A[1],A[5],A[8],Bn[2],Bn[5],Bn[9],Cn[5],Cn[9]): b.w(f"{hd(t)} ( ) {t[6]}.\n({t[7]})\n{PP}[ be ⓥ 현재 ]",[t[5]],ex(t))
for t in (A[0],A[3],A[6],Bn[0],Bn[7],Cn[0],Cn[1],Cn[4]): b.w(f"{(t[0]+' ') if t[0] else ''}( ) {t[4]} {t[5]} {t[6]}.\n({t[7]})\n{PP}[ {t[2].lower()} · 한 단어 ]",[t[1]],ex(t))
def order(s): w=s; return ' / '.join(w)
for t,s in ((A[2],['are','babies','the','pretty','crying']),(Bn[1],['nice','the people','is','helping']),(Cn[1],['bag','is','the','expensive','sleeping']),(Cn[0],['dirty','the','shoes','running','are']),(Bn[2],['trouble','not good','is','making','for you'])):
    assert sorted(' '.join(s).lower().split())==sorted(full(t)[:-1].lower().split()),t
    b.w(f"다음 우리말에 맞게 [ ] 안의 말을 모두 써서 영어 문장으로 쓰세요. ( )\n({t[7]})\n[ {' / '.join(s)} ]",[full(t)],ex(t))
print(Counter('w' if x.get('w') else len(x['o']) for x in b.L)); b.out('/home/claude/k1230/q/items')
