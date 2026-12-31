cd /home/claude/en1231; rm -f fin
one(){ c=$1; p=$2; S=site_$c; rm -rf $S; if [ $c = h2a ]; then mkdir $S; cp h2a/out/index.html $S/; F=index.html; else cp -r /home/claude/o1231/T/$c $S; cp $c/out/* $S/; F=game.js; fi
python3 - $S/$F <<'P'
import sys
f=sys.argv[1];s=open(f).read();a="var MANS=(function(){";assert s.count(a)==1
open(f,'w').write(s.replace(a,"window.__ev=function(s){return eval(s)};"+a))
P
timeout 550 python3 /home/claude/m1231/t4.py $PWD/$S $p $PWD/s_$c $3 > $c.log 2>&1; }
for c in $*; do p=$((9700+RANDOM%200)); one $c $p $([ $c = h2a ] && echo h2a); done; echo done > fin
