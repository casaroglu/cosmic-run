# bash pva.sh outdir WxH spp range range ... (parallel)
cd ~/cizgi/paintroom-plane; O=$1; Z=$2; N=$3; shift 3
for r in "$@"; do (LITE=1 ENG=EEVEE nice -n 5 blender -b -P anim.py -- $O $Z $N $r 2>&1 | grep -E "Error|line [0-9]|^F|ready" | tail -${T:-5}) & done; wait
