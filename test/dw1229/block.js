/* 12-29 17:18 선생님: 중1 A반 정시윤 — 다이어 울프를 이겼는데 앱이 꺼져 진 것으로 처리됨 → 이긴 것으로 기록 · 유령이면 무료 부활 · 「마을로 가기」를 누르면 싸운 자리(숲 1-4)에서 보상 → 다이어 울프 마지막 장면 (한 번만, 이름 불러와질 때까지 기다림)
   dw29: 1 = 자리에 가면 보상(보상과 함께 장면이 켜짐) · 3 = 끝. 보상 전에 꺼도 다음에 받음 */
(function(){var n=0,busy=0;function go(){n++;try{var X=window.__CHX,C=window.CH,st=X&&X.st&&X.st();var nm=st?String(st.nm||'').replace(/\s/g,''):'';if(!st||!nm||!st.ch||!st.vg||!C||!C.stats||!C.gainFx||!C.ITEMDB||!C.ITEMDB.dwfang){if(n<80)setTimeout(go,1500);return}if(nm!=='정시윤')return;
 var q=st.vg,K='gift1229dw';if(q.dw29===3)return;
 if(!q.dw29){if(st[K]||localStorage.getItem(K))return;if(q.sDwEnd){st[K]=Date.now();X.sv();localStorage.setItem(K,String(Date.now()));return}
  if(document.querySelector('.vgscr.on')){n--;setTimeout(go,1500);return}/* 마을·숲·전투 중이면 칠판으로 나올 때까지 기다림 */
  delete q.bLive;delete q.nLive;delete q.dieW;if(q.ghost){q.ghost=0;q.sg=100}q.hp=null;if(q.arch){q.arch.hp=null;q.arch.sg=100}
  if(st.ap&&typeof st.ap.n==='number'&&st.ap.n<1)st.ap.n=1;q.forest=q.forest||Date.now();q.boss_dw=q.boss_dw||Date.now();q.sDwPre=1;q.sDwEnd=1;/* 보상을 주는 순간 풀어 줌 — 장면이 두 번 불려 대사가 끝으로 건너뛰지 않게 */q.dw29=1;st[K]=Date.now();
 }
 if(q.dw29===1&&!document.querySelector('.vgscr.on'))q.last={map:'f',zone:'1-4',x:0,z:-3.6};
 X.sv();localStorage.setItem(K,String(Date.now()));try{X.upd()}catch(e){}
 try{var ca=document.getElementById('chA');if(ca&&/보스전을 끝내지 못했어요/.test(ca.innerText||''))ca.className=''}catch(e){}
 try{document.querySelectorAll('.ghtag').forEach(function(b){b.remove()});var sg=document.getElementById('chStage');if(sg)sg.classList.remove('ghost')}catch(e){}
 if(q.dw29===1)setTimeout(function(){try{C.gainFx({head:'🐺 다이어 울프를 이겼어요!',icon:'<span style="font-size:90px">🏆</span>',title:'이긴 기록을 되살렸어요',sub:'미안해요, 앱이 꺼진 건 시윤이 잘못이 아니에요 · 🏘️ 마을로 가기를 누르면 그 자리에서 보상과 이야기가 이어져요'})}catch(e){}},600);
 var iv=setInterval(function(){try{var s2=X.st(),q=s2.vg,f=document.getElementById('vgf');if(!q||q.dw29===3){clearInterval(iv);return}
  if(!f||!f.classList.contains('on')||q.fz!=='1-4'||document.querySelector('.bcover,#zcov'))return;
  if(q.dw29===1&&!busy){busy=1;clearInterval(iv);setTimeout(function(){try{var q=X.st().vg,left=0;if(q.dw29!==1)return;q.dw29=3;if(q.sDwEnd===1)delete q.sDwEnd;delete q.dlgP;/* 보던 대사 자리 기록이 남아 있으면 장면이 끝줄부터 나옴 */
    [['enh',1],['potion6',2],['wfang',6],['efang',6],['gpelt',4],['frost',3],['shade',6]].forEach(function(x){if(C.canAdd(x[0],x[1]))C.addItem(x[0],x[1]);else{left=1;q.pend=q.pend||[];q.pend.push(x)}});
    if(!(C.itemCount('dwfang')>0)&&JSON.stringify([q.eq||0,(q.arch||{}).eq||0]).indexOf('dwfang')<0)C.mustGet('dwfang',1);X.sv();try{C.sfx('victory')}catch(e){}
    C.gainFx({kind:'quest',head:'🏆 다이어 울프 사냥 성공!',icon:C.itemIcon('dwfang','🐺',92),title:'다이어 울프의 송곳니',sub:'강화의 물약(100%) 1 · 하급 물약 2 · 늑대 재료 25개'+(left?' (창고가 가득 차서 못 넣은 것은 단비 할아버지께 받아요)':'를 창고에 넣었어요'),to:'.vgscr.on .vghud'})}catch(e){console.error(e)}},500)}
 }catch(e){}},700)}catch(e){if(n<80)setTimeout(go,1500)}}setTimeout(go,1200)})();
