import json
def sc(h=None,lines=None,ex=None,table=None,post=None,quiz=None,hold=None):
    d={}
    if h:d['h']=h
    if lines:d['lines']=lines
    if ex:d['ex']=ex
    if table:d['table']=table
    if post:d['post']=post
    if quiz:d['quiz']=quiz
    if hold:d['hold']=hold
    return d
def Q(q,tr,opts,a,note): return {'quiz':{'q':q,'tr':tr,'opts':opts,'a':a,'note':note}}
def E(s,tr,**k): return dict(s=s,tr=tr,**k)
V=[]
def add(key,cls,date,kind,title,block,scenes,bgm):
    for s_ in scenes:
        e_=s_.get('ex')
        if e_:
            for x_ in (e_ if isinstance(e_,list) else [e_]): x_['arrow']=True
    json.dump(dict(cls=cls,date=date,kind=kind,title=title,block=block,bgm=bgm,scenes=scenes),open(f's/{key}.json','w'),ensure_ascii=False,indent=1)

# ---------- 중1 B반 11/12 (3블록 7회차)
add('m1b_c1','중1 B반','2026-11-12','보어','C 역할','3블록 7회차',[
 sc('① 문장의 모양',['@S + be @v + @C','!S = C  (같은 대상)'],ex=E('Syd^S_S is^be_V a+student^n.','Syd는 학생이다.')),
 sc('② C 자리에 오는 것',['C ⇒ @n (이름 / 직업 / 수 관련 표현)','C ⇒ @a (감정 / 상태 / 상황)','^be v는 "~이다"라는 뜻이 없어도 S = C 로 연결해요'],),
 sc('③ C = @n',['직업·이름이 C에 와요'],ex=[E('Syd^S_S is^be_V a+doctor^n.','Syd는 의사이다.  (Syd = a doctor)'),E('Syd^S_S is^be_V a+student^n.','Syd는 학생이다.  (Syd = a student)')]),
 sc('④ C = @a',['상태·감정이 C에 와요'],ex=[E('Jane^S_S is^be_V smart^a.','Jane은 똑똑하다.'),E('Jane^S_S is^be_V ugly^a.','Jane은 못생겼다.')]),
 Q('Jane is ____.','(Jane은 똑똑하다.)',['a student','smart','study'],1,'상태를 말하는 C 자리 → a (smart)'),
 sc('핵심 정리',['S + be v + C','C = n (직업·이름) / a (상태·감정)','!S = C 같은 대상'],hold=2)],4)
add('m1b_c2','중1 B반','2026-11-12','to부정사','To+v - C 위치','3블록 7회차',[
 sc('① C 위치의 to + v',['@S + be @v + to + v','S = to + v  (C = @n)'],ex=E('My+hobby^S_S is^be_V to+play+the+piano^n.','내 취미는 피아노를 치는 것이다.')),
 sc('② S는 어떤 명사?',['!추상 / 관념 n (설명이 필요한 n)','~vision, dream, plan, idea, opinion, hobby, habit, way, thing …']),
 sc('③ 예문 1',None,ex=[E('Her+idea^S_S is^be_V to+buy+a+new+phone.','그녀의 생각은 새 휴대폰을 사는 것이다.',size=40),E('His+habit^S_S is^be_V to+bite+fingernails.','그의 습관은 손톱을 물어뜯는 것이다.',size=40)]),
 sc('④ 예문 2 (과거)',None,ex=[E("Syd's+opinion^S_S was^be_V to+bake+some+bread.",'Syd의 의견은 빵을 조금 굽는 것이었다.',size=38),E("Jack's+vision^S_S was^be_V to+travel+around+the+world.",'Jack의 비전은 세계 일주를 하는 것이었다.',size=38)]),
 Q('My hobby is ____ the piano.','(내 취미는 피아노를 치는 것이다.)',['play','to play','played'],1,'be v 뒤 C 자리 → to + v'),
 sc('핵심 정리',['S + be v + to + v','S = 추상 / 관념 n (plan, idea, hobby …)','!S = to + v'],hold=2)],7)

# ---------- 중2 11/12 (3블록 6회차)
add('m2_it','중2','2026-11-12','to부정사','It … to + v 구문','3블록 6회차',[
 sc('① 원래 문장',['To + v ( n ) + be v + C ( a )','To + v가 S ( n ) 자리에 있어요'],ex=E('To+fix+my+house^S_S is^be_V easy^a.','내 집을 고치는 것은 쉽다.')),
 sc('② 뒤로 이동!',['!S ( n ) = To + v ⇒ 뒤로 이동','It + be v + C ( a ) + to + v ( n )','가S = It / 진짜 S = to + v 부분'],ex=E('It^S_S is^be_V easy^a to+fix+my+house.','내 집을 고치는 것은 쉽다.')),
 sc('③ 핵심 규칙',['n(대상)이 존재하지 않음 ⇒ It','^It은 해석하지 않아요 (가짜 주어)']),
 sc('④ 예문 2',None,ex=[E('To+study+history^S_S is^be_V necessary^a.','역사를 공부하는 것은 필요하다.',size=40),E('It^S_S is^be_V necessary^a to+study+history.','역사를 공부하는 것은 필요하다.',size=40)]),
 Q('____ is necessary to study history.','(역사를 공부하는 것은 필요하다.)',['It','This','They'],0,'가주어 It + C + to + v (진짜 S)'),
 sc('핵심 정리',['To + v + be v + C','= It + be v + C + to + v','!It = 가S / to + v = 진짜 S'],hold=2)],11)
add('m2_one','중2','2026-11-12','수일치','One of 명사 구문','3블록 6회차',[
 sc('① 형태',['one + of + [ the + n s / 소유격 + n s / P . n (us, them) ] + v s','!진짜 S = one  ⇒ 수일치: 단수 v']),
 sc('② 예문 1',['one ⇒ 진짜 S ( n )'],ex=E('One^S_S of+my+friends is^V_V ugly.','내 친구들 중 한 명은 못생겼다.')),
 sc('③ 예문 2 (대명사)',['of 뒤 (P + n) = ad 의미 (꾸며 줌)'],ex=E('One^S_S of+them was^V_V not+kind.','그들 중 한 명은 친절하지 않았다.')),
 Q('One of my friends ____ ugly.','(내 친구들 중 한 명은 못생겼다.)',['are','is','be'],1,'진짜 S = one (단수) → is'),
 sc('핵심 정리',['One of + 복수 명사 → 진짜 S는 one','수일치 : 단수 v (is / was / v-s)','^of 뒤 복수 명사에 속지 않기!'],hold=2)],14)

# ---------- 중1 C반 11/13 (1블록 2회차)
add('m1c_sa','중1 C반','2026-11-13','명사와 동사 수일치','n / v 수일치','1블록 2회차',[
 sc('① n은 어디에 쓰일까?',['!n는 ( S / O / C ) 에 사용']),
 sc('② n이 단수일 때',['a / an + n ⇒ 1개 / 1명','the + n ⇒ 1개 / 1명 / 셀 수 없는 n','n ⇒ 셀 수 없는 n'],ex=E('a+person  /  the+person  /  the+water','한 사람 / 그 사람 / 그 물',size=36)),
 sc('③ n이 복수일 때',['수량표현 (2 이상) + n s ⇒ 2개 이상','The + n s ⇒ 2개 이상 (수량은 모름)'],ex=E('20+apples  /  The+apples','사과 20개 / 그 사과들',size=36)),
 sc('④ n과 v의 수일치',['!n 단수 ⇒ S ( n ) + v s','!n 복수 ⇒ S ( n s ) + v','⇒ n과 v의 수일치는 반대 관계'],ex=[E('Syd^S_S eats^V_V pizza.','Syd는 피자를 먹는다.',size=40),E('The+kids^S_S eat^V_V pizza.','그 아이들은 피자를 먹는다.',size=40)]),
 Q('The dogs ____ her.','(그 개들은 그녀를 문다.)',['bites','bite','biting'],1,'dogs (복수) → v 그대로 (bite)'),
 sc('핵심 정리',['n 단수 → v s','n s 복수 → v','n ↔ v : 반대로!'],hold=2)],2)
add('m1c_qty','중1 C반','2026-11-13','명사와 동사 수일치','수량표현 (a)','1블록 2회차',[
 sc('① 많은',['many + n s (셀 수 있는 n)','much + n ✗ (셀 수 없는 n)','a lot of / lots of + n s 또는 n ✗'],ex=E('She^S_S has^V_V many+friends.','그녀는 친구가 많다.',size=40)),
 sc('② 약간 있는 / 거의 없는',['a few + n s (셀 수 있는 n) ⇒ 약간 있는','few + n s ⇒ 거의 없는','a little + n ✗ (셀 수 없는 n) ⇒ 약간 있는','little + n ✗ ⇒ 거의 없는'],ex=E('She^S_S has^V_V a+little+money.','그녀는 돈이 조금 있다.',size=40)),
 sc('③ 한눈에 비교',table={'head':['셀 수 있는 n s','셀 수 없는 n ✗'],'rows':[['many','much'],['a few / few','a little / little'],['a lot of','a lot of']]}),
 sc('④ 주의',['!A little + n (셀 수 있는 n) ⇒ 작은 + n','a little boy ⇒ 작은 소년 (조금 있는 ✗)'],ex=E('He^S_S is^V_V a+little+boy.','그는 작은 소년이다.',size=40)),
 Q('She has ____ friends.','(그녀는 친구가 많다.)',['much','many','a little'],1,'friends (셀 수 있는 복수) → many'),
 sc('핵심 정리',['많은: many (셀 수 있는) / much (셀 수 없는)','약간: a few / a little','거의 없는: few / little'],hold=2)],9)
add('m1c_tov','중1 C반','2026-11-13','to부정사','to + v의 기초','1블록 2회차',[
 sc('① to + v 만들기',['v ⇒ to + v  (동작)','!v의 의미는 남아 있고, 품사는 변해요','to + v는 v가 아니에요!']),
 sc('② 세 가지 용법',['to + v ⇒ ( n / a / ad ) 용법','^n (명사) / a (형용사) / ad (부사)']),
 sc('③ 예문 (v → to + v)',['먼저 보통 문장 (v)'],ex=E('Syd^S_S eats^V_V pizza.','Syd는 피자를 먹는다.')),
 sc('④ to + v로 바꾸면',['to eat pizza ⇒ n 역할 (S 자리)'],ex=E('To+eat+pizza^S_S is^be_V good^a.','피자를 먹는 것은 좋다.')),
 Q('To eat pizza ____ good.','(피자를 먹는 것은 좋다.)',['are','is','eat'],1,'to + v가 S → 단수 취급, is'),
 sc('핵심 정리',['v ⇒ to + v','품사가 변해요: n / a / ad','!to + v는 v가 아니다'],hold=2)],16)

# ---------- 중1 A반 11/13 (2블록 8회차)
add('m1a_o','중1 A반','2026-11-13','to부정사','to + v (n) - O 자리','2블록 8회차',[
 sc('① O 자리 규칙',['O 자리 ⇒ S + ★ v + to + v','!v ≠ to + v (O 자리)']),
 sc('② to + v만 받는 v',['want, hope, wish, plan, expect, ask, decide, need, order, force, promise …','!v 종류 암기 ★']),
 sc('③ 예문',['v-ing는 안 돼요 ⇒ jumping ✗'],ex=[E('Syd^S_S hopes^V_V to+jump+high.','Syd는 높이 뛰기를 바란다.',size=40),E('They^S_S planned^V_V to+meet+a+pretty+girl.','그들은 예쁜 소녀를 만날 계획이었다.',size=40)]),
 sc('④ 둘 다 가능한 v',['to + v / v-ing (둘 다)','love, like, hate, start, begin, continue'],ex=E('I^S_S love^V_V to+ride / riding a+bike.','나는 자전거 타는 것을 아주 좋아한다.',size=38)),
 Q('They planned ____ a pretty girl.','(그들은 예쁜 소녀를 만날 계획이었다.)',['meeting','to meet','meet'],1,'plan은 to + v만 받는 v'),
 sc('핵심 정리',['to + v만: want · hope · wish · plan · decide …','둘 다: love · like · hate · start · begin','!v 종류 암기'],hold=2)],5)
add('m1a_c','중1 A반','2026-11-13','to부정사','to + v (n) - C 자리','2블록 8회차',[
 sc('① C 자리',['C 자리 ⇒ S + be v + to + v','S ( 추상 / 관념 n ) = C ( n )']),
 sc('② 어떤 n이 S?',['vision, dream, idea, schedule, plan, opinion, news, habit, hobby, way, thing …','!설명을 해 주는 n']),
 sc('③ 예문 1',None,ex=[E('My+vision^S_S is^be_V to+become+a+lawyer.','나의 비전은 변호사가 되는 것이다.',size=40),E("Syd's+plan^S_S is^be_V to+travel+to+Japan.",'Syd의 계획은 일본으로 여행을 가는 것이다.',size=40)]),
 sc('④ 예문 2 (과거)',None,ex=[E('Her+hobby^S_S was^be_V to+watch+a+movie.','그녀의 취미는 영화를 보는 것이었다.',size=40),E("Jack's+idea^S_S was^be_V to+clean+the+truck+first.",'Jack의 생각은 트럭을 먼저 청소하는 것이었다.',size=38)]),
 Q('My vision is ____ a lawyer.','(나의 비전은 변호사가 되는 것이다.)',['become','to become','becoming'],1,'be v 뒤 C 자리 → to + v'),
 sc('핵심 정리',['S + be v + to + v','S = 추상 / 관념 n','!S = to + v'],hold=2)],12)
add('m1a_cb','중1 A반','2026-11-13','보어','C - 보어','2블록 8회차',[
 sc('① 보어(C)의 모양',['@S + be @v + C ( n / a )','!S = C (같은 대상)']),
 sc('② n과 a',['n ⇒ 이름 / 직업 / 수 관련 표현','a ⇒ 감정 / 상태 / 상황']),
 sc('③ C ( n )',None,ex=[E('Syd^S_S is^be_V a+doctor^n.','Syd는 의사이다.  (Syd = a doctor)',size=40),E('I^S_S am^be_V a+tutor^n.','나는 과외 선생님이다.  (I = tutor)',size=40)]),
 sc('④ C ( a )',None,ex=[E('Syd^S_S is^be_V happy^a.','Syd는 행복하다.  (Syd = happy)',size=40),E('She^S_S is^be_V sick^a.','그녀는 아프다.  (she = sick)',size=40)]),
 Q('She is ____.','(그녀는 아프다.)',['sick','sickness','sicken'],0,'상태 → a (sick), S = C'),
 sc('핵심 정리',['S + be v + C','C ( n ) = 이름 · 직업','C ( a ) = 감정 · 상태','!S = C'],hold=2)],18)

# ---------- 초6 B반 11/13 (3블록 3회차)
add('e6b_o','초6 B반','2026-11-13','문장 구조','O의 사용','3블록 3회차',[
 sc('① O의 사용',['@S + @v + O  ( n )','!S ≠ O (다른 대상)']),
 sc('② S와 O',['S : v의 행동을 하는 대상','O : v의 행동을 받는 대상','S ──v──▶ O']),
 sc('③ 예문 1',None,ex=[E('I^S_S hate^V_V my+friend^O.','나는 내 친구를 싫어한다.  (I ≠ friend)',size=40),E('Syd^S_S throws^V_V a+ball^O.','Syd는 공을 던진다.  (Syd ≠ ball)',size=40)]),
 sc('④ 예문 2',None,ex=E('They^S_S bought^V_V a+car^O.','그들은 자동차를 샀다.  (They ≠ car)')),
 Q('I hate my friend. (my friend = ?)','(my friend는 문장에서 무엇일까요?)',['S','O','C'],1,'v의 행동을 받는 대상 = O'),
 sc('핵심 정리',['S + v + O','O = v의 행동을 받는 대상','!S ≠ O'],hold=2)],6)
add('e6b_t','초6 B반','2026-11-13','to부정사','To+v (n) - O 자리','3블록 3회차',[
 sc('① O 자리 to + v',['O 자리 ⇒ S + ★ v + to + v','!S ≠ to + v']),
 sc('② v의 종류 (암기 ★)',['want, need, plan, hope, decide, ask, promise, force, order, expect …']),
 sc('③ 예문 1',None,ex=[E('Syd^S_S wants^V_V to+help+her.','Syd는 그녀를 돕고 싶어 한다.',size=40),E('They^S_S expect^V_V to+fly+to+the+sky.','그들은 하늘로 날기를 기대한다.',size=40)]),
 sc('④ 예문 2',None,ex=[E('She^S_S wishes^V_V to+sleep+for+a+long+time.','그녀는 오랫동안 자기를 바란다.',size=36),E('Jane^S_S planned^V_V to+study+math.','Jane은 수학을 공부할 계획이었다.',size=40)]),
 Q('We needed ____ her.','(우리는 그녀를 만날 필요가 있었다.)',['meeting','to meet','met'],1,'need는 O 자리에 to + v'),
 sc('핵심 정리',['S + v + to + v (O 자리)','want · need · plan · hope · decide …','!v 종류 암기'],hold=2)],20)
