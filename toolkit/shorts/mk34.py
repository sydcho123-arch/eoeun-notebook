exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('e6b_tovb','초6 B반','2026-11-09','to부정사','To+v의 기본','3블록 2회차',[
 sc('① 동사 → to + v',['@v ⇒ to + @v ( @n / @a / @ad )','v의 의미는 있음  ·  to + v의 v는 원형']),
 sc('② 역할이 가능해요',['to + v ⇒ 역할이 가능하다','( )  =  생략 가능']),
 sc('③ 예문 ①②',None,ex=[E('Syd plays games.','Syd는 게임을 한다.',size=36),E('To^S_S play+games is fun.','게임을 하는 것은 재미있다.',size=36)]),
 sc('④ 예문 ③④',None,ex=[E('To^S_S make+a+friend is hard.','친구를 사귀는 것은 어렵다.',size=34),E('To^S_S help+the+girl is not+good.','그 소녀를 돕는 것은 좋지 않다.',size=32)]),
 Q('____ play games is fun.','(게임을 하는 것은 재미있다.)',['For','To','That'],1,'to + v ( v는 원형 )'),
 sc('핵심 정리',['to + v 는 v가 변한 것','@n / @a / @ad 용법 가능','!to + v의 v : 원형  /  뒤는 생략 가능'],hold=2)],6)
add('e6b_tovs','초6 B반','2026-11-09','to부정사','To + v (n) - S 자리','3블록 2회차',[
 sc('① S 자리 to + v',['n의 역할 ⇒ 이름 / 직업 / 수 관련 표현','S 위치 ⇒ to + v + ( n ) + be v + C ( a )']),
 sc('② 단수 be v',['!행동은 셀 수 없다','⇒ be v는 단수  ( is / was )']),
 sc('③ 예문 ①②',None,ex=[E('To^S_S find+a+key is difficult.','열쇠를 찾는 것은 어렵다.',size=34),E('To^S_S earn+money is so+hard.','돈을 버는 것은 정말 어렵다.',size=34)]),
 sc('④ 예문 ③④',None,ex=[E('To^S_S help+my+mom was good.','엄마를 돕는 것은 좋았다.',size=34),E('To^S_S use+a+phone+quietly is important.','전화기를 조용히 사용하는 것은 중요하다.',size=28)]),
 Q('To find a key ____ difficult.','(열쇠를 찾는 것은 어렵다.)',['are','is','be'],1,'to + v가 S → 단수 be v'),
 sc('핵심 정리',['to + v : 원형','뒤 ( n ) 생략 가능','!be v는 단수  ( to + v - S 자리 )'],hold=2)],7)
add('e6b_it','초6 B반','2026-11-20','to부정사','It … to 구문 · 의미상의 S','3블록 5회차',[
 sc('① 뒤로 이동!',['S 위치 ⇒ To + v + be v + C ( a )','to + v ( n ) ⇒ 뒤로 이동','!⇒ It + be v + C ( a ) + to + v ( n )','( It의 뜻 X )']),
 sc('② 예문 ①②',None,ex=[E('To play games is fun.','게임을 하는 것은 재미있다.',size=34),E('It^S_S is^be_V fun to+play+games.','게임을 하는 것은 재미있다.',size=34)]),
 sc('③ 의미상의 S',['P + n ⇒ ad 위치 ( 생략 가능 )  ⇒ 형식 X','It + be v + C ( a ) + P + n + to + v ( n )','!C ( a )가 기준  ⇒ for + n  /  of + n']),
 sc('④ for + n',['일 / 상황 설명 C ⇒ for + n','( easy · hard · difficult · important · fun )'],ex=E('It is hard for me to read English books.','내가 영어책을 읽는 것은 어렵다.',size=26)),
 sc('⑤ of + n',['사람 성격 C ⇒ of + n','( kind · nice · rude · smart · cruel · foolish )'],ex=[E('It was kind of her to help the old man.','그 노인을 도와준 그녀는 친절했다.',size=26),E('It was rude of my son to spit on the street.','길에 침을 뱉은 내 아들은 무례했다.',size=24)]),
 Q('It is hard ____ me to read English books.','(내가 영어책을 읽는 것은 어렵다.)',['of','for','to'],1,'C(a)=hard (상황) → for + n'),
 sc('핵심 정리',['It + be v + C ( a ) + to + v','C가 기준 : 일 / 상황 → for  ·  성격 → of','!It은 뜻 X'],hold=2)],8)
