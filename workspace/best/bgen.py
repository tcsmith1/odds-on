"""Best of the rest: topic blocks (2 Good, 2 Great, 2 Killer), 2 topics per page, 4 per double-sided sheet."""
import sys, os, json, importlib
sys.path.insert(0,'/home/claude/fw'); sys.path.insert(0,'/home/claude/hw')
from genh import HEAD, TAIL, header, grid
COL={"Good":"#1B7A3A","Great":"#A35F00","Killer":"#B3261E"}
def _counts():
    c={}
    cwd=os.getcwd(); os.chdir('/home/claude/fd'); sys.path.insert(0,'/home/claude/fd'); g={}; exec(open('/home/claude/fd/final.py').read(),g); os.chdir(cwd)
    c['F']=(g['FINAL'],g['S'])
    os.chdir('/home/claude/kt'); sys.path.insert(0,'/home/claude/kt'); from final2 import FINAL as H; os.chdir(cwd)
    c['H']=(H,sorted({s for p in H for s in H[p]}))
    return c
CNT=_counts()
def papers(tier,skills):
    if not skills: return 0
    F,S=CNT[tier]; return sum(1 for p in F for s in S if s in F[p] and set(skills)&set(F[p][s]))
def T(title,spec,skills,codes,G,R,K,cols=(2,2,2),fs=13,grow=(1,1,1),acols=2,note=None,weight=1):
    for lv,x in (("G",G),("R",R),("K",K)):
        for q in x: assert len(q)==2,(title,lv,q)
    return dict(title=title,spec=spec,skills=skills,codes=codes,G=G,R=R,K=K,cols=cols,fs=fs,grow=grow,acols=acols,note=note,weight=weight)
def chip(t,tier):
    n=papers(tier,t['skills'])
    freq=t['note'] or (f"on {n} of 45 papers, 2017–2025" if n else "spec topic: not on a 2017–2025 paper")
    cd=f" · Sparx {t['codes']}" if t['codes'] else " · no Sparx code"
    return f'<p style="margin: 0; font-size: 11px; font-weight: 600; color: #4A4E57; white-space: nowrap; border: 1px solid #C9C6BA; border-radius: 4px; padding: 1px 6px">Spec {t["spec"]} · {freq}{cd}</p>'
def block(t,start,tier,ans=False):
    h=(f'<div style="display: flex; align-items: baseline; justify-content: space-between; gap: 10px; border-bottom: 2px solid #16181D; padding-bottom: 3px">'
       f'<h2 style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: {20 if not ans else 16}px; font-weight: 700">{t["title"]}</h2>'+(chip(t,tier) if not ans else "")+'</div>')
    rows=""; n=start
    for lv,key,c,gr in (("Good","G",t['cols'][0],t['grow'][0]),("Great","R",t['cols'][1],t['grow'][1]),("Killer","K",t['cols'][2],t['grow'][2])):
        qs=[q if not ans else a for q,a in t[key]]
        cc=t['acols'] if ans else c
        rows+=(f'<div style="display: flex; gap: 10px; flex: {'none' if ans else gr}; min-height: 0">'
               f'<p style="margin: {"4px" if not ans else "2px"} 0 0; width: 52px; flex-shrink: 0; font-family: \'Space Grotesk\', sans-serif; font-size: {15 if not ans else 13}px; font-weight: 700; color: {COL[lv]}">{lv}</p>'
               + grid(qs,n,cc,t['fs'] if not ans else 11.5,ans) + '</div>')
        n+=len(qs)
    return (f'<section style="display: flex; flex-direction: column; gap: {5 if not ans else 2}px; flex: {'none' if ans else t['weight']}; min-height: 0">{h}{rows}</section>'), n
def footer(l,r): return f'<footer style="display: flex; justify-content: space-between; font-size: 11px; color: #4A4E57; border-top: 1px solid #D5D2C6; padding-top: 6px"><span>{l}</span><span>{r}</span></footer>'
TIERN={"F":"Foundation","H":"Higher"}
def build(sid,sh,tier):
    pages=sh['pages']; n=1; files=[]; allb=[]
    for pi,pg in enumerate(pages):
        body=""
        for t in pg:
            b,n2=block(t,n,tier); body+=b; allb.append((t,n)); n=n2
        kick=f"Best of the rest · {TIERN[tier]} · Sheet {sid} · page {pi+1} of {len(pages)}"
        h=HEAD.format(title=f"{sid} {sh['title']}"+(f" (page {pi+1})" if len(pages)>1 else ""))+header(kick,sh['title'],"Name ____________________")+body+footer(f"Best of the rest · {TIERN[tier]}","Answers on a separate sheet" if pi==len(pages)-1 else "Continued overleaf")+TAIL
        f=f"{sid}{'' if pi==0 else '-p'+str(pi+1)}.dc.html"; open("project/"+f,"w").write(h); files.append(f)
    ab="".join(block(t,st,tier,True)[0] for t,st in allb)
    a=HEAD.format(title=f"{sid} {sh['title']} – answers")+header(f"Answers · Best of the rest · {TIERN[tier]} · Sheet {sid}",sh['title'],"")+ab+'<div style="flex: 1"></div>'+footer(f"Best of the rest · {TIERN[tier]}","Answer sheet")+TAIL
    open(f"project/{sid}-answers.dc.html","w").write(a)
    return files,[f"{sid}-answers.dc.html"]
if __name__=="__main__":
    for mod in sys.argv[1].split(","):
        M=importlib.import_module(mod)
        for sid,sh in M.S.items():
            w,a=build(sid,sh,M.TIER); print("built",sid,sum(len(t[k]) for p in sh['pages'] for t in p for k in "GRK"),"qs",w)
