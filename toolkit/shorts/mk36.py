exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('m1b_dcon','중1 B반','2026-11-23','접속사','기말고사 · 등위 (Con)','4블록 2회차',[
 sc('① 등위 Con 종류',['And , or , but , so','and ⇒ 추가  ( + )','or ⇒ 선택  ( / )','but ⇒ 반전  ( ↔ )','so ⇒ 결과  ( → )']),
 sc('② 특징 ① 같은 단어 생략',['같은 단어는 앞에서부터 생략'],ex=E('Syd^S_S likes+to+eat^V_V pizza and^Con bread.','(he) (likes) (to) (eat) 생략 · Syd는 피자와 빵을 먹는 것을 좋아한다.',size=30)),
 Q("'Syd likes to eat pizza and (  ) bread.' 생략된 말은?",'',['he likes to eat','to eat','he eats'],0,'같은 단어는 앞에서부터 생략 → (he)(likes)(to)(eat)'),
 sc('③ 특징 ② 시제는 동일',['양쪽 문장의 시제는 동일'],ex=[E('Syd^S_S wanted^V_V to+drive+a+car or^Con slept^V_V on+the+bed.','wanted (과거) = slept (과거) ○',size=24),E('Syd^S_S wanted^V_V to+drive+a+car or^Con sleep^V_V on+the+bed.','sleep ✗  (시제 불일치)',size=24)]),
 Q('Syd wanted to drive a car or ____ on the bed.','(Syd는 차를 운전하고 싶었거나 침대에서 잤다.)',['sleep','slept','sleeps'],1,'wanted(과거) = slept(과거) → 시제 일치'),
 sc('④ 특징 ③ 콤마 필수',['등위 Con 뒤에 S + V 가 다 나오면','!콤마 ( , ) 필수'],ex=E('My+father^S_S bought^V_V a+dog, but^Con I^S_S hated^V_V it.','아버지는 개를 샀지만, 나는 그것을 싫어했다.',size=30)),
 Q('My father bought a dog ____ but I hated it. 빈칸에 필요한 것은?','',['콤마 ( , )','마침표 ( . )','아무것도 필요 없음'],0,'but 뒤에 S + V 가 다 나오면 콤마 필수'),
 sc('⑤ 특징 ④ 같은 문법은 연결',['(1) 수일치 ⇒ S + V + and + V','(2) m.v ⇒ S + m.v + v + and + v ( 원형 )'],ex=[E('Syd^S_S draws^V_V a+picture and^Con drinks^V_V water.','수일치 (draws = drinks)',size=30),E('Syd^S_S should open the+door and^Con clean the+room.','원형 = 원형',size=28)]),
 sc('⑥ 특징 ④ v-ing / to + v',['(3) v-ing ⇒ v-ing + and + v-ing','(4) to + v ⇒ to + v + and + ( to ) + v ( 원형 )'],ex=[E('Syd^S_S enjoys^V_V raising+a+dog and^Con writing+a+letter.','v-ing = v-ing',size=22),E('Syd^S_S loves^V_V to+study and^Con play games.','plays ✗ · (to) + 원형',size=30)]),
 Q('Syd should open the door and ____ the room.','(Syd는 문을 열고 방을 청소해야 한다.)',['cleans','clean','cleaned'],1,'m.v 뒤 v 는 원형 → and 뒤 v 도 원형'),
 Q('Syd enjoys raising a dog and ____ a letter.','(Syd는 개를 키우는 것과 편지를 쓰는 것을 즐긴다.)',['write','to write','writing'],2,'v-ing and v-ing → 같은 형태로 연결'),
 sc('핵심 정리',['and ( + ) · or ( / ) · but ( ↔ ) · so ( → )','① 같은 단어는 앞에서부터 생략','② 양쪽 문장의 시제는 동일','③ Con 뒤에 S + V 가 다 나오면 콤마 필수','④ 같은 문법은 연결'],hold=2)],14)
