import json, random
R=random.Random(16)
raw="""My vision|is|travel|travels|traveled|traveling|to Japan|내 비전은 일본을 여행하는 것이다.
Her hobby|is|play|plays|played|playing|the piano|그녀의 취미는 피아노를 치는 것이다.
Syd's idea|was|study|studies|studied|studying|English very hard|시드의 생각은 영어를 아주 열심히 공부하는 것이었다.
Jack's way|was|climb|climbs|climbed|climbing|a big tree|잭의 방법은 큰 나무에 오르는 것이었다.
My dream|is|be|are|was|being|a teacher|내 꿈은 선생님이 되는 것이다.
His plan|is|visit|visits|visited|visiting|his uncle|그의 계획은 삼촌을 방문하는 것이다.
Tom's habit|is|get|gets|got|getting|up early|톰의 습관은 일찍 일어나는 것이다.
Our plan|is|meet|meets|met|meeting|at the park|우리의 계획은 공원에서 만나는 것이다.
Jane's hobby|is|draw|draws|drew|drawing|pictures|제인의 취미는 그림을 그리는 것이다.
Mia's dream|is|be|are|was|being|a singer|미아의 꿈은 가수가 되는 것이다.
My plan|is|watch|watches|watched|watching|a movie tonight|내 계획은 오늘 밤 영화를 보는 것이다.
His idea|is|make|makes|made|making|a cake|그의 생각은 케이크를 만드는 것이다.
Her opinion|is|go|goes|went|going|home early|그녀의 의견은 집에 일찍 가는 것이다.
Tom's schedule|is|visit|visits|visited|visiting|the library on Friday|톰의 일정은 금요일에 도서관을 방문하는 것이다.
Jack's hobby|is|take|takes|took|taking|pictures|잭의 취미는 사진을 찍는 것이다.
Mia's habit|is|drink|drinks|drank|drinking|water every morning|미아의 습관은 매일 아침 물을 마시는 것이다.
Our vision|is|help|helps|helped|helping|many people|우리의 비전은 많은 사람들을 돕는 것이다.
His way|was|ask|asks|asked|asking|his friends|그의 방법은 친구들에게 묻는 것이었다.
Jane's plan|was|buy|buys|bought|buying|a new bag|제인의 계획은 새 가방을 사는 것이었다.
My hobby|is|collect|collects|collected|collecting|stamps|내 취미는 우표를 모으는 것이다.
Syd's dream|was|be|are|was|being|a pilot|시드의 꿈은 조종사가 되는 것이었다.
Their idea|is|clean|cleans|cleaned|cleaning|the room|그들의 생각은 방을 청소하는 것이다.
Her habit|was|walk|walks|walked|walking|to school|그녀의 습관은 학교에 걸어가는 것이었다.
Our schedule|is|have|has|had|having|lunch at noon|우리의 일정은 정오에 점심을 먹는 것이다.
Mia's way|was|use|uses|used|using|easy words|미아의 방법은 쉬운 단어를 사용하는 것이었다.
His dream|is|run|runs|ran|running|fast|그의 꿈은 빨리 달리는 것이다.
Jack's plan|is|swim|swims|swam|swimming|in the sea|잭의 계획은 바다에서 수영하는 것이다.
My idea|was|sing|sings|sang|singing|a song|내 생각은 노래를 부르는 것이었다.
Tom's hobby|is|cook|cooks|cooked|cooking|pasta|톰의 취미는 파스타를 요리하는 것이다.
Jane's vision|is|teach|teaches|taught|teaching|English to kids|제인의 비전은 아이들에게 영어를 가르치는 것이다.
My habit|is|wash|washes|washed|washing|my hands|내 습관은 손을 씻는 것이다.
Mia's idea|was|open|opens|opened|opening|the window|미아의 생각은 창문을 여는 것이었다.
My dream|is|fly|flies|flew|flying|a plane|내 꿈은 비행기를 조종하는 것이다.
Her plan|is|call|calls|called|calling|Syd tonight|그녀의 계획은 오늘 밤 시드에게 전화하는 것이다.
Tom's idea|was|bring|brings|brought|bringing|some food|톰의 생각은 음식을 가져오는 것이었다.
Jack's dream|is|win|wins|won|winning|the game|잭의 꿈은 경기에서 이기는 것이다.
Mia's hobby|is|paint|paints|painted|painting|flowers|미아의 취미는 꽃을 그리는 것이다.
Our way|is|speak|speaks|spoke|speaking|English every day|우리의 방법은 매일 영어로 말하는 것이다.
My habit|was|write|writes|wrote|writing|a diary|내 습관은 일기를 쓰는 것이었다.
Syd's plan|is|join|joins|joined|joining|the club|시드의 계획은 동아리에 가입하는 것이다.
His vision|is|build|builds|built|building|a big school|그의 비전은 큰 학교를 짓는 것이다.
Jane's idea|is|send|sends|sent|sending|a card|제인의 생각은 카드를 보내는 것이다.
Tom's dream|was|see|sees|saw|seeing|the sea|톰의 꿈은 바다를 보는 것이었다.
Her schedule|is|finish|finishes|finished|finishing|homework by five|그녀의 일정은 5시까지 숙제를 끝내는 것이다.
Jack's habit|is|eat|eats|ate|eating|breakfast|잭의 습관은 아침을 먹는 것이다.
Mia's plan|was|move|moves|moved|moving|to a new house|미아의 계획은 새 집으로 이사하는 것이었다.
My way|is|learn|learns|learned|learning|new words every day|내 방법은 매일 새 단어를 배우는 것이다.
Their hobby|is|dance|dances|danced|dancing|together|그들의 취미는 함께 춤추는 것이다.
Our dream|is|be|are|was|being|happy|우리의 꿈은 행복해지는 것이다.
His hobby|is|ride|rides|rode|riding|a bike|그의 취미는 자전거를 타는 것이다.
My dream|is|write|writes|wrote|writing|a book|내 꿈은 책을 쓰는 것이다.
Syd's hobby|is|walk|walks|walked|walking|in the park|시드의 취미는 공원에서 걷는 것이다.
Her way|is|smile|smiles|smiled|smiling|at people|그녀의 방법은 사람들에게 미소 짓는 것이다.
Tom's plan|is|wake|wakes|woke|waking|up at six|톰의 계획은 6시에 일어나는 것이다.
Jack's idea|was|play|plays|played|playing|soccer together|잭의 생각은 함께 축구를 하는 것이었다.
Our habit|is|say|says|said|saying|hello first|우리의 습관은 먼저 인사하는 것이다.
Mia's vision|is|make|makes|made|making|a clean town|미아의 비전은 깨끗한 마을을 만드는 것이다.
Jane's habit|is|brush|brushes|brushed|brushing|her teeth after lunch|제인의 습관은 점심 후에 이를 닦는 것이다.
His schedule|is|leave|leaves|left|leaving|home at eight|그의 일정은 8시에 집을 나서는 것이다.
Their plan|was|visit|visits|visited|visiting|Busan by train|그들의 계획은 기차로 부산에 가는 것이었다."""
B=[]
for l in raw.split("\n"):
    s,be,v,v3,pa,ing,rest,ko=l.split("|")
    B.append(dict(s=s,be=be,v=v,v3=v3,pa=pa,ing=ing,rest=rest,ko=ko))
N=len(B)
def sent(i): b=B[i%N]; return f"{b['s']} {b['be']} to {b['v']} {b['rest']}."
def tp(i): b=B[i%N]; return f"to {b['v']} {b['rest']}"
def wrong(i,k):
    b=B[i%N]; s,be,v=b['s'],b['be'],b['v']
    if k==0: return f"{s} {be} {v} {b['rest']}."
    if k==1: return f"{s} {be} to {b['v3']} {b['rest']}."
    if k==2: return f"{s} {be} to {b['pa']} {b['rest']}."
    return f"{s} {'are' if be=='is' else 'were'} to {v} {b['rest']}."
_c=[14]
def nid():
    _c[0]+=1; return _c[0]%N
H1="알맞은 것을 골라요";H2="맞는 문장은 하나예요";H3="틀린 문장을 하나 골라요";H4="맞는 문장일까요?"
def build(group_n, specs):
    # specs: list of callables(pos)->item; positions balanced
    n=len(specs); k=group_n
    pos=[i%k for i in range(n)]; R.shuffle(pos)
    return [f(p) for f,p in zip(specs,pos)]
def mc(q,c,ws,e,h,p):
    o=list(ws); o.insert(p,c); return dict(q=q,o=o,a=p,e=e,h=h)

def blank(i,n,rot=0):
    b=B[i%N]
    ws=[b['v'],b['v3'],b['pa'],b['ing']]
    if n==3: ws=[ws[(rot)%3],ws[(rot+1)%3]]
    else: ws=ws[:n-1]
    ws=[w for w in ws]
    q=f"{b['s']} {b['be']} (   ) {b['rest']}."
    return lambda p: mc(q,f"to {b['v']}",ws,f"{sent(i)} → {tp(i).split(' ')[0]} {b['v']}",H1,p)
def pick(i,n):
    ws=[wrong((i+9*(j+1))%N,(i+j)%4) for j in range(n-1)]
    return lambda p: mc("다음 중 어법상 알맞은 문장은?",sent(i),ws,f"{sent(i)} → to {B[i%N]['v']}",H2,p)
def wpick(i,n):
    k=i%3; w=wrong(i,k)
    rs=[sent((i+7*(j+1))%N) for j in range(n-1)]
    return lambda p: mc("다음 중 어법상 틀린 문장은?",w,rs,f"{w} → 틀려요. {sent(i)} → to {B[i%N]['v']}",H3,p)
def mean(i,n):
    ws=[B[(i+5*(j+1))%N]['ko'] for j in range(n-1)]
    return lambda p: mc(f"\"{sent(i)}\"의 뜻으로 알맞은 것은?",B[i%N]['ko'],ws,f"{sent(i)} → {B[i%N]['ko']}",H1,p)
def write(i,n):
    ws=[wrong(i,0),wrong(i,1),wrong(i,2),wrong(i,3)][:n-1]
    return lambda p: mc(f"\"{B[i%N]['ko']}\"를 영어로 바르게 쓴 것은?",sent(i),ws,f"{sent(i)} → {B[i%N]['ko']}",H1,p)
def tag(i,role,n):
    b=B[i%N]; S=b['s']; be=b['be']; C=tp(i); rest=b['rest']
    if role=='S': c,ws,rn,e=S,[be,C,rest,"to"],"S(추상 n)",f"{sent(i)} → S는 {S}"
    if role=='V': c,ws,rn,e=be,[S,C,rest,"to"],"be V",f"{sent(i)} → be V는 {be}"
    if role=='C': c,ws,rn,e=C,[S,be,rest,"to"],"C(n) 자리에 온 to+v",f"{sent(i)} → C(n)는 {C}"
    ws=ws[:n-1]
    return lambda p: mc(f"\"{sent(i)}\"에서 {rn}는?",c,ws,e,H1,p)
CON=["bag","desk","pencil","cup","shoe","chair","apple","dog","book","door"]
def nounfill(absn,rest_sent,n,off):
    ws=[CON[(off+j*3)%len(CON)] for j in range(n-1)]
    q=rest_sent.replace("___","(   )")
    return lambda p: mc(q,absn,ws,f"{rest_sent.replace('___',absn)} → {absn}은 추상 n",H1,p)

# ---------- 2지 ----------
two=[]
ox=[(1,1),(2,1),(3,1),(5,1),(8,1),(16,1)]  # true sentences by bank idx-1
def OX(s,ok,e): return dict(q=f"다음 문장은 어법상 알맞은 문장일까요? \"{s}\"",o=["O 맞아요","X 틀려요"],a=0 if ok else 1,e=e,h=H4)
oxs=[
 OX("My vision is to travel to Japan.",1,"My vision is to travel to Japan. → to travel"),
 OX("Her hobby is play the piano.",0,"Her hobby is play the piano. → 틀려요. Her hobby is to play the piano. → to play"),
 OX("Syd's idea was to study English very hard.",1,"Syd's idea was to study English very hard. → to study"),
 OX("My dream is be a doctor.",0,"My dream is be a doctor. → 틀려요. My dream is to be a doctor. → to be"),
 OX("Jane's hobby is to draws pictures.",0,"Jane's hobby is to draws pictures. → 틀려요. Jane's hobby is to draw pictures. → to draw"),
 OX("My dream is to be a teacher.",1,"My dream is to be a teacher. → to be"),
 OX("His vision is to helps people.",0,"His vision is to helps people. → 틀려요. His vision is to help people. → to help"),
 OX("Tom's habit is to get up early.",1,"Tom's habit is to get up early. → to get"),
 OX("Tom's plan is to went to the zoo.",0,"Tom's plan is to went to the zoo. → 틀려요. Tom's plan is to go to the zoo. → to go"),
 OX("Our plan is to meet at the park.",1,"Our plan is to meet at the park. → to meet"),
 OX("Jack's way was climb a big tree.",0,"Jack's way was climb a big tree. → 틀려요. Jack's way was to climb a big tree. → to climb"),
 OX("Mia's habit is to drink water every morning.",1,"Mia's habit is to drink water every morning. → to drink"),
 OX("My plan is to watched a movie tonight.",0,"My plan is to watched a movie tonight. → 틀려요. My plan is to watch a movie tonight. → to watch"),
]
# blanks 14 (own)
bl=[("My dream is (   ) a singer.","to be","being"),("Her hobby is (   ) pictures.","to draw","draws"),
("Jack's way was (   ) a big tree.","to climb","climbed"),("His plan is (   ) his uncle.","to visit","visiting"),
("Our idea is (   ) a cake.","to make","makes"),("My vision is (   ) the world.","to help","helped"),
("Tom's habit is (   ) water every morning.","to drink","drinking"),("Mia's schedule is (   ) the library on Friday.","to visit","visits"),
("My plan is (   ) a movie tonight.","to watch","watching"),("My dream (   ) to be a teacher.","is","are"),
("Syd's idea (   ) to study English very hard.","was","were"),("Her hobby is to (   ) the piano.","play","plays"),
("His habit is to (   ) up early.","get","got"),("Jane's dream is to (   ) a nurse.","be","being")]
blq=[]
for j,(q,c,w) in enumerate(bl):
    p=j%2
    o=[w]; o.insert(p,c)
    full=q.replace("(   )",c)
    blq.append(dict(q=q,o=o,a=p,e=f"{full} → {c}",h=H1))
con=[
 ("dream, hobby, plan은 모두 설명이 필요한 추상 / 관념 n에 속하는 낱말일까요?",1,"dream, hobby, plan → 추상 / 관념 n이에요."),
 ("table(탁자)은 dream처럼 설명이 필요한 추상 / 관념 n일까요?",0,"table은 눈에 보이는 물건이라 추상 n이 아니에요."),
 ("\"My dream is to be a pilot.\"에서 to be a pilot은 C(n) 자리에 온 to+v일까요?",1,"My dream is to be a pilot. → C(n) 자리의 to+v"),
 ("\"Her hobby is to play the piano.\"에서 S는 to play the piano일까요?",0,"S는 Her hobby, to play the piano는 C(n)예요."),
 ("\"My plan is to go camping.\"은 \"내 계획은 캠핑을 가는 것이다.\"라고 해석할까요?",1,"S be V to+v → ~은 ~하는 것이다"),
 ("\"Syd wants to help her.\"에서 to help her는 C(n) 자리일까요?",0,"wants 뒤의 to help her는 O 자리예요. C(n) 자리가 아니에요."),
 ("habit 같은 추상 n 뒤에는 그 뜻을 설명하는 to+v가 올 수 있을까요?",1,"His habit is to get up early. → to get up early가 habit을 설명해요."),
 ("\"Her habit is to read books.\"는 \"그녀의 습관은 책을 읽었다.\"라고 해석할까요?",0,"Her habit is to read books. → 그녀의 습관은 책을 읽는 것이다."),
]
conq=[dict(q=q,o=["O 맞아요","X 틀려요"],a=0 if t else 1,e=e,h=H4) for q,t,e in con]
two=oxs+blq+conq
# interleave: shuffle order deterministic
R.shuffle(two)

# ---------- 3지 ----------
specs3=[]
for _ in range(12): specs3.append(blank(nid(),3,_))
for _ in range(5): specs3.append(pick(nid(),3))
for _ in range(2): specs3.append(wpick(nid(),3))
for _ in range(5): specs3.append(mean(nid(),3))
for _ in range(4): specs3.append(write(nid(),3))
for r in "SVC": specs3.append(tag(nid(),r,3))
specs3+= [
 lambda p: mc("다음 중 추상 / 관념 n은?","dream",["table","pencil"],"dream은 눈에 보이지 않는 추상 / 관념 n",H1,p),
 lambda p: mc("S + be V + to+v 에서 to+v가 C(n) 자리에 올 때 알맞은 해석은?","~하는 것이다",["~했다","~하고 있다"],"My plan is to swim. → 내 계획은 수영하는 것이다.",H1,p),
 lambda p: mc("S + be V + to+v 에서 to 뒤에 오는 동사의 모양은?","동사원형",["동사 + s","동사 + ed"],"to 뒤에는 동사원형: to play, to be",H1,p),
 lambda p: mc("다음 중 to+v가 C 자리에 쓰인 문장은?","His plan is to help her.",["Syd wants to help her.","Tom needs to rest."],"His plan is to help her. → to help her가 C(n) 자리 (나머지는 O 자리)",H1,p),
]
three=build(3,specs3)
# ---------- 4지 ----------
specs4=[]
for _ in range(5): specs4.append(blank(nid(),4))
for _ in range(3): specs4.append(pick(nid(),4))
for _ in range(3): specs4.append(wpick(nid(),4))
for _ in range(3): specs4.append(mean(nid(),4))
for _ in range(3): specs4.append(write(nid(),4))
for r in "SVC": specs4.append(tag(nid(),r,4))
specs4+=[
 lambda p: mc("다음 중 추상 / 관념 n이 아닌 것은?","apple",["vision","hobby","habit"],"apple(사과)은 눈에 보이는 물건이라 추상 n이 아니에요.",H1,p),
 lambda p: mc("\"My dream is to be a pilot.\"에서 to be a pilot의 역할은?","C(n)",["S","be V","O"],"My dream = to be a pilot → C(n) 자리",H1,p),
 lambda p: mc("\"Her hobby is to play the piano.\"에서 Her hobby와 to play the piano의 관계는?","서로 같은 것이다 (S = C)",["서로 반대이다","서로 관계가 없다","to play the piano가 S이다"],"Her hobby = to play the piano → 취미 = 피아노를 치는 것",H1,p),
 lambda p: mc("다음 중 to+v가 O 자리에 쓰인 문장은?","Jane hopes to visit Japan.",["My dream is to be a pilot.","Our plan is to meet at the park.","Mia's habit is to drink water every morning."],"Jane hopes to visit Japan. → hopes 뒤 to visit Japan은 O 자리 (나머지는 C 자리)",H1,p),
 nounfill("hobby","Her ___ is to play the piano.",4,1),
]
four=build(4,specs4)
# ---------- 5지 ----------
specs5=[]
for _ in range(6): specs5.append(blank(nid(),5))
for _ in range(3): specs5.append(pick(nid(),5))
for _ in range(2): specs5.append(wpick(nid(),5))
for _ in range(3): specs5.append(mean(nid(),5))
for _ in range(3): specs5.append(write(nid(),5))
for r in "SVC": specs5.append(tag(nid(),r,5))
specs5+=[
 nounfill("plan","Our ___ is to meet at the park.",5,0),
 nounfill("habit","Tom's ___ is to get up early.",5,2),
 lambda p: mc("다음 중 추상 / 관념 n이 아닌 것은?","shoe",["dream","news","opinion","schedule"],"shoe(신발)는 눈에 보이는 물건이라 추상 n이 아니에요.",H1,p),
 lambda p: mc("S + be V + C(n)에서 C(n) 자리에 올 수 있는 to+v의 모양은?","to + 동사원형",["to + 동사 + s","to + 동사 + ed","동사 + ed","동사 + s"],"to 뒤에는 항상 동사원형: to play, to be",H1,p),
 lambda p: mc("\"His plan is to help her.\"에서 to help her는 어느 자리일까요?","C(n) 자리",["S 자리","be V 자리","O 자리","없어도 되는 자리"],"His plan = to help her → C(n) 자리 (want to ~의 O 자리와 달라요)",H1,p),
]
five=build(5,specs5)
# ---------- 서술형 ----------
wr=[]
def W(q,ans,e): wr.append(dict(q=q,w=1,o=[],a=0,ans=ans,e=e))
for _ in range(10):
    i=nid(); k=_%3; s=wrong(i,k if k<3 else 0)
    W(s,[sent(i)],f"{sent(i)} → to {B[i%N]['v']}")
for _ in range(8):
    i=nid(); b=B[i%N]
    parts=[b['s'],b['be'],"to",b['v']]+b['rest'].split(" ")
    sh=parts[:]
    while sh==parts: R.shuffle(sh)
    W("다음 단어를 알맞게 배열하여 문장을 쓰세요. ("+" / ".join(sh)+")",[sent(i),sent(i)[:-1]],f"{sent(i)} → {b['ko']}")
for _ in range(7):
    i=nid(); b=B[i%N]
    W(f"우리말에 맞게 문장을 쓰세요. ({b['ko']}) ["+b['s']+", "+b['be']+", to "+b['v']+", "+b['rest']+"]",[sent(i),sent(i)[:-1]],f"{sent(i)} → {b['ko']}")
items=two+three+four+five+wr
json.dump({"items":items},open("/home/claude/work/n16e/out/base_e6b_B.json","w"),ensure_ascii=False,indent=1)
print(len(items),len(two),len(three),len(four),len(five),len(wr))
