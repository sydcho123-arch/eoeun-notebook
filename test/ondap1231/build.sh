cd /home/claude/o1231
for c in m1a e6b; do cp $c/live/{sets.js,game.js,index.html} $c/out/; python3 /home/claude/eoeun-notebook/tools/ondap1231/patch.py $c/out; node --check $c/out/sets.js
cp /home/claude/eoeun-$c/{sets.js,game.js,index.html} T/$c/; python3 /home/claude/eoeun-notebook/tools/ondap1231/patch.py T/$c
python3 - $c <<'P'
import sys
p=f'/home/claude/o1231/T/{sys.argv[1]}/sets.js';s=open(p).read();a="window.__qzTabRender=tabRender;tabRender();";assert s.count(a)==1
open(p,'w').write(s.replace(a,"window.__ev2=function(s){return eval(s)};"+a))
P
done
