import json,statistics as st
Q=json.load(open('/home/claude/pos/questions.json'))
S={'h-relfreq','h-ratiocombine','h-lines','percentages','pctchange','h-expand','h-units','equations','h-angles','area','indices','fractions','h-negidx','h-surds'}
STAR={'h-relfreq','h-ratiocombine','indices','fractions','h-negidx','h-surds'}
sits=sorted({q['sit'] for q in Q})
for name,SS in (("Big10+5star",S),("5star only",STAR)):
  print(name)
  for p in ("P1","P2","P3"):
    anym=[sum(q['marks'] for q in Q if q['sit']==t and q['paper']==p and set(q['sheets'])&SS) for t in sits]
    prim=[sum(q['marks'] for q in Q if q['sit']==t and q['paper']==p and q['sheets'] and q['sheets'][0] in SS) for t in sits]
    print(" ",p,"any:",sorted(anym),"median",st.median(anym)," | lead:",sorted(prim),"median",st.median(prim))
