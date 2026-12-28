# 중1C 12/28 <m.v> ① Can 허가/능력 — 205문항 (2지35·3지35·4지45·5지45·서술형45)
import re
src=open('/home/claude/bank145/gen.py').read(); exec(src[:src.index("G='/home/claude/eoeun-e6b/a/'")])
TAR.update({'4':45,'5':45,'w':45}); b=B([],12281)
NM={'I','Syd','Jack','Mina','Ben','Mia','Tom','Jane'}
low=lambda s:s if s in NM else s[0].lower()+s[1:]
BL='빈칸에 알맞은 것은?\n'; KO='우리말에 알맞은 영어 문장은?\n'
HR='m.v 뒤의 ⓥ는 원형이에요'; HK='우리말 뜻을 보아요'; HF='모양을 떠올려요'
F=dict(x.split(':') for x in 'solve:solves,solving eat:eats,eating fly:flies,flying read:reads,reading drive:drives,driving speak:speaks,speaking fix:fixes,fixing carry:carries,carrying catch:catches,catching swim:swims,swimming make:makes,making ride:rides,riding write:writes,writing cook:cooks,cooking open:opens,opening move:moves,moving play:plays,playing take:takes,taking climb:climbs,climbing use:uses,using watch:watches,watching touch:touches,touching drink:drinks,drinking enter:enters,entering close:closes,closing sit:sits,sitting go:goes,going'.split()); F={k:v.split(',') for k,v in F.items()}
# 능력: ⓢ ⓥ 나머지 / 평서 / 의문 / 부정
A=[("Syd","eat","this food","Syd는 이 음식을 먹을 수"),("She","fly","to the sky","그녀는 하늘로 날아갈 수"),("He","solve","a quiz","그는 퀴즈를 풀 수"),
("Mina","speak","English","미나는 영어를 말할 수"),("The girl","read","the book","그 소녀는 그 책을 읽을 수"),("Jack","drive","a truck","Jack은 트럭을 운전할 수"),
("The man","fix","the car","그 남자는 그 차를 고칠 수"),("The boy","carry","the bag","그 소년은 그 가방을 나를 수"),("Ben","catch","the ball","Ben은 그 공을 잡을 수"),
("They","swim","in the sea","그들은 바다에서 수영할 수"),("My mom","make","a cake","나의 엄마는 케이크를 만들 수"),("Tom","ride","a bike","Tom은 자전거를 탈 수"),
("We","write","a letter","우리는 편지를 쓸 수"),("Jane","cook","pasta","Jane은 파스타를 요리할 수"),("Her brother","open","the box","그녀의 남동생은 그 상자를 열 수"),("The students","move","the desk","그 학생들은 그 책상을 옮길 수")]
# 허가 You: ⓥ 나머지 / 된다 / 안 된다
PY=[("play","the game","너는 그 게임을 해도 된다.","너는 그 게임을 하면 안 된다."),("climb","a tree","너는 나무에 올라가도 된다.","너는 나무에 올라가면 안 된다."),("use","my pen","너는 내 펜을 써도 된다.","너는 내 펜을 쓰면 안 된다."),
("open","the door","너는 그 문을 열어도 된다.","너는 그 문을 열면 안 된다."),("watch","TV","너는 TV를 봐도 된다.","너는 TV를 보면 안 된다."),("touch","the cat","너는 그 고양이를 만져도 된다.","너는 그 고양이를 만지면 안 된다."),
("eat","this cake","너는 이 케이크를 먹어도 된다.","너는 이 케이크를 먹으면 안 된다."),("enter","the room","너는 그 방에 들어가도 된다.","너는 그 방에 들어가면 안 된다."),("sit","on the chair","너는 그 의자에 앉아도 된다.","너는 그 의자에 앉으면 안 된다.")]
PI=[("take","a key","제가 열쇠를 가져가도 되나요?"),("open","the window","제가 그 창문을 열어도 되나요?"),("use","your phone","제가 당신의 전화기를 써도 되나요?"),("drink","this water","제가 이 물을 마셔도 되나요?"),
("watch","TV","제가 TV를 봐도 되나요?"),("read","your book","제가 당신의 책을 읽어도 되나요?"),("go","home","제가 집에 가도 되나요?"),("close","the door","제가 그 문을 닫아도 되나요?")]
k0=lambda t:t[3]+' 있다.'; kq=lambda t:t[3]+' 있니?'; kn=lambda t:t[3]+' 없다.'
c=lambda t:f"{t[0]} can {t[1]} {t[2]}."; q=lambda t:f"Can {low(t[0])} {t[1]} {t[2]}?"; n=lambda t:f"{t[0]} can't {t[1]} {t[2]}."
y=lambda t:f"You can {t[0]} {t[1]}."; yn=lambda t:f"You can't {t[0]} {t[1]}."; i_=lambda t:f"Can I {t[0]} {t[1]}?"
rc="can 뒤 ⓥ 는 원형"; rq="Can + ⓢ + ⓥ(원형) + ?"; rn="ⓢ + can't(cannot) + ⓥ(원형)"
yt=lambda t:("You",t[0],t[1]); it=lambda t:("I",t[0],t[1])
# 틀린 모양들
def wc(t): s,v,r=t[:3]; return [f"{s} can {F[v][0]} {r}.",f"{s} can {F[v][1]} {r}.",f"{s} can to {v} {r}.",f"{s} {v} can {r}."]
def wq(t): s,v,r=low(t[0]),t[1],t[2]; return [f"Can {s} {F[v][0]} {r}?",f"{'Does' if s not in('I','they','we','the students') else 'Do'} {s} can {v} {r}?",f"Can {v} {s} {r}?",f"Can {s} to {v} {r}?"]
def wn(t): s,v,r=t[:3]; return [f"{s} can't {F[v][0]} {r}.",f"{s} not can {v} {r}.",f"{s} can't to {v} {r}.",f"{s} can't {F[v][1]} {r}."]
# ---------- 2지 35
for i,t in enumerate(A[:8]): b.put(f"{BL}{t[0]} can ___ {t[2]}.\n({k0(t)})",t[1],[F[t[1]][i%2]],f"{c(t)} → {rc}",HR)
for i,t in enumerate(PY[:5]): b.put(f"{BL}You can't ___ {t[1]}.\n({t[3]})",t[0],['to '+t[0]] if i%2 else [F[t[0]][1]],f"{yn(t)} → can't 뒤 ⓥ 는 원형",HR)
for i,t in enumerate(PI[:5]): b.put(f"{BL}___ I {t[0]} {t[1]}?\n({t[2]})",'Can',[['Am','Do'][i%2]],f"{i_(t)} → 허가 의문: Can + I + ⓥ + ?",HF)
for t in (A[2],A[9],A[11],A[13]): b.put(f"{BL}{t[0]} ___ {t[1]} {t[2]}.\n({kn(t)})","can't",['can'],f"{n(t)} → ~할 수 없다 ⇒ can't",HK)
b.ox('m.v 는 modal verb, 조동사예요.',True,'m.v ⇒ modal verb ⇒ 조동사')
b.ox('m.v 는 ⓥ 를 수식해요.',True,'ⓢ + m.v + ⓥ(원형) · m.v 가 ⓥ 를 수식')
b.ox('m.v 는 화자의 말투를 조절하기 위해서 써요.',True,'m.v ⇒ 화자의 말투를 조절')
b.ox("m.v 뒤의 ⓥ 에는 -s 를 붙일 수 있어요.",False,'m.v 뒤 ⓥ 는 원형')
b.ox('can 에는 허가와 능력의 뜻이 있어요.',True,'Can ⇒ 허가 / 능력')
b.ox("can't 와 cannot 은 뜻이 같아요.",True,"can + not ⇒ can't / cannot")
b.ox("'Syd can eats this food.' 는 맞는 문장이에요.",False,'can 뒤 ⓥ 는 원형 → Syd can eat this food.')
b.ox("'Can she fly to the sky?' 는 맞는 문장이에요.",True,'의문: '+rq)
b.ox("'You not can climb a tree.' 는 맞는 문장이에요.",False,"not 은 can 뒤 → You can't climb a tree.")
b.ox("'He can't solve a quiz.' 는 '그는 퀴즈를 풀 수 없다.' 라는 뜻이에요.",True,"can't ⇒ ~할 수 없다 (능력)")
b.ox('의문문은 can 을 문장 맨 앞에 써요.',True,rq)
b.ox('부정문은 not 을 can 앞에 써요.',False,'can + not 순서예요')
b.ox("'Can I take a key?' 는 '제가 열쇠를 가져가도 되나요?' 라는 뜻이에요.",True,'Can + I ⇒ 허가를 물어봐요')
# ---------- 3지 35
for t in A[8:16]: b.put(f"{BL}{t[0]} can ___ {t[2]}.\n({k0(t)})",t[1],list(F[t[1]]),f"{c(t)} → {rc}",HR)
for t in A[:5]: b.put(f"{BL}Can {low(t[0])} ___ {t[2]}?\n({kq(t)})",t[1],[F[t[1]][0],'to '+t[1]],f"{q(t)} → {rq}",HR)
for i,t in enumerate(PY[2:8]): b.put(f"{BL}You ___ {t[0]} {t[1]}.\n({t[3]})","can't",["not can",["don't can","aren't can"][i%2]],f"{yn(t)} → 허가 부정: You + can't + ⓥ",HF)
MN=[(y(PY[0]),PY[0][2],'허가'),(i_(PI[0]),PI[0][2],'허가'),(yn(PY[1]),PY[1][3],'허가'),(c(A[0]),k0(A[0]),'능력'),(q(A[1]),kq(A[1]),'능력'),(n(A[2]),kn(A[2]),'능력')]
for s,k,m in MN: b.put(f"can 의 뜻은?\n{s}\n({k})",m,['능력' if m=='허가' else '허가','과거'],f"{k} → {m}",HK)
for t in (A[5],A[6],A[12]): b.put(f"{KO}({kn(t)})",n(t),[c(t),q(t)],f"{n(t)} → {rn}",HK)
b.put("can + not 을 줄인 말은?","can't",["don't","isn't"],"can + not ⇒ can't / cannot",HF)
b.put("허가의 의문문 모양은?","Can + I + ⓥ + ?",["I + can + ⓥ + ?","Can + ⓥ + I + ?"],"허가 의문 ⇒ Can + I + ⓥ(원형) + ?",HF)
b.put("능력의 부정문 모양은?","ⓢ + can + not + ⓥ",["ⓢ + not + can + ⓥ","ⓢ + can + ⓥ + not"],"능력 부정 ⇒ ⓢ + can + not + ⓥ(원형)",HF)
b.put("m.v 는 무엇을 수식할까요?","ⓥ",["ⓢ","ⓝ"],"m.v 가 ⓥ 를 수식",HF)
b.put("m.v 뒤에 오는 ⓥ 의 모양은?","원형",["과거형","ⓥ-ing"],"ⓢ + m.v + ⓥ(원형)",HF)
b.put("m.v 의 뜻은?","조동사",["접속사","전치사"],"modal verb ⇒ 조동사",HF)
b.put("m.v 를 쓰는 까닭은?","화자의 말투를 조절하기 위해서",["ⓢ 의 수를 늘리기 위해서","두 문장을 연결하기 위해서"],"m.v ⇒ 화자의 말투를 조절하기 위해서",HF)
# ---------- 4지 45
for i,t in enumerate(A[:8]): b.put(f"{KO}({k0(t)})",c(t),[x for j,x in enumerate(wc(t)) if j!=i%4],f"{c(t)} → {rc}",HK)
for i,t in enumerate(A[4:11]): b.put(f"{KO}({kq(t)})",q(t),[x for j,x in enumerate(wq(t)) if j!=i%4],f"{q(t)} → {rq}",HK)
for i,t in enumerate(A[8:15]): b.put(f"{KO}({kn(t)})",n(t),[x for j,x in enumerate(wn(t)) if j!=i%4],f"{n(t)} → {rn}",HK)
for i,t in enumerate(PI): b.put(f"{KO}({t[2]})",i_(t),[f"Am I can {t[0]} {t[1]}?",f"Can I {F[t[0]][1]} {t[1]}?",f"I can to {t[0]} {t[1]}?"],f"{i_(t)} → 허가 의문: Can + I + ⓥ + ?",HK)
for i,t in enumerate(PY[:5]): b.put(f"{KO}({t[2]})",y(t),[yn(t),f"You can to {t[0]} {t[1]}.",f"You can {F[t[0]][1]} {t[1]}."],f"{y(t)} → 허가 평서: You + can + ⓥ",HK)
MK=[(y(PY[2]),PY[2][2],[PY[2][3],"너는 내 펜을 쓰고 있다.","너는 내 펜을 썼다."]),(yn(PY[4]),PY[4][3],[PY[4][2],"너는 TV를 보고 있다.","너는 TV를 보지 않았다."]),(q(A[3]),kq(A[3]),["미나는 영어를 말했니?","미나는 영어를 말해야 하니?","미나는 영어를 말할 수 없다."]),
(n(A[7]),kn(A[7]),[k0(A[7]),"그 소년은 그 가방을 나르지 않았다.","그 소년은 그 가방을 날라야 한다."]),(c(A[11]),k0(A[11]),[kn(A[11]),"Tom은 자전거를 탔다.","Tom은 자전거를 타야 한다."])]
for s,k,w in MK: b.put(f"문장의 뜻으로 알맞은 것은?\n{s}",k,w,f"{s} → {k}",HK)
for w,r in ((A[5],"driving"),(A[12],"writes"),(A[14],"opens"),):
    s=c(w); bad=s.replace(' '+w[1]+' ',f' {r} '); b.put(f"틀린 부분은?\n{bad}",r,[w[0],'can',w[2]],f"{bad} → {s} ({rc})",'can 뒤 ⓥ 를 확인해요')
b.put("'cannot' 과 같은 말은?","can't",["don't","can to","isn't"],"can + not ⇒ can't / cannot",HF)
b.put("Can 의 두 가지 뜻으로 알맞은 것은?","허가 / 능력",["허가 / 과거","능력 / 과거","미래 / 과거"],"Can ⇒ 허가 / 능력",HF)
# ---------- 5지 45
BADS={"Syd can eats this food.":c(A[0]),"Can she flies to the sky?":q(A[1]),"He not can solve a quiz.":n(A[2]),"Mina can speaking English.":c(A[3]),"The girl can to read the book.":c(A[4]),"Does Jack can drive a truck?":q(A[5]),"The man can't fixes the car.":n(A[6]),
"Can carry the boy the bag?":q(A[7]),"Ben can't to catch the ball.":n(A[8]),"They can swimming in the sea.":c(A[9]),"My mom make can a cake.":c(A[10]),"Can Tom rides a bike?":q(A[11]),"We not can write a letter.":n(A[12]),"Jane can cooks pasta.":c(A[13]),
"You can playing the game.":y(PY[0]),"Am I can take a key?":i_(PI[0]),"You not can climb a tree.":yn(PY[1]),"Can I to open the window?":i_(PI[1]),"You can to use my pen.":y(PY[2]),"Can I drinking this water?":i_(PI[3]),"You can't opening the door.":yn(PY[3]),"Do I can go home?":i_(PI[6])}
def why(w): r=BADS[w]; return rq if r.endswith('?') else (rn if "can't" in r else rc)
BK=list(BADS)
GD=[c(t) for t in A]+[q(t) for t in A]+[n(t) for t in A]+[y(t) for t in PY]+[yn(t) for t in PY]+[i_(t) for t in PI]
R=random.Random(77); base=lambda s:re.sub(r"[^a-z ]","",s.lower().replace("can't",'can').replace(' not','').strip())
def pick(L,k,av=()):
    out=[];sub=set()
    for x in R.sample(L,len(L)):
        core=x.split()[-1]
        if x in av or core in sub: continue
        out.append(x);sub.add(core)
        if len(out)==k:break
    return out
for w in BK[:12]: b.put('다음 중 틀린 문장은?',w,pick(GD,4,(BADS[w],)),f"{w} → {BADS[w]}  ({why(w)})",'모양이 틀린 문장을 찾아요')
gs=[q(A[13]),yn(PY[7]),c(A[15]),i_(PI[7]),n(A[14]),y(PY[8]),q(A[12]),n(A[3]),i_(PI[5]),c(A[6])]
for g in gs:
    ws=pick(BK,4,(g,)); b.put('다음 중 맞는 문장은?',g,ws,f"{g} → 맞는 문장 · 나머지는 모양이 틀렸어요: "+' / '.join(f"{x} → {BADS[x]}" for x in ws[:2])+" …",'모양이 맞는 문장을 찾아요')
for j,k in enumerate([2,3,1,4,3,2,4,1]):
    ws=pick(BK,5-k); L=pick(GD,k,tuple(BADS[x] for x in ws))+ws; R.shuffle(L)
    b.put('다음 중 맞는 문장은 모두 몇 개일까요?\n'+'\n'.join('· '+x for x in L),f'{k}개',[f'{m}개' for m in range(1,6) if m!=k],'틀린 문장: '+' / '.join(f"{x} → {BADS[x]}" for x in L if x in BADS),'한 문장씩 모양을 확인해요')
PQ='(A), (B) 에 알맞은 말끼리 짝지은 것은?\n'
PP=[("He can (A) a quiz.\nCan she (B) to the sky?",'solve - fly',['solves - fly','solve - flies','solves - flies','solving - flying'],'m.v 뒤 ⓥ 는 모두 원형'),
("You can (A) the game.\nYou can't (B) a tree.",'play - climb',['playing - climb','play - climbing','to play - climb','play - to climb'],"can / can't 뒤 ⓥ 는 모두 원형"),
("Can I (A) a key?\nCan Mina (B) English?",'take - speak',['take - speaks','to take - speak','taking - speaking','takes - speaks'],rq),
("Tom can (A) a bike.\nBen can't (B) the ball.",'ride - catch',['rides - catches','ride - catches','rides - catch','riding - catch'],"can / can't 뒤 ⓥ 는 모두 원형"),
("My mom (A) a cake. (나의 엄마는 케이크를 만들 수 있다.)\nJane (B) pasta. (Jane은 파스타를 요리할 수 없다.)","can make - can't cook",["can makes - can't cook","can make - can't cooks","can't make - can cook","can making - can't cooking"],"있다 ⇒ can / 없다 ⇒ can't, 뒤는 원형")]
for s,a,w,e in PP: b.put(PQ+s,a,w,e,HR)
MM=[(y(PY[3]),'허가',PY[3][2],[(c(A[0]),k0(A[0])),(q(A[1]),kq(A[1])),(n(A[2]),kn(A[2])),(c(A[11]),k0(A[11]))]),(i_(PI[4]),'허가',PI[4][2],[(c(A[3]),k0(A[3])),(n(A[8]),kn(A[8])),(q(A[5]),kq(A[5])),(c(A[9]),k0(A[9]))]),(yn(PY[5]),'허가',PY[5][3],[(c(A[4]),k0(A[4])),(n(A[6]),kn(A[6])),(q(A[13]),kq(A[13])),(c(A[7]),k0(A[7]))]),
(c(A[10]),'능력',k0(A[10]),[(y(PY[0]),PY[0][2]),(yn(PY[1]),PY[1][3]),(i_(PI[0]),PI[0][2]),(y(PY[7]),PY[7][2])]),(n(A[12]),'능력',kn(A[12]),[(y(PY[6]),PY[6][2]),(i_(PI[2]),PI[2][2]),(yn(PY[4]),PY[4][3]),(i_(PI[6]),PI[6][2])])]
for s,m,k,L in MM: b.put(f"can 이 '{m}' 의 뜻으로 쓰인 것은?",f"{s} ({k})",[f"{x} ({z})" for x,z in L],f"{k} → {m}",HK)
for t in (A[1],A[2]): b.put(f"{KO}({kq(t)})",q(t),wq(t),f"{q(t)} → {rq}",HK)
for t in (A[0],A[15]): b.put(f"{KO}({kn(t)})",n(t),wn(t),f"{n(t)} → {rn}",HK)
b.put("빈칸에 들어갈 수 없는 것은?\nHe can ___.","solves a quiz",["eat this food","fly to the sky","read the book","swim in the sea"],"can 뒤 ⓥ 는 원형 → solve a quiz",HR)
# ---------- 서술형 45
def nt(s): return [s,s.replace("can't",'cannot'),s.replace("can't",'can not')]
W3=lambda w,why_,alt=(): b.w(w,([*nt(BADS[w])] if "can't" in BADS[w] else [BADS[w]])+list(alt),f"{w} → {BADS[w]}  ({why_})")
for w in BK: 
    alt={"Syd can eats this food.":["Syd eats this food."],"Jane can cooks pasta.":["Jane cooks pasta."],"Does Jack can drive a truck?":["Does Jack drive a truck?"],"Do I can go home?":["Do I go home?"],"Mina can speaking English.":["Mina is speaking English."],"They can swimming in the sea.":["They are swimming in the sea."],"You can playing the game.":["You are playing the game."],"My mom make can a cake.":["My mom makes a cake."]}.get(w,[])
    W3(w,why(w),alt)
P='( ) 안에 알맞은 말을 쓰세요. '
b.w(f"Syd can ( ) this food.\n(Syd는 이 음식을 먹을 수 있다.)\n{P}[ eats ]",['eat'],f"{c(A[0])} → {rc}")
b.w(f"Can she ( ) to the sky?\n(그녀는 하늘로 날아갈 수 있니?)\n{P}[ flies ]",['fly'],f"{q(A[1])} → {rq}")
b.w(f"He ( ) solve a quiz.\n(그는 퀴즈를 풀 수 없다.)\n{P}[ can / not ]",["can't",'cannot','can not'],f"{n(A[2])} → {rn}")
b.w(f"( ) I take a key?\n(제가 열쇠를 가져가도 되나요?)\n{P}[ can / am ]",['Can'],f"{i_(PI[0])} → 허가 의문: Can + I + ⓥ + ?")
b.w(f"You can't ( ) a tree.\n(너는 나무에 올라가면 안 된다.)\n{P}[ climbing ]",['climb'],f"{yn(PY[1])} → can't 뒤 ⓥ 는 원형")
for t in (A[4],A[7],A[11]): b.w(f"다음 문장을 의문문으로 바꿔 쓰세요. ( )\n{c(t)}",[q(t)],f"{q(t)} → {rq}")
for t in (A[10],A[14],A[9]): b.w(f"다음 문장을 부정문으로 바꿔 쓰세요. ( )\n{c(t)}",nt(n(t)),f"{n(t)} → {rn}")
b.w(f"다음 문장을 부정문으로 바꿔 쓰세요. ( )\n{y(PY[4])}",nt(yn(PY[4])),f"{yn(PY[4])} → 허가 부정: You + can't + ⓥ")
def order(s,k,ans,R=random.Random(5)): pass
ORD=[("the game / can / You / play",PY[0][2],[y(PY[0])],'허가 평서: You + can + ⓥ'),("open / I / the window / Can / ?",PI[1][2],[i_(PI[1])],'허가 의문: Can + I + ⓥ + ?'),("touch / the cat / You / can't",PY[5][3],nt(yn(PY[5])),"허가 부정: You + can't + ⓥ"),
("English / speak / can / Mina",k0(A[3]),[c(A[3])],'능력 평서: ⓢ + can + ⓥ'),("the car / Can / fix / the man / ?",kq(A[6]),[q(A[6])],'능력 의문: Can + ⓢ + ⓥ + ?'),("catch / can't / the ball / Ben",kn(A[8]),nt(n(A[8])),"능력 부정: ⓢ + can't + ⓥ")]
for o,k,a,e in ORD: b.w(f"다음 우리말에 맞게 영어 문장으로 쓰세요. ( )\n({k})\n[ {o} ]",a,f"{a[0]} → {e}")
WR=[(k0(A[5]),[c(A[5])],'can / drive / truck'),(kq(A[13]),[q(A[13])],'can / cook / pasta'),(PY[7][3],nt(yn(PY[7])),'can / not / enter / room'),(PI[5][2],[i_(PI[5])],'can / read / your book'),(PY[2][2],[y(PY[2])],'can / use / my pen')]
for k,a,h in WR: b.w(f"다음 우리말을 영어로 쓰세요. ( )\n({k})\n[ {h} ]",a,f"{a[0]} → m.v + ⓥ(원형)")
print(Counter('w' if x.get('w') else len(x['o']) for x in b.L))
b.out('/home/claude/c1228/q/items')
