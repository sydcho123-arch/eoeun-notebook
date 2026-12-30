# 초5A 12/30 <R.P - ⓞ> (R.P ⓞ의 앞쪽) — 145문항. who(회화체)·R.P ⓞ 생략은 맞는 말이 될 수 있어 오답으로 쓰지 않음
import json,random
src=open('/home/claude/bank145/gen.py').read(); exec(src[:src.index("G='/home/claude/eoeun-e6b/a/'")])
b=B([],1230); BL='빈칸에 알맞은 것은?\n'
T=[("A dog","Syd","raised","was so smart","Syd가 기른 개는 매우 똑똑했다."),("The car","my dad","bought","was expensive","나의 아빠가 산 그 차는 비쌌다."),("The book","Tom","read","was very long","톰이 읽은 그 책은 매우 길었다."),("The cake","my mom","made","looked delicious","나의 엄마가 만든 그 케이크는 맛있어 보였다."),("The movie","we","watched","was funny","우리가 본 그 영화는 재미있었다."),("The bag","Mina","wants","is very big","미나가 원하는 그 가방은 매우 크다."),("The bike","Jack","fixed","was too old","잭이 고친 그 자전거는 너무 오래되었다."),("The shoes","she","bought","were very small","그녀가 산 그 신발은 매우 작았다."),("The song","they","sang","was beautiful","그들이 부른 그 노래는 아름다웠다."),("The house","he","built","has ten rooms","그가 지은 그 집은 방이 열 개 있다."),("The cat","I","found","liked fish","내가 찾은 그 고양이는 생선을 좋아했다."),("The phone","Ben","uses","is very old","벤이 사용하는 그 전화기는 매우 오래되었다.")]
P=[("Syd","we","hated","drove a big truck","우리가 미워했던 Syd는 큰 트럭을 운전했다."),("The people","Syd","helped","lived in Daejeon","Syd가 도와준 그 사람들은 대전에 살았다."),("The girl","Jack","likes","plays the piano","잭이 좋아하는 그 소녀는 피아노를 친다."),("The teacher","we","met","was very kind","우리가 만난 그 선생님은 매우 친절했다."),("The boy","Mina","knows","lives in Busan","미나가 아는 그 소년은 부산에 산다."),("The man","she","called","was a doctor","그녀가 전화한 그 남자는 의사였다."),("The singer","my mom","loves","is famous","나의 엄마가 사랑하는 그 가수는 유명하다."),("The woman","he","visited","had a cat","그가 방문한 그 여자는 고양이가 있었다."),("The student","Syd","taught","studied hard","Syd가 가르친 그 학생은 열심히 공부했다."),("The kids","I","saw","were very loud","내가 본 그 아이들은 매우 시끄러웠다."),("The friend","Tom","invited","came late","톰이 초대한 그 친구는 늦게 왔다."),("The worker","my dad","hired","needed money","나의 아빠가 고용한 그 일꾼은 돈이 필요했다.")]
pr=lambda t:t in P; rp=lambda t:'whom' if pr(t) else 'which'; ot=lambda t:'which' if pr(t) else 'whom'
PN={'Syd':'him','The people':'them','The girl':'her','The teacher':'her','The boy':'him','The man':'him','The singer':'her','The woman':'her','The student':'him','The kids':'them','The friend':'him','The worker':'him','The shoes':'them'}
pn=lambda t:PN.get(t[0],'it'); lo=lambda t:t[0] if t[0]=='Syd' else t[0][0].lower()+t[0][1:]; cap=lambda s:s[0].upper()+s[1:]
full=lambda t,r=None:f"{t[0]} {r or rp(t)} {t[1]} {t[2]} {t[3]}."
m1=lambda t:f"{t[0]} {t[3]}."; m2=lambda t:f"{cap(t[1])} {t[2]} {lo(t)}."
rep=lambda t:f"{t[0]} {rp(t)} {t[1]} {t[2]} {lo(t)} {t[3]}."; pro=lambda t:f"{t[0]} {rp(t)} {t[1]} {t[2]} {pn(t)} {t[3]}."
mis=lambda t:f"{t[0]} {t[1]} {t[2]} {rp(t)} {t[3]}."; frt=lambda t:f"{cap(rp(t))} {t[1]} {t[2]} {lo(t)} {t[3]}."
kind=lambda t:f"선행 ⓝ {t[0]} = {'사람' if pr(t) else '사람 외'} ⇒ {rp(t)}"
ex=lambda t:f"{full(t)} → {kind(t)}"; dup=lambda t:f"{full(t)} → {rp(t)} ⇒ ⓞ 역할 ⇒ {lo(t)} / {pn(t)} 는 또 쓰지 않아요"
H1='선행 ⓝ이 사람인지 봐요'; H2='R.P ⓞ 문장 안에는 ⓞ가 없어요'; H3='R.P 바로 앞의 ⓝ을 봐요'
mix=[x for p in zip(T,P) for x in p]
# 2지 35
for t in mix: b.put(f"{BL}{t[0]} ___ {t[1]} {t[2]} {t[3]}.\n({t[4]})",rp(t),[ot(t)],ex(t),H1)
for t in (P[1],T[0],P[5],T[3],P[8]): b.put(f"{BL}{t[0]} {rp(t)} {t[1]} ___ {t[3]}.\n({t[4]})",t[2],[f"{t[2]} {pn(t)}"],dup(t),H2)
b.ox('R.P ⓞ 는 R.P 문장 안에 ⓞ 가 없어요.',True,'R.P ⓞ ⇒ R.P 문장 안에 ⓞ 가 없음')
b.ox('선행 ⓝ 으로 대명사(P.n)를 쓸 수 있어요.',False,'선행 ⓝ 는 P.n(대명사)로 사용이 불가해요')
b.ox("'A dog whom Syd raised was so smart.' 는 맞는 문장이에요.",False,'A dog = 사람 외 ⇒ which → A dog which Syd raised was so smart.')
b.ox("whom 과 which 는 that 으로 바꿀 수 있어요.",True,'R.P 는 that 변경 가능')
b.ox("'The people whom Syd helped the people lived in Daejeon.' 은 맞는 문장이에요.",False,'whom 이 ⓞ 역할 → The people whom Syd helped lived in Daejeon.')
b.ox('R.P ⓞ 에서 선행 ⓝ 이 사람이면 whom 을 써요.',True,'사람 ⇒ whom / 사람 외 ⇒ which')
# 3지 35
for t in T[6:]+P[6:]: b.put(f"{BL}{t[0]} ___ {t[1]} {t[2]} {t[3]}.\n({t[4]})",rp(t),[ot(t),pn(t)],ex(t),H1)
for t in (P[0],T[0],P[1],T[1],P[2],T[4],P[3],T[8],P[7],T[9]): b.put(f"다음 문장에서 선행 ⓝ 은?\n{full(t)}",t[0],[t[1],rp(t)],f"{full(t)} → {rp(t)} 바로 앞의 ⓝ ⇒ {t[0]}",H3)
for t in (P[0],T[2],P[4],T[5],P[9],T[6]): b.put(f"다음 문장에서 R.P 문장은?\n{full(t)}",f"{rp(t)} {t[1]} {t[2]}",[f"{t[0]} {rp(t)}",f"{t[2]} {t[3]}"],f"{t[0]} [ {rp(t)} {t[1]} {t[2]} ] {t[3]}.",'R.P 부터 R.P 문장의 ⓥ 까지예요')
for t in (T[0],P[1],T[7],P[3],T[11]): b.put(f"{BL}{t[0]} {rp(t)} {t[1]} ___ {t[3]}.\n({t[4]})",t[2],[f"{t[2]} {pn(t)}",f"{t[2]} {lo(t)}"],dup(t),H2)
b.put('선행 ⓝ 으로 쓸 수 없는 것은?','They',['The people','A dog'],'They = P.n(대명사) ⇒ 선행 ⓝ 로 사용 불가','대명사를 찾아요')
b.put(f'다음 문장의 whom 과 바꿔 쓸 수 있는 것은?\n{full(P[1])}','that',['which','them'],'R.P 는 that 변경 가능 → The people that Syd helped lived in Daejeon.','전부 쓸 수 있는 R.P 예요')
# 4지 25
MG='다음 두 문장을 하나로 합친 문장은?\n'
for t in mix[:16]: b.put(f"{MG}{m1(t)}  ( main )\n{m2(t)}  ( R.P )",full(t),[full(t,ot(t)),rep(t),mis(t)],ex(t),'같은 단어를 R.P 로 바꿔 R.P 문장 맨 앞으로 보내요')
for t in mix[15:24]: b.put(f"우리말에 알맞은 영어 문장은?\n({t[4]})",full(t),[full(t,ot(t)),pro(t),frt(t)],ex(t),'선행 ⓝ + R.P + ⓢ + ⓥ 모양이에요')
# 5지 25
R=[full(t) for t in mix]
def oth(k,n,bad):
    o=[];i=k
    while len(o)<n:
        i=(i+5)%24
        if mix[i] is not bad and R[i] not in o: o.append(R[i])
    return o
for k,(t,f) in enumerate([(T[0],0),(P[1],rep),(T[3],0),(P[5],mis),(T[7],pro),(P[7],0),(T[8],mis),(P[9],0)]):
    w=f(t) if f else full(t,ot(t)); b.put('다음 중 틀린 문장은?',w,oth(k*3,4,t),f"{w} → {full(t)}  ({kind(t)})",'선행 ⓝ과 R.P를 하나씩 봐요')
for k,t in enumerate((P[0],T[1],P[3],T[5],P[6],T[10],P[8])):
    o=[mix[(k*3+j*7+2)%24] for j in range(5)]; o=[x for x in o if x is not t][:4]
    fs=[lambda x:full(x,ot(x)),rep,mis,pro]; b.put('다음 중 맞는 문장은?',full(t),[fs[j](o[j]) for j in range(4)],ex(t),'선행 ⓝ + R.P + ⓢ + ⓥ 모양이에요')
gap=lambda t:f"{t[0]} ___ {t[1]} {t[2]} {t[3]}."
for k in range(5):
    t=T[k*2+1]; b.put('빈칸에 whom 이 들어갈 수 없는 문장은?',gap(t),[gap(P[(k*2+j*3)%12]) for j in range(4)],ex(t),H1)
    t=P[k*2]; b.put('빈칸에 which 가 들어갈 수 없는 문장은?',gap(t),[gap(T[(k*2+j*3+1)%12]) for j in range(4)],ex(t),H1)
# 서술형 25
for t in (P[0],T[0],P[2],T[2],P[4],T[6],P[10],T[11]): b.w(f"{t[0]} ( ) {t[1]} {t[2]} {t[3]}.\n({t[4]})\n( ) 안에 알맞은 말을 쓰세요. [ whom / which ]",[rp(t)],ex(t))
for t in (P[1],T[1],P[3],T[3],P[5],T[5],P[7],T[8],P[8]): b.w(f"앞 문장을 main 으로 하고 whom / which 를 써서 한 문장으로 쓰세요. ( )\n{m1(t)}\n{m2(t)}",[full(t)],ex(t))
om=lambda t:f"{t[0]} {t[1]} {t[2]} {t[3]}."
for t,f in ((T[4],0),(P[6],0),(T[9],rep),(P[9],rep)):
    w=f(t) if f else full(t,ot(t)); b.w(w,[full(t),full(t,'that'),om(t)]+([full(t,'who')] if pr(t) else []),f"{w} → {full(t)}  ({kind(t)})")
for t,s in ((T[7],"she / were / which / the shoes / bought / very small"),(P[11],"needed / my dad / whom / the worker / money / hired"),(T[10],"found / the cat / fish / which / I / liked"),(P[2],"plays / the girl / likes / whom / Jack / the piano")):
    assert sorted(s.replace(' / ',' ').lower().split())==sorted(full(t)[:-1].lower().split()),t
    b.w(f"다음 우리말에 맞게 [ ] 안의 말을 모두 써서 영어 문장으로 쓰세요. ( )\n({t[4]})\n[ {s} ]",[full(t)],ex(t))
print(Counter('w' if x.get('w') else len(x['o']) for x in b.L)); b.out('/home/claude/t1230/q/items')
