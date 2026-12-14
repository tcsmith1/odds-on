# Final fine-grained tags: third (fine) pass, reconciled with the audited topic-level tags.
import tags, tags_b, fine
from tags_f import F1,F2,F3
F=fine.F; S=tags.SERIES
par={k:v[1] for k,v in F.items()}
kids={}
for k,p in par.items(): kids.setdefault(p,[]).append(k)
M={"P1":tags.P1,"P2":tags.P2,"P3":tags.P3}; FF={"P1":F1,"P2":F2,"P3":F3}; BB={"P1":tags_b.B1,"P2":tags_b.B2,"P3":tags_b.B3}
FINAL={p:{} for p in M}; log=[]
for D in (F1,F2,F3):
    for x in D:
        if 'recur_proof' in D[x]: D[x].discard('recur_proof'); D[x].add('recur_convert')
for p in M:
    for s in S:
        out=set()
        for k in FF[p][s]:
            pp=par[k]
            if pp=="prob" or pp in M[p][s] or pp in BB[p][s]: out.add(k)      # topic confirmed by an earlier pass
            else: log.append(("rejected",p,s,k))
        for c in M[p][s]:                                                      # audited topic with no subtopic tagged
            if c!="prob" and not any(par[k]==c for k in out) and len(kids[c])==1:
                out.add(kids[c][0]); log.append(("added",p,s,kids[c][0]))
        if out & {"tree","without_rep","rel_freq","freq_tree","venn"}: out.add("prob")
        if "trig_3d" in out: out.add("pythag")
        FINAL[p][s]=out

# Verified question-by-question (19 Nov): avg_list = mean/median/range/IQR problems not from a table/graph
AVG_KEEP={"P1":{"J23","J24","J25","N17","N24"},"P2":{"J18","J20","J22","N22"},"P3":{"J17","J19","J21","J24","N18","N22"}}
for p in FINAL:
    for s in FINAL[p]:
        FINAL[p][s].discard("avg_list")
        if s in AVG_KEEP[p]: FINAL[p][s].add("avg_list")
