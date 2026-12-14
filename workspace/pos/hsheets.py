"""Higher worksheet -> skills it teaches. Rule 1 (grouping): skills share a sheet only if one is a direct step
towards the other. Rule 2 (ranking): a sheet's place comes from its LEAD skill = its most frequent single skill
(papers out of 45, then sittings). Sheets that teach the same lead skill share a rank.
Part 2 = sheets whose lead skill is on at least 12 of 45 papers. Stated exception: the sine rule, cosine rule
and 1/2 ab sin C (all on the formula sheet)."""
SHEETS={
 "h-relfreq":["prob","rel_freq","freq_tree"], "h-trees":["tree","without_rep"], "h-venn":["venn"],
 "h-ratiocombine":["ratio_combine"], "h-ratioshare":["ratio_share"],
 "h-lines":["line_mxc","line_plot"], "h-perp":["circle_eq","line_parperp"],
 "percentages":["pct_change"], "pctchange":["pct_change","one_of_another"], "reverse":["pct_reverse"], "h-compound":["compound"],
 "h-expand":["expand_double","expand_triple"], "h-solvequad":["quad_factor","quad_formula"], "h-factorise":["quad_factor","fact_quad1","fact_quad_a","fact_dots","fact_common"],
 "h-cts":["complete_sq"], "h-identities":["identities"],
 "h-units":["units"], "equations":["solve_lin"], "h-angles":["angles"], "polygons":["polygons"], "area":["area_perim"],
 "indices":["idx_laws"], "h-negidx":["idx_negfrac"], "fractions":["frac_arith","one_of_another"], "h-fdp":["fdp_convert","recur_convert"],
 "h-graphs":["graph_sketch","graph_plot","exponential"], "h-bounds":["bounds_ei","bounds_calc"], "h-inequalities":["ineq"],
 "h-pythag":["pythag"], "h-trig":["trig_right","trig_3d"], "h-exacttrig":["exact_trig"], "h-circles":["circle_th"], "h-functions":["functions"],
 "h-volume":["vol_prism","vol_cone"], "h-proportion":["prop_eq","prop_word"], "h-measures":["density_pressure","speed"],
 "h-surds":["surd_simp","surd_rat"], "h-stdform":["stdform"], "h-sequences":["seq_linear","seq_quad","seq_geo"], "h-algfrac":["algfrac_add","algfrac_simp"],
 "h-primes":["primes_pfd","hcf_lcm"], "h-averages":["avg_table","avg_list"], "h-simul":["simul","simul_quad"], "h-circlearea":["circ_area","arc_sector"],
 "h-histograms":["histograms"], "h-cumfreq":["cum_freq","box_plots"], "rearrange":["rearrange_once","rearrange_twice"],
 "h-reallife":["rg_dt","rg_vt","rg_curve"], "h-vectors":["vec_column","vec_proof"],
 "h-sinerule":["sine_rule"], "h-cosrule":["cosine_rule"], "h-area":["area_sinc"],
 # new sheets
 "h-transform":["transform","enlarge"], "h-algproof":["alg_proof"], "h-estim":["estim"], "h-graphtrans":["graph_trans"],
 "h-counting":["counting"], "h-similar":["sim_areavol","sim_length"], "h-shapes":["shape_props"], "h-congruence":["congruence"],
}
FORMULA_EXC={"h-sinerule","h-cosrule","h-area"}
