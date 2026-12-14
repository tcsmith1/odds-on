#!/bin/bash
# mont.sh slugs  -> pdf/m.jpg (question pages only, 2 per row)
cd /home/claude/fw; L=""
for s in ${1//,/ }; do for f in $s.dc.html $s-p2.dc.html; do [ -f project/$f ] && L="$L\"$f\","; done; done
python3 render.py "{\"m.pdf\":[${L%,}]}" >/dev/null && cd pdf && rm -f mm-*.jpg && pdftoppm -jpeg -r ${2:-62} m.pdf mm && montage mm-*.jpg -tile 2x -geometry +4+4 m.jpg && echo done
