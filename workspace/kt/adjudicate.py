# Outcome of checking every series-level disagreement against the question text.
from tags_b import B1,B2,B3
ACCEPT = {  # second pass was right: topic was on that series' paper(s)
 "one_of_another":"J19 J21 J23 N18 N22", "shape_props":"J20 J21 J22 J23 N18", "estim":"J19", "surds":"N17",
 "graph_trans":"J17 J19 N22", "units":"J22 N17 N23", "bestbuy":"J21 N18", "simul":"N22", "alg_proof":"N24",
 "scale_draw":"J18 N19 N23", "solve_lin":"J18 N23", "angles":"J18 N22", "trig_right":"J18 N19", "sine_cos":"N17",
 "area_perim":"J21", "loci":"J24", "exact_trig":"J21", "circles":"J18", "vectors":"J23", "tree":"N19", "box_plots":"J18",
}
REMOVE = {"rearrange":"J25"}   # mine was wrong (rearranging the sine rule is not the rearranging-formulae topic)
EXTRA = [("pythag","N18","P3")]  # similar-triangles question needing Pythagoras (first-pass text)
def apply(P1,P2,P3):
    log=[]
    for k,ss in ACCEPT.items():
        for s in ss.split():
            for name,mine,b in (("P1",P1,B1),("P2",P2,B2),("P3",P3,B3)):
                if k in b[s] and k not in mine[s]: mine[s].add(k); log.append(f"+ {k} {s} {name}")
    for k,ss in REMOVE.items():
        for s in ss.split():
            for name,mine in (("P1",P1),("P2",P2),("P3",P3)):
                if k in mine[s]: mine[s].discard(k); log.append(f"- {k} {s} {name}")
    for k,s,p in EXTRA:
        {"P1":P1,"P2":P2,"P3":P3}[p][s].add(k); log.append(f"+ {k} {s} {p}")
    for D in (P1,P2,P3):          # a 3D Pythagoras/trig question always uses Pythagoras
        for s in D:
            if "trig_3d" in D[s]: D[s].add("pythag")
    return log
