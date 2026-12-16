#!/bin/bash
# render + encode chapters given as args (default all)
cd "$(dirname "$0")"; L=${@:-$(ls -d ch[0-9][0-9] | sort)}
for c in $L; do (cd $c && rm -rf frames && mkdir frames && ~/cizgi/.venv/bin/python tools/render.py . frames > render.log 2>&1) && ./encode_chapter.sh $c; done
