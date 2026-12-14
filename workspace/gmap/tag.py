import re,os,sys,json
sys.path.insert(0,'/home/claude/gmap')
from grades2 import H as GH, F as GF
from lists import secs, build
GC={2:"#4A4E57",3:"#4A4E57",4:"#2F7A3F",5:"#1B7A3A",6:"#2F6EB5",7:"#7A4FB5",8:"#B3261E",9:"#B3261E"}
def chip(g): return f'<span data-gtag="1" style="display: inline-block; font-size: 10px; font-weight: 700; line-height: 1.5; color: #FFFFFF; background: {GC[g]}; border-radius: 3px; padding: 0 5px; margin-right: 6px; vertical-align: 2px; white-space: nowrap; font-style: normal; text-transform: none; letter-spacing: 0">Grade {g}{"+" if g>=8 else ""}</span>'
def secbadge(g,core,tier="H"):
    plus = (tier=="H") or (tier=="F" and g<5)   # a section is a floor, not a ceiling; Foundation 5 is the top grade
    txt=f"Grade {g}{'+' if plus else ''} section"
    return f'<span data-gsec="1" style="display: inline-flex; align-items: center; margin-left: 10px; vertical-align: middle; font-size: 11px; font-weight: 700; line-height: 1.35; color: #FFFFFF; background: {GC[g]}; border-radius: 4px; padding: 1px 7px; white-space: nowrap; letter-spacing: 0; text-transform: none">{txt}</span>'
def clean(h):
    h=re.sub(r'<span data-gtag="1"[^>]*>[^<]*</span>','',h); h=re.sub(r'<span data-gsec="1"[^>]*>[^<]*</span>','',h); return h
def qnums(spec):
    out=[]
    for part in spec.split(","):
        part=part.strip()
        if "–" in part: a,b=part.split("–"); out+=list(range(int(a),int(b)+1))
        elif part.isdigit(): out.append(int(part))
    return out
QP=re.compile(r'(<p style="margin: 0; font-size: [\d.]+px; font-weight: 700; min-width: \d+px">)(\d+)\.(</p>)(<(?:div|p)[^>]*>)?')
def run(tier):
    base="/home/claude/hw/project/" if tier=="H" else "/home/claude/fw/project/"
    G=GH if tier=="H" else GF
    L,rank,core=build(tier)
    log=[]
    for s,(grades,tags) in G.items():
        files=[base+s+".dc.html"]+([base+s+"-p2.dc.html"] if os.path.exists(base+s+"-p2.dc.html") else [])
        S=secs(tier,s); c=core[s]
        # question tags: {qnum: grade}
        qt={}
        for key,lst in tags.items():
            sg=S[key][1] if isinstance(key,int) else dict(S)[key]
            for spec,gr,tp in lst:
                if gr!=sg and spec[0].isdigit():
                    for q in qnums(spec): qt[q]=gr
        si=0
        for f in files:
            h=clean(open(f).read())
            # section badges, in order of h2 occurrence, only for the sections in the map
            def hsub(m):
                nonlocal si
                out=m.group(0)
                if si<len(S):
                    g=S[si][1]
                    if g>c and not (tier=="F" and g<=3): out+=secbadge(g,c,tier)
                si+=1; return out
            h=re.sub(r'<h2[^>]*>(?:Good|Great|Killer)</h2>',hsub,h)
            def qsub(m):
                n=int(m.group(2))
                if n in qt and m.group(4):
                    log.append((s,n,qt[n])); return m.group(1)+m.group(2)+"."+m.group(3)+m.group(4)+chip(qt[n])
                return m.group(0)
            h=QP.sub(qsub,h)
            open(f,"w").write(h)
        missing=set(qt)-{n for x,n,_ in log if x==s}
        if missing: print("MISSING",s,sorted(missing))
    return log
if __name__=="__main__":
    for t in ("H","F"):
        lg=run(t); print(t,len(lg))
