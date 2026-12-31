cd /home/claude/en1231; p=9890
for c in e5a e5b e6a e6b m1a m1b m1c h2a; do rm -rf site; if [ $c = h2a ]; then mkdir site; cp h2a/out/index.html site/; F=index.html; else cp -r /home/claude/o1231/T/$c site; cp $c/out/* site/; F=game.js; fi
python3 - site/$F <<'P'
import sys
f=sys.argv[1];s=open(f).read();a="var MANS=(function(){";assert s.count(a)==1
open(f,'w').write(s.replace(a,"window.__ev=function(s){return eval(s)};"+a))
P
p=$((p+1)); timeout 200 python3 /home/claude/m1231/tm.py $PWD/site $p $PWD/s_$c > $c.log 2>&1; done; echo done > fin
