cd /home/claude/o1231; M=/home/claude/eoeun-notebook/tools/munjang1231
for c in m1a e6b; do rm -rf T2/$c; cp -r /home/claude/eoeun-$c T2/$c; rm -rf T2/$c/.git; cp $M/out/mk_$c.json T2/$c/a/; python3 $M/patch.py T2/$c $c a/mk_$c.json; node --check T2/$c/sets.js; python3 - $c <<'P'
import sys
p=f'/home/claude/o1231/T2/{sys.argv[1]}/sets.js';s=open(p).read();a="window.__qzTabRender=tabRender;tabRender();"
open(p,'w').write(s.replace(a,"window.__ev2=function(s){return eval(s)};"+a))
P
done
