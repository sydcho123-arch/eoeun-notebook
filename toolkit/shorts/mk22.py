exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('m1c_tovn','중1 C반','2026-11-17','to부정사','to + v (n) - S 자리','1블록 3회차',[
 sc('① n은 무엇이고 어디에 쓸까?',['@n ⇒ ( 이름 / 직업 / 수 관련 표현 )','@n ⇒ @S / @O / @C / P + @n','!to + @v ⇒ @S / @O / @C 위치','!P + @n 위치는 ✗']),
 sc('② @S 위치 공식',['To + @v + ( @n ) + be @v + @C ( @a )','( @n ) ⇒ 생략 가능','!행동은 셀 수 ✗ ⇒ 셀 수 없는 @n','!⇒ be @v는 단수']),
 sc('③ 예문 ①②',['to + v가 S 자리 ⇒ be v는 단수'],ex=[E('To+find+a+key^S_S is^be_V not+easy^a.','열쇠를 찾는 것은 쉽지 않다.',size=34),E('To+save+some+money^S_S is^be_V difficult^a.','돈을 모으는 것은 어렵다.',size=32)]),
 sc('④ 예문 ③④',['v는 항상 단수 (was도 단수)'],ex=[E('To+make+new+friends^S_S was^be_V awesome^a.','새 친구를 사귀는 것은 멋졌다.',size=32),E('To+study+English^S_S was^be_V boring^a.','영어를 공부하는 것은 지루했다.',size=32)]),
 Q('To save some money ____ difficult.','(돈을 모으는 것은 어렵다.)',['are','is','be'],1,'to + v가 S → be v는 단수 (is)'),
 sc('핵심 정리',['to + v ⇒ S / O / C 위치','S 자리: To + v + (n) + be v (단수)','!행동은 셀 수 ✗ ⇒ be v는 항상 단수'],hold=2)],17)
