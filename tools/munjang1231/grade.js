/* 문장 만들기 채점 (2026-12-31 선생님: 콤마는 정확히 써야 정답 · 띄어쓰기·마침표·대소문자·줄임말은 같은 것으로 봄 · 자리 옮기는 말은 모두 정답)
   정답은 {a|b|} 꼴로 적고 펼쳐서 비교 */
function mkExp(p){var i=0;function seq(d){var out=[''];while(i<p.length){var c=p.charAt(i);if(d&&(c==='|'||c==='}'))break;var a;if(c==='{'){i++;a=[];for(;;){a=a.concat(seq(1));if(p.charAt(i++)!=='|')break}}else{var j=i;while(j<p.length&&!(p.charAt(j)==='{'||(d&&(p.charAt(j)==='|'||p.charAt(j)==='}'))))j++;a=[p.slice(i,j)];i=j}var n=[];out.forEach(function(o){a.forEach(function(x){n.push(o+x)})});out=n}return out}return seq(0)}
var MKS={mom:'mother',mum:'mother',dad:'father',grandma:'grandmother',grandpa:'grandfather',photo:'picture',photos:'pictures',shop:'store',shops:'stores',film:'movie',films:'movies',glad:'happy',pleased:'happy',delighted:'happy',kid:'child',kids:'children',bicycle:'bike',bicycles:'bikes',exam:'test',exams:'tests',present:'gift',presents:'gifts',large:'big',begin:'start',begins:'starts',began:'started',beginning:'starting',cellphone:'phone',smartphone:'phone',television:'tv',till:'until',somebody:'someone',everybody:'everyone',anybody:'anyone',favourite:'favorite',colour:'color',two:'2',three:'3',four:'4',five:'5',six:'6',seven:'7',eight:'8',nine:'9',ten:'10',eleven:'11',twelve:'12',twenty:'20',thirty:'30',ninety:'90',hundred:'100'};
var MKK=Object.keys(MKS).sort(function(a,b){return b.length-a.length}),MKR=new RegExp(MKK.join('|'),'g');
function mkNz(s,nc){s=String(s);try{s=s.normalize('NFKC')}catch(e){}
 s=s.toLowerCase().replace(/[‘’´`]/g,"'").replace(/[、]/g,',').replace(/[​-‍⁠﻿­]/g,'');
 s=s.replace(/won't|\bwont\b/g,'will not').replace(/can't|\bcant\b|\bcannot\b/g,'can not').replace(/n't/g,' not').replace(/\b(do|does|did|is|are|was|were|have|has|had|would|could|should|must)nt\b/g,'$1 not').replace(/let's/g,'let us').replace(/'m/g,' am').replace(/\bim\b/g,'i am').replace(/'re/g,' are').replace(/'ve/g,' have').replace(/'ll/g,' will').replace(/'d\b/g,' would');
 var o=[s],Q=s.split(/'s(?![a-z])/),k=Q.length-1;if(k>0&&k<6)for(var b=1;b<(1<<k);b++){var t=Q[0];for(var q=0;q<k;q++)t+=((b>>q)&1?' is':"'s")+Q[q+1];o.push(t)}if(k>0)o.push(s.replace(/'s(?![a-z])/g,' has'));
 return o.map(function(x){x=x.replace(/'/g,'').replace(/[^a-z0-9,]+/g,' ').replace(/\s*,\s*/g,' , ').replace(/[\s,]+$/,'').trim();return x.replace(/ /g,'').replace(/,/g,nc?'':',').replace(MKR,function(w){return MKS[w]})})}
function mkSet(it,nc){var A={};it.a.forEach(function(p){mkExp(p).forEach(function(x){A[mkNz(x,nc)[0]]=1})});return A}
/* 1 = 정답 · 2 = 콤마만 틀림 · 0 = 오답 */
function mkOk(it,v){var A=mkSet(it);if(mkNz(v).some(function(x){return x&&A[x]}))return 1;var B=mkSet(it,1);return mkNz(v,1).some(function(x){return x&&B[x]})?2:0}
if(typeof module!=='undefined')module.exports={mkExp:mkExp,mkNz:mkNz,mkOk:mkOk};
