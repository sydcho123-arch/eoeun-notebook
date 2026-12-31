import sys
for d,S,G in (('m1a','sets.js','game.js'),('e6b','sets.js','game.js'),('h2a','index.html','index.html')):
    p='/home/claude/vo/VT/'+d+'/'
    for f,a,b in ((S,'window.__qzTabRender=function(){tabRender();voRender()}','window.__ev2=function(s){return eval(s)};'),(G,'window.__bst=function(){return BT};','window.__ev=function(s){return eval(s)};')):
        s=open(p+f,encoding='utf-8',newline='').read();assert s.count(a)==1,(d,f,s.count(a))
        if b not in s: s=s.replace(a,b+a if 'ev2' in b else a+b)
        open(p+f,'w',encoding='utf-8',newline='').write(s)
