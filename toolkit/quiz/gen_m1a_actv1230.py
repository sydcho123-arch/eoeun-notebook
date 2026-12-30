# 중1A 12/30 두 번째 <행동을 기반으로 사용하는 ⓥ> — 205문항
# moving/moved, burning/burned 는 우리말이 있어야 하나로 정해짐 → 우리말 없는 문제는 모양이 틀린 것(원형·ⓥs·과거형)만 틀린 보기로 씀
src=open('/home/claude/bank145/gen.py').read(); exec(src[:src.index("G='/home/claude/eoeun-e6b/a/'")])
TAR.update({'4':45,'5':45,'w':45}); b=B([],1231); R=random.Random(11)
BL='빈칸에 알맞은 것은?\n'; KO='우리말에 알맞은 영어 문장은?\n'
# pre, 맞는 분사, 반대 분사, 원형, ⓥs, ⓝ, post, ko, 짧은 우리말
P=[("A","working","worked","work","works","man","helped me","일하고 있는 남자가 나를 도왔다.","일하고 있는 남자"),("The","moving","moved","move","moves","car","crashed into the house","움직이고 있는 그 차는 그 집을 들이받았다.","움직이고 있는 차"),("The","standing","stood","stand","stands","woman","is cute","서 있는 그 여자는 귀엽다.","서 있는 여자"),("A","sleeping","slept","sleep","sleeps","dog","was stupid","자고 있는 개는 어리석었다.","자고 있는 개"),
("The","ringing","rung","ring","rings","phone","is black","울리고 있는 그 전화기는 검은색이다.","울리고 있는 전화기"),("A","rolling","rolled","roll","rolls","stone","hit me","굴러가고 있는 돌이 나를 쳤다.","굴러가고 있는 돌"),("The","dancing","danced","dance","dances","girl","is my sister","춤추고 있는 그 소녀는 나의 여동생이다.","춤추고 있는 소녀"),("The","flying","flown","fly","flies","bird","is big","날고 있는 그 새는 크다.","날고 있는 새"),
("The","crying","cried","cry","cries","baby","wants milk","울고 있는 그 아기는 우유를 원한다.","울고 있는 아기"),("The","barking","barked","bark","barks","dog","is angry","짖고 있는 그 개는 화가 났다.","짖고 있는 개"),("The","sinking","sunk","sink","sinks","ship","is old","가라앉고 있는 그 배는 오래되었다.","가라앉고 있는 배"),("The","burning","burned","burn","burns","house","is big","불타고 있는 그 집은 크다.","불타고 있는 집"),
("The","cooking","cooked","cook","cooks","man","is kind","요리하고 있는 그 남자는 친절하다.","요리하고 있는 남자"),("The","hiding","hid","hide","hides","boy","is Jack","숨어 있는 그 소년은 Jack이다.","숨어 있는 소년"),("Syd helped the","crying","cried","cry","cries","boy","","Syd는 울고 있는 그 소년을 도왔다.","울고 있는 소년"),("She likes the","dancing","danced","dance","dances","man","","그녀는 춤추고 있는 그 남자를 좋아한다.","춤추고 있는 남자")]
D=[("The","broken","breaking","break","breaks","car","is there","고장 난 그 차는 거기에 있다.","고장 난 차"),("The","cooked","cooking","cook","cooks","food","is served","요리된 그 음식이 제공된다.","요리된 음식"),("Syd knows the","moved","moving","move","moves","box","","Syd는 옮겨진 그 상자를 안다.","옮겨진 상자"),("The man has a","fixed","fixing","fix","fixes","machine","","그 남자는 고쳐진 기계를 가지고 있다.","고쳐진 기계"),
("She made the","burned","burning","burn","burns","bread","","그녀는 그 탄 빵을 만들었다.","탄 빵"),("The","loved","loving","love","loves","guy","has a girlfriend","사랑받는 그 남자는 여자친구가 있다.","사랑받는 남자"),("The","painted","painting","paint","paints","wall","is white","페인트칠된 그 벽은 하얗다.","페인트칠된 벽"),("The","hidden","hiding","hide","hides","key","was here","숨겨진 그 열쇠는 여기에 있었다.","숨겨진 열쇠"),
("The","pushed","pushing","push","pushes","desk","is heavy","밀린 그 책상은 무겁다.","밀린 책상"),("I found the","hidden","hiding","hide","hides","box","","나는 숨겨진 그 상자를 찾았다.","숨겨진 상자"),("The","fixed","fixing","fix","fixes","bike","is mine","고쳐진 그 자전거는 나의 것이다.","고쳐진 자전거"),("The","broken","breaking","break","breaks","window","is big","깨진 그 창문은 크다.","깨진 창문"),
("The","moved","moving","move","moves","chair","is small","옮겨진 그 의자는 작다.","옮겨진 의자"),("We like the","painted","painting","paint","paints","house","","우리는 페인트칠된 그 집을 좋아한다.","페인트칠된 집"),("They sold the","fixed","fixing","fix","fixes","car","","그들은 고쳐진 그 차를 팔았다.","고쳐진 차"),("She ate the","cooked","cooking","cook","cooks","fish","","그녀는 요리된 그 생선을 먹었다.","요리된 생선")]
s=lambda t,w=None:f"{t[0]} {w or t[1]} {t[5]}{' '+t[6] if t[6] else ''}."
ru=lambda t:f"{t[5]} 가(이) 직접 함 ⇒ 현재분사 ⓥ-ing" if t in P else f"{t[5]} 가(이) 받음 ⇒ 과거분사 ⓥed"
ru0=ru; ru=lambda t:ru0(t).replace(' 가(이)',' =')
ru=lambda t:(f"ⓝ({t[5]})가 함 ⇒ 현재분사 ⓥ-ing" if t in P else f"ⓝ({t[5]})가 받음 ⇒ 과거분사 ⓥed")
ex=lambda t:f"{s(t)} → {ru(t)}"; H='ⓝ 가 하는지, 받는지 생각해요'; mix=[x for z in zip(P,D) for x in z]
np=lambda t:f"{'an' if t[1][0] in 'aeiou' else 'a'} {t[1]} {t[5]}"
# 2지 35
for t in mix[:20]: b.put(f"{BL}{s(t,'___')}\n({t[7]})",t[1],[t[2]],ex(t),H)
for t in (P[0],D[0],P[5],D[3],P[10],D[5],P[8],D[7]): b.put(f"{s(t)}\n이 문장에서 {t[5]} 은(는) 행동을 하나요, 받나요?".replace(f"{t[5]} 은(는)",f"ⓝ ({t[5]}) 는"),'직접 함' if t in P else '받음',['받음' if t in P else '직접 함'],ex(t),f"{t[1]} 의 모양을 보아요")
b.ox('ⓥ-ing + ⓝ 은 ⓝ 가 직접 하는 행동이에요.',True,'현재분사 ⇒ 직접하는 행동 (ⓝ가 함)')
b.ox('ⓥed + ⓝ 은 ⓝ 가 행동을 받은 거예요.',True,'과거분사 ⇒ 행동을 받음 (ⓝ가 받음)')
b.ox("'a burning house' 는 불타고 있는 집이에요.",True,'burning ⇒ 현재분사 (집이 불타고 있음)')
b.ox("'a broken car' 의 broken 은 현재분사예요.",False,'broken ⇒ 과거분사 (행동을 받음)')
b.ox('ⓥ-ing 뒤의 ⓝ 에는 살아 있는 것만 올 수 있어요.',False,'ⓝ ⇒ stuff / alive 둘 다 가능 (The ringing phone)')
b.ox("'울고 있는 아기' 는 a cried baby 예요.",False,'아기가 직접 울고 있음 ⇒ a crying baby')
b.ox('현재분사와 과거분사는 뒤의 ⓝ 을 수식할 수 있어요.',True,'분사(ⓐ) + ⓝ')
# 3지 35
for t in P[8:]+D[8:]: b.put(f"{BL}{s(t,'___')}\n({t[7]})",t[1],[t[2],t[3]],ex(t),H)
for t in (P[1],D[1],P[4],D[4],P[7],D[6],P[9],D[10]): b.put(f"다음 문장에서 {t[1]} 의 종류는?\n{s(t)}",'현재분사' if t in P else '과거분사',['과거분사' if t in P else '현재분사','동명사'],ex(t),'ⓝ 를 수식하는 말의 모양을 보아요')
for t in (D[4],P[3],D[0],P[5],D[5],P[11],D[2],P[13],D[11],P[2],D[15]): b.put(f"우리말에 알맞은 영어는?\n({t[8]})",np(t) if t[5] not in('bread','food') else f"{t[1]} {t[5]}",[(f"a {x} {t[5]}" if t[5] not in('bread','food') else f"{x} {t[5]}") for x in (t[2],t[3])],f"{t[8]} ⇒ {t[1]} {t[5]} : {ru(t)}",H)
# 4지 45
for t in mix: b.put(f"{KO}({t[7]})",s(t),[s(t,t[2]),s(t,t[3]),s(t,t[4])],ex(t),H)
for q,t,w in [('The burning house is big.',P[11],['불에 탄 그 집은 크다.','그 큰 집은 불에 탈 것이다.','그 집을 태우는 것은 큰일이다.']),('She made the burned bread.',D[4],['그녀는 타고 있는 그 빵을 만들었다.','그녀는 빵을 만들다가 불에 데었다.','그녀는 그 빵을 태우지 않았다.']),('The moving car crashed into the house.',P[1],['옮겨진 그 차는 그 집을 들이받았다.','그 차는 움직이는 그 집을 들이받았다.','그 차는 그 집으로 옮겨졌다.']),
('Syd knows the moved box.',D[2],['Syd는 움직이고 있는 그 상자를 안다.','Syd는 그 상자를 옮기는 법을 안다.','Syd는 그 상자를 옮겼다.']),('The hiding boy is Jack.',P[13],['숨겨진 그 물건은 Jack의 것이다.','그 소년은 Jack을 숨겼다.','그 소년은 Jack에게서 숨는다.']),('The loved guy has a girlfriend.',D[5],['사랑하는 그 여자는 남자친구가 있다.','그 남자는 여자친구를 사랑했다.','그 남자는 여자친구가 없다.'])]: b.put(f"문장의 뜻으로 알맞은 것은?\n{q}",t[7],w,ex(t),H)
sh=lambda t:f"{t[8]} = a ___ {t[5]}"
for t,o in ((P[8],(D[0],D[3],D[7])),(P[4],(D[6],D[10],D[2])),(P[9],(D[11],D[9],D[13]))): b.put('빈칸에 ⓥ-ing 가 들어가는 것은?',sh(t),[sh(x) for x in o],f"{t[8]} ⇒ {np(t)} : {ru(t)}",H)
for t,o in ((D[3],(P[2],P[5],P[6])),(D[12],(P[7],P[10],P[3])),(D[7],(P[0],P[12],P[11])),(D[11],(P[9],P[8],P[1]))): b.put('빈칸에 ⓥed (과거분사) 가 들어가는 것은?',sh(t),[sh(x) for x in o],f"{t[8]} ⇒ {np(t)} : {ru(t)}",H)
# 5지 45
eq=lambda t,w=None:f"{w or t[1]} {t[5]} = {t[8]}"
def some(L,k,av=()): 
    o=[]
    for x in R.sample(L,len(L)):
        if x in av or x[5] in [y[5] for y in list(o)+list(av)]: continue
        o.append(x)
        if len(o)==k: return o
for t in (P[0],D[0],P[4],D[2],P[7],D[4],P[10],D[6],P[13],D[9]): b.put('영어와 우리말이 잘못 짝지어진 것은?',eq(t,t[2]),[eq(x) for x in some(mix,4,(t,))],f"{t[8]} ⇒ {t[1]} {t[5]} : {ru(t)}",H)
for t in (D[1],P[1],D[3],P[3],D[8],P[6],D[11],P[11]): b.put('영어와 우리말이 바르게 짝지어진 것은?',eq(t),[eq(x,x[2]) for x in some(mix,4,(t,))],ex(t),H)
# 우리말 없이도 틀린 모양
BAD=[(P[2],"stand"),(P[3],"sleep"),(P[8],"cried"),(P[10],"sink"),(P[6],"dances"),(P[7],"flew"),(P[4],"rang"),(P[5],"roll"),(D[0],"broke"),(D[7],"hid"),(D[9],"hide"),(D[1],"cooks"),(D[3],"fix"),(D[10],"fixes"),(D[6],"paint"),(D[13],"paints"),(D[5],"loves"),(D[15],"cooks"),(P[11],"burn"),(D[2],"moves"),(D[4],"burn"),(D[14],"fix"),(D[11],"broke"),(P[9],"barks")]
bs=lambda z:s(z[0],z[1]); fx=lambda z:f"{bs(z)} → {s(z[0])}"
for i in (0,8,5,11,2,14,18,9,16,22): z=BAD[i]; b.put('다음 중 틀린 문장은?',bs(z),[s(x) for x in some(mix,4,(z[0],))],f"{fx(z)}  (ⓝ 를 수식할 때는 ⓥ-ing 나 과거분사)",'ⓝ 앞의 ⓥ 모양을 보아요')
for k in (2,3,1,4,2,3,1):
    W=[]
    for z in R.sample(BAD,len(BAD)):
        if z[0][5] not in [y[0][5] for y in W]: W.append(z)
        if len(W)==5-k: break
    L=[bs(z) for z in W]+[s(x) for x in some(mix,k,tuple(z[0] for z in W))]; R.shuffle(L)
    b.put('다음 중 맞는 문장은 모두 몇 개일까요?\n'+'\n'.join('· '+x for x in L),f'{k}개',[f'{n}개' for n in range(1,6) if n!=k],'틀린 문장: '+' / '.join(map(fx,W)),'ⓝ 앞의 ⓥ 모양을 보아요')
for t,u in ((P[0],D[0]),(D[2],P[1]),(P[5],D[3]),(D[4],P[11]),(P[13],D[7]),(D[5],P[6]),(P[12],D[1]),(P[2],D[6])):
    c=f"{t[1]} - {u[1]}"; b.put(f"(A), (B) 에 알맞은 말끼리 짝지은 것은?\n{s(t,'(A)')} ({t[8]})\n{s(u,'(B)')} ({u[8]})",c,[f"{t[2]} - {u[1]}",f"{t[1]} - {u[2]}",f"{t[2]} - {u[2]}",f"{t[3]} - {u[3]}"],f"{ex(t)} / {ex(u)}",H)
b.put('분사의 종류가 다른 하나는?',s(D[10]),[s(P[i]) for i in (0,4,7,10)],f"{ex(D[10])} · 나머지는 현재분사",'ⓥ-ing 인지 과거분사인지 보아요')
b.put('분사의 종류가 다른 하나는?',s(P[9]),[s(D[i]) for i in (1,3,6,11)],f"{ex(P[9])} · 나머지는 과거분사",'ⓥ-ing 인지 과거분사인지 보아요')
# 서술형 45
al=lambda t:[t[1]]+(['burnt'] if t[1]=='burned' else [])
for t in mix[:24]: b.w(f"{s(t,'( )')}\n({t[7]})\n( ) 안에 알맞은 말을 쓰세요. [ {t[3]} · 한 단어 ]",al(t),ex(t))
for t in mix[20:]+[mix[1]]: b.w(f"[ ] 안의 ⓥ 를 알맞게 바꿔 문장 전체를 쓰세요. ( )\n{s(t,'['+t[3]+']')}\n({t[7]})",[s(t,w) for w in al(t)],ex(t))
for t,q in ((P[4],['phone','the','black','is','ringing']),(D[3],['has','machine','the man','fixed','a']),(P[5],['stone','me','a','hit','rolling']),(D[2],['the','Syd','box','moved','knows']),(P[1],['into','car','crashed','the','the house','moving']),(D[5],['guy','a girlfriend','loved','the','has']),(P[2],['cute','the','woman','standing','is']),(D[0],['is','broken','there','the','car'])):
    assert sorted(' '.join(q).lower().split())==sorted(s(t)[:-1].lower().split()),t
    A=[s(t)]+(["The broken car is there.","There is the broken car."] if t is D[0] else [])
    b.w(f"다음 우리말에 맞게 [ ] 안의 말을 모두 써서 영어 문장으로 쓰세요. ( )\n({t[7]})\n[ {' / '.join(q)} ]",list(dict.fromkeys(A)),ex(t))
print(Counter('w' if x.get('w') else len(x['o']) for x in b.L)); b.out('/home/claude/l1230/q/items')
