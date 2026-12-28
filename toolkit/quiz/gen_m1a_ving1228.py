# 중1A 12/28 <ⓥ-ing (ⓝ)> 동명사 — 205문항. ⓢ·ⓒ 자리는 to+ⓥ 도 문법에 맞으므로 to+ⓥ 를 틀린 보기로 쓰지 않는다. stop/quit 뒤 to+ⓥ 도 쓰지 않는다.
src=open('/home/claude/bank145/gen.py').read(); exec(src[:src.index("G='/home/claude/eoeun-e6b/a/'")])
TAR.update({'4':45,'5':45,'w':45}); b=B([],122819); R=random.Random(28)
BL='빈칸에 알맞은 것은?\n'; KO='우리말에 알맞은 영어 문장은?\n'
r1='ⓥ-ing 가 ⓢ 자리 ⇒ be ⓥ 는 단수'; r2='이 ⓥ 는 ⓞ 자리에 ⓥ-ing 를 써요'; r3='ⓢ(추상/관념) = ⓒ ⇒ ⓒ 자리에 ⓥ-ing'; r4='ⓟ 뒤에는 ⓥ-ing (ⓝ)'; r5='look forward to 의 to 는 ⓟ ⇒ ⓥ-ing'
H1='ⓢ 자리에 무엇이 왔는지 보아요'; H2='앞에 있는 ⓥ 의 종류를 확인해요'; H3='ⓢ 와 ⓒ 가 같은지 보아요'; H4='앞에 ⓟ 가 있는지 보아요'
# ing base s3 rest C ko
S=[("Finding","Find","Finds","Syd","hard","Syd를 찾는 것은 어렵다."),("Reading","Read","Reads","books","fun","책을 읽는 것은 재미있다."),("Learning","Learn","Learns","English","easy","영어를 배우는 것은 쉽다."),("Playing","Play","Plays","soccer","exciting","축구를 하는 것은 신난다."),
("Cooking","Cook","Cooks","dinner","difficult","저녁을 요리하는 것은 어렵다."),("Riding","Ride","Rides","a bike","easy","자전거를 타는 것은 쉽다."),("Watching","Watch","Watches","movies","interesting","영화를 보는 것은 흥미롭다."),("Telling","Tell","Tells","a lie","bad","거짓말을 하는 것은 나쁘다."),
("Cleaning","Clean","Cleans","the room","boring","그 방을 청소하는 것은 지루하다."),("Helping","Help","Helps","friends","good","친구들을 돕는 것은 좋다.")]
# subj v ing base s3 rest ko toOK(틀린 보기로 to 사용 가능)
O=[("Syd","finished","eating","eat","eats","hotdogs","Syd는 핫도그 먹는 것을 끝냈다.",1),("I","enjoy","playing","play","plays","games","나는 게임하는 것을 즐긴다.",1),("She","avoids","meeting","meet","meets","the boy","그녀는 그 소년을 만나는 것을 피한다.",1),("He","denied","breaking","break","breaks","the window","그는 그 창문을 깬 것을 부인했다.",1),
("We","postponed","visiting","visit","visits","the museum","우리는 그 박물관을 방문하는 것을 연기했다.",1),("They","put off","cleaning","clean","cleans","the house","그들은 그 집을 청소하는 것을 미뤘다.",1),("Tom","gave up","learning","learn","learns","French","Tom은 프랑스어 배우는 것을 포기했다.",1),("My brother","keeps","singing","sing","sings","songs","나의 남동생은 노래 부르는 것을 계속한다.",1),
("Dad","quit","drinking","drink","drinks","coffee","아빠는 커피 마시는 것을 그만뒀다.",0),("Jane","suggested","watching","watch","watches","a movie","Jane은 영화 보는 것을 제안했다.",1),("The boys","stopped","playing","play","plays","soccer","그 소년들은 축구하는 것을 멈췄다.",0),("I","don't mind","opening","open","opens","the door","나는 그 문을 여는 것을 꺼리지 않는다.",1)]
C=[("My hobby","playing","play","plays","games","나의 취미는 게임을 하는 것이다."),("My dream","becoming","become","becomes","a singer","나의 꿈은 가수가 되는 것이다."),("Her habit","drinking","drink","drinks","milk","그녀의 습관은 우유를 마시는 것이다."),("His plan","visiting","visit","visits","Seoul","그의 계획은 서울을 방문하는 것이다."),
("My idea","making","make","makes","a cake","나의 아이디어는 케이크를 만드는 것이다."),("Their plan","building","build","builds","a house","그들의 계획은 집을 짓는 것이다."),("Her hobby","collecting","collect","collects","stamps","그녀의 취미는 우표를 모으는 것이다."),("His habit","reading","read","reads","comic books","그의 습관은 만화책을 읽는 것이다."),
("Syd's dream","buying","buy","buys","a new car","Syd의 꿈은 새 차를 사는 것이다."),("Jack's idea","using","use","uses","the computer","Jack의 아이디어는 그 컴퓨터를 사용하는 것이다.")]
P=[("He learns English","by","reading","read","reads","books","그는 책을 읽음으로써 영어를 배운다."),("She made money","by","selling","sell","sells","cars","그녀는 차를 팔아서 돈을 벌었다."),("I am interested","in","learning","learn","learns","history","나는 역사를 배우는 것에 관심이 있다."),("He is afraid","of","riding","ride","rides","a bike","그는 자전거 타는 것을 두려워한다."),
("We thought","of","buying","buy","buys","a new house","우리는 새 집을 사는 것을 생각했다."),("The man insisted","on","helping","help","helps","the girl","그 남자는 그 소녀를 돕겠다고 고집했다."),("I look forward","to","meeting","meet","meets","you","나는 너를 만나는 것을 기대한다."),("They look forward","to","visiting","visit","visits","Korea","그들은 한국을 방문하는 것을 기대한다."),
("She looks forward","to","seeing","see","sees","her friend","그녀는 그녀의 친구를 보는 것을 기대한다."),("Mina is interested","in","cooking","cook","cooks","dinner","미나는 저녁을 요리하는 것에 관심이 있다.")]
s=lambda t:f"{t[0]} {t[3]} is {t[4]}."; o=lambda t:f"{t[0]} {t[1]} {t[2]} {t[5]}."; c=lambda t:f"{t[0]} is {t[1]} {t[4]}."; p=lambda t:f"{t[0]} {t[1]} {t[2]} {t[5]}."
rp=lambda t:r5 if t[1]=='to' else r4
ws=lambda t:[f"{t[0]} {t[3]} are {t[4]}.",f"{t[1]} {t[3]} is {t[4]}.",f"{t[2]} {t[3]} is {t[4]}.",f"{t[0]} is {t[3]} {t[4]}."]
wo=lambda t:([f"{t[0]} {t[1]} to {t[3]} {t[5]}."] if t[7] else [f"{t[0]} {t[1]} be {t[3]} {t[5]}."])+[f"{t[0]} {t[1]} {t[3]} {t[5]}.",f"{t[0]} {t[1]} {t[4]} {t[5]}.",f"{t[0]} {t[2]} {t[1]} {t[5]}."]
wc=lambda t:[f"{t[0]} is {t[2]} {t[4]}.",f"{t[0]} are {t[1]} {t[4]}.",f"{t[0]} is {t[3]} {t[4]}.",f"{t[0]} {t[1]} {t[4]}."]
wp=lambda t:[f"{t[0]} {t[1]} {t[3]} {t[5]}.",f"{t[0]} {t[1]} {t[4]} {t[5]}."]+([f"{t[0]} {t[2]} {t[5]}.",f"{t[0]} {t[1]} be {t[3]} {t[5]}."] if t[1]=='to' else [f"{t[0]} {t[1]} to {t[3]} {t[5]}.",f"{t[0]} {t[2]} {t[1]} {t[5]}."])
# ---- 2지 35
for t in S[:5]: b.put(f"{BL}{t[0]} {t[3]} ___ {t[4]}.\n({t[5]})",'is',['are'],f"{s(t)} → {r1}",H1)
for t in S[5:9]: b.put(f"{BL}___ {t[3]} is {t[4]}.\n({t[5]})",t[0],[t[1]],f"{s(t)} → ⓢ 자리에 ⓥ-ing (ⓝ)",H1)
for t in (O[0],O[1],O[2],O[4],O[6],O[9]): b.put(f"{BL}{t[0]} {t[1]} ___ {t[5]}.\n({t[6]})",t[2],['to '+t[3]],f"{o(t)} → {r2}",H2)
for t in C[:4]: b.put(f"{BL}{t[0]} is ___ {t[4]}.\n({t[5]})",t[1],[t[2]],f"{c(t)} → {r3}",H3)
for t in (P[0],P[2],P[4],P[6]): b.put(f"{BL}{t[0]} {t[1]} ___ {t[5]}.\n({t[6]})",t[2],[t[3]],f"{p(t)} → {rp(t)}",H4)
b.put(f"{s(S[1])}\n이 문장에서 Reading 은 어느 자리일까요?",'ⓢ 자리',['ⓞ 자리'],'be ⓥ 앞 ⇒ ⓢ 자리',H1)
b.put(f"{o(O[1])}\n이 문장에서 playing 은 어느 자리일까요?",'ⓞ 자리',['ⓢ 자리'],'enjoy 뒤 ⇒ ⓞ 자리',H2)
b.ox('동명사는 ⓥ-ing 모양이에요.',True,'ⓥ-ing (ⓝ) ⇒ 동명사')
b.ox('동명사는 문장에서 ⓝ(이름) 역할을 해요.',True,'동명사 ⇒ 이름 (ⓝ)')
b.ox('ⓥ-ing 가 ⓢ 자리에 오면 be ⓥ 는 are 를 써요.',False,r1+' (is)')
b.ox('ⓥ-ing (행동)은 셀 수 없어서 단수로 생각해요.',True,r1)
b.ox('finish 뒤 ⓞ 자리에는 to + ⓥ 를 써요.',False,'finish + ⓥ-ing')
b.ox('avoid 뒤 ⓞ 자리에는 ⓥ-ing 를 써요.',True,'avoid + ⓥ-ing')
b.ox("'My hobby is playing games.' 에서 My hobby 와 playing games 는 같은(=) 것이에요.",True,'ⓢ = ⓒ')
b.ox("look forward to 의 to 는 ⓟ 예요.",True,r5)
b.ox('ⓟ 뒤에는 ⓥ 원형을 써요.',False,r4)
b.ox(f"'Finding Syd are hard.' 는 맞는 문장이에요.",False,'Finding Syd is hard. → '+r1)
# ---- 3지 35
for t in S[6:10]: b.put(f"{BL}{t[0]} {t[3]} ___ {t[4]}.\n({t[5]})",'is',['are','am'],f"{s(t)} → {r1}",H1)
for t in S[:4]: b.put(f"{BL}___ {t[3]} is {t[4]}.\n({t[5]})",t[0],[t[1],t[2]],f"{s(t)} → ⓢ 자리에 ⓥ-ing (ⓝ)",H1)
for t in (O[0],O[3],O[5],O[6],O[7],O[9],O[11]): b.put(f"{BL}{t[0]} {t[1]} ___ {t[5]}.\n({t[6]})",t[2],['to '+t[3],t[3]],f"{o(t)} → {r2}",H2)
for t in C[4:10]: b.put(f"{BL}{t[0]} is ___ {t[4]}.\n({t[5]})",t[1],[t[2],t[3]],f"{c(t)} → {r3}",H3)
for t in (P[1],P[3],P[5],P[7],P[8],P[9]): b.put(f"{BL}{t[0]} {t[1]} ___ {t[5]}.\n({t[6]})",t[2],[t[3],t[4]],f"{p(t)} → {rp(t)}",H4)
for q,w,a,e in [(s(S[3]),'Playing','ⓢ','be ⓥ 앞 ⇒ ⓢ 자리'),(o(O[7]),'singing','ⓞ','keep 뒤 ⇒ ⓞ 자리'),(c(C[1]),'becoming','ⓒ','My dream = becoming a singer ⇒ ⓒ 자리'),(c(C[6]),'collecting','ⓒ','Her hobby = collecting stamps ⇒ ⓒ 자리')]:
    b.put(f"{q}\n이 문장에서 {w} 의 자리는?",a+' 자리',[x+' 자리' for x in 'ⓢⓞⓒ' if x!=a],e,'be ⓥ 나 일반 ⓥ 를 먼저 찾아요')
b.put(f"{BL}I look forward ___ meeting you.\n(나는 너를 만나는 것을 기대한다.)",'to',['by','of'],f"{p(P[6])} → look forward to + ⓥ-ing",H4)
b.put('ⓥ-ing 가 ⓢ 자리에 오면 be ⓥ 는 무엇을 쓸까요? (현재)','is',['are','am'],r1,H1)
b.put('동명사의 모양은?','ⓥ-ing',['to + ⓥ','ⓥ-ed'],'동명사 ⇒ ⓥ-ing (ⓝ)','오늘 필기 제목을 떠올려요')
b.put('look forward to + ⓥ-ing 에서 to 는 무엇일까요?','ⓟ',['ⓥ','ⓐ'],r5,H4)
# ---- 4지 45
for t in S[:8]: b.put(f"{KO}({t[5]})",s(t),ws(t)[:3],f"{s(t)} → {r1}",H1)
for t in (O[0],O[1],O[2],O[3],O[4],O[6],O[8],O[9],O[10]): b.put(f"{KO}({t[6]})",o(t),wo(t)[:3],f"{o(t)} → {r2}",H2)
for t in C[:8]: b.put(f"{KO}({t[5]})",c(t),wc(t)[:3],f"{c(t)} → {r3}",H3)
for t in P[:7]: b.put(f"{KO}({t[6]})",p(t),wp(t)[:3],f"{p(t)} → {rp(t)}",H4)
MS=[(s(S[7]),S[7][5],["거짓말을 하는 것은 쉽다.","거짓말을 듣는 것은 나쁘다.","거짓말을 하는 것은 재미있다."]),(o(O[6]),O[6][6],["Tom은 프랑스어 배우는 것을 끝냈다.","Tom은 프랑스어 배우는 것을 즐겼다.","Tom은 프랑스어 배우는 것을 제안했다."]),(o(O[5]),O[5][6],["그들은 그 집을 청소하는 것을 끝냈다.","그들은 그 집을 청소하는 것을 즐겼다.","그들은 그 집을 청소하는 것을 계속했다."]),
(c(C[3]),C[3][5],["그의 꿈은 서울을 방문하는 것이다.","그의 계획은 서울에서 사는 것이다.","그의 습관은 서울을 방문하는 것이다."]),(p(P[7]),P[7][6],["그들은 한국을 방문하는 것을 포기했다.","그들은 한국을 방문하는 것을 두려워한다.","그들은 한국을 방문하는 것을 멈췄다."])]
for q,k,w in MS: b.put(f"문장의 뜻으로 알맞은 것은?\n{q}",k,w,f"{q} → {k}",'우리말 뜻을 보아요')
for a,x in [('want',['enjoy','finish','mind']),('decide',['avoid','give up','keep'])]: b.put('ⓞ 자리에 ⓥ-ing 를 쓰는 ⓥ 가 아닌 것은?',a,x,f"{a} + to ⓥ · 나머지는 ⓥ-ing",H2)
for a,x in [('desk',['dream','habit','idea']),('car',['vision','plan','opinion'])]: b.put('추상 / 관념 ⓝ 가 아닌 것은?',a,x,f"{a} 는 눈에 보이는 물건이에요",'눈에 보이는 물건을 찾아요')
b.put('ⓥ-ing 가 ⓢ 자리인 문장의 모양은?','ⓥ-ing + ⓝ + be ⓥ + ⓒ(ⓐ)',['ⓢ + ⓥ + ⓥ-ing','ⓢ + be ⓥ + ⓥ-ing','ⓟ + ⓥ-ing'],r1,H1)
b.put('ⓥ-ing 가 ⓞ 자리인 문장의 모양은?','ⓢ + ⓥ + ⓥ-ing',['ⓥ-ing + ⓝ + be ⓥ + ⓒ(ⓐ)','ⓢ + be ⓥ + ⓥ-ing','ⓟ + ⓥ-ing'],'ⓢ + ⓥ(enjoy, finish …) + ⓥ-ing',H2)
b.put('ⓥ-ing 가 ⓒ 자리인 문장의 모양은?','ⓢ(추상/관념) + be ⓥ + ⓥ-ing',['ⓥ-ing + ⓝ + be ⓥ + ⓒ(ⓐ)','ⓢ + ⓥ(finish) + ⓥ-ing','ⓟ + ⓥ-ing'],r3,H3)
b.put('빈칸에 알맞은 모양은?\nlook forward + to + ___','ⓥ-ing',['ⓥ 원형','ⓥ-ed','to + ⓥ'],r5,H4)
# ---- 5지 45
BADS={"Finding Syd are hard.":(s(S[0]),r1),"Read books is fun.":(s(S[1]),r1),"Learning English are easy.":(s(S[2]),r1),"Plays soccer is exciting.":(s(S[3]),r1),"Cook dinner is difficult.":(s(S[4]),r1),"Watching movies are interesting.":(s(S[6]),r1),"Cleans the room is boring.":(s(S[8]),r1),
"Syd finished to eat hotdogs.":(o(O[0]),'finish + ⓥ-ing'),"I enjoy to play games.":(o(O[1]),'enjoy + ⓥ-ing'),"She avoids meet the boy.":(o(O[2]),'avoid + ⓥ-ing'),"He denied to break the window.":(o(O[3]),'deny + ⓥ-ing'),"We postponed to visit the museum.":(o(O[4]),'postpone + ⓥ-ing'),"They put off to clean the house.":(o(O[5]),'put off + ⓥ-ing'),"Tom gave up learn French.":(o(O[6]),'give up + ⓥ-ing'),"Dad quit drink coffee.":(o(O[8]),'quit + ⓥ-ing'),"Jane suggested to watch a movie.":(o(O[9]),'suggest + ⓥ-ing'),
"My hobby is play games.":(c(C[0]),r3),"Her habit is drinks milk.":(c(C[2]),r3),"Their plan are building a house.":(c(C[5]),'Their plan 은 단수 ⇒ is'),"His habit is reads comic books.":(c(C[7]),r3),"My idea is make a cake.":(c(C[4]),r3),
"He learns English by read books.":(p(P[0]),r4),"I am interested in learn history.":(p(P[2]),r4),"He is afraid of to ride a bike.":(p(P[3]),r4),"I look forward to meet you.":(p(P[6]),r5),"They look forward to visit Korea.":(p(P[7]),r5)}
BK=list(BADS); assert len(BK)==26; GD=[s(t) for t in S]+[o(t) for t in O]+[c(t) for t in C]+[p(t) for t in P]; HH='ⓥ-ing 자리와 be ⓥ 를 확인해요'
def pick(L,k,av=()):
    out=[];sub=set()
    for x in R.sample(L,len(L)):
        z=x.split()[-1]
        if x in av or z in sub: continue
        out.append(x);sub.add(z)
        if len(out)==k:break
    assert len(out)==k; return out
for w in BK[::2][:12]: b.put('다음 중 틀린 문장은?',w,pick(GD,4,(BADS[w][0],)),f"{w} → {BADS[w][0]}  ({BADS[w][1]})",HH)
for g,r in [(s(S[5]),r1),(s(S[7]),r1),(s(S[9]),r1),(o(O[7]),'keep + ⓥ-ing'),(o(O[10]),'stop + ⓥ-ing'),(o(O[11]),'mind + ⓥ-ing'),(c(C[1]),r3),(c(C[6]),r3),(p(P[4]),r4),(p(P[8]),r5)]:
    w=pick(BK,4); b.put('다음 중 맞는 문장은?',g,w,f"{g} → {r} · 틀린 문장: "+' / '.join(f"{x} → {BADS[x][0]}" for x in w),HH)
for k in [3,2,4,1,2,3,1,4]:
    w=pick(BK,5-k); L=pick(GD,k,tuple(BADS[x][0] for x in w))+w; R.shuffle(L)
    b.put('다음 중 맞는 문장은 모두 몇 개일까요?\n'+'\n'.join('· '+x for x in L),f'{k}개',[f'{n}개' for n in range(1,6) if n!=k],'틀린 문장: '+' / '.join(f"{x} → {BADS[x][0]}" for x in L if x in BADS),'한 문장씩 확인해요')
PQ='(A), (B) 에 알맞은 말끼리 짝지은 것은?\n'
for q,a,w,e in [("Finding Syd (A) hard.\nSyd finished (B) hotdogs.",'is - eating',['are - eating','is - to eat','are - to eat','is - eats'],'ⓢ 자리 ⇒ 단수 / finish + ⓥ-ing'),
("Watching movies (A) interesting.\nTheir plan (B) building a house.",'is - is',['are - is','is - are','are - are','am - is'],'ⓥ-ing ⇒ 단수 / Their plan ⇒ 단수'),
("I enjoy (A) games.\nI look forward to (B) you.",'playing - meeting',['to play - meeting','playing - meet','to play - meet','play - meeting'],'enjoy + ⓥ-ing / to(ⓟ) + ⓥ-ing'),
("He learns English by (A) books.\nTom gave up (B) French.",'reading - learning',['read - learning','reading - to learn','read - to learn','reads - learn'],'ⓟ + ⓥ-ing / give up + ⓥ-ing'),
("My hobby is (A) games.\nI am interested in (B) history.",'playing - learning',['play - learning','playing - learn','plays - learning','play - learn'],'ⓢ = ⓒ / ⓟ + ⓥ-ing'),
("She avoids (A) the boy.\nCleaning the room (B) boring.",'meeting - is',['to meet - is','meeting - are','meet - is','to meet - are'],'avoid + ⓥ-ing / ⓢ 자리 ⇒ 단수'),
("We postponed (A) the museum.\nThey look forward to (B) Korea.",'visiting - visiting',['to visit - visiting','visiting - visit','to visit - visit','visit - visits'],'postpone + ⓥ-ing / to(ⓟ) + ⓥ-ing')]: b.put(PQ+q,a,w,e,'자리마다 앞말을 확인해요')
for t,f,w,r,h in [(S[8],s,ws,r1,H1),(O[5],o,wo,r2,H2),(O[7],o,wo,r2,H2),(C[8],c,wc,r3,H3),(P[8],p,wp,r5,H4)]: b.put(f"{KO}({t[5] if f in (s,c) else t[6]})",f(t),w(t),f"{f(t)} → {r}",h)
for q,a,x in [("Syd ___ eating hotdogs.",'wanted',['finished','enjoyed','avoided','kept']),("They ___ cleaning the room.",'decided',['put off','finished','gave up','stopped']),("Tom ___ learning French.",'hopes',['enjoys','keeps','avoids','quits'])]: b.put(f"빈칸에 들어갈 수 없는 것은?\n{q}",a,x,f"{a} 뒤에는 to + ⓥ · 나머지는 ⓥ-ing",H2)
# ---- 서술형 45
low=lambda x:x[0].lower()+x[1:]
INF={t[0]+' ':'To '+t[1].lower()+' ' for t in S}
for w in BK:
    g,r=BADS[w]; A=[g]; i=BK.index(w)
    if i<7:
        for k,v in INF.items():
            if g.startswith(k): A.append(g.replace(k,v,1))
    if 16<=i<21:
        t=next(t for t in C if c(t)==g); A.append(f"{t[0]} is to {t[2]} {t[4]}.")
    if i<7 or 16<=i<21: A+=[x.replace(' is ',' was ',1) for x in A]
    if w=="Their plan are building a house.": A+=["Their plans are building a house."]
    if w=="He is afraid of to ride a bike.": A+=["He is afraid to ride a bike."]
    b.w(w,A,f"{w} → {g}  ({r})")
PP='( ) 안에 알맞은 말을 쓰세요. '
for q,k,h,a,e in [("Riding a bike ( ) easy.",S[5][5],'be ⓥ 현재',['is'],r1),("( ) friends is good.",S[9][5],'help',['Helping','To help'],'ⓢ 자리에 ⓥ-ing'),("Syd finished ( ) hotdogs.",O[0][6],'eat',['eating'],'finish + ⓥ-ing'),("My brother keeps ( ) songs.",O[7][6],'sing',['singing'],'keep + ⓥ-ing'),
("I don't mind ( ) the door.",O[11][6],'open',['opening'],'mind + ⓥ-ing'),("My dream is ( ) a singer.",C[1][5],'become',['becoming','to become'],r3),("She made money by ( ) cars.",P[1][6],'sell',['selling'],r4),("She looks forward to ( ) her friend.",P[8][6],'see',['seeing'],r5)]: b.w(f"{q}\n({k})\n{PP}[ {h} ]",a,f"{q.replace('( )',a[0])} → {e}")
OR="다음 우리말에 맞게 영어 문장으로 쓰세요. ( )\n"
for k,w,a,r in [(S[0][5],"hard / Finding / is / Syd",[s(S[0])],r1),(S[7][5],"a lie / is / Telling / bad",[s(S[7])],r1),(O[10][6],"playing / The boys / soccer / stopped",[o(O[10])],'stop + ⓥ-ing'),(O[9][6],"watching / Jane / a movie / suggested",[o(O[9])],'suggest + ⓥ-ing'),(C[6][5],"collecting / Her hobby / stamps / is",[c(C[6]),"Collecting stamps is her hobby."],r3),(P[7][6],"visiting / look forward / They / to / Korea",[p(P[7])],r5)]: b.w(f"{OR}({k})\n[ {w} ]",a,f"{a[0]} → {r}")
for k,w,a,r in [(O[1][6],"I / enjoy / play / games",[o(O[1])],'enjoy + ⓥ-ing'),(O[6][6],"Tom / gave up / learn / French",[o(O[6])],'give up + ⓥ-ing'),(C[0][5],"my hobby / is / play / games",[c(C[0]),"My hobby is to play games.","Playing games is my hobby.","To play games is my hobby."],r3),(S[1][5],"read / books / is / fun",[s(S[1]),"To read books is fun."],r1),(P[2][6],"I / am / interested in / learn / history",[p(P[2])],r4)]: b.w(f"다음 우리말을 영어로 쓰세요. ( )\n({k})\n[ {w} ]",a,f"{a[0]} → {r}")
print(Counter('w' if x.get('w') else len(x['o']) for x in b.L))
b.out('/home/claude/a1228/q/items')
