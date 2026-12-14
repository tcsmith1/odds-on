"""Collect Foundation batches (fb*.py), add metadata, render maths and figures -> foundation.json"""
import json, hashlib, os, importlib, re
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
matplotlib.rcParams.update({"mathtext.fontset":"custom","mathtext.rm":"Carlito","mathtext.it":"Carlito:italic","mathtext.bf":"Carlito:bold","font.family":"Carlito"})
from PIL import Image
import ffigs as figs
COL={"Good":"#1B7A3A","Great":"#A6600A","Killer":"#B3261E"}
os.makedirs("math",exist_ok=True)
def render(t,color,bold):
    h=hashlib.md5((t+color+str(bold)+"v2").encode()).hexdigest()[:10]; p=f"math/{h}.png"
    if not os.path.exists(p):
        with matplotlib.rc_context({"mathtext.default":"bf"} if bold else {}):
            f=plt.figure(figsize=(0.01,0.01)); f.text(0,0,t,fontsize=30,color=color,fontweight="bold" if bold else "normal")
        f.savefig(p,dpi=200,bbox_inches="tight",pad_inches=0.03,transparent=True); plt.close(f)
    w,h=Image.open(p).size; return {"img":p,"w":w,"h":h}
R=json.load(open("/home/claude/fpos/frank.json"))
FM=json.load(open("/tmp/fws/meta.json"))
TOPR=[r for r in R if r["part"]=="Top 30"]           # 31 sheets, ranks 1..30 (tie at 30)
META={i+1:r for i,r in enumerate(TOPR)}             # key 31 = Fraction operations
NAMES={}
ALL={}
for b in sorted(f[:-3] for f in os.listdir(".") if re.fullmatch(r"fb\d+\.py",f)):
    m=importlib.import_module(b); ALL.update(m.T)
for t,tp in ALL.items():
    r=META[t]; tp["papers"]=r["papers"]; tp["sittings"]=r["sit"]; tp["p1"]=FM[r["sheet"]][4]; tp.setdefault("label",str(r["rank"]))
    assert tp["name"]==r["title"], (t,tp["name"],r["title"])
    NAMES[str(t)]=[r["title"],r["papers"],tp["p1"],tp["label"]]
    assert len(tp["ex"])==6 and [e["level"] for e in tp["ex"]]==["Good","Good","Great","Great","Killer","Killer"], t
    for e in tp["ex"]:
        e["ql"]=[dict(text=q, **(render(q,"#16181D",False) if "$" in q else {})) for q in e["q"]]
        al=[]
        for l in e["a"]:
            fin=l.startswith("!"); l=l.lstrip("!"); d={"text":l,"final":fin}
            if "$" in l: d.update(render(l,COL[e["level"]] if fin else "#2B2E35",fin))
            al.append(d)
        e["al"]=al
        if e.get("fig"):
            figs.make(e["fig"]); w,h=Image.open(f"fig/{e['fig']}.png").size; e["figwh"]=[w,h]
json.dump({str(k):ALL[k] for k in sorted(ALL)},open("foundation.json","w"),ensure_ascii=False,indent=1)
json.dump(NAMES,open("foundation_names.json","w"),ensure_ascii=False,indent=1)
print("topics",sorted(ALL))
