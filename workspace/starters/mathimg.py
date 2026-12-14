import json,hashlib,os,matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
matplotlib.rcParams["mathtext.fontset"]="stix"
import sys; FN=sys.argv[1] if len(sys.argv)>1 else "starters.json"; D=json.load(open(FN)); os.makedirs("math",exist_ok=True)
import re
def big(t):
    out=[];i=0;depth=0
    while i<len(t):
        if t.startswith("^{",i):
            j=i+2;d=1
            while d: d+= (t[j]=="{")-(t[j]=="}"); j+=1
            out.append(t[i:j]); i=j; continue
        if t.startswith("\\frac",i): out.append("\\dfrac"); i+=5; continue
        out.append(t[i]); i+=1
    return "".join(out)
def render(tex,color):
    tex=big(tex)
    h=hashlib.md5((tex+color).encode()).hexdigest()[:10]; p=f"math/{h}.png"
    if not os.path.exists(p):
        f=plt.figure(figsize=(0.01,0.01)); f.text(0,0,f"${tex}$",fontsize=30,color=color)
        f.savefig(p,dpi=200,bbox_inches="tight",pad_inches=0.04,transparent=True); plt.close(f)
    return p
COL={"Good":"#1B7A3A","Great":"#A6600A","Killer":"#B3261E"}
for st in D["starters"]:
    for c in st:
        if c.get("m"): c["mimg"]=render(c["m"].replace("\\\\","\\"),"#16181D")
        if c.get("am"): c["aimg"]=render(c["am"].replace("\\\\","\\"),COL[c["level"]])
json.dump(D,open(FN,"w"),ensure_ascii=False,indent=1); print("rendered",len(os.listdir("math")))
