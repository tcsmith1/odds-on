import json, re
from tags import *
from codes import KEY
exec(open("analyse.py").read().split("rows=[]")[0])  # reuse validation + prob union
N=len(SERIES)
calc={k:sum((k in P2[s]) or (k in P3[s]) for s in SERIES) for k in NAMES}
allp={k:sum((k in P1[s]) or (k in P2[s]) or (k in P3[s]) for s in SERIES) for k in NAMES}
NAMES.update({"prob":("Probability","any type, sum to 1"),"proportion":("Proportion","direct, inverse, y = kx²"),
 "graph_shapes":("Graph shapes","quadratic, cubic, 1/x"),"bounds":("Bounds","error intervals"),"rate_graphs":("Rate graphs","gradient, area under, v-t"),
 "straight_line":("Straight-line graphs","gradient, y = mx + c"),"frac_dec":("Fractions & decimals","× ÷ + −, mixed numbers"),
 "volume":("Volume & surface area","cylinders, cones, spheres"),"similar":("Similar shapes","length, area, volume"),
 "factorise":("Factorising","quadratics, DOTS"),"averages":("Averages & spread","mean, median, range"),"trig_3d":("3D Pythagoras & trig","line & plane angles"),
 "pct":("Percentages","% change, reverse %"),"quad_solve":("Solving quadratics","factorise or formula"),"indices":("Laws of indices","negative & fractional"),
 "surds":("Surds","simplify & rationalise"),"recur":("Recurring decimals","convert & prove"),"units":("Unit conversions","metric, area, volume"),
 "circle_th":("Circle theorems","tangents, cyclic quads"),"sequences":("Sequences","linear, quadratic, GP"),"area_perim":("Area & perimeter","compound shapes"),
 "counting":("Counting","product rule")})

STYLE = {6:("#7C2D12","#FBE3D8"),5:("#9A3412","#FDEDE7"),4:("#92400E","#FEF3C7"),3:("#1E4E7C","#E6EFF8"),2:("#1E6B41","#E5F3EA"),1:("#374151","#EEEEE8")}
HEAD = open("project/Main.dc.html").read().split("<header")[0]
def foot(text, n, tot, title):
    return f'''<footer style="margin-top: auto; display: flex; justify-content: space-between; font-size: 12px; color: #4B5563; border-top: 1px solid #D5D2C6; padding-top: 10px">
<span>{text}</span>
<span>Page {n} of {tot}</span>
</footer>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":794,"height":1123}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
def head(title):
    return re.sub(r"<title>.*?</title>", f"<title>{title}</title>", HEAD).replace("padding: 40px 40px 32px","padding: 36px 40px 28px").replace("gap: 18px","gap: 14px")
def tier(n, maxstars, label, keys, pct=None):
    ink,bg = STYLE[n if maxstars==6 else n+ (1 if n==5 else 0) if False else n]
    stars = "★"*n + "☆"*(maxstars-n)
    out=[f'<section style="display: flex; flex-direction: column; gap: 6px">',
         f'<div style="display: flex; align-items: baseline; gap: 12px; border-bottom: 2px solid {ink}; padding-bottom: 3px">',
         f'<h2 style="margin: 0; font-size: 22px; letter-spacing: 2px; color: {ink}; font-weight: 700" aria-label="{n} stars">{stars}</h2>',
         f'<p style="margin: 0; font-size: 14px; font-weight: 600; color: {ink}">{label}</p></div>',
         '<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px">']
    for k in keys:
        name,sub=NAMES[k]
        right = f'<p style="margin: 0; font-size: 15px; font-weight: 700; color: {ink}">{pct[k]}%</p>' if pct else ""
        out.append(f'<div style="background: {bg}; border-radius: 8px; padding: 5px 10px; height: 40px; box-sizing: border-box; display: flex; align-items: center; gap: 8px">'
                   f'<div style="flex: 1; min-width: 0; display: flex; flex-direction: column">'
                   f'<p style="margin: 0; font-size: 13px; line-height: 16px; font-weight: 600; color: #16213A; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{name}</p>'
                   + (f'<p style="margin: 0; font-size: 12px; line-height: 15px; font-weight: 700; letter-spacing: 0.02em; color: {ink}; white-space: nowrap">{" · ".join(KEY[k].split())}</p></div>{right}</div>' if KEY.get(k) else f'<p style="margin: 0; font-size: 12px; line-height: 15px; font-style: italic; color: #374151; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{sub} (no Sparx code)</p></div>{right}</div>'))
    out.append('</div></section>')
    return "\n".join(out)
def header(kicker, title, note):
    return f'''<header style="display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 3px solid #16213A; padding-bottom: 10px">
<div style="display: flex; flex-direction: column; gap: 4px">
<p style="margin: 0; font-size: 13px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #9A3412">{kicker}</p>
<h1 style="margin: 0; font-family: 'Space Grotesk', sans-serif; font-size: 36px; line-height: 1; font-weight: 700">{title}</h1>
</div>
<p style="margin: 0; font-size: 12px; line-height: 1.4; color: #374151; max-width: 300px; text-align: right">{note}</p>
</header>'''
def note(title, paras):
    ps="\n".join(f'<p style="margin: 0; font-size: 13px; line-height: 1.5">{p}</p>' for p in paras)
    return f'<section style="display: flex; flex-direction: column; gap: 8px; background: #F7F7F2; border-radius: 10px; padding: 16px 20px">\n<h2 style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: 19px; font-weight: 700">{title}</h2>\n{ps}\n</section>'
def order(keys, score): return sorted(keys, key=lambda k:(-score[k], NAMES[k][0]))

# ---------- Calculator sheet (5 stars, out of 15 series, either calculator paper) ----------
def cstar(c): return 5 if c>=13 else 4 if c>=8 else 3 if c>=6 else 2 if c>=2 else 1 if c>=1 else 0
C={n:order([k for k in NAMES if cstar(calc[k])==n], calc) for n in range(1,6)}
STYLE5={5:STYLE[5],4:STYLE[4],3:STYLE[3],2:STYLE[2],1:STYLE[1]}
lab={5:"Most likely to appear",4:"More likely than not",3:"Roughly 50/50",2:"Less likely",1:"Least likely to appear"}
ckick="AQA GCSE Maths · Higher tier · January 2027"
cnote="Calculator papers. Ratings count how often each topic appeared on Paper 2 or Paper 3 in every series since 2017. A guide, not a guarantee."
cfoot="AQA GCSE Maths Higher · Papers 2 & 3 (calculator) · based on 30 papers, June & November 2017–2025"
c1=head("Calculator Key Topics – page 1")+header(ckick,"Calculator Papers Key Topics",cnote)+"\n"+tier(5,5,lab[5],C[5])+"\n"+tier(4,5,lab[4],C[4])+"\n"+foot(cfoot,1,2,"")
c2=head("Calculator Key Topics – page 2")+tier(3,5,lab[3],C[3])+"\n"+tier(2,5,lab[2],C[2])+"\n"+tier(1,5,lab[1],C[1])+"\n"+note("How the stars were decided",[
 "Every question on 30 calculator papers (Paper 2 and Paper 3; 9 June and 6 November series, 2017–2025) was tagged by topic. Each series has two calculator papers, so a topic counts once per series if it was on either.",
 "<strong>★★★★★</strong> in 13 or more of the 15 series. <strong>★★★★</strong> in 8 to 12. <strong>★★★</strong> in 6 or 7. <strong>★★</strong> in 2 to 5. <strong>★</strong> once.",
 "Paper 2 and Paper 3 were compared topic by topic. No topic showed a difference big enough to be more than chance, so they share one list.",
 "Exact trig values have never appeared on a calculator paper. They belong to Paper 1, so learn them for that.",
 "The U-codes are Sparx Maths topic codes. Type one into Sparx to practise that topic."])+"\n"+foot(cfoot,2,2,"")

# ---------- All-topics frequency sheet (6 stars, % of 15 series, any paper) ----------
pc={k:round(100*allp[k]/N) for k in NAMES}
def astar(p): return 6 if p>=90 else 5 if p>=80 else 4 if p>=60 else 3 if p>=40 else 2 if p>=20 else 1
A={n:order([k for k in NAMES if allp[k]>0 and astar(pc[k])==n], allp) for n in range(1,7)}
alab={6:"90% or more of exam series",5:"80% to 89%",4:"60% to 79%",3:"40% to 59%",2:"20% to 39%",1:"Under 20%"}
akick="AQA GCSE Maths · Higher tier · all three papers"
anote="How often each topic has appeared in an exam series (Papers 1, 2 and 3 together), June and November 2017–2025."
afoot="AQA GCSE Maths Higher · Papers 1, 2 & 3 · 45 papers across 15 exam series, 2017–2025"
a1=head("Every Topic Ranked – page 1")+header(akick,"Every Topic, Ranked",anote)+"\n"+tier(6,6,alab[6],A[6],pc)+"\n"+tier(5,6,alab[5],A[5],pc)+"\n"+foot(afoot,1,2,"")
a2=head("Every Topic Ranked – page 2")+tier(4,6,alab[4],A[4],pc)+"\n"+tier(3,6,alab[3],A[3],pc)+"\n"+tier(2,6,alab[2],A[2],pc)+"\n"+tier(1,6,alab[1],A[1],pc)+"\n"+note("How to read the percentages",[
 "An exam series is one sitting of all three papers, in June or November. There have been 15 Higher series since 2017. 100% means the topic was on at least one of the three papers in every series.",
 "Every question on all 45 papers was tagged by topic. A question can count towards more than one topic (a compound-shape question that needs Pythagoras counts for both).",
 "The U-codes are Sparx Maths topic codes. Type one into Sparx to practise that topic."])+"\n"+foot(afoot,2,2,"")

for fn,html in (("Calc1.dc.html",c1),("Calc2.dc.html",c2),("All1.dc.html",a1),("All2.dc.html",a2)):
    open("project/"+fn,"w").write(html)
for n in range(5,0,-1): print("CALC",n,len(C[n]),[f"{NAMES[k][0]}({calc[k]})" for k in C[n]])
for n in range(6,0,-1): print("ALL",n,len(A[n]),[f"{NAMES[k][0]} {pc[k]}%" for k in A[n]])
