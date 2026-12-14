import tags, fine, final_fine as ff
C={'P1':tags.P1,'P2':tags.P2,'P3':tags.P3}; F=ff.FINAL; SER=tags.SERIES
par={t:v[1] for t,v in fine.F.items()}; kids={}
for t,k in par.items(): kids.setdefault(k,set()).add(t)
LOST={(p,s,k) for p in C for s in SER for k in C[p][s] if k in kids and not (kids[k]&F[p][s])}
LOST.add(('P1','J22','surds'))   # Q28 exact trig: 3 of 4 marks are surd manipulation (teacher-checked)
G=[("h-relfreq","Probability",["prob","tree","without_rep","venn","rel_freq","freq_tree"]),("h-ratiocombine","Combining ratios",["ratio_combine"]),("h-expand","Expanding brackets",["expand_double","expand_triple"]),
("pct","% amounts & change",["pct_change"]),("h-lines","y = mx + c & plotting",["line_plot","line_mxc"]),("h-sequences","Sequences",["seq_linear","seq_quad","seq_geo"]),("h-measures","Speed, density & pressure",["speed","density_pressure"]),
("h-averages","Averages",["avg_list","avg_table"]),("h-volume","Volume",["vol_prism","vol_cone"]),("h-units","Units",["units"]),("equations","Linear equations",["solve_lin"]),("h-angles","Angle facts",["angles"]),
("h-solvequad","Solving quadratics",["quad_factor","quad_formula"]),("area","Area & perimeter",["area_perim"]),("indices","Index laws",["idx_laws"]),("h-bounds","Bounds",["bounds_ei","bounds_calc"]),
("h-proportion","Proportion",["prop_word","prop_eq"]),("fractions","Fractions",["frac_arith"]),("h-ratioshare","Sharing ratio",["ratio_share"]),("h-graphs","Graph shapes",["graph_plot","graph_sketch"]),
("h-reallife","Real-life graphs",["rg_dt","rg_vt","rg_curve"]),("h-cumfreq","Cum freq & box",["cum_freq","box_plots"]),("h-venn","Venn",["venn"]),("h-negidx","Negative indices",["idx_negfrac"]),
("h-inequalities","Linear inequalities",["ineq"]),("h-pythag","Pythagoras",["pythag"]),("h-circles","Circle theorems",["circle_th"]),("h-vectors","Vectors",["vec_column","vec_proof"]),
("h-algfrac","Algebraic fractions",["algfrac_simp","algfrac_add"]),("h-surds","Surds",["surd_simp","surd_rat"]),
("h-compound","Compound",["compound"]),("h-trig","SOHCAHTOA",["trig_right"]),("h-simul","Simultaneous",["simul","simul_quad"]),("rearrange","Rearranging",["rearrange_once","rearrange_twice"]),("h-trees","Trees",["tree"]),
("h-cts","Completing the square",["complete_sq"]),("h-histograms","Histograms",["histograms"]),("polygons","Polygons",["polygons"]),("reverse","Reverse %",["pct_reverse"]),("h-factorise","Factorising quadratics",["fact_quad1","fact_quad_a"]),
("h-perp","Parallel & perp",["line_parperp"]),("h-sinerule","Sine rule",["sine_rule"]),("h-bearings","Bearings",["bearings"]),("h-cosrule","Cosine rule",["cosine_rule"]),("h-area","Area rule",["area_sinc"])]
def count(ts):
    ts=set(ts); keysfull={k for k in {par[t] for t in ts} if kids[k]<=ts}; keysany={par[t] for t in ts}
    old=[(p,s) for p in C for s in SER if ts&F[p][s]]
    sure=[(p,s) for p in C for s in SER if (ts&F[p][s]) or any((p,s,k) in LOST for k in keysfull)]
    maybe=[(p,s) for p in C for s in SER if (ts&F[p][s]) or any((p,s,k) in LOST for k in keysany)]
    f=lambda L:(len(L),len({s for _,s in L}))
    return f(old),f(sure),f(maybe)
R={}
if __name__=="__main__":
    for slug,n,ts in G:
        o,s,m=count(ts); R[slug]=(s,m)
        print(f"{n:26s} old {o[0]:2d}/{o[1]:2d}  sure {s[0]:2d}/{s[1]:2d}  max {m[0]:2d}/{m[1]:2d}")
