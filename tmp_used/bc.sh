#!/bin/bash
# build checks and make contact sheet per check
cd /home/claude/ucheck
for m in "$@"; do
  out=$(python3 build.py $m 2>&1 | grep -v "agent-proxy\|accounts.google\|If a host\|Allowed domains\|Use the Read\|^$\|^-") ; echo "$m: $out"
  f=$(ls -t pdf/*.pdf | head -1)
  rm -f /tmp/cc-*.png; pdftoppm -png -r 45 "$f" /tmp/cc
  python3 -c "
from PIL import Image;import glob
fs=sorted(glob.glob('/tmp/cc-*.png'));ims=[Image.open(f) for f in fs];w,h=ims[0].size
sh=Image.new('RGB',(w*len(ims),h),'white')
for i,im in enumerate(ims): sh.paste(im,(i*w,0))
sh.save('/tmp/v_$m.png')"
done
