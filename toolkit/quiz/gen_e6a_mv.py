# 초6A 12/22 <m.v> can / be able to — 145문항 (2지35·3지35·4지25·5지25·서술형25)
import json,random
src=open('/home/claude/bank145/gen.py').read(); exec(src[:src.index("G='/home/claude/eoeun-e6b/a/'")])
b=B([],1222); C1=lambda x:x[0].upper()+x[1:]
low=lambda s:s if s in('I','Syd','Jack','Mina','Ben','Mia','Tom') else s[0].lower()+s[1:]
BL='빈칸에 알맞은 것은?\n'; KO='우리말에 알맞은 영어 문장은?\n'
HR='m.v 뒤의 ⓥ는 원형이에요'; HB='ⓢ와 시제에 맞는 be ⓥ를 골라요'; HT='be able to + ⓥ(원형)'; HK='우리말 뜻을 보아요'; HF='모양을 떠올려요'
F={'move':('moves','moving'),'study':('studies','studying'),'help':('helps','helping'),'fix':('fixes','fixing'),'clean':('cleans','cleaning'),'touch':('touches','touching'),'use':('uses','using'),'find':('finds','finding'),'climb':('climbs','climbing'),'cook':('cooks','cooking'),'play':('plays','playing'),'open':('opens','opening'),'drink':('drinks','drinking'),'read':('reads','reading'),'drive':('drives','driving'),'carry':('carries','carrying'),'speak':('speaks','speaking'),'eat':('eats','eating'),'swim':('swims','swimming'),'catch':('catches','catching'),'make':('makes','making'),'watch':('watches','watching'),'close':('closes','closing')}
# 능력: ⓢ, ⓥ, 나머지, 평서, 의문, 부정
A=[("He","move","the box","그는 그 상자를 옮길 수 있다.","그는 그 상자를 옮길 수 있니?","그는 그 상자를 옮길 수 없다."),
("Syd","study","English","Syd는 영어를 공부할 수 있다.","Syd는 영어를 공부할 수 있니?","Syd는 영어를 공부할 수 없다."),
("She","drive","a truck","그녀는 트럭을 운전할 수 있다.","그녀는 트럭을 운전할 수 있니?","그녀는 트럭을 운전할 수 없다."),
("The girl","read","the book","그 소녀는 그 책을 읽을 수 있다.","그 소녀는 그 책을 읽을 수 있니?","그 소녀는 그 책을 읽을 수 없다."),
("Mina","speak","English","미나는 영어를 말할 수 있다.","미나는 영어를 말할 수 있니?","미나는 영어를 말할 수 없다."),
("My dad","fix","the chair","나의 아빠는 그 의자를 고칠 수 있다.",None,"나의 아빠는 그 의자를 고칠 수 없다."),
("The boy","carry","the bag","그 소년은 그 가방을 나를 수 있다.","그 소년은 그 가방을 나를 수 있니?","그 소년은 그 가방을 나를 수 없다."),
("Ben","catch","the ball","벤은 그 공을 잡을 수 있다.","벤은 그 공을 잡을 수 있니?","벤은 그 공을 잡을 수 없다."),
("The man","help","her","그 남자는 그녀를 도울 수 있다.","그 남자는 그녀를 도울 수 있니?","그 남자는 그녀를 도울 수 없다."),
("My mom","make","a cake","나의 엄마는 케이크를 만들 수 있다.",None,"나의 엄마는 케이크를 만들 수 없다.")]
# 허가 평서/부정 (You) · 의문 (I)
PY=[("climb","the tree","너는 그 나무에 올라가도 된다.","너는 그 나무에 올라가면 안 된다."),("use","my pen","너는 내 펜을 써도 된다.","너는 내 펜을 쓰면 안 된다."),("open","the door","너는 그 문을 열어도 된다.","너는 그 문을 열면 안 된다."),("play","games","너는 게임을 해도 된다.","너는 게임을 하면 안 된다."),("eat","this food","너는 이 음식을 먹어도 된다.","너는 이 음식을 먹으면 안 된다."),("touch","the box","너는 그 상자를 만져도 된다.","너는 그 상자를 만지면 안 된다.")]
PI=[("cook","this food","제가 이 음식을 요리해도 되나요?"),("drink","this water","제가 이 물을 마셔도 되나요?"),("open","the window","제가 그 창문을 열어도 되나요?"),("read","your book","제가 당신의 책을 읽어도 되나요?"),("watch","TV","제가 TV를 봐도 되나요?"),("use","your phone","제가 당신의 전화기를 써도 되나요?")]
# be able to: ⓢ, be, ⓥ, 나머지, 우리말
E=[("I","am","fix","a car","나는 차를 고칠 수 있다."),("They","are","clean","the rooms","그들은 그 방들을 청소할 수 있다."),("Jack","is","touch","a lion","잭은 사자를 만질 수 있다."),("I","was","use","a hammer","나는 망치를 사용할 수 있었다."),("The people","were","find","a key","그 사람들은 열쇠를 찾을 수 있었다."),
("She","is","carry","the box","그녀는 그 상자를 나를 수 있다."),("We","are","speak","English","우리는 영어를 말할 수 있다."),("He","was","open","the door","그는 그 문을 열 수 있었다."),("The boys","were","move","the table","그 소년들은 그 탁자를 옮길 수 있었다."),("Mina","is","read","the book","미나는 그 책을 읽을 수 있다."),
("You","are","drive","a truck","너는 트럭을 운전할 수 있다."),("My friends","were","catch","the ball","나의 친구들은 그 공을 잡을 수 있었다."),("The girl","was","make","a cake","그 소녀는 케이크를 만들 수 있었다."),("I","am","study","math","나는 수학을 공부할 수 있다.")]
WH={'am':'I ⇒ am','are':'You, We, They, 복수 ⓝs ⇒ are','is':'단수 ⇒ is','was':'I / 단수 + 과거 ⇒ was','were':'복수 + 과거 ⇒ were'}
c=lambda t,m='can':f"{t[0]} {m} {t[1]} {t[2]}."; q=lambda t:f"Can {low(t[0])} {t[1]} {t[2]}?"
e=lambda t:f"{t[0]} {t[1]} able to {t[2]} {t[3]}."; en=lambda t:f"{t[0]} {t[1]} not able to {t[2]} {t[3]}."; eq=lambda t:f"{C1(t[1])} {low(t[0])} able to {t[2]} {t[3]}?"
def neg(k): return k.replace('수 있었다','수 없었다').replace('수 있다','수 없다')
def ask(k): return k.replace('수 있었다.','수 있었니?').replace('수 있다.','수 있니?')
# ---------- 2지 35
for i,t in enumerate(A): b.put(f"{BL}{t[0]} can ___ {t[2]}.\n({t[3]})",t[1],[F[t[1]][i%2]],f"{c(t)} → can 뒤 ⓥ 는 원형",HR)
for v,o,k in PI[:5]: b.put(f"{BL}___ I {v} {o}?\n({k})",'Can',['Am'],f"Can I {v} {o}? → 허가 의문: Can + ⓢ(I) + ⓥ + ?",HF)
for t in E[:7]: b.put(f"{BL}{t[0]} ___ able to {t[2]} {t[3]}.\n({t[4]})",t[1],[{'am':'are','are':'is','is':'are','was':'were','were':'was'}[t[1]]],f"{e(t)} → {WH[t[1]]}",HB)
for t in E[7:12]: b.put(f"{BL}{t[0]} {t[1]} able ___ {t[3]}.\n({t[4]})",'to '+t[2],['to '+F[t[2]][0]],f"{e(t)} → be able to + ⓥ(원형)",HT)
b.ox('m.v 는 modal verb (조동사) 예요.',True,'m.v ⇒ modal verb (조동사)')
b.ox('m.v 뒤의 ⓥ 는 원형을 써요.',True,'ⓢ + m.v + ⓥ (원형)')
b.ox("'He can moves the box.' 는 맞는 문장이에요.",False,'can 뒤 ⓥ 는 원형 → He can move the box.')
b.ox('can 은 허가와 능력을 나타내요.',True,'can ⇒ 허가 / 능력')
b.ox("can't 는 cannot 과 같은 말이에요.",True,"can't ⇒ cannot")
b.ox('be able to 는 informal (자유롭게) 이에요.',False,'be able to ⇒ formal (격식있는) · can ⇒ informal (자유롭게)')
b.ox("'She is able to drives a car.' 는 맞는 문장이에요.",False,'be able to 뒤 ⓥ 는 원형 → She is able to drive a car.')
b.ox('be able to 의 be ⓥ 는 ⓢ 와 시제에 맞춰요.',True,'be ⓥ ⇒ am / are / is / was / were')
# ---------- 3지 35
for t in A[:8]: b.put(f"{BL}{t[0]} ___ {t[1]} {t[2]}.\n({t[5]})","can't",["isn't","not can"],f"{c(t,chr(99)+'an'+chr(39)+'t')} → 능력 부정: ⓢ + can't + ⓥ",HF)
OP={'am':['are','is'],'are':['is','am'],'is':['are','am'],'was':['am','were'],'were':['was','is']}
for t in E[3:13]: b.put(f"{BL}{t[0]} ___ able to {t[2]} {t[3]}.\n({t[4]})",t[1],['is','were'] if t[1]=='was' and t[0]!='I' else OP[t[1]],f"{e(t)} → {WH[t[1]]}",HB)
for v,o,k,n in PY: b.put(f"{BL}You can ___ {o}.\n({k})",v,list(F[v]),f"You can {v} {o}. → can 뒤 ⓥ 는 원형",HR)
for t in E[:5]: b.put(f"{BL}{t[0]} {t[1]} not able ___ {t[3]}.\n({neg(t[4])})",'to '+t[2],[t[2],'to '+F[t[2]][1]],f"{en(t)} → ⓢ + be ⓥ + not + able + to + ⓥ(원형)",HT)
b.put("「너는 내 펜을 써도 된다.」 에서 can 의 뜻은?\nYou can use my pen.",'허가',['능력','과거'],'~해도 된다 ⇒ 허가',HK)
b.put("「그는 그 상자를 옮길 수 있다.」 에서 can 의 뜻은?\nHe can move the box.",'능력',['허가','과거'],'~할 수 있다 ⇒ 능력',HK)
b.put("「제가 TV를 봐도 되나요?」 에서 can 의 뜻은?\nCan I watch TV?",'허가',['능력','과거'],'~해도 되나요? ⇒ 허가',HK)
b.put('be able to 가 나타내는 것은?','능력',['허가','과거'],'be able to ⇒ 능력',HF)
b.put('formal (격식있는) 표현은?','be able to',['can',"can't"],'be able to ⇒ formal · can ⇒ informal',HF)
b.put('m.v 가 수식하는 것은?','ⓥ',['ⓢ','ⓝ'],'ⓢ + m.v + ⓥ (원형) · m.v 가 ⓥ 를 수식해요',HF)
# ---------- 4지 25
def wc(t): return [f"{t[0]} can {F[t[1]][0]} {t[2]}.",f"{t[0]} can {F[t[1]][1]} {t[2]}.",f"{t[0]} can to {t[1]} {t[2]}.",f"{t[0]} is can {t[1]} {t[2]}."]
def wq(t): return [f"Can {low(t[0])} {F[t[1]][0]} {t[2]}?",f"Does {low(t[0])} can {t[1]} {t[2]}?",f"Can {t[1]} {low(t[0])} {t[2]}?",f"Can {low(t[0])} to {t[1]} {t[2]}?"]
def wn(t): return [f"{t[0]} can't {F[t[1]][0]} {t[2]}.",f"{t[0]} not can {t[1]} {t[2]}.",f"{t[0]} can't to {t[1]} {t[2]}.",f"{t[0]} doesn't can {t[1]} {t[2]}."]
X={'am':'is','are':'is','is':'are','was':'were','were':'was'}
def we(t): return [f"{t[0]} {t[1]} able {t[2]} {t[3]}.",f"{t[0]} {X[t[1]]} able to {t[2]} {t[3]}.",f"{t[0]} {t[1]} able to {F[t[2]][1]} {t[3]}.",f"{t[0]} able to {t[2]} {t[3]}."]
def weq(t): return [f"{C1(t[1])} {low(t[0])} able {t[2]} {t[3]}?",f"{C1(X[t[1]])} {low(t[0])} able to {t[2]} {t[3]}?",f"Do {low(t[0])} able to {t[2]} {t[3]}?",f"{C1(t[1])} able to {low(t[0])} {t[2]} {t[3]}?"]
def wen(t): return [f"{t[0]} {t[1]} able not {t[2]} {t[3]}.",f"{t[0]} not {t[1]} able to {t[2]} {t[3]}.",f"{t[0]} {t[1]} not able {t[2]} {t[3]}.",f"{t[0]} {t[1]} not able to {F[t[2]][1]} {t[3]}."]
CT=chr(39).join(['can','t'])
rc="can 뒤 ⓥ 는 원형"; rq="Can + ⓢ + ⓥ + ?"; rn="ⓢ + can't + ⓥ"; re_="ⓢ + be ⓥ + able + to + ⓥ(원형)"; req="Be ⓥ + ⓢ + able + to + ⓥ + ?"; ren="ⓢ + be ⓥ + not + able + to + ⓥ"
for t in A[:4]: b.put(f"{KO}({t[3]})",c(t),wc(t)[:3],f"{c(t)} → {rc}",HK)
for t in (A[1],A[2],A[3],A[4]): b.put(f"{KO}({t[4]})",q(t),wq(t)[:3],f"{q(t)} → {rq}",HK)
for t in (A[5],A[8],A[9]): b.put(f"{KO}({t[5]})",c(t,CT),wn(t)[:3],f"{c(t,CT)} → {rn}",HK)
for t in (E[0],E[1],E[2],E[4]): b.put(f"{KO}({t[4]})",e(t),we(t)[:3],f"{e(t)} → {re_}",HK)
for t in (E[6],E[9],E[10]): b.put(f"{KO}({ask(t[4])})",eq(t),weq(t)[:3],f"{eq(t)} → {req}",HK)
for t in (E[3],E[7],E[8]): b.put(f"{KO}({neg(t[4])})",en(t),wen(t)[:3],f"{en(t)} → {ren}",HK)
for t in (A[2],A[6],A[7],A[8]): 
    s=f"{t[0]} is able to {t[1]} {t[2]}."
    b.put(f"can 을 be able to 로 알맞게 바꾼 문장은?\n{c(t)}",s,[f"{t[0]} are able to {t[1]} {t[2]}.",f"{t[0]} is able {t[1]} {t[2]}.",f"{t[0]} can able to {t[1]} {t[2]}."],f"{s} → 능력: can = be able to",HT)
# ---------- 5지 25
CNT=[(["Can Syd study English?","He can moves the box.","Jack is able to touch a lion.","I am able fix a car.","You can't play games."],3),
(["They are able to clean the rooms.","Can I to open the window?","She not can drive a truck.","The boy can carries the bag.","I were able to use a hammer."],1),
(["Is Mina able to read the book?","The man can't help her.","We are not able to speak English.","He was able to open the door.","Ben can catching the ball."],4),
(["Do you able to drive a truck?","My dad can fix the chair.","The people was able to find a key.","Can I watch TV?","The girl is able not make a cake."],2)]
BAD_={"He can moves the box.":"can move","I am able fix a car.":"able to fix","Can I to open the window?":"Can I open","She not can drive a truck.":"can't drive","The boy can carries the bag.":"can carry","I were able to use a hammer.":"I was","Ben can catching the ball.":"can catch","Do you able to drive a truck?":"Are you able to","The people was able to find a key.":"The people were","The girl is able not make a cake.":"is not able to make"}
for L,k in CNT:
    assert sum(x not in BAD_ for x in L)==k
    b.put('다음 중 맞는 문장은 모두 몇 개일까요?\n'+'\n'.join('· '+x for x in L),f'{k}개',[f'{n}개' for n in range(1,6) if n!=k],'틀린 문장: '+' / '.join(f"{x} → {BAD_[x]}" for x in L if x in BAD_),'한 문장씩 모양을 확인해요')
PQ='(A), (B) 에 알맞은 말끼리 짝지은 것은?\n'
b.put(PQ+"He can (A) the box.\nHe is able (B) the box.",'move - to move',['moves - to move','move - move','to move - to move','moving - moving'],'can + ⓥ(원형) / be able to + ⓥ(원형)','can 과 be able to 뒤를 비교해요')
b.put(PQ+"Yesterday, I (A) able to use a hammer.\nNow, they (B) able to clean the rooms.",'was - are',['am - are','were - are','was - is','am - is'],'I + 과거(Yesterday) ⇒ was / They + 현재(Now) ⇒ are',HB)
b.put(PQ+"Can the girl (A) the book?\nIs the girl able (B) the book?",'read - to read',['reads - to read','read - read','reads - read','to read - reading'],'Can + ⓢ + ⓥ + ? / Be ⓥ + ⓢ + able + to + ⓥ + ?','ⓥ 는 원형이에요')
for t in (E[5],E[11],E[13]): b.put(f"{KO}({t[4]})",e(t),we(t),f"{e(t)} → {re_}",HK)
for t in (E[2],E[12]): b.put(f"{KO}({neg(t[4])})",en(t),wen(t),f"{en(t)} → {ren}",HK)
R=[c(A[0]),q(A[1]),c(A[8],CT),e(E[0]),e(E[1]),eq(E[2]),en(E[3]),e(E[4]),c(A[2]),q(A[3]),c(A[4]),e(E[7]),c(A[7],CT),e(E[8]),"Can I watch TV?","You can use my pen.",e(E[9]),c(A[5]),eq(E[6]),en(E[10])]
bads=[("My dad can fixes the chair.",c(A[5]),rc),("The boy can to carry the bag.",c(A[6]),rc),("Can the girl reads the book?",q(A[3]),rq),("They is able to clean the rooms.",e(E[1]),WH['are']),("Jack is able touch a lion.",e(E[2]),re_),("I were able to use a hammer.",e(E[3]),WH['was']),("Mina not can speak English.",c(A[4],CT),rn),("We able to speak English.",e(E[6]),re_)]
for i,(w,r,why) in enumerate(bads):
    pool=[x for x in R if x!=r]; ok=[pool[(i*5+j*3)%len(pool)] for j in range(4)]; b.put('다음 중 틀린 문장은?',w,ok,f"{w} → {r}  ({why})",'모양이 틀린 문장을 찾아요')
W=[x for t in A[:5] for x in wc(t)[:3]]+[x for t in E[:6] for x in we(t)[:4]]+[x for t in A[5:9] for x in wn(t)[:2]]
goods=[("Can I open the window?",'허가 의문: '+rq),(c(A[9]),rc),(en(E[1]),ren),(eq(E[4]),req),("You can't touch the box.",'허가 부정: '+rn)]
for i,(g,why) in enumerate(goods): b.put('다음 중 맞는 문장은?',g,[W[(i*7+j*11+j)%len(W)] for j in range(4)],f"{g} → {why}",'모양이 맞는 문장을 찾아요')
# ---------- 서술형 25
be2={'am':['am','was'],'is':['is','was'],'are':['are','were'],'was':['was','am'],'were':['were','are']}
def nots(s): return [s] if "can't" not in s else [s,s.replace("can't",'cannot'),s.replace("can't",'can not')]
b.w(f"He can ( ) the box.\n(그는 그 상자를 옮길 수 있다.)\n( ) 안에 알맞은 말을 쓰세요. [ moves ]",['move'],'He can move the box. → '+rc)
b.w(f"Can Syd ( ) English?\n(Syd는 영어를 공부할 수 있니?)\n( ) 안에 알맞은 말을 쓰세요. [ studies ]",['study'],'Can Syd study English? → '+rq)
b.w("A man ( ) help her.\n(한 남자는 그녀를 도울 수 없다.)\n( ) 안에 알맞은 말을 쓰세요. [ can / not ]",["can't",'cannot','can not'],"A man can't help her. → "+rn)
for t in (E[1],E[4],E[7]): b.w(f"{t[0]} ( ) able to {t[2]} {t[3]}.\n({t[4]})\n( ) 안에 알맞은 be ⓥ 를 쓰세요.",[t[1]],f"{e(t)} → {WH[t[1]]}")
b.w("I am able ( ) a car.\n(나는 차를 고칠 수 있다.)\n( ) 안에 알맞은 말을 쓰세요. [ fix ]",['to fix'],'I am able to fix a car. → '+re_)
b.w("( ) I cook this food?\n(제가 이 음식을 요리해도 되나요?)\n( ) 안에 알맞은 m.v 를 쓰세요. [ can / am ]",['Can'],'Can I cook this food? → 허가 의문: '+rq)
fix=[("She can drives a truck.",["She can drive a truck.","She drives a truck."],rc),("Ben can catching the ball.",["Ben can catch the ball."],rc),("You can to use my pen.",["You can use my pen."],rc),
("Can the boy carries the bag?",["Can the boy carry the bag?"],rq),("You not can play games.",nots("You can't play games."),'허가 부정: '+rn),
("Mina is able read the book.",["Mina is able to read the book.","Mina was able to read the book."],re_),("The boys was able to move the table.",["The boys were able to move the table.","The boys are able to move the table.","The boy was able to move the table."],'복수 ⇒ are / were'),
("I is able to study math.",["I am able to study math.","I was able to study math."],'I ⇒ am / was'),("You are able to driving a truck.",["You are able to drive a truck.","You were able to drive a truck."],'be able to + ⓥ(원형)'),
("We are not able speak English.",["We are not able to speak English.","We aren't able to speak English.","We were not able to speak English."],ren)]
for w,a,why in fix: b.w(w,a,f"{w} → {a[0]}  ({why})")
for t in (A[0],A[3]): s=f"{t[0]} is able to {t[1]} {t[2]}."; b.w(f"can 을 be able to 로 바꿔 문장을 다시 쓰세요. ( )\n{c(t)}",[s],f"{s} → 능력: can = be able to")
b.w("be able to 를 can 으로 바꿔 문장을 다시 쓰세요. ( )\nThey are able to clean the rooms.",["They can clean the rooms."],'They can clean the rooms. → 능력: be able to = can')
b.w("다음 문장을 의문문으로 바꿔 쓰세요. ( )\nMina can speak English.",["Can Mina speak English?","Is Mina able to speak English?"],'Can Mina speak English? → '+rq)
b.w("다음 문장을 부정문으로 바꿔 쓰세요. ( )\nHe can move the box.",nots("He can't move the box.")+["He is not able to move the box."],"He can't move the box. → "+rn)
b.w("다음 우리말에 맞게 영어 문장으로 쓰세요. ( )\n(너는 나무에 올라가도 된다.)\n[ you / can / climb / a tree ]",["You can climb a tree."],'You can climb a tree. → 허가 평서: ⓢ + can + ⓥ')
b.w("다음 우리말에 맞게 영어 문장으로 쓰세요. ( )\n(잭은 사자를 만질 수 있다.)\n[ is / Jack / able / to / a lion / touch ]",["Jack is able to touch a lion."],'Jack is able to touch a lion. → '+re_)
from collections import Counter
print(Counter('w' if x.get('w') else len(x['o']) for x in b.L))
b.out('/home/claude/e6a1222/q/items_1222')
