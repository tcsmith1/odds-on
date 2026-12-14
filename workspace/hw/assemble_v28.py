import json,re,os,html as H
P='project/'
TOP=[("h-relfreq",45,"Probability"),("h-ratiocombine",37,"Combining ratios"),("h-lines",37,"y = mx + c and plotting"),("percentages",36,"Percentages of amounts"),("pctchange",36,"Percentage change"),
("h-expand",35,"Expanding brackets"),("h-sequences",33,"Sequences"),("h-measures",33,"Speed, density & pressure"),("h-averages",31,"Averages"),("h-volume",30,"Volume"),("h-units",30,"Units"),("equations",30,"Linear equations"),
("h-angles",30,"Angle facts"),("h-solvequad",30,"Solving quadratics"),("area",29,"Area & perimeter"),("indices",28,"Index laws"),("h-proportion",28,"Direct & inverse proportion"),("fractions",28,"Fractions"),
("h-bounds",27,"Bounds"),("h-ratioshare",27,"Sharing in a ratio"),("h-graphs",27,"Recognising graph shapes"),("h-reallife",25,"Real-life graphs"),("h-algfrac",25,"Algebraic fractions"),
("h-cumfreq",24,"Cumulative frequency & box plots"),("h-venn",24,"Venn diagrams"),("h-negidx",23,"Negative & fractional indices"),("h-inequalities",23,"Linear inequalities"),("h-pythag",23,"Pythagoras"),
("h-circles",22,"Circle theorems"),("h-vectors",22,"Vectors"),("h-functions",22,"Functions"),("h-surds",18,"Surds")]
AL=set()
RANK={}; k=0
for s_,_,_ in TOP:
    if s_!="pctchange": k+=1
    RANK[s_]=k
RANK["h-surds"]="+"
def NS(s_,n): return (f"at least {n}" if s_ in AL else f"{n}")
OTH=[("h-fdp",25,13),("h-trig",21,14),("h-compound",20,15),("h-primes",20,15),("h-circlearea",20,15),("h-simul",19,15),("rearrange",19,14),("h-stdform",18,14),("h-identities",17,13),("h-trees",16,13),("h-cts",15,13),("h-histograms",14,14),("reverse",14,12),("polygons",14,11),("h-exacttrig",12,12),("h-perp",12,11),("h-factorise",12,8),("h-sinerule",11,10),("h-bearings",9,9),("h-cosrule",9,9),("h-area",6,6)]
OTHER=[o[0] for o in OTH]; OC={o[0]:o[1:] for o in OTH}
def pages(s):
    out=[s+".dc.html"]+([s+"-p2.dc.html"] if os.path.exists(P+s+"-p2.dc.html") else []); return out
KICK=r'(?:6★ crossover worksheet|Higher key topic worksheet|Higher Top \d+ · (?:No\. \d+|Paper 1 extra)|Higher: other key topic)'
FOOT=r'(?:Paper 1 extra: [^<]*|On \d+ of 45 papers\. Included because[^<]*|Higher key topic: assessed in every series, 2017–2026|Crossover topic: grade 4/5, Foundation &amp; Higher|No\. \d+ of the Higher Top \d+: [^<]*|Other key topic worth revising[^<]*|Other key topic: [^<]*)'
def title(s): return H.unescape(re.search(r'<h1[^>]*>(.*?)</h1>',open(P+s+".dc.html").read(),re.S).group(1))
for s,n,_ in TOP:
    for f in pages(s)+[s+"-answers.dc.html"]:
        t=open(P+f).read(); t=re.sub(KICK,"Higher Top 30 · Paper 1 extra" if s=="h-surds" else f"Higher Top 30 · No. {RANK[s]}",t); ft=f"No. {RANK[s]} of the Higher Top 30: on {NS(s,n)} of the 45 Higher papers, June 2017 to June 2025"
        if s=="h-surds": ft="Paper 1 extra: below the cut-off (18 of 45 papers), but on Paper 1 in all 15 sittings"
        t=re.sub(FOOT,ft,t); open(P+f,"w").write(t)
for s in OTHER:
    for f in pages(s)+[s+"-answers.dc.html"]:
        t=open(P+f).read(); t=re.sub(KICK,"Higher: other key topic",t); ft=f"Other key topic: on {OC[s][0]} of 45 papers and in {OC[s][1]} of 15 sittings, June 2017 to June 2025"
        if s=="h-identities": ft="Other key topic: on 17 of 45 papers, but in every sitting since June 2019"
        if s=="h-exacttrig": ft="Other key topic: on 12 of 45 papers, and every one was Paper 1 (12 of 15 sittings)"
        if s in ("h-sinerule","h-cosrule","h-area"): ft=f"On {OC[s][0]} of 45 papers. Included because the rule is on your formula sheet: since 2022, one of the three non-right-angled trig rules has come up in every series (7 of 7)"
        t=re.sub(FOOT,ft,t); open(P+f,"w").write(t)

P1PRI={"h-relfreq":15,"h-surds":15,"indices":14,"fractions":14,"h-ratiocombine":13,"h-negidx":13,"h-fdp":13}
NAME='<p style="margin: 0; font-size: 12px; color: #4A4E57; text-align: right; white-space: nowrap">Name ____________________</p></header>'
def badge(n): return ('<div style="display: flex; flex-direction: column; align-items: flex-end; gap: 1px; background: #9A3412; color: #FFFFFF; border-radius: 6px; padding: 5px 10px 6px">'
    '<p style="margin: 0; font-size: 12px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; white-space: nowrap"><span style="letter-spacing: 1px">★★★★★</span>&nbsp; Paper 1 priority</p>'
    f'<p style="margin: 0; font-size: 11px; white-space: nowrap">On Paper 1 in {n} of 15 sittings. Revise before Paper 1.</p></div>')
import re as _re
for s_,n in P1PRI.items():
    for f in pages(s_):
        t=open(P+f).read()
        t=_re.sub(r'<div style="display: flex; align-items: flex-end; gap: 14px">(<div style="display: flex; flex-direction: column; align-items: flex-end; gap: 1px; background: #9A3412.*?</div>)?'+_re.escape(NAME[:-9])+'</div></header>',NAME,t,flags=_re.S)
        assert NAME in t, f
        t=t.replace(NAME,'<div style="display: flex; align-items: flex-end; gap: 14px">'+badge(n)+NAME[:-9]+'</div></header>')
        open(P+f,"w").write(t)
# contents page
def row(a,b,c,d,bold=False):
    w="700" if bold else "400"
    return f'<tr><td style="padding: 0 6px; font-weight: 700; text-align: right">{a}</td><td style="padding: 0 6px; font-weight: {w}">{b}</td><td style="padding: 0 6px; text-align: center">{c}</td><td style="padding: 0 6px; color: #4A4E57">{d}</td></tr>'
seen=[]; rows=""
for s,n,name in TOP:
    rows+=row(f"{RANK[s]}" if s=="h-surds" else f"{RANK[s]}.",name+(' <span style="background: #9A3412; color: #FFFFFF; border-radius: 4px; padding: 0 5px; font-size: 10px; font-weight: 700; letter-spacing: 0.05em">PAPER 1 ★★★★★</span>' if s in P1PRI else ""),(f"{n}+/45" if s in AL else (f"{n}/45+" if s=="h-surds" else f"{n}/45")),title(s))
ORW=[row(f'{i+1}.',title(s)+(' <span style="background: #9A3412; color: #FFFFFF; border-radius: 4px; padding: 0 5px; font-size: 10px; font-weight: 700; letter-spacing: 0.05em">PAPER 1 ★★★★★</span>' if s in P1PRI else ''),f'{OC[s][0]}/45',f'{OC[s][1]}/15') for i,s in enumerate(OTHER)]; hh=-(-len(ORW)//2); orows1=''.join(ORW[:hh]); orows2=''.join(ORW[hh:])
th='<tr style="border-bottom: 1.5px solid #16181D"><th style="padding: 2px 6px"></th><th style="padding: 2px 6px; text-align: left">Topic</th><th style="padding: 2px 6px">Papers</th><th style="padding: 2px 6px; text-align: left">Worksheet</th></tr>'
C=f'''<div style="width: 794px; height: 1123px; box-sizing: border-box; padding: 36px 40px 28px; background: #FFFFFF; color: #16181D; font-family: Inter, sans-serif; display: flex; flex-direction: column; gap: 8px">
<header style="border-bottom: 3px solid #16181D; padding-bottom: 10px"><p style="margin: 0; font-size: 12px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #4A4E57">AQA 8300 Higher revision pack</p><h1 style="margin: 4px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: 30px; line-height: 1.05; font-weight: 700">Higher Top 30 & other key topics</h1></header>
<p style="margin: 0; font-size: 12px; line-height: 1.35; color: #2B2E35">The Top 30 are the topics on the most Higher papers from June 2017 to June 2025 (15 sittings, 45 papers), each on at least 22 papers and in at least 14 of the 15 sittings. +Surds misses the paper cut-off but has been on Paper 1 in every sitting, so it is added as a Paper 1 extra. Related skills are grouped into one worksheet, and a paper counts once if any skill in the group appears. Every sheet runs Good, Great, Killer, with Sparx codes on each band and answers on a separate page.</p>
<div style="border: 2px solid #9A3412; background: #FDEDE7; border-radius: 8px; padding: 8px 12px; display: flex; flex-direction: column; gap: 3px"><p style="margin: 0; font-size: 13px; font-weight: 700; color: #9A3412">★★★★★ Paper 1 priority: revise these seven first for the non-calculator paper</p><p style="margin: 0; font-size: 12px; color: #2B2E35">Probability, Surds, Index laws, Fractions, Combining ratios, Negative &amp; fractional indices and (from Part 2) Fractions, decimals &amp; recurring decimals were each on Paper 1 in at least 13 of the 15 sittings.</p></div>\n<h2 style="margin: 0; font-family: 'Space Grotesk', sans-serif; font-size: 19px; font-weight: 700">Part 1: the Top 30</h2>
<table style="border-collapse: collapse; font-size: 12px; line-height: 1.2">{th}{rows}</table>
<h2 style="margin: 4px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: 19px; font-weight: 700">Part 2: other key topics worth revising</h2>
<div style="display: flex; gap: 18px"><table style="border-collapse: collapse; font-size: 11.5px; line-height: 1.25; flex: 1">{orows1}</table><table style="border-collapse: collapse; font-size: 11.5px; line-height: 1.25; flex: 1">{orows2}</table></div>
<p style="margin: 0; font-size: 11.5px; color: #4A4E57">The sine rule, cosine rule and ½ab sin C are not key topics on frequency (together on 20 of 45 papers). They are included because all three are on the formula sheet (2022 to 2027), so there is nothing to memorise. Since the sheet arrived, at least one of them has come up in every series (7 of 7: June 2022 to June 2025, plus November).</p>
<footer style="margin-top: auto; display: flex; justify-content: space-between; font-size: 11px; color: #4A4E57; border-top: 1px solid #D5D2C6; padding-top: 6px"><span>Rank by papers out of 45; ties share the order shown</span><span>Contents</span></footer></div>'''
tmpl=open(P+"h-expand.dc.html").read()
i=tmpl.index('<div style="width: 794px'); 
# find end of first page div by locating the script/style tail after it
j=tmpl.rindex('</div>',0,tmpl.index('</template>') if '</template>' in tmpl else len(tmpl))
open(P+"contents.dc.html","w").write(tmpl[:i]+C+tmpl[j+6:])
order=["contents"]+[s for s,_,_ in TOP]+OTHER
json.dump(order,open("order28.json","w"))
work=["contents.dc.html"]+[f for s in order[1:] for f in pages(s)]
ans=[s+"-answers.dc.html" for s in order[1:]]
json.dump({"Higher Top 30 worksheets.pdf":work,"Higher Top 30 worksheets - answers.pdf":ans},open("sets28.json","w"))
# canvas
c=json.load(open(P+"canvas.json")); c["title"]="Higher Top 30 Worksheets"; B={}; O=[]
for i,s in enumerate(order):
    fs=[s+".dc.html"] if s=="contents" else pages(s)+[s+"-answers.dc.html"]
    lab="Contents" if s=="contents" else ("Top 30 Paper 1 extra. " if s=="h-surds" else f"Top 30 No. {RANK[s]}. " if s in RANK else "Other: ")+title(s)
    for k,f in enumerate(fs):
        sfx="" if s=="contents" else (" – answers" if f.endswith("-answers.dc.html") else (f" (page {k+1})" if len(fs)>2 else ""))
        B[f]={"x":k*874,"y":i*1243,"w":794,"h":1123,"title":lab+sfx,"paper":"a4"}; O.append(f)
c["boards"]=B; c["order"]=O; json.dump(c,open(P+"canvas.json","w"),ensure_ascii=False)
print(len(order),len(work),len(ans),len(O))
