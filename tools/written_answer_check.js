const fs=require('fs'),A=process.argv.slice(2);const [f,cls]=A;
global.window=global;global.document={getElementById:()=>null,addEventListener(){},createElement:()=>({})};const miss=new Set();
global.XMLHttpRequest=function(){this.open=(m,u)=>{this.u=u};this.send=()=>{const b=this.u.replace(/^.*\//,'').replace(/\..*$/,'');for(const p of [`/home/claude/zg26/_blob/${b}`,`/home/claude/zg26/blob/${b}`,...['e6a','e6b','m1a','m1c','m2'].flatMap(c=>[`/home/claude/eoeun-${c}/a/${b}.json`])])if(fs.existsSync(p)){this.responseText=fs.readFileSync(p,'utf8');this.status=200;return}miss.add(b);this.responseText='[]'}};
let s=fs.readFileSync(f,'utf8');
function cut(k,o='{',c='}'){let i=s.indexOf(k);if(i<0)return '';let j=s.indexOf(o,i),d=0,q=null;for(let n=j;n<s.length;n++){const ch=s[n];if(q){if(ch=='\\')n++;else if(ch==q)q=null}else if(ch=='"'||ch=="'")q=ch;else if(ch==o)d++;else if(ch==c){d--;if(!d)return s.slice(i,n+1)}}}
function fn(name){let i=s.indexOf('function '+name+'(');let best=null;const next=s.slice(i+10).search(/\n(function|var|window|\()|\}function |;function /);for(let e=s.indexOf('}',i);e>0&&e<i+6000;e=s.indexOf('}',e+1)){try{new Function(s.slice(i,e+1));return s.slice(i,e+1)}catch(x){}}throw name}
const src='var SETS='+(()=>{let i=s.indexOf('var SETS=')+9,d=0,q=null;for(let j=i;;j++){const c=s[j];if(q){if(c=='\\')j++;else if(c==q)q=null}else if(c=='"'||c=="'")q=c;else if('[{('.includes(c))d++;else if(']})'.includes(c)){d--;if(!d)return s.slice(i,j+1)}}})()+';';
let qx='';let a=s.indexOf('__QX');if(a>0){let st=s.lastIndexOf('var __QX',a+5);if(st<0)st=s.lastIndexOf(';',a)+1;let e=s.indexOf('}catch(e){}});',a);qx=s.slice(st,e+13)}
(0,eval)(src);try{(0,eval)(qx)}catch(e){console.error(cls,'QX',e.message,qx.slice(0,80))}
for(const n of['chkW','beAlt','fillAlt','chkQ'])(0,eval)(n+'='+fn(n));
{const z=s.search(/(var|window\.)\s*__ZX\s*=/);if(z>=0){let j=s.indexOf('{',z),d=0,q=null;for(let n=j;;n++){const c=s[n];if(q){if(c=='\\')n++;else if(c==q)q=null}else if(c=='"'||c=="'")q=c;else if(c=='{')d++;else if(c=='}'){d--;if(!d){global.__ZX=(0,eval)('('+s.slice(j,n+1)+')');break}}}}else global.__ZX={}}
let tot=0,out=[],empty=0;
SETS.forEach(S=>{if(!S.items||!S.items.length)empty++;(S.items||[]).forEach((it,i)=>{if(!it.w)return;tot++;const bad=(t,v)=>out.push([S.id,i,t,it.q,it.ans.slice(0,3),v]);
 it.ans.forEach(x=>{if(!chkQ(it,x))bad('정답자체',x)});const a0=it.ans[0],short=a0.split(/\s+/).length<4&&!/[.?!]$/.test(a0);
 if(short){const line=it.q.split('\n').find(l=>/___|\(\s*\)/.test(l)&&/[A-Za-z]{2}/.test(l)&&!/안에/.test(l));
  if(line){let L=line.replace(/\([^()]*[가-힣][^()]*\)/g,'').replace(/^.*[가-힣][^A-Za-z(_]*/,'').trim();const n=(L.match(/___+|\(\s*\)/g)||[]).length;const p=a0.split(' / ');let k=0;const full=L.replace(/___+|\(\s*\)/g,()=>p.length===n?p[k++]:a0);if(!chkQ(it,full))bad('빈칸-전체문장',full)}
  else bad('빈칸없음-짧은답','')}
})});
console.log('==',cls,'세트',SETS.length,'빈세트',empty,'서술형',tot,'걸림',out.length,'못읽음',[...miss].join(','));
fs.writeFileSync(`/home/claude/chk/${cls}.json`,JSON.stringify(out));
