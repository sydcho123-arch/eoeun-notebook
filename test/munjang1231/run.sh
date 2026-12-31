cd /home/claude/o1231/N; M=/home/claude/eoeun-notebook/tools/munjang1231
while read c id; do rm -rf $c/out $c/site; cp -r $c/live $c/out; python3 $M/patch.py $c/out $c /_blob/$id; node --check $c/out/sets.js && echo syntax ok
 for f in sets.js index.html; do python3 /home/claude/eoeun-tools/guard/guard_1222.py $c/live/$f $c/out/$f; done; python3 /home/claude/eoeun-notebook/tools/keepcheck.py $c $PWD/$c/out | tail -1
 cp -r ../T/$c $c/site; cp $c/out/* $c/site/; cp $M/out/mk_$c.json $c/site/_blob/$id
 python3 - $c <<'P'
import sys
p=f'/home/claude/o1231/N/{sys.argv[1]}/site/sets.js';s=open(p).read();a="window.__qzTabRender=tabRender;tabRender();";assert s.count(a)==1
open(p,'w').write(s.replace(a,"window.__ev2=function(s){return eval(s)};"+a))
P
done <<L
e5a 8c0b153219319d6ce37e93726e3c6c8f
e5b 815c52584fc3ef74e5bc6ffb9f0d75d4
e6a 48150177a473f3ffec96787c6264c896
L
