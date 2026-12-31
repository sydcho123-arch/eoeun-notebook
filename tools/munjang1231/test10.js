const G=require('./grade.js'),S=require('./sample10.js');let bad=0,N=0;
S.forEach((it,i)=>{const all=[...new Set(it.a.flatMap(G.mkExp))];const w=all[0].replace(/[^\w' ]/g,'').split(' ').length;
 all.forEach(x=>{[x,x.toLowerCase().replace(/[.,]/g,''),x.replace(/ /,''),x.toUpperCase()+' ',x.replace(/,/g,' , ').replace('.',' !'),x.replace(/does not/,"doesn't").replace(/do not/,'don’t').replace(/is going/,"'s going").replace(/ 's/,"'s").replace(/dream is/,"dream's").replace(/^It is/,"It's")].forEach(v=>{N++;if(!G.mkOk(it,v)){bad++;console.log('맞는데 틀림',v)}})});
 it.no.forEach(v=>{N++;if(G.mkOk(it,v)){bad++;console.log('틀린데 맞음',v)}});
 console.log(i+1,it.lv,w+'단어','정답',all.length+'가지','|',all.slice(0,60).filter((_,k)=>k%Math.max(1,Math.floor(all.length/5))==0).join(' // '))});
console.log('검사',N,'어긋남',bad);
