/* 문장 만들기 채점 (12-31) — 정답은 {a|b|} 꼴로 적고 펼쳐서 비교. 대소문자·마침표·콤마·띄어쓰기·줄임말은 모두 같은 것으로 봄 */
function mkExp(p){var m=/\{([^{}]*)\}/.exec(p);if(!m)return[p.replace(/\s+/g,' ').trim()];var r=[];m[1].split('|').forEach(function(x){mkExp(p.slice(0,m.index)+x+p.slice(m.index+m[0].length)).forEach(function(y){if(r.indexOf(y)<0)r.push(y)})});return r}
var MKN={ninety:'90'};
function mkNz(s){s=String(s);try{s=s.normalize('NFKC')}catch(e){}
 s=s.toLowerCase().replace(/[‘’´`＇]/g,"'").replace(/\bwon'?t\b/g,'will not').replace(/\b(can't|cant|cannot)\b/g,'can not').replace(/\b(do|does|did|is|are|was|were|have|has|had|would|could|should|must)n'?t\b/g,'$1 not').replace(/'m\b/g,' am').replace(/\bim\b/g,'i am').replace(/'re\b/g,' are').replace(/'ve\b/g,' have').replace(/'ll\b/g,' will').replace(/\blet's\b/g,'let us');
 var o=[s];if(/[a-z]'s\b/.test(s)){o.push(s.replace(/([a-z])'s\b/g,'$1 is'));o.push(s.replace(/([a-z])'s\b/g,'$1 has'))}
 return o.map(function(x){return x.replace(/[^a-z0-9]+/g,' ').split(' ').map(function(w){return MKN[w]||w}).join('')})}
function mkOk(it,v){var A={};it.a.forEach(function(p){mkExp(p).forEach(function(x){mkNz(x).forEach(function(y){A[y]=1})})});return mkNz(v).some(function(x){return x&&A[x]})}
if(typeof module!=='undefined')module.exports={mkExp:mkExp,mkNz:mkNz,mkOk:mkOk};
