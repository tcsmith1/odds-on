"""Post-Paper-1 calculator revision lists. TEACHER ONLY. Uses ONLY June 2026 Paper 1 (never Papers 2/3).
A skill is removed if any June 2026 Paper 1 question tested it (lead or secondary skill)."""
import os, sys, json, re
TIER=sys.argv[1]
# June 2026 Paper 1, question -> skills tested (read from sell/H1.txt and sell/F1.txt only)
H26={"1a":["seq_geo"],"1b":["seq_geo"],"2a":["fdp_convert"],"2b":["frac_arith"],"3":["quad_factor","fact_quad1"],
 "4":["one_of_another","units"],"5":["graph_plot"],"6":["pie_charts"],"7":["transform"],"9":["idx_laws"],"10":["stdform","fdp_convert"],
 "11":["ratio_share"],"12":["rel_freq","prob"],"13":["venn","prob"],"14":["area_perim"],"15":["estim"],"16":["cum_freq","box_plots"],
 "17":["circle_th"],"18":["rg_vt"],"19":["congruence"],"20":["rearrange_once"],"21":["expand_triple"],"22":["ratio_combine"],
 "23":["complete_sq"],"24":["idx_negfrac"],"25":["seq_quad"],"26":["surd_simp"]}
F26={"1":["written","frac_amt","powers"],"2":["bar","one_of"],"3":["place","neg","fdp"],"4":["time","money"],"5":["twoway","prob"],
 "6":["shape_props"],"7":["estim","round"],"8":["written"],"9":["neg","fdp"],"10":["ratio_simp","prob"],"11":["frac_arith","subst"],
 "12":["money"],"13":["pct_amt"],"14":["enlarge","perim"],"15":["realgraph","exchange"],"16":["angles"],"17":["one_of","units"],
 "18":["solve"],"19":["quadgraph"],"20":["reflect","rotate","translate"],"21":["notation"],"22":["idx"],"23":["frac_arith"],
 "24":["seq_next"],"25":["stdform","fdp"],"26":["ratio_share","ratio_part"],"27":["relfreq"]}
D="/home/claude/kt" if TIER=="Higher" else "/home/claude/fd"
gen="gen3.py" if TIER=="Higher" else "gen_f.py"
os.chdir(D); sys.path.insert(0,D); sys.path.insert(0,D+"/verify"); src=open(gen).read(); src=src[:src.index("files={}")]
g={"__name__":"x"}; exec(src,g)
F,CC=g["F"],g["CC"]
USED=sorted({k for v in (H26 if TIER=="Higher" else F26).values() for k in v})
bad=[k for k in USED if k not in F]; assert not bad, bad
g["STYLE"][0]=("#4B5563","#EEEEEA")
_th=g["tier_html"]
def tier_html(n,maxs,label,keys,pct,cont):
    if n: return _th(n,maxs,label,keys,pct,cont)
    ink,bg=g["STYLE"][0]
    return (f'<section style="display: flex; flex-direction: column; gap: 5px"><div style="display: flex; align-items: baseline; gap: 12px; border-bottom: 2px solid {ink}; padding-bottom: 2px">'
            f'<h2 style="margin: 0; font-size: 19px; color: {ink}; font-weight: 700">✓ Already on Paper 1</h2>'
            f'<p style="margin: 0; font-size: 14px; font-weight: 600; color: {ink}">{label}{" (continued)" if cont else ""}</p></div>'
            f'<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 5px">'+"".join(g["chip"](k,ink,bg,None) for k in keys)+'</div></section>')
g["tier_html"]=tier_html
_hd=g["header"]; g["header"]=lambda *a: _hd(*a).replace("max-width: 300px","max-width: 240px")
left=[k for k in F if k not in USED]
st=g["stars5"]; order=g["order"]
t=[(n,g["LAB5"][n],order([k for k in left if st(CC[k])==n],CC)) for n in (5,4,3,2,1)]
t=[x for x in t if x[2]]
refresh=order([k for k in USED if st(CC[k])==5],CC)
t.append((0,"but ★★★★★ on calculator papers too: give these a quick refresh",refresh))
tierw="Higher tier" if TIER=="Higher" else "Foundation tier"
files=g["build"]("PX" if TIER=="Higher" else "FX","Papers 2 &amp; 3: What's Left",f"AQA {TIER} · after the Paper 1 mock",
  "Skills tested on the Paper 1 mock are taken out. The rest are ranked from 30 calculator papers.",
  f"AQA GCSE Maths {TIER} · Papers 2 &amp; 3 after the Paper 1 mock · 30 calculator papers, 2017–2025",t,5,None,
  ["Every skill tested on the Paper 1 mock you have just sat has been taken out, so this list is the key content that has not been assessed yet. The rest is ranked by how often each skill was on either calculator paper (Paper 2 or 3) in the 15 sittings since 2017.",
   g["RULE5"],
   "Skills from Paper 1 can still come up again on Papers 2 and 3. The grey section lists the ones that are also ★★★★★ on calculator papers: a quick refresh is worth it.",
   g["CODES"]])
print(TIER,files,"removed",len(USED),"left",len(left),"refresh",len(refresh)); json.dump(files,open(f"/home/claude/afterp1/{TIER}.json","w"))
