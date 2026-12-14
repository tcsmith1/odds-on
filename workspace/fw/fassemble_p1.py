"""Foundation Paper 1 priority rule: lead skill on Paper 1 in at least 12 of 15 sittings, including at least 5 of the 7 since 2022."""
import json, os
_cwd=os.getcwd(); os.chdir('/home/claude/fd'); _g={}; exec(open('/home/claude/fd/final.py').read(),_g); os.chdir(_cwd)
REC={'J22','N22','J23','N23','J24','N24','J25'}
R=[r for r in json.load(open('/home/claude/fpos/frank.json')) if r['part']!='OUT']
P1={r['sheet'] for r in R if r['p1']>=12 and sum(r['lead'] in _g['FINAL']['P1'][x] for x in REC)>=5}
