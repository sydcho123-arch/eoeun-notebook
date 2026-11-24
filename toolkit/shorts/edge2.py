import sys,subprocess,io
from PIL import Image
import numpy as np
v=sys.argv[1]; bad=0
raw=subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-i',v,'-vf','fps=1','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
imgs=raw.split(b'\x89PNG\r\n\x1a\n')[1:]
for i,b in enumerate(imgs):
    a=np.array(Image.open(io.BytesIO(b'\x89PNG\r\n\x1a\n'+b)).convert('L')).astype(int)
    for name,strip in (('오른쪽',a[:,-6:]),('왼쪽',a[:,:6])):
        if (strip<110).sum()>6: print(f'WARN {i}s {name} 잘림 의심'); bad+=1
print('edge OK' if not bad else f'edge 경고 {bad}건')
