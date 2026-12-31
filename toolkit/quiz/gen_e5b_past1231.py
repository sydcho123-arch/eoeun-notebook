# 초5B 12/31 <past time - 과거시제> 145문항. 판서의 ⓥ 10개만 사용. 틀린 보기는 영어에 없는 꼴이거나 우리말 뜻(~했다)·yesterday 로 막음
import json,random
src=open('/home/claude/bank145/gen.py').read(); exec(src[:src.index("G='/home/claude/eoeun-e6b/a/'")])
b=B([],1231); BL='빈칸에 알맞은 것은?\n'
W={'play':('played','plaied','plays'),'stay':('stayed','staied','stays'),'enjoy':('enjoyed','enjoied','enjoys'),'study':('studied','studyed','studies'),'try':('tried','tryed','tries'),'cry':('cried','cryed','cries'),'say':('said','sayed','says'),'pay':('paid','payed','pays'),'do':('did','doed','does'),'go':('went','goed','goes')}
KM={'play':'놀다','stay':'머무르다','enjoy':'즐기다','study':'공부하다','try':'시도하다','cry':'울다','say':'말하다','pay':'지불하다','do':'하다','go':'가다'}
T=[('Tom','play','soccer','톰은 축구를 했다.'),('He','study','history','그는 역사를 공부했다.'),('The man','say','hello','그 남자는 안녕이라고 말했다.'),('Syd','go','to school','Syd는 학교에 갔다.'),('She','enjoy','eating pizza','그녀는 피자 먹는 것을 즐겼다.'),('The baby','cry','out','그 아기는 크게 울었다.'),('My dad','pay','the money','나의 아빠는 그 돈을 지불했다.'),('Ben','do','his homework','벤은 그의 숙제를 했다.'),('The man','stay','at home','그 남자는 집에 머물렀다.'),('Jack','try','the new food','잭은 그 새로운 음식을 먹어 보았다.'),
('Mina','play','the piano','미나는 피아노를 쳤다.'),('Jane','study','English','제인은 영어를 공부했다.'),('My mom','say','no','나의 엄마는 안 된다고 말했다.'),('The girl','go','to the park','그 소녀는 공원에 갔다.'),('Tom','enjoy','the party','톰은 그 파티를 즐겼다.'),('The boy','cry','at school','그 소년은 학교에서 울었다.'),('She','pay','for the cake','그녀는 그 케이크 값을 지불했다.'),('My mom','do','the dishes','나의 엄마는 설거지를 했다.'),('Syd','stay','in Seoul','Syd는 서울에 머물렀다.'),('The boy','try','again','그 소년은 다시 시도했다.')]
f=lambda t,k=0:f"{t[0]} {W[t[1]][k]} {t[2]}."; pt=lambda t:W[t[1]][0]
gr=lambda v:{'play':1,'stay':1,'enjoy':1,'study':2,'try':2,'cry':2,'say':3,'pay':3}.get(v,4)
RU={1:'ⓥed',2:'ⓥied',3:'ed 를 붙이지 않음',4:'모양이 바뀜'}
ex=lambda t:f"{t[1]} 의 과거 ⇒ {pt(t)} ( {RU[gr(t[1])]} )"; exv=lambda v:f"{v} 의 과거 ⇒ {W[v][0]} ( {RU[gr(v)]} )"
H1='예전의 끝난 사건이니까 과거 ⓥ 를 써요'; H2='ⓥ 의 과거 모양을 떠올려요'
V=list(W)
# 2지 35
for t in T: b.put(f"{BL}{t[0]} ___ {t[2]}.\n({t[3]})",pt(t),[W[t[1]][1]],ex(t),H1)
for v in V[:9]: b.put(f"{v} ({KM[v]}) 의 과거는?",W[v][0],[W[v][1]],exv(v),H2)
b.ox('과거시제는 예전의 끝난 사건을 말할 때 써요.',True,'과거시제 ⇒ 예전의 끝난 사건')
b.ox('과거시제는 앞으로 할 일을 말할 때 써요.',False,'과거시제 ⇒ 예전의 끝난 사건')
b.ox('과거시제는 현재에 영향이 있어요.',False,'과거시제 ⇒ 현재에 영향이 X')
b.ox('study 의 과거는 studied 예요.',True,exv('study'))
b.ox("'Syd goed to school.' 은 맞는 문장이에요.",False,'go 의 과거 ⇒ went → Syd went to school.')
b.ox('say 의 과거는 sayed 예요.',False,exv('say'))
# 3지 35
for t in T: b.put(f"{BL}{t[0]} ___ {t[2]} yesterday.",pt(t),[W[t[1]][1],W[t[1]][2]],ex(t)+' · yesterday ⇒ 과거','yesterday 는 예전의 끝난 때예요')
T3={'play':'playied','stay':'stayied','enjoy':'enjoyied','study':'studed','try':'tryied','cry':'cryied','say':'saied','pay':'paied','go':'wented','do':'dided'}
for v in V: b.put(f"{v} ({KM[v]}) 의 과거는?",W[v][0],[W[v][1],T3[v]],exv(v),H2)
b.put('과거시제가 나타내는 것은?','예전의 끝난 사건',['지금 하고 있는 일','앞으로 할 일'],'과거시제 ⇒ 예전의 끝난 사건 (현재에 영향이 X)','past 의 뜻을 떠올려요')
b.put('다음 문장에서 ⓥ 는?\nThe baby cried out.','cried',['The baby','out'],'The baby (ⓢ) cried (ⓥ) out.','ⓢ 바로 뒤를 봐요')
b.put('다음 문장에서 ⓢ 는?\nThe man stayed at home.','The man',['stayed','at home'],'The man (ⓢ) stayed (ⓥ) at home.','누가 머물렀는지 봐요')
b.put('ⓥ 를 과거로 바꾼 것은?\npay','paid',['pays','to pay'],exv('pay'),H2)
b.put('ⓥied 로 바뀌는 ⓥ 는?','cry',['play','say'],'cry ⇒ cried / play ⇒ played / say ⇒ said','y 가 없어지는 ⓥ 를 찾아요')
# 4지 25
for t in T[:10]: b.put(f"우리말에 알맞은 영어 문장은?\n({t[3]})",f(t),[f(t,1),f(t,2),f"{t[0]} {T3[t[1]]} {t[2]}."],ex(t),H1)
for t in T[10:19]: b.put(f"다음 문장을 과거시제로 바꾼 문장은?\n{f(t,2)}",f(t),[f(t,1),f"{t[0]} {t[1]} {t[2]}.",f"{t[0]} {T3[t[1]]} {t[2]}."],ex(t),H2)
b.put('과거 모양이 ⓥied 인 ⓥ 는?','study',['play','stay','pay'],'study ⇒ studied / played · stayed · paid','과거 모양을 하나씩 써 봐요')
b.put('과거 모양이 ⓥied 가 아닌 ⓥ 는?','enjoy',['try','cry','study'],'enjoy ⇒ enjoyed / tried · cried · studied','과거 모양을 하나씩 써 봐요')
b.put('과거 모양이 ⓥed 인 ⓥ 는?','stay',['say','cry','go'],'stay ⇒ stayed / said · cried · went','과거 모양을 하나씩 써 봐요')
b.put('과거 모양이 ⓥed 가 아닌 ⓥ 는?','pay',['play','stay','enjoy'],'pay ⇒ paid / played · stayed · enjoyed','과거 모양을 하나씩 써 봐요')
b.put('said 는 어느 ⓥ 의 과거인가요?','say',['stay','pay','do'],exv('say'),'뜻은 말했다예요')
b.put('went 는 어느 ⓥ 의 과거인가요?','go',['do','stay','try'],exv('go'),'뜻은 갔다예요')
# 5지 25
def oth(k,n,t):
    o=[];i=k;us={t[1]}
    while len(o)<n:
        i=(i+3)%20
        if T[i][1] not in us: o.append(T[i]);us.add(T[i][1])
    return o
for k,t in enumerate([T[1],T[2],T[4],T[5],T[13],T[16],T[17],T[19]]): b.put('다음 중 틀린 문장은?',f(t,1),[f(x) for x in oth(k*2,4,t)],f"{f(t,1)} → {f(t)}  ({ex(t)})",'ⓥ 의 과거 모양을 하나씩 봐요')
for k,t in enumerate([T[0],T[3],T[6],T[7],T[9],T[11],T[18]]): b.put('다음 중 맞는 문장은?',f(t),[f(x,1) for x in oth(k*2+1,4,t)],ex(t),'ⓥ 의 과거 모양을 하나씩 봐요')
pr=lambda v,k=0:f"{v} - {W[v][k]}"
for k,v in enumerate(['study','pay','enjoy','go','cry']):
    o=[x for x in V[k:]+V[:k] if x!=v]; b.put('ⓥ 와 과거를 잘못 짝지은 것은?',pr(v,1),[pr(x) for x in o[::2][:4]],f"{pr(v,1)} → {pr(v)}",H2)
for k,v in enumerate(['say','try','stay','do','play']):
    o=[x for x in V[k+2:]+V[:k+2] if x!=v]; b.put('ⓥ 와 과거를 바르게 짝지은 것은?',pr(v),[pr(x,1) for x in o[::2][:4]],exv(v),H2)
# 서술형 25
for t in (T[1],T[2],T[3],T[4],T[5],T[6],T[7],T[8],T[9],T[0]): b.w(f"{t[0]} ( ) {t[2]}.\n({t[3]})\n( ) 안에 {t[1]} 를 과거로 바꿔 쓰세요.",[pt(t)],ex(t))
for t in (T[11],T[12],T[13],T[14],T[15],T[16],T[17],T[18]): b.w(f"{t[0]} {W[t[1]][1]} {t[2]} yesterday.",[f"{t[0]} {pt(t)} {t[2]} yesterday."],ex(t))
R=random.Random(5)
for t in (T[0],T[3],T[5],T[8],T[10],T[12],T[19]):
    ws=[t[0][0].lower()+t[0][1:] if t[0] not in('Tom','Syd','Mina') else t[0],pt(t)]+t[2].split(' ')
    if t[2]=='the piano': ws=ws[:2]+['the piano']
    q=ws[:]
    while q==ws: R.shuffle(q)
    b.w(f"다음 우리말에 맞게 [ ] 안의 말을 모두 써서 영어 문장으로 쓰세요. ( )\n({t[3]})\n[ {' / '.join(q)} ]",[f(t)],ex(t))
b.out('/home/claude/b1231/q/items')
