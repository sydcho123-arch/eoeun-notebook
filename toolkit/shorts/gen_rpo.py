import json, random
rng = random.Random(1117)
T = [("Syd needs","a table","my father makes"),("I like","the cake","Mom bakes"),("Tom reads","a book","his teacher likes"),
("She wears","a dress","her mother buys"),("We eat","the pizza","Dad cooks"),("Mia loves","the doll","her aunt sends"),
("I see","the dog","Tom walks"),("He plays","the game","his friends like"),("Jane sings","a song","she writes"),
("The boy finds","the ball","he kicks"),("My mother keeps","a plant","I grow"),("We visit","the park","Tom knows"),
("She eats","the soup","her grandma cooks"),("Mia draws","a picture","her mother likes"),("I carry","the box","Dad packs"),
("Jack drinks","the milk","Mom buys"),("They ride","the bike","their uncle fixes"),("The girl wants","the toy","her friend has"),
("I know","the song","Jane sings"),("Tom takes","the bus","his friends take"),("She feeds","the cat","I find"),
("He keeps","the letter","Mia writes"),("I open","the door","Tom closes"),("Syd eats","the apple","Jack picks"),
("She plants","the flower","her son likes"),("The teacher reads","the story","the kids love"),("The kids enjoy","the cookie","Grandma makes"),
("Jane wears","the hat","her mother makes"),("I want","the ice cream","Mia eats"),("They clean","the room","Jack uses"),
("I like","the photo","Tom takes"),("We sing","the song","our teacher teaches"),("Mom washes","the shirt","I wear"),
("My friend has","a camera","his dad buys"),("Syd paints","the box","Jane makes"),("They bought","a new car","I wanted to buy"),
("Dad drives","the car","Uncle sells"),("I use","the pencil","Mom buys"),("Jack cooks","the rice","his mother buys"),
("Mia opens","the bag","her father packs"),("Tom likes","the pie","his aunt bakes"),("I eat","the bread","Dad buys"),
("Mia reads","the note","Syd writes"),("We watch","the show","our friends like"),("Jane holds","the cup","her brother fills"),
("She keeps","the gift","her friend sends"),("Syd cleans","the window","Mia opens"),("I fix","the chair","Jack breaks"),
("They love","the movie","Tom picks"),("Mom sells","the vase","I make"),("Dad grows","the tree","my uncle plants"),
("The kids play","the game","their teacher teaches"),("Jack needs","the key","Jane finds"),("I hold","the bag","Mom carries"),
("She tastes","the soup","Dad makes")]
P = [("She helps","an old guy","the people bother","m"),("I know","the girl","Tom likes","f"),("Syd meets","a man","Jane knows","m"),
("Mom thanks","the boy","I help","m"),("We like","the woman","the kids know","f"),("Jack sees","a lady","Mia knows","f"),
("I call","the boy","my sister likes","m"),("He visits","the woman","his father helps","f"),("The girl hugs","the grandpa","she loves","m"),
("Tom meets","the girl","Jack knows","f"),("Dad teaches","the boy","I meet","m"),("She invites","the boy","Mia likes","m"),
("Mia thanks","the girl","Syd helps","f"),("My uncle likes","the woman","my aunt knows","f"),("Jane calls","the boy","Tom meets","m"),
("Jack helps","an old lady","Mia knows","f"),("They meet","the girl","their son likes","f"),("He likes","the girl","his mother knows","f"),
("Syd visits","the man","his uncle knows","m"),("She meets","a boy","her brother likes","m"),("We call","the girl","Jane meets","f"),
("I see","the man","Tom helps","m"),("Jane thanks","the lady","her mother knows","f"),("Tom follows","the boy","Jack knows","m"),
("The kids help","the old man","Jane knows","m"),("I know","the lady","Jack helps","f"),("She thanks","the man","her son knows","m"),
("Tom calls","the girl","his friends like","f"),("We meet","the boy","Mia knows","m"),("Syd helps","the old man","the kids know","m"),
("Jane sees","the woman","Mom calls","f"),("Jack thanks","the girl","Tom helps","f"),("Mia visits","the grandma","her father loves","f"),
("I like","the boy","Syd meets","m"),("Dad meets","the lady","I know","f")]
class E: pass
ents=[]
for p,n,c in T:
    e=E(); e.pre,e.n,e.cl,e.p,e.rp,e.pr=p,n,c,False,"which","it"; ents.append(e)
for p,n,c,g in P:
    e=E(); e.pre,e.n,e.cl,e.p,e.rp,e.pr=p,n,c,True,"whom","him" if g=="m" else "her"; ents.append(e)
for e in ents:
    e.subj=" ".join(e.pre.split()[:-1])
    e.cs=e.cl.split()[0] if " to " in e.cl else " ".join(e.cl.split()[:-1])
    e.full=f"{e.pre} {e.n} {e.rp} {e.cl}."
    e.s1=f"{e.pre} {e.n}."
    e.s2=f"{e.cl[0].upper()+e.cl[1:]} {e.n}."
    e.wrp="which" if e.p else "whom"
    e.A=f"{e.pre} {e.n} {e.wrp} {e.cl}."
    e.B=f"{e.pre} {e.n} {e.rp} {e.cl} {e.pr}."
    e.C=f"{e.pre} {e.n} {e.rp} {e.cl} {e.n}."
    e.D=f"{e.pre} {e.n} {e.wrp} {e.cl} {e.pr}."
    e.kind="사람" if e.p else "사람 외"
byfull={e.full:e for e in ents}
order=ents[:]; rng.shuffle(order); ptr=[0]
def nxt(k=1):
    out=[]
    while len(out)<k:
        e=order[ptr[0]%len(order)]; ptr[0]+=1
        if e not in out: out.append(e)
    return out if k>1 else out[0]
def reason_wrong(e,kind):
    if kind=="A": return f"{e.n}는 {e.kind} → {e.wrp}가 아니라 {e.rp}"
    if kind=="B": return f"R.P가 O 역할이라 {e.pr}를 또 쓰지 않아요 (O 생략)"
    if kind=="C": return f"R.P 문장의 O({e.n})는 생략해요"
    return f"{e.n}는 {e.kind}이라 {e.rp}, 그리고 O({e.pr})는 생략해요"
def tgt_queue(k,n):
    base=[i%k for i in range(n)]; rng.shuffle(base); return base
Q={3:tgt_queue(3,35),4:tgt_queue(4,25),5:tgt_queue(5,25)}
Q2=[0]*6+[1]*6; rng.shuffle(Q2)
def put(correct,dis,t):
    d=list(dis); rng.shuffle(d); d.insert(t,correct); return d
def blank_q(e): return f"{e.pre} {e.n} (   ) {e.cl}."
def blank_dis(e,k):
    if e.p: pool=["which","it",e.pr,"them"]
    else: pool=["whom","who","it","them"]
    return pool[:k-1]
def blank_e(e): return f"{e.full} → {e.n}는 {e.kind}, O 자리 → {e.rp}"
def blank_h(e): return "선행 n이 사람이에요" if e.p else "선행 n이 사람 외예요"
def blank_item(e,k,t):
    o=put(e.rp,blank_dis(e,k),t)
    return {"q":blank_q(e),"o":o,"a":t,"e":blank_e(e),"h":blank_h(e)}
OX=["O 맞아요","X 틀려요"]
groups={2:[],3:[],4:[],5:[],0:[]}
# 2지 ox
for i in range(13):
    e=nxt()
    if i<7:
        groups[2].append({"q":f'다음 문장은 어법상 알맞은 문장일까요? "{e.full}"',"o":OX,"a":0,"e":f"{e.full} → 맞아요 ({e.n}는 {e.kind} → {e.rp}, R.P 문장에 O가 없어요)","h":"맞는 문장일까요?"})
    else:
        kind=["A","B","B","A","C","B"][i-7]
        w=getattr(e,kind)
        groups[2].append({"q":f'다음 문장은 어법상 알맞은 문장일까요? "{w}"',"o":OX,"a":1,"e":f"{w} → 틀려요 ({reason_wrong(e,kind)})","h":"맞는 문장일까요?"})
for i in range(12):
    e=nxt(); t=Q2[i]
    groups[2].append(blank_item(e,2,t))
concept=[
("R.P O 뒤의 R.P 문장에는 O가 없어요.",0,"목적격 R.P(R.P O)는 R.P 문장에 O가 없어요 (선행 n이 O 역할)"),
("R.P O 뒤의 R.P 문장에는 S가 없어요.",1,"S가 없는 것은 주격 R.P예요. R.P O는 O가 없어요"),
("선행 n이 사람 외이면 which를 써요.",0,"사람 외 → which"),
("선행 n이 사람 외이면 whom을 써요.",1,"사람 외 → which, 사람 → whom"),
("선행 n이 사람이면 whom을 써요.",0,"사람 → whom"),
("선행 n이 사람이면 which를 써요.",1,"사람 → whom, 사람 외 → which"),
("R.P 문장은 main 문장의 선행 n을 수식해 줘요.",0,"R.P 문장이 선행 n을 수식해요"),
("R.P 문장은 선행 n이 아니라 main 문장의 V를 수식해요.",1,"R.P 문장은 선행 n을 수식해요"),
("main 문장과 R.P 문장에는 같은 n이 하나씩 있고, 그 n이 선행 n이에요.",0,"같은 n 2개 → 선행 n"),
("\"Syd needs a table which my father makes.\"에서 R.P 문장은 \"Syd needs a table\"이에요.",1,"R.P 문장은 [which my father makes]이고, Syd needs a table은 main 문장이에요"),
]
for s,a,e in concept:
    groups[2].append({"q":f'다음 설명은 맞는 설명일까요? "{s}"',"o":OX,"a":a,"e":e,"h":"맞는 문장일까요?"})
KO=[("Syd needs a table which my father makes.","Syd는 우리 아빠가 만드는 탁자가 필요해요.",["Syd는 탁자를 만드는 우리 아빠가 필요해요.","우리 아빠는 Syd가 만드는 탁자가 필요해요.","Syd는 우리 아빠가 필요한 탁자를 만들어요.","Syd의 아빠는 탁자를 만들고 싶어 해요."]),
("I like the cake which Mom bakes.","나는 엄마가 구워 주시는 케이크를 좋아해요.",["엄마는 내가 굽는 케이크를 좋아해요.","나는 케이크를 굽는 엄마를 좋아해요.","나는 엄마가 좋아하는 케이크를 구워요.","엄마는 케이크를 굽는 나를 좋아해요."]),
("She helps an old guy whom the people bother.","그녀는 사람들이 귀찮게 하는 노인을 도와줘요.",["사람들은 그녀가 귀찮게 하는 노인을 도와줘요.","그녀는 노인을 귀찮게 하는 사람들을 도와줘요.","사람들은 노인을 도와주는 그녀를 귀찮게 해요.","그녀는 사람들을 귀찮게 하는 노인을 도와줘요."]),
("I know the girl whom Tom likes.","나는 Tom이 좋아하는 여자아이를 알아요.",["나는 Tom을 좋아하는 여자아이를 알아요.","Tom은 내가 좋아하는 여자아이를 알아요.","Tom은 여자아이를 좋아하는 나를 알아요.","나는 여자아이가 좋아하는 Tom을 알아요."]),
("Mia draws a picture which her mother likes.","Mia는 엄마가 좋아하는 그림을 그려요.",["Mia의 엄마는 Mia가 좋아하는 그림을 그려요.","Mia는 그림을 좋아하는 엄마를 그려요.","Mia는 그림을 그리는 엄마를 좋아해요.","엄마는 Mia가 그린 그림을 좋아하지 않아요."]),
("We eat the pizza which Dad cooks.","우리는 아빠가 요리하신 피자를 먹어요.",["아빠는 우리가 요리한 피자를 먹어요.","우리는 피자를 요리하는 아빠를 도와요.","우리는 아빠가 먹는 피자를 요리해요.","아빠는 우리가 먹는 피자를 사요."]),
("Jack sees a lady whom Mia knows.","Jack은 Mia가 아는 여자분을 봐요.",["Jack은 Mia를 아는 여자분을 봐요.","Mia는 Jack이 아는 여자분을 봐요.","Mia는 여자분을 보는 Jack을 알아요.","Jack은 여자분이 아는 Mia를 봐요."]),
("I carry the box which Dad packs.","나는 아빠가 싸신 상자를 들고 가요.",["아빠는 내가 싼 상자를 들고 가요.","나는 상자를 싸는 아빠를 도와요.","나는 아빠가 드는 상자를 싸요.","아빠는 상자를 들고 가는 나를 도와줘요."]),
("Tom meets the girl whom Jack knows.","Tom은 Jack이 아는 여자아이를 만나요.",["Tom은 Jack을 아는 여자아이를 만나요.","Jack은 Tom이 아는 여자아이를 만나요.","Jack은 여자아이를 만나는 Tom을 알아요.","Tom은 여자아이가 아는 Jack을 만나요."]),
("Jane wears the hat which her mother makes.","Jane은 엄마가 만들어 주신 모자를 써요.",["Jane의 엄마는 Jane이 만든 모자를 써요.","Jane은 모자를 만드는 엄마를 좋아해요.","Jane은 엄마가 쓰는 모자를 만들어요.","엄마는 Jane이 쓰는 모자를 사요."])]
for s,_,_ in KO: assert s in byfull, s
Sty=[("I know","a girl","who","likes dogs"),("She has","a friend","who","plays the piano"),("We know","a man","who","drives a bus"),
("The teacher helps","the boy","who","carries the bag"),("Jane reads","a book","which","has many pictures"),("Tom has","a cat","which","eats fish"),
("Mia sees","a bird","which","eats seeds"),("I like","the dog","which","chases the ball")]
Sfull=[f"{a} {b} {c} {d}." for a,b,c,d in Sty]
def ko_item(i,k,t):
    s,c,w=KO[i]; e=byfull[s]
    return {"q":f'다음 문장의 뜻으로 알맞은 것은? "{s}"',"o":put(c,w[:k-1],t),"a":t,"e":f"{s} → {c}","h":"알맞은 것을 골라요"}
def wrong_pick(k,t,i):
    es=nxt(k); we=es[0]; kind=["A","B","C","D"][i%4]
    wsent=getattr(we,kind)
    o=put(wsent,[x.full for x in es[1:]],t)
    return {"q":"다음 중 어법상 틀린 문장은?","o":o,"a":t,"e":f"{wsent} → 틀려요 ({reason_wrong(we,kind)})","h":"틀린 문장을 하나 골라요"}
def right_pick(k,t,i):
    es=nxt(k); ce=es[0]
    kinds=["A","B","C","D"]; rot=i%4
    dis=[getattr(x,kinds[(rot+j)%4]) for j,x in enumerate(es[1:])]
    o=put(ce.full,dis,t)
    return {"q":"다음 중 어법상 알맞은 문장은?","o":o,"a":t,"e":f"{ce.full} → {ce.n}는 {ce.kind} → {ce.rp}, R.P 문장에 O가 없어요","h":"맞는 문장은 하나예요"}
def combine(k,t,i):
    e=nxt(); kinds=["A","B","C","D"]; rot=i%4
    dis=[getattr(e,kinds[(rot+j)%4]) for j in range(k-1)]
    return {"q":f"다음 두 문장을 합친 문장으로 알맞은 것은? ① {e.s1} ② {e.s2}","o":put(e.full,dis,t),"a":t,"e":f"{e.full} → R.P 문장의 O({e.n})는 빠지고 {e.rp}{'으로' if e.p else '로'} 선행 n을 수식해요","h":"알맞은 것을 골라요"}
def ante(k,t):
    e=nxt()
    dis=[e.subj,e.cs,e.rp][:k-1]
    assert len(set(dis+[e.n]))==k
    return {"q":f'다음 문장에서 선행 n은? "{e.full}"',"o":put(e.n,dis,t),"a":t,"e":f"{e.full} → main 문장과 R.P 문장에 똑같이 있는 n → {e.n}이 선행 n","h":"두 문장에 똑같이 있는 n이에요"}
def tag(k,t):
    e=nxt()
    dis=[f"{e.pre} {e.n}",f"{e.n} {e.rp}",f"{e.pre} {e.n} {e.rp}",e.rp][:k-1]
    return {"q":f'다음 문장에서 [ ]로 묶이는 R.P 문장은? "{e.full}"',"o":put(f"{e.rp} {e.cl}",dis,t),"a":t,"e":f"{e.pre} {e.n} [{e.rp} {e.cl}.] → [ ] 안이 R.P 문장 (R.P부터 끝까지)","h":"R.P부터 시작하는 문장이에요"}
def gap(t,mode):
    if mode=="O":
        e=nxt(); q=f"{e.pre} {e.n} [{e.rp} {e.cl}.]"; ans="O"; ex=f"{q} → R.P 문장에 O가 없어요 (선행 n {e.n}이 O 역할)"
    else:
        a,b,c,d=Sty[rng.randrange(len(Sty))]; q=f"{a} {b} [{c} {d}.]"; ans="S"; ex=f"{q} → R.P 문장에 S가 없어요 (S 자리, 지난 시간 주격)"
    return {"q":f"다음 문장의 [ ] 안(R.P 문장)에서 빠진 것은? {q}","o":put(ans,[x for x in ["S","V","O"] if x!=ans],t),"a":t,"e":ex,"h":"S, V, O 중 비어 있는 자리를 찾아요"}
def distinguish(k,t,mode):
    if mode=="O":
        e=nxt(); correct=e.full; dis=rng.sample(Sfull,4)
        q="다음 중 R.P 문장에서 O가 빠진 문장은?"; ex=f"{e.full} → R.P 문장에 O가 없어요 (나머지는 S가 없는 주격)"
    else:
        c=rng.choice(Sfull); correct=c; dis=[x.full for x in nxt(4)]
        q="다음 중 R.P 문장에서 S가 빠진 문장은?"; ex=f"{c} → R.P 문장에 S가 없어요 (나머지는 O가 없는 목적격)"
    return {"q":q,"o":put(correct,dis,t),"a":t,"e":ex,"h":"빠진 자리가 S인지 O인지 살펴봐요"}
q3=iter(Q[3]); q4=iter(Q[4]); q5=iter(Q[5])
# 3지
for i in range(8): groups[3].append(blank_item(nxt(),3,next(q3)))
for i in range(5): groups[3].append(ante(3,next(q3)))
for i,m in enumerate(["O","O","S","O"]): groups[3].append(gap(next(q3),m))
for i in range(5): groups[3].append(wrong_pick(3,next(q3),i))
for i in range(4): groups[3].append(right_pick(3,next(q3),i))
for i in range(4): groups[3].append(ko_item(i,3,next(q3)))
for i in range(5): groups[3].append(combine(3,next(q3),i))
# 4지
for i in range(5): groups[4].append(blank_item(nxt(),4,next(q4)))
for i in range(4): groups[4].append(wrong_pick(4,next(q4),i+1))
for i in range(4): groups[4].append(right_pick(4,next(q4),i+1))
for i in range(3): groups[4].append(combine(4,next(q4),i))
for i in range(3): groups[4].append(ko_item(4+i,4,next(q4)))
for i in range(3): groups[4].append(ante(4,next(q4)))
for i in range(3): groups[4].append(tag(4,next(q4)))
# 5지
for i in range(5): groups[5].append(blank_item(nxt(),5,next(q5)))
for i in range(4): groups[5].append(wrong_pick(5,next(q5),i+2))
for i in range(4): groups[5].append(right_pick(5,next(q5),i+2))
for i in range(3): groups[5].append(combine(5,next(q5),i))
for i in range(3): groups[5].append(ko_item(7+i,5,next(q5)))
for i in range(3): groups[5].append(tag(5,next(q5)))
for i,m in enumerate(["O","S","O"]): groups[5].append(distinguish(5,next(q5),m))
# 서술형
W=groups[0]
def wi(q,ans,e): W.append({"q":q,"w":1,"o":[],"a":0,"ans":ans,"e":e})
for i,kind in enumerate(["B","B","B","B","B","A","A","A"]):
    e=nxt(); w=getattr(e,kind)
    wi(f"{w} (틀린 곳을 고쳐 쓰세요)",[e.full],reason_wrong(e,kind))
for i in range(8):
    e=nxt()
    wi(f"(다음 두 문장을 {e.rp}{'을' if e.p else '를'} 써서 한 문장으로 합쳐 쓰세요) ① {e.s1} ② {e.s2}",[e.full],f"{e.full} → R.P 문장의 O({e.n})는 생략하고 {e.rp}{'으로' if e.p else '로'} 이어요")
for i in range(4):
    e=nxt(); ws=(e.rp+" "+e.cl).split(); rng.shuffle(ws)
    if " ".join(ws)==e.rp+" "+e.cl: ws.reverse()
    wi(f"{e.pre} {e.n} [ ({' / '.join(ws)}) ]. (괄호 안 단어를 배열해 전체 문장을 쓰세요)",[e.full],f"{e.full} → [R.P + S + v] 순서, O는 생략")
for i in range(3):
    e=nxt()
    wi(f"{blank_q(e)} (which / whom 중 알맞은 것을 쓰세요)",[e.rp],blank_e(e))
for i in range(2):
    e=nxt()
    ans=[e.n]+([e.n.split(" ",1)[1]] if e.n.split()[0] in ("a","an","the") else [])
    ans=list(dict.fromkeys(ans))
    wi(f'다음 문장에서 선행 n을 쓰세요. "{e.full}"',ans,f"{e.full} → 두 문장에 똑같이 있는 n은 {e.n}")
items=[]
for k in (2,3,4,5,0):
    g=groups[k]; rng.shuffle(g); items+=g
assert len(items)==145,len(items)
json.dump({"items":items},open("/home/claude/work/n16e/out/base_e6a_rpo.json","w"),ensure_ascii=False,indent=1)
print(len(items),ptr[0])
