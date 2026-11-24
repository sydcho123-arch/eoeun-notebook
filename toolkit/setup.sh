#!/bin/bash
# 새 대화방에서 필기장·쇼츠·문제 도구를 원래 경로로 복원
set -e
T=$(cd "$(dirname "$0")" && pwd)
mkdir -p /home/claude/work/{note7,note8,fonts,logofix,m1b_q} /home/claude/sh/mk/{s,out} /home/claude/sh/gen /home/claude/bgm2
cp $T/note8/*.py /home/claude/work/note8/
cp $T/note8/note7_ca.html /home/claude/work/note7/ca.html
cp $T/logofix/* /home/claude/work/logofix/
cp $T/quiz/*.py /home/claude/work/m1b_q/
cp $T/shorts/*.py /home/claude/sh/mk/; [ -f $T/shorts/page.html ] && cp $T/shorts/page.html /home/claude/sh/mk/
[ -f $T/shorts/gen_rpo.py ] && cp $T/shorts/gen_rpo.py /home/claude/sh/gen/
cp $T/bgm/newbgm.py /home/claude/bgm2/
cp $T/fonts_package.json /home/claude/work/fonts/package.json
cd /home/claude/work/fonts && npm install --silent
pip install --break-system-packages -q playwright numpy pillow 2>/dev/null || true
python3 -m playwright install chromium >/dev/null 2>&1 || true
which ffmpeg pdftoppm >/dev/null || echo "ffmpeg / poppler-utils 설치 필요"
echo "복원 완료"
