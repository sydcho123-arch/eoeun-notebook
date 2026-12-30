exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
# 2026-12-30 중1A 두 번째 <행동을 기반으로 사용하는 v>
add('m1a_1230b','중1 A반','2026-12-30','현재분사 · 과거분사','행동을 기반으로 사용하는 v','4블록 4회차',[
 sc('@v 의 종류',['cook, dance, fly, work, cry, move','stand, bark, sleep, sink, roll, ring','burn, hide, push, paint, fix …']),
 sc('A / the + @v -ing + @n',['@v -ing ⇒ 현재분사','!직접하는 행동 ( @n 가 함 )'],ex=[E('A+working^a_S man^n_S helped^V_V me.','일하고 있는 남자가 나를 도왔다.',size=30),E('The+ringing^a_S phone^n_S is^beV_V black.','울리고 있는 그 전화기는 검은색이다.',size=30)]),
 Q('A ____ stone hit me.','(굴러가고 있는 돌이 나를 쳤다.)',['rolled','rolling','roll'],1,'돌이 직접 굴러감 ⇒ @v -ing'),
 sc('A / the + @v ed + @n',['@v ed ⇒ 과거분사','!행동을 받음 ( @n 가 받음 )'],ex=[E('The+broken^a_S car^n_S is^beV_V there.','고장 난 그 차는 거기에 있다.',size=30),E('Syd^S_S knows^V_V the+moved^a box.^n','Syd는 옮겨진 그 상자를 안다.',size=30)]),
 Q('The man has a ____ machine.','(그 남자는 고쳐진 기계를 가지고 있다.)',['fixing','fix','fixed'],2,'기계가 고침을 받음 ⇒ @v ed'),
 sc('비교하기',None,ex=[E('The+moving^a_S car^n_S crashed^V_V into+the+house.','움직이고 있는 그 차 ⇒ 차가 직접 함',size=25),E('She^S_S made^V_V the+burned^a bread.^n','그 탄 빵 ⇒ 빵이 받음',size=30)]),
 Q('The ____ guy has a girlfriend.','(사랑받는 그 남자는 여자친구가 있다.)',['loved','loving','love'],0,'남자가 사랑을 받음 ⇒ @v ed'),
 sc('핵심 정리',['@v -ing + @n ⇒ 현재분사, @n 가 함','@v ed + @n ⇒ 과거분사, @n 가 받음','!분사 ( @a ) 가 뒤의 @n 을 수식'],hold=2)],11)
