"""Draft question -> pack code tags from the existing keyword classifiers. Output reviewed by hand in tags_H.py / tags_F.py."""
import sys, json, re
sys.path.insert(0,'../pos'); sys.path.insert(0,'../fpos')
import classify as HC, fclassify as FC
W='/home/user/odds-on/workspace'
def nums(rk,od):
    R={r['sheet']:r for r in json.load(open(f'{W}/{rk}'))}; o=json.load(open(f'{W}/{od}'))[2:]
    return {s:R[s]['rank'] for s in o}
HN=nums('pos/higher_rank.json','hw/order29.json'); FN=nums('fpos/frank.json','fw/forder.json')
FN.update({'f-errint':FN['f-rounding'],'f-density':FN['f-speed'],'f-sequences':'30s','f-fracarith':'30f'})
for tier,C,N,folder in (("H",HC,HN,"pos"),("F",FC,FN,"fpos")):
    import glob,os
    out=[]
    for f in sorted(glob.glob(f'{W}/{folder}/P?_*.txt')):
        p,s=os.path.basename(f)[:-4].split('_')
        for l in open(f):
            if not l.strip(): continue
            q,mk,top=l.strip().split('|')
            codes=[]
            for sh in C.classify(top):
                c=f"T{N[sh]}" if sh in N else f"?{sh}"
                if c not in codes: codes.append(c)
            out.append(f"{p}_{s}|{q}|{mk}|{top}|{' '.join(codes)}")
    open(f'draft_{tier}.txt','w').write("\n".join(out)+"\n")
    print(tier,len(out),sum(1 for x in out if x.endswith('|')),'unmapped',sum(1 for x in out if '?' in x.split('|')[-1]),'unknown sheet')
