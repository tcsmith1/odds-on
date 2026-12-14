import json,re,os,html as H
P='project/'
import json as _j
_R=_j.load(open('/home/claude/pos/higher_rank.json'))
_SK={"prob":"probability","ratio_combine":"combining & changing ratios","line_mxc":"y = mx + c","pct_change":"% of amounts & % change","expand_double":"expanding brackets","units":"unit conversions","solve_lin":"linear equations","angles":"angle facts","area_perim":"area & perimeter","idx_laws":"index laws","frac_arith":"fraction arithmetic","ratio_share":"sharing in a ratio","graph_sketch":"recognising graph shapes","bounds_ei":"error intervals","venn":"Venn diagrams","idx_negfrac":"negative & fractional indices","ineq":"linear inequalities","pythag":"Pythagoras","circle_th":"circle theorems","functions":"functions","trig_right":"SOH CAH TOA","vol_prism":"volume of prisms & cylinders","prop_eq":"proportion equations","alg_proof":"algebraic proof","transform":"rotate, reflect, translate","compound":"compound interest","density_pressure":"density & pressure","quad_factor":"solving quadratics by factorising","surd_simp":"simplifying surds","stdform":"standard form","seq_linear":"linear sequences","algfrac_add":"algebraic fractions","estim":"estimation","identities":"identities","primes_pfd":"prime factors","avg_table":"averages from tables","graph_trans":"graph transformations","fdp_convert":"fractions, decimals & %","simul":"simultaneous equations","tree":"tree diagrams","circ_area":"circle area & circumference","counting":"counting","circle_eq":"equation of a circle","complete_sq":"completing the square","histograms":"histograms","cum_freq":"cumulative frequency","pct_reverse":"reverse percentages","polygons":"angles in polygons","rearrange_once":"rearranging formulae","rg_dt":"distance-time & real-life graphs","vec_column":"column vectors","sim_areavol":"similar shapes","shape_props":"properties of shapes","exact_trig":"exact trig values","congruence":"congruence","sine_rule":"sine rule","cosine_rule":"cosine rule","area_sinc":"½ab sin C"}
TOP=[(r["sheet"],r["papers"],None) for r in _R if r["part"]=="Top 30"]
RANK={r["sheet"]:r["rank"] for r in _R}; LEAD={r["sheet"]:r for r in _R}
AL=set()
def NS(s_,n): return f"{n}"
OTH=[(r["sheet"],r["papers"],r["sit"]) for r in _R if r["part"]=="Part 2"]
OTHER=[o[0] for o in OTH]; OC={o[0]:o[1:] for o in OTH}
def pages(s):
    out=[s+".dc.html"]+([s+"-p2.dc.html"] if os.path.exists(P+s+"-p2.dc.html") else []); return out
KICK=r'(?:6★ crossover worksheet|Higher key topic worksheet|Higher Top \d+ · (?:No\. \d+|Paper 1 extra)|Higher: other key topic)'
FOOT=r'(?:No\. \d+ of the Higher Top 30[.·] [^<]*|Other key topic\. Lead skill[^<]*|Other key topic · [^<]*|Paired with [^<]*|Paper 1 extra: [^<]*|On \d+ of 45 papers\. Included because[^<]*|Higher key topic: assessed in every series, 2017–2026|Crossover topic: grade 4/5, Foundation &amp; Higher|No\. \d+ of the Higher Top \d+: [^<]*|Other key topic worth revising[^<]*|Other key topic: [^<]*)'
def title(s): return H.unescape(re.search(r'<h1[^>]*>(.*?)</h1>',open(P+s+".dc.html").read(),re.S).group(1))
for s,n,_ in TOP:
    for f in pages(s)+[s+"-answers.dc.html"]:
        t=open(P+f).read(); t=re.sub(KICK,f"Higher Top 30 · No. {RANK[s]}",t); L_=LEAD[s]; ft=f"No. {RANK[s]} of the Higher Top 30 · lead skill: {_SK[L_['lead']]}, {n}/45 papers, {L_['sit']}/15 sittings (2017–2025)"
        if s=="h-factorise": ft=f"Paired with Solving quadratics (No. {RANK[s]}): factorising is the step before solving by factorising"
        t=re.sub(FOOT,ft,t); open(P+f,"w").write(t)
for s in OTHER:
    for f in pages(s)+[s+"-answers.dc.html"]:
        t=open(P+f).read(); t=re.sub(KICK,"Higher: other key topic",t); L_=LEAD[s]; ft=f"Other key topic · lead skill: {_SK[L_['lead']]}, {OC[s][0]}/45 papers, {OC[s][1]}/15 sittings (2017–2025)"
        if s in ("h-sinerule","h-cosrule","h-area"): ft=f"On {OC[s][0]} of 45 papers. Included because the rule is on your formula sheet: since 2022, one of the three non-right-angled trig rules has come up in every series (7 of 7)"
        t=re.sub(FOOT,ft,t); open(P+f,"w").write(t)

P1PRI={r["sheet"]:r["p1"] for r in _R if r["p1"]>=13 and r["part"]!="OUT"}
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
    if s in seen: continue
    grp=[x for x,_,_ in TOP if RANK[x]==RANK[s]]; seen+=grp; name=" + ".join(title(x) for x in grp)
    rows+=row(f"{RANK[s]}.",name+(' <span style="background: #9A3412; color: #FFFFFF; border-radius: 4px; padding: 0 5px; font-size: 10px; font-weight: 700; letter-spacing: 0.05em">PAPER 1 ★★★★★</span>' if s in P1PRI else ""),f"{n}/45",(lambda z:z[0].upper()+z[1:])(_SK[LEAD[s]['lead']]))
ORW=[row(f'{RANK[s]}.',title(s)+(' <span style="background: #9A3412; color: #FFFFFF; border-radius: 4px; padding: 0 5px; font-size: 10px; font-weight: 700; letter-spacing: 0.05em">PAPER 1 ★★★★★</span>' if s in P1PRI else ''),f'{OC[s][0]}/45',f'{OC[s][1]}/15') for i,s in enumerate(OTHER)]; hh=-(-len(ORW)//2); orows1=''.join(ORW[:hh]); orows2=''.join(ORW[hh:])
th='<tr style="border-bottom: 1.5px solid #16181D"><th style="padding: 2px 6px"></th><th style="padding: 2px 6px; text-align: left">Worksheet</th><th style="padding: 2px 6px">Papers</th><th style="padding: 2px 6px; text-align: left">Lead skill</th></tr>'
C=f'''<div style="width: 794px; height: 1123px; box-sizing: border-box; padding: 36px 40px 28px; background: #FFFFFF; color: #16181D; font-family: Inter, sans-serif; display: flex; flex-direction: column; gap: 8px">
<header style="border-bottom: 3px solid #16181D; padding-bottom: 10px"><p style="margin: 0; font-size: 12px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #4A4E57">AQA 8300 Higher revision pack</p><h1 style="margin: 4px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: 30px; line-height: 1.05; font-weight: 700">Higher Top 30 & other key topics</h1></header>
<p style="margin: 0; font-size: 12px; line-height: 1.35; color: #2B2E35">Based only on the 45 Higher papers from June 2017 to June 2025. Each worksheet is ranked by its <b>lead skill</b>: the single skill on it that appeared on the most papers (then the most sittings). Skills share a worksheet only when one is a direct step towards the other, and grouping never moves a sheet up the list. Part 2 is every other sheet whose lead skill was on at least 12 of the 45 papers. Every sheet runs Good, Great, Killer, with Sparx codes and answers on a separate page.</p>
<div style="border: 2px solid #9A3412; background: #FDEDE7; border-radius: 8px; padding: 8px 12px; display: flex; flex-direction: column; gap: 3px"><p style="margin: 0; font-size: 13px; font-weight: 700; color: #9A3412">★★★★★ Paper 1 priority: revise these six first for the non-calculator paper</p><p style="margin: 0; font-size: 12px; color: #2B2E35">Probability, Combining ratios, Index laws, Fraction arithmetic, Negative &amp; fractional indices and Surds: each lead skill was on Paper 1 in at least 13 of the 15 sittings.</p></div>\n<h2 style="margin: 0; font-family: 'Space Grotesk', sans-serif; font-size: 19px; font-weight: 700">Part 1: the Top 30</h2>
<table style="border-collapse: collapse; font-size: 12px; line-height: 1.2">{th}{rows}</table>
<h2 style="margin: 4px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: 19px; font-weight: 700">Part 2: other key topics worth revising</h2>
<div style="display: flex; gap: 18px"><table style="border-collapse: collapse; font-size: 11.5px; line-height: 1.25; flex: 1">{orows1}</table><table style="border-collapse: collapse; font-size: 11.5px; line-height: 1.25; flex: 1">{orows2}</table></div>
<p style="margin: 0; font-size: 11.5px; color: #4A4E57">The sine rule, cosine rule and ½ab sin C are not key topics on frequency (together on 20 of 45 papers). They are included because all three are on the formula sheet (2022 to 2027), so there is nothing to memorise. Since the sheet arrived, at least one of them has come up in every series (7 of 7: June 2022 to June 2025, plus November).</p>
<footer style="margin-top: auto; display: flex; justify-content: space-between; font-size: 11px; color: #4A4E57; border-top: 1px solid #D5D2C6; padding-top: 6px"><span>Ranked by lead skill: papers out of 45, then sittings. Sheets with the same lead skill share a number.</span><span>Contents</span></footer></div>'''
tmpl=open(P+"h-expand.dc.html").read()
i=tmpl.index('<div style="width: 794px'); 
# find end of first page div by locating the script/style tail after it
j=tmpl.rindex('</div>',0,tmpl.index('</template>') if '</template>' in tmpl else len(tmpl))
open(P+"contents.dc.html","w").write(tmpl[:i]+C+tmpl[j+6:])
import guide
open(P+"guide.dc.html","w").write(open(P+"contents.dc.html").read().replace(C,guide.page(title)))
order=["contents","guide"]+[s for s,_,_ in TOP]+OTHER
json.dump(order,open("order29.json","w"))
work=["contents.dc.html","guide.dc.html"]+[f for s in order[2:] for f in pages(s)]
ans=[s+"-answers.dc.html" for s in order[2:]]
json.dump({"Higher Top 30 worksheets.pdf":work,"Higher Top 30 worksheets - answers.pdf":ans},open("sets29.json","w"))
# canvas
c=json.load(open(P+"canvas.json")); c["title"]="Higher Top 30 Worksheets"; B={}; O=[]
for i,s in enumerate(order):
    if s=="guide": continue
    fs=["contents.dc.html","guide.dc.html"] if s=="contents" else pages(s)+[s+"-answers.dc.html"]
    lab="Contents" if s=="contents" else ("Top 30 Paper 1 extra. " if s=="h-surds" else f"Top 30 No. {RANK[s]}. " if s in RANK else "Other: ")+title(s)
    for k,f in enumerate(fs):
        sfx=(" · Where do I start?" if k==1 else "") if s=="contents" else (" – answers" if f.endswith("-answers.dc.html") else (f" (page {k+1})" if len(fs)>2 else ""))
        B[f]={"x":k*874,"y":i*1243,"w":794,"h":1123,"title":lab+sfx,"paper":"a4"}; O.append(f)
c["boards"]=B; c["order"]=O; json.dump(c,open(P+"canvas.json","w"),ensure_ascii=False)
print(len(order),len(work),len(ans),len(O))
