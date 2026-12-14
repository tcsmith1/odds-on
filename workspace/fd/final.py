exec(open('/home/claude/fd/recon.py').read())
exec(open('/home/claude/fd/verd.py').read())
import json
P=json.load(open('/home/claude/fd/adj_prompts.json'))
FINAL={p:{} for p in PA}
for p in PA:
    for s in S:
        tags=set(PA[p][s])|set(PB[p][s])
        key=f"{p}_{s}"
        if key in P and P[key][1]:
            for k,v in zip(P[key][1],V[key]):
                if v=='N': tags.discard(k)
                else: tags.add(k)
        FINAL[p][s]=tags
# transformations from AQA mark schemes
for k in ("reflect","rotate","translate","enlarge"):
    for p,s in [("P1","J24"),("P2","J20"),("P2","J21"),("P2","N17"),("P2","N23"),("P3","N18")]: FINAL[p][s].discard(k)
FINAL["P1"]["J24"].add("enlarge"); FINAL["P2"]["J20"]|={"reflect","rotate"}; FINAL["P2"]["J21"].add("enlarge")
FINAL["P2"]["N17"].add("enlarge"); FINAL["P2"]["N23"].add("rotate"); FINAL["P3"]["N18"].add("rotate")
FINAL["P1"]["N24"].add("scale")   # Q16 accurate scale drawing
FINAL["P3"]["N24"].add("interest")
def count(ps,k): return sum(any(k in FINAL[p][s] for p in ps) for s in S)
