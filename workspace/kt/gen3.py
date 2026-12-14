import re, json
import sys; sys.path.insert(0,"verify")
from final2 import FINAL
from fine import F
from tags import SERIES as S
N=len(S)
def cnt(k,ps): return sum(any(k in FINAL[p][s] for p in ps) for s in S)
P1C={k:cnt(k,["P1"]) for k in F}; CC={k:cnt(k,["P2","P3"]) for k in F}; AC={k:cnt(k,["P1","P2","P3"]) for k in F}
STYLE={6:("#7C2D12","#FBE3D8"),5:("#9A3412","#FDEDE7"),4:("#92400E","#FEF3C7"),3:("#1E4E7C","#E6EFF8"),2:("#1E6B41","#E5F3EA"),1:("#374151","#EEEEE8")}
HEAD=open("project/Main.dc.html").read().split("<header")[0]
HEAD=HEAD.replace("padding: 40px 40px 32px","padding: 36px 40px 28px").replace("gap: 18px","gap: 10px")
PAGE_H=1123-36-28; ROW=41; TIER_HEAD=30; GAP=10
def head(t): return re.sub(r"<title>.*?</title>",f"<title>{t}</title>",HEAD)
import json as _json
sys.path.insert(0,"/home/claude/pos"); from hsheets import SHEETS as _SH
_RK={r["sheet"]:r["rank"] for r in _json.load(open("/home/claude/pos/higher_rank.json")) if r["part"]!="OUT"}
SHEET={}
for _s,_ks in sorted(_SH.items(),key=lambda x:_RK.get(x[0],999)):
    if _s in _RK:
        for _k in _ks: SHEET.setdefault(_k,f"No. {_RK[_s]}")
def chip(k,ink,bg,pct):
    name,_,codes=F[k]
    sh=SHEET.get(k); tag=(f'<span style="font-size: 10.5px; font-weight: 700; color: {ink}; border: 1px solid {ink}; border-radius: 4px; padding: 0 4px; white-space: nowrap">{sh}</span>' if sh else "")
    pc=f'<span style="display: flex; gap: 5px; align-items: baseline">{tag}'+(f'<span style="font-size: 13px; font-weight: 700; color: {ink}">{pct}%</span>' if pct is not None else "")+'</span>'
    cl=(f'<p style="margin: 0; font-size: 12px; line-height: 15px; font-weight: 700; letter-spacing: 0.02em; color: {ink}; white-space: nowrap; overflow: hidden">{" · ".join(codes.split())}</p>' if codes
           else '<p style="margin: 0; font-size: 12px; line-height: 15px; font-style: italic; color: #374151">no Sparx code</p>')
    line2=f'<div style="display: flex; justify-content: space-between; align-items: baseline; gap: 6px">{cl}{pc}</div>'
    return (f'<div style="background: {bg}; border-radius: 8px; padding: 2px 9px; height: 36px; box-sizing: border-box; display: flex; align-items: center">'
            f'<div style="flex: 1; min-width: 0; display: flex; flex-direction: column"><p style="margin: 0; font-size: 12.5px; letter-spacing: -0.01em; line-height: 16px; font-weight: 600; color: #16213A; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{name}</p>{line2}</div></div>')
def tier_html(n,maxs,label,keys,pct,cont):
    ink,bg=STYLE[n]; stars="★"*n+"☆"*(maxs-n)
    return (f'<section style="display: flex; flex-direction: column; gap: 5px"><div style="display: flex; align-items: baseline; gap: 12px; border-bottom: 2px solid {ink}; padding-bottom: 2px">'
            f'<h2 style="margin: 0; font-size: 22px; letter-spacing: 2px; color: {ink}; font-weight: 700" aria-label="{n} stars">{stars}</h2>'
            f'<p style="margin: 0; font-size: 14px; font-weight: 600; color: {ink}">{label}{" (continued)" if cont else ""}</p></div>'
            f'<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 5px">'+"".join(chip(k,ink,bg,pct[k] if pct else None) for k in keys)+'</div></section>')
def header(kick,title,note):
    return (f'<header style="display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 3px solid #16213A; padding-bottom: 10px">'
            f'<div style="display: flex; flex-direction: column; gap: 4px"><p style="margin: 0; font-size: 13px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #9A3412">{kick}</p>'
            f'<h1 style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: 36px; line-height: 1; font-weight: 700">{title}</h1></div>'
            f'<p style="margin: 0; font-size: 12px; line-height: 1.4; color: #374151; max-width: 300px; text-align: right">{note}</p></header>')
def notes(paras):
    ps="".join(f'<p style="margin: 0; font-size: 11.5px; line-height: 1.38">{p}</p>' for p in paras)
    return f'<section style="display: flex; flex-direction: column; gap: 4px; background: #F7F7F2; border-radius: 10px; padding: 9px 14px"><h2 style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: 16px; font-weight: 700">How the stars were decided</h2>{ps}</section>'
def foot(txt,i,n):
    return (f'<footer style="margin-top: auto; display: flex; justify-content: space-between; font-size: 12px; color: #4B5563; border-top: 1px solid #D5D2C6; padding-top: 8px"><span>{txt}</span><span>Page {i} of {n}</span></footer></div></x-dc>'
            '<script type="text/x-dc" data-dc-script data-props=\'{"$preview":{"width":794,"height":1123}}\'>\nclass Component extends DCLogic {\nrenderVals() {\nreturn {};\n}\n}\n</script>\n</body>\n</html>\n')
FORCE=True
def build(prefix,title,kick,hnote,ftxt,tiers,maxs,pct,note_paras):
    # tiers: list of (stars,label,keys). Paginate rows; tiers can continue onto the next page.
    pages=[[]]; used=82  # page 1 starts below the header
    for n,label,keys in tiers:
        i=0; cont=False
        while i<len(keys):
            room=PAGE_H-used-30-GAP-TIER_HEAD  # leave room for footer
            rows=max(0,room//ROW)
            if rows<1: pages.append([]); used=0; continue
            take=keys[i:i+rows*3]; pages[-1].append(tier_html(n,maxs,label,take,pct,cont))
            r=-(-len(take)//3); used+=TIER_HEAD+r*ROW+GAP; i+=len(take); cont=True
    nh=40+26*len(note_paras)
    if PAGE_H-used-30 < nh and not FORCE: pages.append([]); used=0
    pages[-1].append(notes(note_paras))
    out=[]
    for i,blocks in enumerate(pages,1):
        html=head(f"{title} – page {i}")+(header(kick,title,hnote) if i==1 else "")+"\n".join(blocks)+foot(ftxt,i,len(pages))
        fn=f"{prefix}{i}.dc.html"; open("project/"+fn,"w").write(html); out.append(fn)
    return out
def stars5(c): return 5 if c>=13 else 4 if c>=8 else 3 if c>=6 else 2 if c>=2 else 1 if c>=1 else 0
def order(keys,score): return sorted(keys,key=lambda k:(-score[k],F[k][0]))
LAB5={5:"Most likely to appear",4:"More likely than not",3:"Roughly 50/50",2:"Less likely",1:"Least likely to appear"}
RULE5="<strong>★★★★★</strong> in 13 or more of the 15 sittings. <strong>★★★★</strong> in 8 to 12. <strong>★★★</strong> in 6 or 7. <strong>★★</strong> in 2 to 5. <strong>★</strong> once."
METHOD="Every question was read three separate times and tagged by skill, and the readings were reconciled. Every disputed tag was then checked against the question paper itself. A question that tests two skills counts for both."
CODES="The U-codes are Sparx Maths topic codes: type one into Sparx to practise that skill. A tag such as <strong>No. 6</strong> is the worksheet number in the Higher revision pack (Top 30 first, then Part 2). One worksheet can cover several skills, so its count can be higher than any single skill here."
files={}
t=[(n,LAB5[n],order([k for k in F if stars5(P1C[k])==n],P1C)) for n in (5,4,3,2,1)]
files["P1"]=build("NC","Paper 1 Key Topics","AQA GCSE Maths · Higher tier · January 2027","Non-calculator. Ratings come from every June and November Paper 1 since 2017. A guide, not a guarantee.",
  "AQA GCSE Maths Higher · Paper 1 (non-calculator) · 15 papers, June & November 2017–2025",t,5,None,
  ["Based on all 15 Paper 1 Higher papers (9 June, 6 November, 2017–2025). November papers count the same as June: same specification, examiners and format.",RULE5,METHOD,CODES])
t=[(n,LAB5[n],order([k for k in F if stars5(CC[k])==n],CC)) for n in (5,4,3,2,1)]
files["CALC"]=build("CA","Calculator Papers Key Topics","AQA GCSE Maths · Higher tier · January 2027","Papers 2 and 3. Ratings count how often each skill appeared on either calculator paper in every sitting since 2017.",
  "AQA GCSE Maths Higher · Papers 2 & 3 (calculator) · 30 papers, June & November 2017–2025",t,5,None,
  ["Based on 30 calculator papers. Each sitting has two calculator papers, so a skill counts once per sitting if it was on either. Paper 2 and Paper 3 showed no consistent difference, so they share one list.",RULE5,METHOD,"Exact trig values have never appeared on a calculator paper: learn them for Paper 1.",CODES])
pc={k:round(100*AC[k]/N) for k in F}
def stars6(p): return 6 if p>=90 else 5 if p>=80 else 4 if p>=60 else 3 if p>=40 else 2 if p>=20 else 1
LAB6={6:"90% or more of sittings",5:"80% to 89%",4:"60% to 79%",3:"40% to 59%",2:"20% to 39%",1:"Under 20%"}
t=[(n,LAB6[n],order([k for k in F if AC[k]>0 and stars6(pc[k])==n],AC)) for n in (6,5,4,3,2,1)]
files["ALL"]=build("AL","Every Skill, Ranked","AQA GCSE Maths · Higher tier · all three papers","How often each skill appeared in a sitting (Papers 1, 2 and 3 together), June and November 2017–2025.",
  "AQA GCSE Maths Higher · Papers 1, 2 & 3 · 45 papers across 15 sittings, 2017–2025",t,6,pc,
  ["A sitting is one set of all three papers, in June or November. There have been 15 Higher sittings since 2017. 100% means the skill was on at least one of the three papers every time.",METHOD,CODES])
json.dump(files,open("pages.json","w")); print(files)
print("P1 stars:",{n:len([k for k in F if stars5(P1C[k])==n]) for n in range(6)})
