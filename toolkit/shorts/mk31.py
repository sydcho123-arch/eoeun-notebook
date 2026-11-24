exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('m1b_idi','중1 B반','2026-11-19','to부정사','To + @v (@ad) 관용 표현·go,come','4블록 1회차',[
 sc('① 관용 표현 ①',['@S + live + to + be @v + @n','!@n 까지 살다  ( 나이 )']),
 sc('② 예문 1',['to be ( @ad ) + 나이 @n'],ex=[E('Syd^S_S lived^V_V to+be^ad 90.^n','Syd는 90세까지 살았다.',size=40),E('She^S_S lived^V_V to+be^ad 45.^n','그녀는 45세까지 살았다.',size=40)]),
 Q('Syd lived ____ 90.','(Syd는 90세까지 살았다.)',['to be','be','to being'],0,'live + to be + 나이 ⇒ ~까지 살다'),
 sc('③ 관용 표현 ②',['@S + grow up + to + be @v + @n','!커서 @n 이 되다  ( 직업 )']),
 sc('④ 예문 2',['to be ( @ad ) + 직업 @n'],ex=[E('The+man^S_S grew+up^V_V to+be^ad a+doctor.^n','그 남자는 자라서 의사가 되었다.',size=32),E('My+friend^S_S grew+up^V_V to+be^ad a+lawyer.^n','내 친구는 자라서 변호사가 되었다.',size=30)]),
 Q('The man grew up ____ a doctor.','(그 남자는 자라서 의사가 되었다.)',['to be','be','to being'],0,'grow up + to be + 직업 ⇒ 커서 ~이 되다'),
 sc('⑤ to + @v ( go, come )',['목적 ⇒ " ~하기 위해서 "','go / come + to + 장소 + to + @v @ad']),
 sc('⑥ 예문 3 ( go )',['I went to the library ...'],ex=[E('I^S_S went^V_V to^P the+library to+borrow+many+books.^ad','나는 많은 책을 빌리기 위해서 도서관에 갔다.',size=27),E('Syd^S_S went^V_V to^P the+office to+work+with+her.^ad','Syd는 그녀와 일하기 위해서 사무실에 갔다.',size=28)]),
 Q('I went to the library ____ borrow many books.','(나는 책을 빌리기 위해서 도서관에 갔다.)',['to','for','at'],0,'목적 ⇒ to + 동사원형 ( ~하기 위해서 )'),
 sc('⑦ 예문 4 ( come )',['She came here ...'],ex=[E('She^S_S came^V_V here to+throw+a+party.^ad','그녀는 파티를 열기 위해서 여기에 왔다.',size=28),E('The+boy^S_S came^V_V to^P the+class to+meet+his+friend.^ad','그 소년은 친구를 만나기 위해서 교실에 왔다.',size=26)]),
 sc('핵심 정리',['live + to be + @n ⇒ ~까지 살다 ( 나이 )','grow up + to be + @n ⇒ 커서 ~이 되다 ( 직업 )','!go / come + to + v ⇒ ~하기 위해서 ( 목적 )'],hold=2)],5)
