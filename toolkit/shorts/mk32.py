exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('m1c_tovc','중1 C반','2026-11-20','to부정사','to + @v (@n) - @C 자리','1블록 4회차',[
 sc('① @C 위치 공식',['@S + be @v + to + @v','!@C ( @n )  ⇒  @S = @C  ( 같은 대상 )']),
 sc('② @S ( @n ) 의 종류',['추상 / 관념 @n','vision · dream · idea · opinion · plan','schedule · way · thing · habit · hobby','issue · problem …']),
 sc('③ 예문 ①②',['S = to + v  ( C )'],ex=[E('My+habit^S_S is^be_V to+bite+nails.^n','내 습관은 손톱을 물어뜯는 것이다.',size=36),E('Her+idea^S_S is^be_V to+travel+to+China.^n','그녀의 생각은 중국으로 여행을 가는 것이다.',size=29)]),
 Q('My habit is ____ bite nails.','(내 습관은 손톱을 물어뜯는 것이다.)',['to','for','at'],0,'S = to + v ( C 위치 )'),
 sc('④ 예문 ③④',['be v 는 S 시제에 맞게 ( is / was )'],ex=[E("Syd's+plan^S_S is^be_V to+take+a+test.^n",'Syd의 계획은 시험을 보는 것이다.',size=32),E('His+hobby^S_S was^be_V to+play+the+guitar.^n','그의 취미는 기타를 치는 것이었다.',size=30)]),
 sc('⑤ 예문 ⑤',None,ex=E('Our+opinion^S_S was^be_V to+help+the+poor.^n','우리의 의견은 가난한 사람들을 돕는 것이었다.',size=30)),
 Q('Her idea is ____ travel to China.','(그녀의 생각은 중국으로 여행을 가는 것이다.)',['to','be','of'],0,'idea (S) = to + v ( C )'),
 sc('핵심 정리',['@S 가 추상 / 관념 @n','!@S = to + @v  ( @C ( @n ) )','vision · dream · idea · plan · habit · hobby'],hold=2)],3)
add('m1c_that','중1 C반','2026-11-20','접속사','that - @Con','1블록 4회차',[
 sc('① @Con 이란?',['@S + @v 를 추가해 주는 단어','!절 ( 문장 )']),
 sc('② @Con 문장 + Main 문장',['@Con + @S + @v , @S + @v','!⇒ @S + @v + @Con + @S + @v']),
 sc('③ V3 : that ( @Con )',['@S + @v + ( that ) + @S + @v','( 생각 / 의견 )  that 생략 가능','!@O ( @n 절 )']),
 sc('④ @v 의 종류',['think · believe · know · say','understand · suggest · ask','realize · agree …']),
 sc('⑤ 예문 ①②',['( that ) = @Con  /  뒤 문장 = @O ( @n 절 )'],ex=[E('I^S_S thought^V_V (that)^Con my+girlfriend+was+so+nice.^n','나는 내 여자친구가 아주 착하다고 생각했다.',size=26),E('Syd^S_S said^V_V (that)^Con his+son+sang+a+song+well.^n','Syd는 그의 아들이 노래를 잘 불렀다고 말했다.',size=27)]),
 Q('I thought ____ my girlfriend was so nice.','(나는 내 여자친구가 아주 착하다고 생각했다.)',['that','what','to'],0,'think + ( that ) + S + V'),
 sc('⑥ 예문 ③④',None,ex=[E('They^S_S suggest^V_V (that)^Con the+people+should+clean+the+park.^n','그들은 사람들이 공원을 청소해야 한다고 제안한다.',size=22),E('She^S_S understood^V_V (that)^Con he+loved+his+dog.^n','그녀는 그가 그의 개를 사랑한다는 것을 이해했다.',size=30)]),
 Q('She understood ____ he loved his dog.','(그녀는 그가 그의 개를 사랑한다는 것을 이해했다.)',['that','who','of'],0,'understand + ( that ) + S + V'),
 sc('핵심 정리',['@Con ⇒ @S + @v 를 추가해 주는 단어','!@S + @v + ( that ) + @S + @v','that 은 생략 가능  ( @O ( @n 절 ) )'],hold=2)],8)
