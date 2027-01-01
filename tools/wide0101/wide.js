/* 게임 화면이 켜져 있는지 보고 틀에 알림 (필기장·문제 풀기로 돌아오면 세로) */
(function(){var P=window.__SH,D=document;if(!P)return;
function vis(e){if(!e)return false;var c=getComputedStyle(e);return c.display!=='none'&&c.visibility!=='hidden'}
function game(){return !!(D.querySelector('.vgscr.on,.warb,.epi,#zcov,#zcov2,.bcover')||vis(D.getElementById('mono'))||vis(D.getElementById('chRoom'))||vis(D.getElementById('chEnter'))||D.querySelector('.gdrm'))}
/* 메뉴에 「세로로 보기·가로로 보기」 단추 — game.js 는 그대로 두고 여기서 넣음 */
function btn(){var f=D.querySelectorAll('.vgmenu .mnfs');for(var i=0;i<f.length;i++){var m=f[i].parentNode;if(m.querySelector('.mnturn'))continue;var b=D.createElement('button');b.type='button';b.className='mnturn';b.innerHTML='🔄<b>'+(P.wide()?'세로로 보기':'가로로 보기')+'</b>';f[i].after(b)}}
var on=0,off=0;function look(){btn();var g=game();if(g){off=0;if(!on){on=1;P.game(1)}}else if(on){if(!off)off=Date.now();else if(Date.now()-off> 1000){on=0;off=0;P.game(0)}}}
setInterval(look,160);D.addEventListener('click',function(){if(on){P.first();return}setTimeout(look,0);setTimeout(look,60)},true);D.addEventListener('touchend',function(){if(on)P.first()},true);
D.addEventListener('click',function(e){var b=e.target&&e.target.closest&&e.target.closest('.mnturn');if(!b)return;e.stopPropagation();e.preventDefault();var m=b.closest('.vgmenu');if(m)m.hidden=true;try{CH.sfx('tick')}catch(x){}P.turn()},true);
if(!game())P.game(0);/* 게임 안에서 새로고침되면 칠판이 옆으로 누운 채 남지 않게 */
window.__wide39={on:function(){return innerWidth>innerHeight&&innerHeight<=520},game:game,look:look};look()})();
