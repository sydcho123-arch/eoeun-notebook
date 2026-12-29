import re,hashlib,os
LOOT="function wloot(){var o={};B.drops.forEach(function(d){o[d.id]=(o[d.id]||0)+d.n});if(B.horde&&CH.ITEMDB.enh50)o.enh50=(o.enh50||0)+1;return Object.keys(o).map(function(k){return[k,o[k]]})}"
R=[
# 1 마지막 적이 쓰러지는 순간 이김 저장
("else qbl.nLive=Date.now();","else qbl.nLive=Date.now();B.wmk=1;"),
("if(u.d.extra)u.d.extra.forEach(function(e){B.drops.push({id:e[0],n:e[1]})})}\n","if(u.d.extra)u.d.extra.forEach(function(e){B.drops.push({id:e[0],n:e[1]})});winMark()}\n /* 12-29 17:38 선생님: 마지막 적이 쓰러지는 순간 바로 이긴 것으로 저장 — 보스가 쓰러지는 장면·승리 창에서 앱이 꺼져도 이긴 것 그대로, 전리품(winL)은 다음에 켤 때 받음 */\n "+LOOT+"\n function winMark(){try{if(!B.wmk||B.wm||B.over||foes().length)return;var q=QS();B.wm={o:B.bossK?q['boss_'+B.bossK]:0};delete q.bLive;delete q.nLive;if(B.bossK)q['boss_'+B.bossK]=q['boss_'+B.bossK]||Date.now();q.winL=wloot();X.sv()}catch(e){console.error(e)}}\n function winUndo(){try{if(!B.wm)return;var q=QS();if(B.bossK){if(B.wm.o)q['boss_'+B.bossK]=B.wm.o;else delete q['boss_'+B.bossK]}delete q.winL;B.wm=null}catch(e){}}\n"),
("function defeat(){if(B.over)return;if(opt.faint){faintEnd();return}B.over=true;","function defeat(){if(B.over)return;if(opt.faint){faintEnd();return}B.over=true;winUndo();"),
# 2 전리품
(" function giveLoot(list,done,picked){\n"," function giveLoot(list,done,picked){var keepL=function(a){try{var q=QS();if(a&&a.length)q.winL=a.map(function(x){return[x.id,x.n||1]});else delete q.winL;X.sv()}catch(e){}};keepL(null);\n"),
("if(_ms.must.length){CH.mustQueue(","if(_ms.must.length){keepL(_ms.rest);CH.mustQueue("),
("if(need>CH.freeSlots()&&CH.freeSlots()>0){CH.lootPick(","if(need>CH.freeSlots()&&CH.freeSlots()>0){keepL(rest);CH.lootPick("),
("if(!over.length){X.toast('📦 전리품을 창고에 넣었어요!',true);done();return}\n  var nm=","if(!over.length){X.toast('📦 전리품을 창고에 넣었어요!',true);done();return}keepL(over);\n  var nm="),
("function drop(){over.forEach(","function drop(){keepL(null);over.forEach("),
("setInterval(fx,4000)},3200)})();/* 12-08 선생님: 보스전 도중","setInterval(fx,4000)},3200)})();/* 12-29 선생님: 승리 장면에서 앱이 꺼져 못 받은 전리품을 다시 켤 때 줌 */setTimeout(function(){try{var q=QS(),L=q.winL;if(!L||BT)return;delete q.winL;if(!L.length){X.sv();return}var rest=[],nm=L.map(function(x){return(CH.ITEMDB[x[0]]||{}).nm+' '+x[1]}).join(' · ');L.forEach(function(x){if(!CH.ITEMDB[x[0]])return;if(CH.isMust&&CH.isMust(x[0])){CH.mustGet(x[0],x[1]);return}var n=x[1];while(n>0&&CH.canAdd(x[0],1)){CH.addItem(x[0],1);n--}if(n>0)rest.push([x[0],n])});if(rest.length)q.pend=(q.pend||[]).concat(rest);X.sv();setTimeout(function(){try{CH.gainFx({small:true,head:'🏆 이긴 전투의 전리품',icon:CH.itemIcon(L[0][0],'🎁',92),title:'이긴 기록이 저장돼 있어요',sub:nm+(rest.length?' (자리가 없는 것은 단비 할아버지께 받아요)':'')})}catch(e){}},900)}catch(e){console.error(e)}},2600);/* 12-08 선생님: 보스전 도중"),
# 3 빛 효과 가볍게
("var gl=new T.PointLight(0xfff0b0,0,6*(u.S||1));gl.position.set(u.wx,(u.wy||0)+.9*(u.S||1),u.wz);sc.add(gl);","/* 12-29: 진짜 빛을 새로 더하면 그림 계산을 모두 다시 해서 1~2초 멈춤(폰이 앱을 끔) → 둥근 빛 그림과 몸 빛만 씀 */var gl={position:new T.Vector3(u.wx,(u.wy||0)+.9*(u.S||1),u.wz),intensity:0};"),
("try{sc.remove(gl);sc.remove(halo);hm.map","try{sc.remove(halo);hm.map"),
# 4 대사가 끝줄로 건너뜀
("var i=+pr,pg=t[i];if(pg&&!pg.__sh){","var i=+pr,pg=t[i];if(first&&i>0)return pg;/* 12-29: 처음 띄울 때 끝줄을 미리 읽는 것은 「본 것」으로 치지 않음 */if(pg&&!pg.__sh){"),
("var src=off?pages.slice(off):pages,s3=","var first=1,src=off?pages.slice(off):pages,s3="),
("return _dlgR.call(this,px,ch2,function(){fin();done&&done.apply(this,arguments)})};","var rr=_dlgR.call(this,px,ch2,function(){fin();done&&done.apply(this,arguments)});first=0;return rr};"),
("function dwEnd(){var q=QS();if(q.sDwEnd||","function dwEnd(){var q=QS();if(document.querySelector('.vgdlg.on')||q.sDwEnd||"),
]
def do(s,w):
    for a,b in R:
        if w=='h2a' and '_ms.must.length' in a and 'mustSplit' not in s: continue
        assert s.count(a)==1,(w,s.count(a),a[:80]);s=s.replace(a,b)
    return s
def ver(h,g):
    m=re.findall(r'game\.js\?v=[0-9A-Za-z]+',h);assert len(set(m))==1,m
    return h.replace(m[0],'game.js?v='+hashlib.sha256(g.encode()).hexdigest()[:10])
rd=lambda p:open(p,encoding='utf-8').read()
def wr(p,s):
    os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w',encoding='utf-8').write(s)
if __name__=='__main__':
    for c in sorted(os.listdir('live')):
        h=rd(f'live/{c}/index.html')
        if c=='h2a':h=do(h,c)
        else:g=do(rd(f'live/{c}/game.js'),c);h=ver(h,g);wr(f'up/{c}/game.js',g)
        wr(f'up/{c}/index.html',h);print(c,'ok')
    for r in ('e6a','e6b','m1a','m1c','m2'):
        d=f'/home/claude/eoeun-{r}';g=do(rd(d+'/game.js'),'git '+r);wr(f'git/{r}/game.js',g);wr(f'git/{r}/index.html',ver(rd(d+'/index.html'),g));print('git',r)
