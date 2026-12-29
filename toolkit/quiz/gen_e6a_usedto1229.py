# 초6A 12/29 <used to + ⓥ> — 145문항
import json,random
src=open('/home/claude/bank145/gen.py').read(); exec(src[:src.index("G='/home/claude/eoeun-e6b/a/'")])
b=B([],1229)
BL='빈칸에 알맞은 것은?\n'; KO='우리말에 알맞은 영어 문장은?\n'
I=dict(x.split(':') for x in 'play:playing hit:hitting write:writing cut:cutting carry:carrying drink:drinking keep:keeping clean:cleaning watch:watching open:opening cook:cooking drive:driving travel:traveling take:taking walk:walking read:reading live:living study:studying use:using swim:swimming ride:riding bake:baking like:liking love:loving believe:believing think:thinking'.split())
A=[("This phone","is","play","games","이 전화기는 게임을 하는 데 사용된다."),("His bat","is","hit","a ball","그의 방망이는 공을 치는 데 사용된다."),("This pen","is","write","a letter","이 펜은 편지를 쓰는 데 사용된다."),("The knife","is","cut","bread","그 칼은 빵을 자르는 데 사용된다."),("The truck","is","carry","boxes","그 트럭은 상자들을 나르는 데 사용된다."),("These cups","are","drink","water","이 컵들은 물을 마시는 데 사용된다."),("The boxes","are","keep","toys","그 상자들은 장난감을 보관하는 데 사용된다."),("The mop","is","clean","the floor","그 대걸레는 바닥을 청소하는 데 사용된다."),("My computer","is","watch","movies","나의 컴퓨터는 영화를 보는 데 사용된다."),("The key","is","open","the door","그 열쇠는 문을 여는 데 사용된다."),("The pans","are","cook","food","그 팬들은 음식을 요리하는 데 사용된다."),("These pens","are","write","cards","이 펜들은 카드를 쓰는 데 사용된다.")]
D=[("I","am used to","drive","a big truck","나는 큰 트럭을 운전하는 데 익숙하다."),("My mom","is used to","cook","Korean food","나의 엄마는 한국 음식을 요리하는 데 익숙하다."),("They","are accustomed to","take","a test","그들은 시험을 보는 데 익숙하다."),("Jack","gets used to","live","in Korea","잭은 한국에 사는 데 익숙하다."),("We","are used to","walk","to school","우리는 학교에 걸어가는 데 익숙하다."),("Mina","is accustomed to","read","English books","미나는 영어 책을 읽는 데 익숙하다."),("The boy","is used to","play","chess","그 소년은 체스를 하는 데 익숙하다."),("Ben","gets used to","drink","milk","벤은 우유를 마시는 데 익숙하다."),("My friends","are used to","study","at night","나의 친구들은 밤에 공부하는 데 익숙하다."),("She","is accustomed to","drive","at night","그녀는 밤에 운전하는 데 익숙하다."),("You","are used to","use","this computer","너는 이 컴퓨터를 사용하는 데 익숙하다."),("Syd","gets used to","travel","to Japan","Syd는 일본으로 여행하는 데 익숙하다.")]
P=[("I","used to","play","the guitar","나는 과거에 기타를 연주하곤 했다."),("She","would","study","science","그녀는 과거에 과학을 공부하곤 했다."),("My dad","used to","drive","a bus","나의 아빠는 과거에 버스를 운전하곤 했다."),("We","would","swim","in the river","우리는 과거에 강에서 수영하곤 했다."),("Mina","used to","read","comic books","미나는 과거에 만화책을 읽곤 했다."),("They","would","watch","TV at night","그들은 과거에 밤에 TV를 보곤 했다."),("Jack","used to","live","in Busan","잭은 과거에 부산에 살곤 했다."),("He","would","walk","to the park","그는 과거에 공원으로 걸어가곤 했다."),("The girl","used to","ride","a bike","그 소녀는 과거에 자전거를 타곤 했다."),("My mom","would","bake","bread","나의 엄마는 과거에 빵을 굽곤 했다.")]
BE=[("Syd","a doctor","n","Syd는 과거에 의사이곤 했다."),("Syd","sick","a","Syd는 과거에 아프곤 했다."),("My uncle","a teacher","n","나의 삼촌은 과거에 선생님이곤 했다."),("The boy","shy","a","그 소년은 과거에 수줍어하곤 했다."),("He","a singer","n","그는 과거에 가수이곤 했다."),("Mina","lazy","a","미나는 과거에 게으르곤 했다.")]
ST=[("I","like","milk","나는 과거에 우유를 좋아하곤 했다."),("Jack","love","the song","잭은 과거에 그 노래를 사랑하곤 했다."),("She","believe","him","그녀는 과거에 그를 믿곤 했다."),("We","think","so","우리는 과거에 그렇게 생각하곤 했다.")]
def past(v): return {'play':'played','study':'studied','drive':'drove','swim':'swam','read':'reads','watch':'watched','live':'lived','walk':'walked','ride':'rode','bake':'baked'}[v]
fa=lambda t:f"{t[0]} {t[1]} used to {t[2]} {t[3]}."; fd=lambda t:f"{t[0]} {t[1]} {I[t[2]]} {t[3]}."; fp=lambda t:f"{t[0]} {t[1]} {t[2]} {t[3]}."; fb=lambda t:f"{t[0]} used to be {t[1]}."; fs=lambda t:f"{t[0]} used to {t[1]} {t[2]}."
def rd(t): h=t[1].split(); return ('get' if h[0]=='gets' else 'be ⓥ')+f" + {h[1]} + to(ⓟ) + ⓥ-ing(ⓝ) ⇒ 익숙하다"
ra='ⓢ(stuff) + be ⓥ + used + to + ⓥ(원형) ⇒ 사용된다'; rp=lambda t:f"{t[1]}(m.v) + ⓥ(원형) ⇒ 과거에 ~이곤 했다"; rb=lambda t:f"used to(m.v) + be ⓥ + ⓒ({'ⓝ' if t[2]=='n' else 'ⓐ'}) ⇒ 과거에 ~이곤 했다"; rs='would 는 action ⓥ 만 써요. love / like / think / believe 는 used to 를 써요'
HA='ⓢ가 stuff 예요. 사용된다!'; HD='to 는 ⓟ 예요. 뒤에는 ⓝ!'; HP='m.v 뒤의 ⓥ는 원형이에요'; HS='action ⓥ 인지 보아요'; HK='우리말 뜻을 보아요'; HF='모양을 떠올려요'
WHO={'am':'I ⇒ am','is':'단수 ⓢ ⇒ is','are':'복수 ⓢ ⇒ are'}
# 2지 35
for t in A[:7]: b.put(f"{BL}{t[0]} {t[1]} used to ___ {t[3]}.\n({t[4]})",t[2],[I[t[2]]],f"{fa(t)} → {ra}",HA)
for t in D[:8]: b.put(f"{BL}{t[0]} {t[1]} ___ {t[3]}.\n({t[4]})",I[t[2]],[t[2]],f"{fd(t)} → {rd(t)}",HD)
for t in P[:7]: b.put(f"{BL}{t[0]} {t[1]} ___ {t[3]}.\n({t[4]})",t[2],[I[t[2]]],f"{fp(t)} → {rp(t)}",HP)
for t in ST: b.put(f"{BL}{t[0]} ___ {t[1]} {t[2]}.\n({t[3]})",'used to',['would'],f"{fs(t)} → {rs}",HS)
for t in BE[:3]: b.put(f"{BL}{t[0]} ___ be {t[1]}.\n({t[3]})",'used to',['would'],f"{fb(t)} → would 는 action ⓥ 만 써요. be ⓥ 는 used to 를 써요",HS)
b.ox('「ⓢ 는 ⓥ 로 사용된다」 에서 ⓢ 는 행동을 받는 대상이에요.',True,'ⓢ(stuff) + be ⓥ + used + to + ⓥ → ⓢ 는 행동을 받는 대상')
b.ox('「익숙하다」 뜻의 be used to 에서 to 는 ⓟ 예요.',True,'be ⓥ + used + to(ⓟ) + ⓥ-ing(ⓝ)')
b.ox("'I am used to drive a big truck.' 는 맞는 문장이에요.",False,'to(ⓟ) + ⓥ-ing → I am used to driving a big truck.')
b.ox('「과거에 ~이곤 했다」 뜻의 would 뒤에 love, like 를 쓸 수 있어요.',False,'would + action ⓥ → love / like / think / believe (X)')
b.ox('「과거에 ~이곤 했다」 뜻의 used to 는 m.v 예요.',True,'used to(m.v) + ⓥ(원형)')
b.ox("'This pen is used to writing a letter.' 는 맞는 문장이에요.",False,'to + ⓥ(원형) → This pen is used to write a letter.')
# 3지 35
OPB={'is':['are','am'],'are':['is','am'],'am':['is','are']}
for t in (A[5],A[7],A[10],A[8],A[11]): b.put(f"{BL}{t[0]} ___ used to {t[2]} {t[3]}.\n({t[4]})",t[1],OPB[t[1]],f"{fa(t)} → {WHO[t[1]]}",'ⓢ에 맞는 be ⓥ를 골라요')
for t in (A[2],A[3],A[7],A[9]): b.put(f"{BL}{t[0]} {t[1]} used ___ {t[3]}.\n({t[4]})",'to '+t[2],['to '+I[t[2]],t[2]],f"{fa(t)} → {ra}",HA)
for t in (D[0],D[1],D[4],D[6],D[8],D[10]): b.put(f"{BL}{t[0]} {t[1][:-3]} ___ {t[3]}.\n({t[4]})",'to '+I[t[2]],['to '+t[2],I[t[2]]],f"{fd(t)} → {rd(t)}",HD)
for t in (D[2],D[5],D[9]): be=t[1].split()[0]; b.put(f"{BL}{t[0]} ___ accustomed to {I[t[2]]} {t[3]}.\n({t[4]})",be,OPB[be],f"{fd(t)} → {WHO[be]}",'ⓢ에 맞는 be ⓥ를 골라요')
for t in P[3:9]: b.put(f"{BL}{t[0]} {t[1]} ___ {t[3]}.\n({t[4]})",t[2],[I[t[2]],past(t[2])],f"{fp(t)} → {rp(t)}",HP)
for t in BE[2:]: b.put(f"{BL}{t[0]} used to ___ {t[1]}.\n({t[3]})",'be',['is','being'],f"{fb(t)} → {rb(t)}",HP)
M=['사용된다','익숙하다','과거에 ~이곤 했다']
for s,k,e in [(fa(A[1]),0,ra),(fd(D[1]),1,rd(D[1])),(fp(P[2]),2,rp(P[2])),(fd(D[7]),1,rd(D[7])),(fp(P[9]),2,rp(P[9]))]: b.put(f"다음 문장에 들어 있는 뜻은?\n{s}",M[k],[x for x in M if x!=M[k]],f"{s} → {e}",'to 앞과 뒤의 모양을 보아요')
b.put('be used to + ⓥ-ing 에서 ⓥ-ing 의 품사는?','명사 ⓝ',['형용사 ⓐ','부사 ad'],'to(ⓟ) + ⓥ-ing(ⓝ)',HD)
b.put('「과거에 ~이곤 했다」 의 would 뒤에 쓸 수 없는 ⓥ 는?','like',['study','swim'],rs,HS)
# 4지 25
def wa(t): return [f"{t[0]} {t[1]} used to {I[t[2]]} {t[3]}.",f"{t[0]} used to {t[2]} {t[3]}.",f"{t[0]} {t[1]} used {t[2]} {t[3]}."]
def wd(t):
    h,u,_=t[1].split(); w3=f"{t[0]} {u} to {t[2]} {t[3]}." if u=='used' else f"{t[0]} {h} {u} {I[t[2]]} {t[3]}."
    return [f"{t[0]} {t[1]} {t[2]} {t[3]}.",w3,f"{t[0]} {u} to {I[t[2]]} {t[3]}."]
def wp(t):
    be={'I':'am','They':'are','We':'are'}.get(t[0],'is')
    return [f"{t[0]} {be} used to {I[t[2]]} {t[3]}.",f"{t[0]} {t[1]} {I[t[2]]} {t[3]}.",f"{t[0]} would to {t[2]} {t[3]}." if t[1]=='would' else f"{t[0]} {be} used to {t[2]} {t[3]}."]
for t in (A[0],A[1],A[4],A[5],A[6],A[8],A[9]): b.put(f"{KO}({t[4]})",fa(t),wa(t),f"{fa(t)} → {ra}",HK)
for t in D[1:9]: b.put(f"{KO}({t[4]})",fd(t),wd(t),f"{fd(t)} → {rd(t)}",HK)
for t in P[:3]+P[5:8]: b.put(f"{KO}({t[4]})",fp(t),wp(t),f"{fp(t)} → {rp(t)}",HK)
for t in (BE[0],BE[1]): b.put(f"{KO}({t[3]})",fb(t),[f"{t[0]} is used to be {t[1]}.",f"{t[0]} used to is {t[1]}.",f"{t[0]} used to being {t[1]}."],f"{fb(t)} → {rb(t)}",HK)
for t in (ST[0],ST[2]): b.put(f"{KO}({t[3]})",fs(t),[f"{t[0]} would {t[1]} {t[2]}.",f"{t[0]} used to {I[t[1]]} {t[2]}.",f"{t[0]} {'am' if t[0]=='I' else 'is'} used to {I[t[1]]} {t[2]}."],f"{fs(t)} → {rs}",HK)
# 5지 25
R=[fa(A[1]),fd(D[4]),fp(P[0]),fb(BE[4]),fp(P[3]),fd(D[2]),fa(A[6]),fp(P[8]),fd(D[7]),fa(A[9]),fp(P[1]),fd(D[10]),fb(BE[3]),fa(A[10]),fp(P[9])]
bads=[("The knife is used to cutting bread.",fa(A[3]),ra),("The boy is used to play chess.",fd(D[6]),rd(D[6])),("My dad used to driving a bus.",fp(P[2]),rp(P[2])),("They would to watch TV at night.",fp(P[5]),rp(P[5])),("Jack used to lived in Busan.",fp(P[6]),rp(P[6])),("Mina is accustomed reading English books.",fd(D[5]),rd(D[5])),("These cups is used to drink water.",fa(A[5]),WHO['are']),("Syd used to is a doctor.",fb(BE[0]),rb(BE[0]))]
for i,(w,r,why) in enumerate(bads): b.put('다음 중 틀린 문장은?',w,[R[(i*4+j*4+i//4)%15] for j in range(4)],f"{w} → {r}  ({why})",'to 앞과 뒤의 모양을 보아요')
W=["This pen is used to writing a letter.","I am used to drive a big truck.","She would studies science.","The key is used open the door.","My mom used to cooking Korean food.","He used to is a singer.","We are used walking to school.","The pans is used to cook food.","We would to swim in the river.","The girl used to rides a bike.","My friends are used to study at night.","Mina used to lazy."]
for i,(g,why) in enumerate([(fa(A[7]),ra),(fd(D[9]),rd(D[9])),(fp(P[4]),rp(P[4])),(fb(BE[1]),rb(BE[1])),(fd(D[3]),rd(D[3]))]): b.put('다음 중 맞는 문장은?',g,[W[(i*5+j*3)%12] for j in range(4)],f"{g} → {why}",'모양이 맞는 문장을 찾아요')
def pick(q,g,why,o,h): b.put(q,g,o,f"{g} → {why}",h)
q1='「사용된다」 의 뜻이 들어 있는 문장은?'; q2='「익숙하다」 의 뜻이 들어 있는 문장은?'; q3='「과거에 ~이곤 했다」 의 뜻이 들어 있는 문장은?'
pick(q1,fa(A[4]),ra,[fd(D[0]),fd(D[5]),fp(P[4]),fb(BE[2])],HA); pick(q1,fa(A[11]),ra,[fd(D[3]),fd(D[8]),fp(P[7]),fs(ST[0])],HA); pick(q1,fa(A[2]),ra,[fd(D[10]),fd(D[2]),fp(P[2]),fp(P[5])],HA)
pick(q2,fd(D[1]),rd(D[1]),[fa(A[10]),fa(A[3]),fp(P[0]),fp(P[9])],HD); pick(q2,fd(D[3]),rd(D[3]),[fa(A[0]),fa(A[6]),fp(P[6]),fb(BE[5])],HD); pick(q2,fd(D[9]),rd(D[9]),[fa(A[8]),fa(A[4]),fp(P[1]),fs(ST[3])],HD)
pick(q3,fp(P[8]),rp(P[8]),[fa(A[1]),fa(A[7]),fd(D[6]),fd(D[11])],HP); pick(q3,fb(BE[2]),rb(BE[2]),[fa(A[5]),fa(A[9]),fd(D[0]),fd(D[2])],HP); pick(q3,fp(P[3]),rp(P[3]),[fa(A[2]),fa(A[11]),fd(D[4]),fd(D[7])],HP)
for x,y,s1,s2,k in [(A[2],D[0],fa,fd,1),(D[1],P[0],fd,fp,2),(A[9],D[6],fa,fd,3)]:
    g=lambda t,f: I[t[2]] if f is fd else t[2]; w=lambda t,f: t[2] if f is fd else I[t[2]]; to=lambda t: t[2]+'s'
    bl=lambda t,f: f(t).replace(f" {g(t,f)} "," ___ ",1)
    b.put(f"빈칸에 순서대로 알맞은 것은?\n{bl(x,s1)}\n({x[4]})\n{bl(y,s2)}\n({y[4]})",f"{g(x,s1)} - {g(y,s2)}",[f"{w(x,s1)} - {g(y,s2)}",f"{g(x,s1)} - {w(y,s2)}",f"{w(x,s1)} - {w(y,s2)}",f"{to(x)} - {to(y)}"],f"{s1(x)} / {s2(y)}",'to 뒤의 모양을 하나씩 보아요')
# 서술형 25
FL='( ) 안에 알맞은 말을 쓰세요. '
for t in (A[3],A[8],A[6]): b.w(f"{t[0]} {t[1]} used to ( ) {t[3]}.\n({t[4]})\n{FL}[ {I[t[2]]} ]",[t[2]],f"{fa(t)} → {ra}")
for t in (D[4],D[5],D[11]): b.w(f"{t[0]} {t[1]} ( ) {t[3]}.\n({t[4]})\n{FL}[ {t[2]} ]",[I[t[2]]]+(['travelling'] if t[2]=='travel' else []),f"{fd(t)} → {rd(t)}")
for t in (P[8],P[7]): b.w(f"{t[0]} {t[1]} ( ) {t[3]}.\n({t[4]})\n{FL}[ {I[t[2]]} ]",[t[2]],f"{fp(t)} → {rp(t)}")
t=BE[4]; b.w(f"{t[0]} used to ( ) {t[1]}.\n({t[3]})\n{FL}[ is ]",['be'],f"{fb(t)} → {rb(t)}")
t=ST[1]; b.w(f"{t[0]} ( ) {t[1]} {t[2]}.\n({t[3]})\n{FL}[ used to / would ]",['used to'],f"{fs(t)} → {rs}")
fix=[("This pen is used to writing a letter.",["This pen is used to write a letter.","This pen was used to write a letter."],ra),
("The truck are used to carry boxes.",["The truck is used to carry boxes.","The truck was used to carry boxes.","The trucks are used to carry boxes.","The truck used to carry boxes."],WHO['is']),
("The boxes is used to keep toys.",["The boxes are used to keep toys.","The boxes were used to keep toys.","The box is used to keep toys.","The boxes used to keep toys."],WHO['are']),
("The key is use to open the door.",["The key is used to open the door.","The key was used to open the door."],ra),
("My mom is used to cook Korean food.",["My mom is used to cooking Korean food.","My mom was used to cooking Korean food.","My mom used to cook Korean food.","My mom gets used to cooking Korean food.","My mom got used to cooking Korean food."],rd(D[1])),
("They are accustomed to take a test.",["They are accustomed to taking a test.","They're accustomed to taking a test.","They were accustomed to taking a test."],rd(D[2])),
("Ben gets used to drink milk.",["Ben gets used to drinking milk.","Ben got used to drinking milk.","Ben used to drink milk.","Ben is used to drinking milk.","Ben was used to drinking milk."],rd(D[7])),
("She would studied science.",["She would study science.","She'd study science.","She studied science.","She would have studied science."],rp(P[1])),
("Syd used to is sick.",["Syd used to be sick.","Syd is sick.","Syd was sick."],rb(BE[1])),
("We would to swim in the river.",["We would swim in the river.","We'd swim in the river.","We used to swim in the river."],rp(P[3]))]
for w,a,why in fix: b.w(w,a,f"{w} → {a[0]}  ({why})")
OR='다음 우리말에 맞게 [ ] 안의 말을 모두 써서 영어 문장으로 쓰세요. ( )\n'
for s,k,ws,why in [(fa(A[7]),A[7][4],"used / the mop / the floor / is / to / clean",ra),(fd(D[8]),D[8][4],"studying / my friends / to / used / at night / are",rd(D[8])),(fp(P[4]),P[4][4],"read / used / Mina / to / comic books",rp(P[4])),(fp(P[9]),P[9][4],"bread / would / my mom / bake",rp(P[9])),(fb(BE[2]),BE[2][3],"a teacher / to / my uncle / be / used",rb(BE[2]))]:
    b.w(f"{OR}({k})\n[ {ws} ]",[s]+(["At night my friends are used to studying."] if 'studying at night' in s else []),f"{s} → {why}")
print(Counter('w' if x.get('w') else len(x['o']) for x in b.L)); b.out('/home/claude/a1229/q/items')
