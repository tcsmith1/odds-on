# Source-checked final tags: final_fine.FINAL plus additions confirmed against the question papers (verify/decisions.py)
import copy, sys
sys.path.insert(0,'/home/claude/kt/verify')
from final_fine import FINAL as F0
import decisions as D
FINAL=copy.deepcopy(F0)
for p,s,t,ev in D.ADD:
    FINAL[p][s].add(t)
    if t in {"tree","without_rep","rel_freq","freq_tree","venn"}: FINAL[p][s].add("prob")
