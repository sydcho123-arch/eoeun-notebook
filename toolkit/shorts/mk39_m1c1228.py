exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
# 2026-12-28 중1C <m.v> ① Can
add('m1c_1228','중1 C반','2026-12-28','조동사(m.v)','m.v - Can (허가 · 능력)','2블록 6회차',[
 sc('m.v ⇒ 조동사',['modal verb ⇒ 조동사','@S + m.v + @v ( 원형 )','m.v 가 @v 를 수식','화자의 말투를 조절하기 위해서']),
 sc('① Can - 허가',['평서 ⇒ You + can + @v','의문 ⇒ Can + I + @v + ?',"부정 ⇒ You + can + not + @v","!can + not ⇒ can't / cannot"]),
 sc('Can - 허가',ex=[E('You^S_S can^m.v play^V_V the game.','너는 그 게임을 해도 된다.',size=32),E('Can^m.v I^S_S take^V_V a key?','제가 열쇠를 가져가도 되나요?',size=32),E("You^S_S can't^m.v climb^V_V a tree.",'너는 나무에 올라가면 안 된다.',size=32)]),
 Q('You can ____ the game.','(너는 그 게임을 해도 된다.)',['plays','playing','play'],2,'You + can + @v (원형)'),
 Q('____ I take a key?','(제가 열쇠를 가져가도 되나요?)',['Can','Do','Am'],0,'허가 의문 ⇒ Can + I + @v + ?'),
 sc('① Can - 능력',['평서 ⇒ @S + can + @v','의문 ⇒ Can + @S + @v + ?',"부정 ⇒ @S + can + not + @v","!can + not ⇒ can't / cannot"]),
 sc('Can - 능력',ex=[E('Syd^S_S can^m.v eat^V_V this food.','Syd는 이 음식을 먹을 수 있다.',size=32),E('Can^m.v she^S_S fly^V_V to the sky?','그녀는 하늘로 날아갈 수 있니?',size=32),E("He^S_S can't^m.v solve^V_V a quiz.",'그는 퀴즈를 풀 수 없다.',size=32)]),
 Q("He can't ____ a quiz.",'(그는 퀴즈를 풀 수 없다.)',['solves','solve','to solve'],1,"@S + can't + @v (원형)"),
 Q("'Syd can eat this food.' 에서 can 의 뜻은?",'(Syd는 이 음식을 먹을 수 있다.)',['허가','능력'],1,'~할 수 있다 ⇒ 능력'),
 sc('핵심 정리',['Can ⇒ 허가 / 능력','평서 @S + can + @v · 의문 Can + @S + @v + ?',"부정 @S + can't / cannot + @v",'!@v 는 원형'],hold=2)],5)
