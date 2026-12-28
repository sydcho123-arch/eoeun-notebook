exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
# 2026-12-28 초6B <to+ⓥ(ⓐ)> ③ 추상/관념 ⓝ
add('e6b_1228','초6 B반','2026-12-28','to부정사','to + v (a) - 추상/관념 n','4블록 7회차',[
 sc('③ 추상 / 관념 @n',['추상 / 관념 @n ⇒ @n 에 대한 설명이 필요','@S + @v + O + to + @v + @n ( 설명 )','to + @v ( a ) 가 O ( n ) 를 수식','!맨 끝의 @n ⇒ 설명']),
 sc('추상 / 관념 @n',['vision, dream, time, way','hope, wish, decision, plan','idea, opinion, habit, hobby …']),
 Q('추상 / 관념 @n 은 어느 것일까요?','(@n 에 대한 설명이 필요한 말)',['car','dream','water'],1,'dream ⇒ 추상 / 관념 @n'),
 sc('예문 ①',ex=[E('Syd^S_S found^V_V a+dream^n to+invent^a a+new+phone.^n','Syd는 새 전화기를 발명할 꿈을 찾았다.',size=25),E('I^S_S want^V_V a+way^n to+solve^a a+problem.^n','나는 문제를 해결할 방법을 원한다.',size=28)]),
 Q('I want a way ____ a problem.','(나는 문제를 해결할 방법을 원한다.)',['to solve','solve','to solving'],0,'추상 / 관념 @n + to + @v ( 원형 ) + @n'),
 sc('예문 ②',ex=[E("The+man^S_S doesn't+know^V_V an+opinion^n to+meet^a a+president.^n",'그 남자는 대통령을 만날 의견을 알지 못한다.',size=19.5),E('They^S_S need^V_V a+habit^n to+play^a games.^n','그들은 게임을 할 습관이 필요하다.',size=28),E('Two+boys^S_S have^V_V time^n to+study^a history.^n','두 소년은 역사를 공부할 시간이 있다.',size=27)]),
 Q('Two boys have ____ to study history.','(두 소년은 역사를 공부할 시간이 있다.)',['a dream','time','a way'],1,'time ⇒ 추상 / 관념 @n'),
 sc('핵심 정리',['추상 / 관념 @n ⇒ 설명이 필요','@S + @v + O + to + @v + @n','to + @v ( a ) ⇒ 앞의 O ( n ) 를 수식','!끝에 @n ( 설명 ) 을 꼭 써요'],hold=2)],3)
