/* 2027-01-01 선생님 「레벨 10~19도 가로로, 시작하자마자」: 바깥 틀(index.html)이 게임에 들어갈 때만 이 화면을 통째로 옆으로 돌려 보여 줌. 필기장·문제 풀기는 세로 그대로. 틀 없이 열면 아래는 아무 일도 안 함 */
(function(){var P=null;try{P=parent!==window&&parent.__SH||null}catch(e){}if(!P)return;window.__SH=P;window.__CL=P.cl;
var D=document;function df(o,k,g){try{Object.defineProperty(o,k,{configurable:true,get:g})}catch(e){}}
df(D,'fullscreenEnabled',function(){return P.can()});df(D,'fullscreenElement',function(){return P.on()?D.documentElement:null});df(D,'webkitFullscreenElement',function(){return P.on()?D.documentElement:null});
D.documentElement.requestFullscreen=D.documentElement.webkitRequestFullscreen=function(){return P.go(1)};D.exitFullscreen=D.webkitExitFullscreen=function(){return P.exit()};
addEventListener('click',function(e){var a=e.target&&e.target.closest&&e.target.closest('a[href]');if(!a||!/^https?:/.test(a.href)||a.target==='_blank'||a.hasAttribute('download'))return;if(a.origin===location.origin&&a.pathname===location.pathname)return;e.preventDefault();P.open(a.href)});
/* 돌린 화면에서는 브라우저가 미는 방향(touch-action)을 폰 기준으로 봐서 목록이 안 밀림 → pan-x 와 pan-y 를 서로 바꿈. 바로 세우면 되돌림 */
/* 아이폰은 미는 방향을 화면 기준으로 보므로 둘 다 열어 둠 */var R9=0,IOS=/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);function sw(rs,r){for(var i=0;i<rs.length;i++){var c=rs[i];if(c.cssRules&&c.cssRules.length&&!c.selectorText)sw(c.cssRules,r);var s=c.style,v=s&&s.touchAction;if(!v||!/^pan-[xy]$/.test(c._ta||v))continue;if(!c._ta){c._ta=v;c._pr=s.getPropertyPriority('touch-action')}s.setProperty('touch-action',r?(IOS?'pan-x pan-y':c._ta==='pan-y'?'pan-x':'pan-y'):c._ta,c._pr)}}
function one(n){try{if(!n||n.tagName!=='STYLE'||!n.sheet)return;var c=n.sheet.cssRules,k=R9+':'+c.length;if(n._r9===k)return;n._r9=k;sw(c,R9)}catch(e){}}
function all(r){R9=r?1:0;[].forEach.call(D.querySelectorAll('style'),one)}
P.cb.push(all);addEventListener('load',function(){all(P.rot())});setInterval(function(){if(R9)all(1)},2500);window.__rot9=all})();
