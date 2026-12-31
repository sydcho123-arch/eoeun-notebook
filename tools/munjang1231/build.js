/* 문장 글(src/*.txt) → 문제은행 json. 줄: 난이도|우리말|힌트(6B는 비우면 자동)|정답|정답2…  #! 도움말  #- 6B 힌트에서 뺄 말
   A ~ VP 목적(앞뒤 자리) · A #때 (앞뒤) · A @when B (앞뒤) · A %without v-ing (앞뒤) · A ;but B (콤마+접속사) · A &and(he) B (주어 생략/안 함) · S =is= VP (C자리) */
const fs=require('fs'),G=require('./grade.js');
const T={'a/':'{a|the}','an/':'{an|the}','the/':'{the|}','some/':'{some|}','that/':'{that|}','very/':'{very|so|really}','lots/':'{a lot of|lots of|many}','much/':'{a lot of|lots of|much}','will/is':'{will|is going to}','will/are':'{will|are going to}','will/am':'{will|am going to}','must/':'{must|have to|should}','musts/':'{must|has to|should}','mustnt/':'{must not|should not}','may/':'{may|can}','might/':'{may|might}','so/':'{so|very|really|too}','big/':'{big}','my/':'{my|our}','who/':'{who|that}','whom/':'{whom|who|that}','which/':'{which|that}','mayq/':'{may|can|could}','yb/':'{younger|little|}','ob/':'{older|big|elder|}'};
const LIGHT=new Set('the some any also to too around own a the_'.split(' '));
const light=s=>s.replace(/\{([^{}]*)\}/g,(m,b)=>{const o=b.split('|');if(!o.includes(''))return m;const r=o.filter(x=>x);return r.length&&r.every(x=>LIGHT.has(x))?'{|'+r.join('|')+'}':m});
const tok=s=>light(tok0(s));
const tok0=s=>s.split(' ').map(w=>T[w]||w).join(' ');
const PP='{to|in order to|so as to}';
function clause(s){ // 한 절 안의 자리 바꾸기
 let m;
 if(m=/^(.*?) &(and|but|or)\((\w+)\) (.*)$/.exec(s)){const A=clause(m[1]),out=[];A.forEach(a=>out.push(a+' '+m[2]+' '+m[4],a+', '+m[2]+' '+m[3]+' '+m[4]));return out}
 if(m=/^(.*) =(it|IT)= (.*)$/.exec(s)){const r=[`to ${m[1]} ${m[3]}`,`it ${m[3]} to ${m[1]}`];return m[2]==='IT'?r.reverse():r}
 if(m=/^(.*) =(is|was)= (.*)$/.exec(s))return[`${m[1]} ${m[2]} to ${m[3]}`,`to ${m[3]} ${m[2]} ${m[1]}`];
 let t=null,p=null,q=null;
 if(m=/^(.*?) #([^~%]+?)(?= [~%]|$)(.*)$/.exec(s)){t=m[2].trim();s=m[1]+m[3]}
 if(m=/^(.*) ~ (.*)$/.exec(s)){p=m[2];s=m[1]}
 if(m=/^(.*) %(.*)$/.exec(s)){q=m[2];s=m[1]}
 if(p!=null&&t)return[`${s} ${PP} ${p} ${t}`,`${s} ${t} ${PP} ${p}`,`${t}{,|} ${s} ${PP} ${p}`,`${PP} ${p}, ${s} ${t}`,`${PP} ${p} ${t}, ${s}`,`${t}, ${PP} ${p}, ${s}`];
 if(p!=null)return[`${s} ${PP} ${p}`,`${PP} ${p}, ${s}`];
 if(q!=null&&t)return[`${s} ${q} ${t}`,`${s} ${t} ${q}`,`${t}{,|} ${s} ${q}`,`${q}, ${s} ${t}`,`${q} ${t}, ${s}`,`${t}, ${q}, ${s}`];
 if(q!=null)return[`${s} ${q}`,`${q}, ${s}`];
 if(t)return[`${s} ${t}`,`${t}{,|} ${s}`];
 return[s]}
function sent(s){const parts=s.split(/ ;(and|but|so|or) /);let acc=sub(parts[0]);for(let i=1;i<parts.length;i+=2){const B=sub(parts[i+1]);const n=[];acc.forEach(a=>B.forEach(b=>n.push(`${a}, ${parts[i]} ${b}`)));acc=n}return acc}
function sub(s){const m=/^(.*?) @(because|when|while|before|after|if) (.*)$/.exec(s);if(!m)return clause(s);const c=m[2]==='because'?'{because|since|as}':m[2],A=clause(m[1]),B=clause(m[3]),n=[];A.forEach(a=>B.forEach(b=>n.push(`${a} ${c} ${b}`)));A.forEach(a=>B.forEach(b=>n.push(`${c} ${b}, ${a}`)));return n}
const cap=s=>s.replace(/(^|[.?] )[a-z]/g,x=>x.toUpperCase()).replace(/\bcan not\b/g,"can't").replace(/\bCan not\b/g,"Can't").replace(/\bdo not\b/g,"don't").replace(/\bDo not\b/g,"Don't").replace(/\b(does|did|is|are|was|were|could|should|must|had) not\b/g,"$1n't").replace(/\bwill not\b/g,"won't");
const LEM={wants:'want',wanted:'want',hopes:'hope',hoped:'hope',decided:'decide',plans:'plan',planned:'plan',needs:'need',needed:'need',asked:'ask',knows:'know',knew:'know',wondered:'wonder',wonders:'wonder',expects:'expect',expected:'expect',wishes:'wish',learned:'learn',learns:'learn',agreed:'agree',promised:'promise',lives:'live',lived:'live',likes:'like',liked:'like',has:'have',had:'have',told:'tell',taught:'teach',bought:'buy',went:'go',goes:'go',came:'come',comes:'come',forgot:'forget',opens:'open',plays:'play',played:'play',speaks:'speak',works:'work',worked:'work',ate:'eat',drank:'drink',tried:'try',showed:'show',shows:'show',asks:'ask',chose:'choose',looks:'look',walks:'walk',takes:'take',took:'take',lost:'lose',found:'find',barks:'bark',broke:'break',reads:'read',teaches:'teach',studies:'study',studied:'study',doubted:'doubt',explained:'explain',remembers:'remember',remembered:'remember',cooks:'cook',cooked:'cook',makes:'make',made:'make',gave:'give',called:'call',passed:'pass',met:'meet',arrived:'arrive',helped:'help',answered:'answer',swims:'swim',started:'start',starts:'start',loves:'love',loved:'love',saw:'see',said:'say',watches:'watch',discussed:'discuss',drives:'drive',belongs:'belong',agrees:'agree',failed:'fail',wears:'wear',brought:'bring',visited:'visit',invited:'invite'};
const STOP=new Set('a an the to is are was were am be does did not of for will it and i he she they we you my his her our their your him them us me'.split(' '));
function rnd(s){let h=2166136261;for(const c of s){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return()=>{h=Math.imul(h^h>>>15,2246822507)+1|0;return(h>>>0)/4294967296}}
function load(f,cls){let tip='',cond='',stop=new Set(),items=[],n=0;for(const l0 of fs.readFileSync(f,'utf8').split('\n')){const l=l0.trim();if(!l)continue;if(l.startsWith('#?')){cond=l.slice(2).trim();stop=new Set();continue}if(l.startsWith('#!')){tip=l.slice(2).trim();continue}if(l.startsWith('#-')){stop=new Set(l.slice(2).trim().toLowerCase().split(/[ ,]+/));continue}
 const p=[];let d=0,cur='';for(const ch of l){if(ch==='{')d++;if(ch==='}')d--;if(ch==='|'&&!d){p.push(cur);cur=''}else cur+=ch}p.push(cur);
 const[lv,k,h]=p;if(!/^[enh]$/.test(lv)||p.length<4)throw new Error(f+': '+l);
 let a=[];p.slice(3).forEach(s=>{const Q=/\?$/.test(s);sent(tok(s.replace(/[?]$/,'').trim())).forEach(x=>{x=x.replace(/\{([^{}]*)\}/g,(m,b)=>b.includes('|')?m:b);a.push(x+(Q?'?':'.'))})});
 a=[...new Set(a)];a.forEach(x=>{if(/[\/~%@#&;=]|\?\?/.test(x))console.log('🔴 기호 남음',x)});const first=cap(G.mkExp(a[0])[0].replace(/\s+/g,' ').replace(/ ([.,?])/g,'$1').trim());
 let hint=h.trim();if(!hint){const w=first.replace(/[.?,]/g,'').replace(/can't/g,'can').replace(/won't/g,'will').replace(/n't\b/g,'').replace(/\b(get|gets|got) up\b/g,'get_up').replace(/\btake care of\b/g,'take_care_of').replace(/\bgo to bed\b/g,'go_to_bed').replace(/\bevery day\b/g,'every_day').replace(/\bget off\b/g,'get_off').replace(/\bput on\b/g,'put_on').replace(/'s\b/g,'').split(' ').map((x,i)=>i===0&&!/^(I|[A-Z][a-z]+)$/.test(x)?x.toLowerCase():x).map((x,i)=>{const y=x.toLowerCase();return LEM[y]||(i===0&&!NAMES.has(x)&&x!=='I'?y:x)}).filter((x,i,A)=>!STOP.has(x.toLowerCase())&&!stop.has(x.toLowerCase())&&!NAMES.has(x.replace(/'s$/,''))&&!(x==='do'&&A[i-1]!=='to'));const u=[...new Set(w)],r=rnd(k);for(let i=u.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[u[i],u[j]]=[u[j],u[i]]}hint=u.join(',').replace(/_/g,' ')}
 // 자리를 옮긴 정답 하나 더 보여 주기
 let alt='';for(const x of a.slice(1)){const y=cap(G.mkExp(x)[0].replace(/\s+/g,' ').replace(/ ([.,?])/g,'$1').trim());if(y!==first){alt=y;break}}
 items.push({l:lv,k,h:hint.split(',').map(x=>x.trim()),a,z:first,y:alt,e:tip,c:cond})}return items}
const NAMES=new Set('Syd Tom Mina Minsu Jisu Mia Jack Jane Sam Ben Jin Anna Peter Emma Olivia Max Goldilocks Domingo Jennifer Chris Carlos Camila Amy Sumi Inho Alex David Lucy Hojin Jacob Minji Yuna Diego '.split(' '));
module.exports={load};
if(require.main===module&&process.argv[2]==='json'){for(const [k,fs2] of Object.entries({m1a:['to','ger','con'],e6b:['wh','to','pn','mv']})){const o={};fs2.forEach(f=>o['mk-'+f]=load(__dirname+`/src/${k}-${f}.txt`));fs.writeFileSync(process.argv[3]+`/mk_${k}.json`,JSON.stringify(o));console.log(k,Object.values(o).map(x=>x.length),JSON.stringify(o).length)}}
else if(require.main===module){const f=process.argv[2],I=load(f);const c={e:0,n:0,h:0};let mx=0,bad=0;const seen={},sz={};I.forEach((it,i)=>{c[it.l]++;const A=it.a.reduce((n,p)=>n+(p.match(/\{[^{}]*\}/g)||[]).reduce((m,g)=>m*g.split('|').length,1),0);mx=Math.max(mx,A);if(A>6000)console.log('너무 많음',A,it.k);if(seen[it.k]||sz[it.z]){console.log('겹침',it.k,it.z)}seen[it.k]=sz[it.z]=1;if(G.mkOk(it,it.z)!==1||(it.y&&G.mkOk(it,it.y)!==1)){bad++;console.log('채점 어긋남',it.z,it.y)}if(/[{}|~#@%&;=\/]/.test(it.z+it.y))console.log('기호 남음',it.z,it.y)});console.log(f,I.length,JSON.stringify(c),'최대 가지',mx,'어긋남',bad);I.forEach(it=>it.a.slice(0,1).forEach(p=>{(p.match(/\{\|the[^}]*\} \w+( \w+)?/g)||[]).forEach(x=>{if(!/s( \w+)?$/.test(x)&&!/ \w+s /.test(x+' '))console.log('관사?',x,'|',it.z)})}));if(process.argv[3])I.forEach((it,i)=>console.log(`${i+1}${it.l} ${it.k} [${it.h.join(' / ')}] ${it.z}${it.y?' ≈ '+it.y:''}`))}
