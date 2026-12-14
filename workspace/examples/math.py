import json,hashlib,os,matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
matplotlib.rcParams.update({"mathtext.fontset":"custom","mathtext.rm":"Carlito","mathtext.it":"Carlito:italic","mathtext.bf":"Carlito:bold","font.family":"Carlito"})
COL={"Good":"#1B7A3A","Great":"#A6600A","Killer":"#B3261E"}
os.makedirs("math",exist_ok=True); D=json.load(open("examples.json"))
def render(t,color,bold):
    h=hashlib.md5((t+color+str(bold)).encode()).hexdigest()[:10]; p=f"math/{h}.png"
    if not os.path.exists(p):
        f=plt.figure(figsize=(0.01,0.01)); f.text(0,0,t,fontsize=30,color=color,fontweight="bold" if bold else "normal")
        f.savefig(p,dpi=200,bbox_inches="tight",pad_inches=0.03,transparent=True); plt.close(f)
    from PIL import Image; w,h=Image.open(p).size; return {"img":p,"w":w,"h":h}
for t in D.values():
    for e in t["ex"]:
        out=[]
        for l in e["a"]:
            fin=l.startswith("!"); l=l.lstrip("!")
            d={"text":l,"final":fin}
            if "$" in l: d.update(render(l,COL[e["level"]] if fin else "#2B2E35",fin))
            out.append(d)
        e["al"]=out
json.dump(D,open("examples.json","w"),ensure_ascii=False,indent=1); print("math ok")
