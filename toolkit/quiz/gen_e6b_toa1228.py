# 초6B 12/28 <to+ⓥ(ⓐ)> ③ 추상/관념 ⓝ — 145문항
src=open('/home/claude/bank145/gen.py').read(); exec(src[:src.index("G='/home/claude/eoeun-e6b/a/'")])
b=B([],12283)
BL='빈칸에 알맞은 것은?\n'; KO='우리말에 알맞은 영어 문장은?\n'
H1='추상/관념 ⓝ 뒤에 to + ⓥ 가 와요'; H2='우리말 뜻을 보아요'; H3='설명이 필요한 ⓝ 을 떠올려요'
# ⓢ+ⓥ / 추상ⓝ / ⓥ / ing / s / 설명ⓝ / 우리말
S=[("Syd found","a dream","invent","inventing","invents","a new phone","Syd는 새 전화기를 발명할 꿈을 찾았다."),
("I want","a way","solve","solving","solves","a problem","나는 문제를 해결할 방법을 원한다."),
("Two boys have","time","study","studying","studies","history","두 소년은 역사를 공부할 시간이 있다."),
("Mina has","a plan","visit","visiting","visits","her uncle","미나는 그녀의 삼촌을 방문할 계획이 있다."),
("We made","a decision","sell","selling","sells","the car","우리는 그 차를 팔 결정을 했다."),
("My dad has","a wish","buy","buying","buys","a house","나의 아빠는 집을 살 소원이 있다."),
("The girl had","an idea","make","making","makes","a robot","그 소녀는 로봇을 만들 생각이 있었다."),
("He needs","time","read","reading","reads","a book","그는 책을 읽을 시간이 필요하다."),
("She found","a way","open","opening","opens","the box","그녀는 그 상자를 열 방법을 찾았다."),
("Jack has","a dream","write","writing","writes","a novel","Jack은 소설을 쓸 꿈이 있다."),
("The students have","a plan","clean","cleaning","cleans","the room","그 학생들은 그 방을 청소할 계획이 있다."),
("I have","time","help","helping","helps","my mom","나는 나의 엄마를 도울 시간이 있다."),
("My friends know","a way","catch","catching","catches","a fish","나의 친구들은 물고기를 잡을 방법을 안다."),
("The boy has","a hope","meet","meeting","meets","a singer","그 소년은 가수를 만날 희망이 있다."),
("Ben made","a plan","learn","learning","learns","English","Ben은 영어를 배울 계획을 세웠다."),
("They need","a habit","play","playing","plays","games","그들은 게임을 할 습관이 필요하다.")]
K={"a dream":"꿈","a way":"방법","time":"시간","a plan":"계획","a decision":"결정","a wish":"소원","an idea":"생각","a hope":"희망","a habit":"습관"}
F=lambda t:f"{t[0]} {t[1]} to {t[2]} {t[5]}."
E=lambda t:f"{F(t)} → 추상/관념 ⓝ({t[1]}) + to + ⓥ({t[2]}) + ⓝ({t[5]})"
no=lambda t:f"{t[0]} {t[1]} {t[2]} {t[5]}."; ing=lambda t:f"{t[0]} {t[1]} to {t[3]} {t[5]}."; es=lambda t:f"{t[0]} {t[1]} to {t[4]} {t[5]}."; od=lambda t:f"{t[0]} to {t[2]} {t[1]} {t[5]}."
AB=['vision','dream','time','way','hope','wish','decision','plan','idea','opinion','habit','hobby']; CO=['car','water','chair','pen','phone','milk','truck','bed','house','book','sofa','food']
ea=lambda w:f"{w} ⇒ 추상/관념 ⓝ · 설명이 필요한 ⓝ"
# 2지 35
for i,t in enumerate(S[:10]): b.put(f"{BL}{t[0]} {t[1]} ___ {t[5]}.\n({t[6]})",'to '+t[2],[t[2] if i%2 else 'to '+t[3]],E(t),H1)
for i in range(8): b.put('다음 중 추상/관념 ⓝ 은?' ,AB[i],[CO[i]],ea(AB[i]),H3)
for t,w in ((S[1],'a dream'),(S[4],'a hobby'),(S[7],'a way'),(S[9],'time')): b.put(f"{BL}{t[0]} ___ to {t[2]} {t[5]}.\n({t[6]})",t[1],[w],f"{E(t)} · {K[t[1]]} ⇒ {t[1]}",H2)
for t,w in ((S[0],'a new car'),(S[2],'math'),(S[10],'the box'),(S[14],'science')): b.put(f"{BL}{t[0]} {t[1]} to {t[2]} ___.\n({t[6]})",t[5],[w],E(t),H2)
b.ox('추상/관념 ⓝ 은 ⓝ 에 대한 설명이 필요해요.',True,'추상/관념 ⓝ ⇒ ⓝ 에 대한 설명이 필요')
b.ox('to + ⓥ (ⓐ) 는 앞에 있는 ⓞ (ⓝ) 를 수식해요.',True,'ⓞ (ⓝ) ← to + ⓥ (ⓐ) 수식')
b.ox('추상/관념 ⓝ 뒤에는 to + ⓥ-ing 를 써요.',False,'추상/관념 ⓝ + to + ⓥ(원형)')
b.ox('truck 은 추상/관념 ⓝ 이에요.',False,'추상/관념 ⓝ ⇒ vision, dream, time, way, hope …')
b.ox('decision 은 추상/관념 ⓝ 이에요.',True,ea('decision'))
b.ox("'I want a way solve a problem.' 은 맞는 문장이에요.",False,'to 가 빠졌어요 → I want a way to solve a problem.')
b.ox("'Two boys have time to study history.' 는 맞는 문장이에요.",True,E(S[2]))
b.ox('ⓢ + ⓥ + ⓞ + to + ⓥ 뒤에는 설명하는 ⓝ 이 와요.',True,'ⓢ + ⓥ + ⓞ + to + ⓥ + ⓝ (설명)')
b.ox("'a way to solve a problem' 은 '문제를 해결할 방법' 이라는 뜻이에요.",True,'to solve a problem 이 a way 를 꾸며요')
# 3지 35
for i,t in enumerate(S[6:16]): b.put(f"{BL}{t[0]} {t[1]} ___ {t[5]}.\n({t[6]})",'to '+t[2],[t[2],'to '+(t[3] if i%2 else t[4])],E(t),H1)
for i in range(9): b.put('다음 중 추상/관념 ⓝ 은? (셋 중 하나)' ,AB[(i+3)%12],[CO[(i+5)%12],CO[(i+8)%12]],ea(AB[(i+3)%12]),H3)
for t,ws in ((S[2],['a way','a dream']),(S[3],['a wish','time']),(S[5],['a way','a habit']),(S[6],['time','a hobby']),(S[8],['a plan','a decision']),(S[11],['a hope','a way']),(S[12],['a habit','a wish']),(S[13],['time','a way'])): b.put(f"{BL}{t[0]} ___ to {t[2]} {t[5]}.\n({t[6]})",t[1],ws,f"{E(t)} · {K[t[1]]} ⇒ {t[1]}",H2)
for t,ws in ((S[1],['a box','a book']),(S[5],['a car','a phone']),(S[7],['a letter','a novel']),(S[9],['a letter','a book'])): b.put(f"{BL}{t[0]} {t[1]} to {t[2]} ___.\n({t[6]})",t[5],ws,E(t),H2)
for t,s in ((S[0],'Syd'),(S[1],'I'),(S[8],'She'),(S[14],'Ben')): b.put(f"'to {t[2]}' 가 수식하는 말은?\n{F(t)}",t[1],[s,t[5]],f"{t[1]} ← to {t[2]} (수식)",'앞에 있는 ⓞ (ⓝ) 를 보아요')
# 4지 25
for i,t in enumerate(S[:13]): w=[no(t),ing(t),es(t),od(t)]; w.pop(i%4); b.put(f"{KO}({t[6]})",F(t),w,E(t),H2)
for c,w in (('opinion',['chair','milk','pen']),('hobby',['truck','sofa','water']),('vision',['house','food','bed']),('idea',['phone','book','car'])): b.put('ⓝ 에 대한 설명이 필요한 추상/관념 ⓝ 은?',c,w,ea(c),H3)
for t,w in ((S[0],["Syd는 새 전화기를 발명했다.","Syd는 새 전화기를 살 꿈을 찾았다.","Syd는 새 전화기를 발명할 시간을 찾았다."]),(S[1],["나는 문제를 해결했다.","나는 문제를 해결할 시간을 원한다.","나는 문제를 만들 방법을 원한다."]),(S[3],["미나는 그녀의 삼촌을 방문했다.","미나는 그녀의 삼촌을 방문할 시간이 있다.","미나는 그녀의 삼촌을 도울 계획이 있다."]),(S[8],["그녀는 그 상자를 열었다.","그녀는 그 상자를 만들 방법을 찾았다.","그녀는 그 상자를 열 시간을 찾았다."]),(S[13],["그 소년은 가수를 만났다.","그 소년은 가수를 만날 시간이 있다.","그 소년은 가수를 도울 희망이 있다."])): b.put(f"문장의 뜻으로 알맞은 것은?\n{F(t)}",t[6],w,f"{F(t)} → {t[6]}",H2)
b.put('추상/관념 ⓝ 을 꾸미는 문장의 모양은?','ⓢ + ⓥ + ⓞ + to + ⓥ + ⓝ',['ⓢ + ⓥ + to + ⓥ + ⓞ + ⓝ','ⓢ + ⓥ + ⓞ + ⓥ + to + ⓝ','ⓢ + ⓥ + ⓞ + ⓝ + to + ⓥ'],'ⓢ + ⓥ + ⓞ + to + ⓥ + ⓝ (설명)',H1)
b.put("'to' 가 들어갈 자리는?\nI want ( A ) a way ( B ) solve ( C ) a problem ( D ).",'( B )',['( A )','( C )','( D )'],E(S[1]),H1)
b.put("'to' 가 들어갈 자리는?\nHe ( A ) needs ( B ) time ( C ) read ( D ) a book.",'( C )',['( A )','( B )','( D )'],E(S[7]),H1)
# 5지 25
for t in S[7:16]: b.put(f"{KO}({t[6]}) (다섯 중 하나)",F(t),[no(t),ing(t),es(t),od(t)],E(t),H2)
for bad,f,g in ((3,no,(0,1,2,4)),(6,ing,(5,7,8,9)),(10,es,(11,12,13,14)),(12,no,(0,3,5,7)),(14,ing,(1,6,9,11))): t=S[bad]; b.put('다음 중 틀린 문장은?',f(t),[F(S[i]) for i in g],f"{f(t)} → {F(t)}  (추상/관념 ⓝ + to + ⓥ 원형)",'to + ⓥ(원형) 인지 확인해요')
for ok,ws in ((4,(no(S[0]),ing(S[2]),es(S[8]),od(S[1]))),(8,(no(S[13]),ing(S[9]),es(S[5]),od(S[11]))),(11,(no(S[2]),ing(S[1]),es(S[6]),od(S[10]))),(13,(no(S[4]),ing(S[7]),es(S[12]),od(S[3])))): b.put('다음 중 맞는 문장은?',F(S[ok]),list(ws),E(S[ok])+' · 나머지는 to + ⓥ(원형) 모양이나 자리가 틀렸어요','to + ⓥ(원형) 인지 확인해요')
for c,w in (('chair',['dream','plan','wish','habit']),('water',['time','way','idea','hope']),('truck',['vision','decision','opinion','hobby'])): b.put('다음 중 추상/관념 ⓝ 이 아닌 것은?',c,w,f"{c} 은(는) 추상/관념 ⓝ 이 아니에요",H3)
for t,n1 in ((S[0],1),(S[4],1),(S[12],1),(S[15],1)):
    A,B1,C1,D1=t[0],t[1],'to '+t[2],t[5]; j=lambda *x:' - '.join(x)
    b.put(f"우리말에 맞게 순서대로 놓은 것은?\n({t[6]})",j(A,B1,C1,D1),[j(A,C1,B1,D1),j(A,D1,C1,B1),j(A,B1,D1,C1),j(C1,A,B1,D1)],E(t),H1)
# 서술형 25
for t in (S[0],S[1],S[2],S[4],S[8]): b.w(f"{t[0]} {t[1]} ( ) {t[5]}.\n({t[6]})\n( ) 안에 알맞은 말을 쓰세요. [ {t[2]} ]",['to '+t[2]],E(t))
for t,f in ((S[3],no),(S[5],ing),(S[7],no),(S[9],ing),(S[10],es),(S[11],no),(S[12],ing)): b.w(f(t),[F(t)]+([f"{t[0]} {t[1]} of {t[3]} {t[5]}."] if f is ing else []),f"{f(t)} → {F(t)}  (추상/관념 ⓝ + to + ⓥ 원형)")
for t in (S[6],S[8],S[13],S[14],S[1],S[2]):
    s1=t[0].rsplit(' ',1); b.w(f"다음 우리말에 맞게 영어 문장으로 쓰세요. ( )\n({t[6]})\n[ {t[5]} / {s1[1]} / to / {t[1]} / {s1[0]} / {t[2]} ]",[F(t)],E(t))
for t,h in ((S[0],'found / a dream / invent / a new phone'),(S[4],'made / a decision / sell / the car'),(S[9],'has / a dream / write / a novel'),(S[11],'have / time / help / my mom')): b.w(f"다음 우리말을 영어로 쓰세요. ( )\n({t[6]})\n[ {h} ]",[F(t)],E(t))
for t in (S[1],S[3],S[5]): w=t[1].split()[1]; b.w(f"{t[0]} a ( ) to {t[2]} {t[5]}.\n({t[6]})\n( ) 안에 알맞은 추상/관념 ⓝ 을 쓰세요. [ {w[0]} 로 시작 ]",[w],f"{F(t)} → {K[t[1]]} ⇒ {w}")
b.out('/home/claude/s1228/q/items')
