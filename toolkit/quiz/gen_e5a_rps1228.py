# 초5A 12/28 <R.P ⓢ - 뒤쪽> — 145문항
import json,random
src=open('/home/claude/bank145/gen.py').read(); exec(src[:src.index("G='/home/claude/eoeun-e6b/a/'")])
b=B([],1228); BL='빈칸에 알맞은 것은?\n'
T=[("Syd bought","a box","was so dirty","Syd는 매우 더러웠던 상자를 샀다."),("She found","a key","could open the house","그녀는 그 집을 열 수 있었던 열쇠를 찾았다."),("I have","a bag","is very big","나는 매우 큰 가방이 있다."),("Tom read","a book","was very long","톰은 매우 길었던 책을 읽었다."),("My mom made","a cake","looked delicious","나의 엄마는 맛있어 보였던 케이크를 만들었다."),("We visited","a house","had ten rooms","우리는 방이 열 개 있었던 집을 방문했다."),("Mina has","a cat","likes fish","미나는 생선을 좋아하는 고양이가 있다."),("He fixed","a bike","was too old","그는 너무 오래되었던 자전거를 고쳤다."),("They saw","a bird","could talk","그들은 말할 수 있었던 새를 보았다."),("I want","a phone","takes good pictures","나는 좋은 사진을 찍는 전화기를 원한다."),("Jack bought","shoes","were very expensive","잭은 매우 비쌌던 신발을 샀다."),("She likes","movies","are funny","그녀는 재미있는 영화들을 좋아한다.")]
P=[("The man hired","a worker","needed a lot of money","그 남자는 많은 돈이 필요했던 일꾼을 고용했다."),("Syd loved to teach","students","studied English hard","Syd는 영어를 열심히 공부한 학생들을 가르치는 것을 매우 좋아했다."),("I met","a girl","was very kind","나는 매우 친절했던 소녀를 만났다."),("She has","a friend","plays soccer well","그녀는 축구를 잘하는 친구가 있다."),("We know","a boy","lives in Busan","우리는 부산에 사는 소년을 안다."),("He helped","a woman","had a heavy box","그는 무거운 상자를 가지고 있었던 여자를 도왔다."),("Mina called","a doctor","could speak English","미나는 영어를 말할 수 있었던 의사에게 전화했다."),("They thanked","a man","fixed their car","그들은 그들의 차를 고친 남자에게 고마워했다."),("I have","an uncle","teaches math","나는 수학을 가르치는 삼촌이 있다."),("Jack saw","a singer","was very famous","잭은 매우 유명했던 가수를 보았다."),("My dad met","people","needed help","나의 아빠는 도움이 필요했던 사람들을 만났다."),("She likes","kids","are honest","그녀는 정직한 아이들을 좋아한다.")]
pr=lambda t:t in P; rp=lambda t:'who' if pr(t) else 'which'; ot=lambda t:'which' if pr(t) else 'who'
PN={'a worker':'he','students':'they','a girl':'she','a friend':'she','a boy':'he','a woman':'she','a doctor':'he','a man':'he','an uncle':'he','a singer':'she','people':'they','kids':'they','shoes':'they','movies':'they'}
pn=lambda t:PN.get(t[1],'it'); cap=lambda s:s[0].upper()+s[1:]
full=lambda t,r=None:f"{t[0]} {t[1]} {r or rp(t)} {t[2]}."
m1=lambda t:f"{t[0]} {t[1]}."; m2=lambda t:f"{cap(t[1])} {t[2]}."
rep=lambda t:f"{t[0]} {t[1]} {rp(t)} {t[1]} {t[2]}."; non=lambda t:f"{t[0]} {t[1]} {t[2]}."; bef=lambda t:f"{t[0]} {rp(t)} {t[1]} {t[2]}."; pro=lambda t:f"{t[0]} {t[1]} {pn(t)} {t[2]}."; rpp=lambda t:f"{t[0]} {t[1]} {rp(t)} {pn(t)} {t[2]}."
kind=lambda t:f"선행 ⓝ {t[1]} = {'사람' if pr(t) else '사람 외'} ⇒ {rp(t)}"
ex=lambda t:f"{full(t)} → {kind(t)}"; dup=lambda t:f"{full(t)} → {rp(t)} 가 ⓢ 역할 ⇒ {t[1]} / {pn(t)} 는 또 쓰지 않아요"
H1='선행 ⓝ이 사람인지 봐요'; H2='R.P ⓢ 문장 안에는 ⓢ가 없어요'; H3='R.P 바로 앞의 ⓝ을 봐요'
mix=[x for p in zip(T,P) for x in p]
# 2지 35
for t in mix: b.put(f"{BL}{t[0]} {t[1]} ___ {t[2]}.\n({t[3]})",rp(t),[ot(t)],ex(t),H1)
for t in (T[0],P[2],T[3],P[4],T[7]): b.put(f"{BL}{t[0]} {t[1]} ___ {t[2]}.\n({t[3]})",rp(t),[f"{rp(t)} {pn(t)}"],dup(t),H2)
b.ox('두 문장에서 같은 단어가 선행 ⓝ 이에요.',True,'두 문장에서 같은 단어 ⇒ 선행 ⓝ')
b.ox('R.P ⓢ 는 R.P 문장 안에 ⓢ 가 없어요.',True,'R.P ⓢ ⇒ R.P 문장 안에 ⓢ 가 없음')
b.ox("'She found a key who could open the house.' 는 맞는 문장이에요.",False,'a key = 사람 외 ⇒ which → She found a key which could open the house.')
b.ox('선행 ⓝ 이 사람이면 R.P ⓢ 는 which 를 써요.',False,'사람 ⇒ who / 사람 외 ⇒ which')
b.ox('R.P 문장은 선행 ⓝ 을 뒤에서 꾸며 줘요.',True,'선행 ⓝ + [ R.P 문장 ] ⇒ 뒤에서 수식')
b.ox("'The man hired a worker who a worker needed a lot of money.' 는 맞는 문장이에요.",False,'who 가 ⓢ 역할 → The man hired a worker who needed a lot of money.')
# 3지 35
for t in T[6:]+P[6:]: b.put(f"{BL}{t[0]} {t[1]} ___ {t[2]}.\n({t[3]})",rp(t),[ot(t),'whom'],ex(t),H1)
SUB=lambda t:{'Syd loved to teach':'Syd','The man hired':'the man','My mom made':'my mom','My dad met':'my dad'}.get(t[0],t[0].split()[0] if t[0].split()[0] in('Syd','Tom','Mina','Jack','I') else t[0].split()[0].lower())
for t in (T[0],P[0],T[1],P[1],T[4],P[2],T[5],P[5],T[10],P[7]): b.put(f"다음 문장에서 선행 ⓝ 은?\n{full(t)}",t[1],[SUB(t),rp(t)],f"{full(t)} → {rp(t)} 바로 앞의 ⓝ ⇒ {t[1]}",H3)
for t in (T[2],P[3],T[3],P[4],T[8],P[9]): b.put(f"다음 문장에서 R.P 문장은?\n{full(t)}",f"{rp(t)} {t[2]}",[f"{t[0]} {t[1]}",f"{t[1]} {rp(t)}"],f"{t[0]} {t[1]} [ {rp(t)} {t[2]} ].",'R.P 부터 시작하는 문장이에요')
for t in (T[1],P[0],T[0],P[1],T[5],P[8],T[9]): b.put(f"{BL}{t[0]} {t[1]} {rp(t)} ___.\n({t[3]})",t[2],[f"{t[1]} {t[2]}",f"{pn(t)} {t[2]}"],dup(t),H2)
# 4지 25
MG='다음 두 문장을 하나로 합친 문장은?\n'
for t in mix[:16]: b.put(f"{MG}{m1(t)}\n{m2(t)}",full(t),[full(t,ot(t)),rep(t),non(t)],ex(t),'같은 단어를 찾아 R.P 로 바꿔요')
for t in mix[15:24]: b.put(f"우리말에 알맞은 영어 문장은?\n({t[3]})",full(t),[full(t,ot(t)),bef(t),pro(t)],ex(t),'선행 ⓝ + R.P + ⓥ 모양이에요')
# 5지 25
R=[full(t) for t in mix]
def oth(k,n,bad): 
    o=[];i=k
    while len(o)<n:
        i=(i+5)%24
        if mix[i] is not bad and R[i] not in o: o.append(R[i])
    return o
for k,(t,f) in enumerate([(T[0],full),(P[2],rep),(T[4],full),(P[5],non),(T[7],rep),(P[7],full),(T[8],non),(P[9],full)]):
    w=f(t,ot(t)) if f is full else f(t); b.put('다음 중 틀린 문장은?',w,oth(k*3,4,t),f"{w} → {full(t)}  ({kind(t)})",'선행 ⓝ과 R.P를 하나씩 봐요')
for k,t in enumerate((P[0],T[1],P[3],T[5],P[6],T[10],P[8])):
    o=[mix[(k*3+j*7+2)%24] for j in range(5)]; o=[x for x in o if x is not t][:4]
    fs=[lambda x:full(x,ot(x)),rep,non,rpp]; b.put('다음 중 맞는 문장은?',full(t),[fs[j](o[j]) for j in range(4)],ex(t),'선행 ⓝ + R.P + ⓥ 모양이에요')
gap=lambda t:f"{t[0]} {t[1]} ___ {t[2]}."
for k in range(5):
    t=T[k*2+1]; b.put('빈칸에 who 가 들어갈 수 없는 문장은?',gap(t),[gap(P[(k*2+j*3)%12]) for j in range(4)],f"{full(t)} → {kind(t)}",H1)
    t=P[k*2]; b.put('빈칸에 which 가 들어갈 수 없는 문장은?',gap(t),[gap(T[(k*2+j*3+1)%12]) for j in range(4)],f"{full(t)} → {kind(t)}",H1)
# 서술형 25
for t in (T[0],P[2],T[2],P[4],T[6],P[7],T[11],P[11]): b.w(f"{t[0]} {t[1]} ( ) {t[2]}.\n({t[3]})\n( ) 안에 알맞은 말을 쓰세요. [ who / which ]",[rp(t)],ex(t))
for t in (T[1],P[0],T[3],P[1],T[5],P[5],T[7],P[8],T[8]): b.w(f"앞 문장을 main 으로 하고 who / which 를 써서 한 문장으로 쓰세요. ( )\n{m1(t)}\n{m2(t)}",[full(t)],ex(t))
for t,f in ((T[4],1),(P[3],1),(T[10],2),(P[6],2)):
    w=full(t,ot(t)) if f==1 else rep(t); b.w(w,[full(t),full(t,'that')],f"{w} → {full(t)}  ({kind(t)})")
def order(t,s): return f"다음 우리말에 맞게 [ ] 안의 말을 모두 써서 영어 문장으로 쓰세요. ( )\n({t[3]})\n[ {s} ]"
for t,s in ((T[9],"takes / I / which / a phone / want / good pictures"),(P[9],"a singer / very famous / Jack / was / who / saw"),(P[10],"needed / my dad / who / people / help / met"),(T[2],"very big / a bag / is / I / which / have")):
    assert sorted(s.replace(' / ',' ').lower().split())==sorted(full(t)[:-1].lower().split()),t; b.w(order(t,s),[full(t)],ex(t))
print(Counter('w' if x.get('w') else len(x['o']) for x in b.L)); b.out('/home/claude/w1230/q/items')
