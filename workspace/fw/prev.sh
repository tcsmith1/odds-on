#!/bin/bash
# usage: prev.sh slug1,slug2  -> pdf/pv-*.jpg
cd /home/claude/fw; L=""
for s in ${1//,/ }; do for f in $s.dc.html $s-p2.dc.html $s-answers.dc.html; do [ -f project/$f ] && L="$L\"$f\","; done; done
python3 render.py "{\"prev.pdf\":[${L%,}]}" >/dev/null && cd pdf && rm -f pv-*.jpg && pdftoppm -jpeg -r ${2:-70} prev.pdf pv && ls pv-*
