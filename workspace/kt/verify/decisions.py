# Source-checked decisions on disputed tags. ADD: (paper, series, fine_tag, evidence). DROP: rejected tags confirmed not present.
ADD=[]; KEEP_REJ=[]; Q=[]
def add(p,s,t,ev): ADD.append((p,s,t,ev))
def rej(p,s,t,ev): KEEP_REJ.append((p,s,t,ev))
def query(p,s,t,ev): Q.append((p,s,t,ev))
add("P1","J23","surd_simp","Q22 a=√2, b=√18 match expressions")
add("P1","J23","algfrac_add","Q27 average speed 2ab/(a+b) from 30/a + 30/b")
add("P1","J23","sim_length","Q15 trapezium diagonals: similar/congruent triangles true/false")
add("P1","J22","surd_simp","Q28 (cos30 sin45 tan60)^2: surd manipulation (teacher-checked)")
add("P1","J17","surd_simp","Q29 4tan60/(2sin45 - tan45) into c/(a-b): surd manipulation")
rej("P1","J17","circle_vocab","no circle-parts question"); rej("P1","J17","prop_eq","Q8 is a unit conversion formula"); rej("P1","J17","prop_word","as above")
add("P2","J17","arc_sector","Q25 logo area includes sector BCE")
query("P2","J17","area_sinc","Q25 logo triangles ABE/DCE: ½ab sin C?"); query("P2","J17","cosine_rule","Q20 find angle x [3]")
rej("P2","J17","ineq","no inequality question")
rej("P3","J17","expand_double","Q26 forming quadratic: carried inside solving quadratics"); rej("P3","J17","fact_quad1","as above")
# J18 P1: lost straight_line = Q7 equally spaced points on a line (not y=mx+c) -> no fine change
# J18 P2
add("P2","J18","quad_factor","Q26 4x²+5x+3 = x+2 -> (2x+1)²=0: one meeting point")
rej("P2","J18","graph_sketch","no sketch question"); rej("P2","J18","exponential","Q18 3^x=300 is not a graph")
# J18 P2 lost indices: Q18 3^x = 300 bracket by integers -> not index laws; no fine change
# J19 P2
add("P2","J19","pct_change","Q9c % of matches; Q13 girls' mean as % of boys' mean")
query("P2","J19","trig_right","Q16 area of ABC from ACD area 80.5; Q19 trapezium area")
rej("P2","J19","without_rep","Q14 is counting codes, not probability")
# J19 P3
add("P3","J19","algfrac_simp","Q15 simplify product of algebraic fractions")
# lost frac_dec = Q1 £1.50 as a fraction of 60p (one amount of another) -> no change to fraction arithmetic
rej("P3","J19","circle_th","Q27 concentric circles chord: trig, not a circle theorem"); rej("P3","J19","graph_sketch","Q23 sketch y=3^x counted as exponential")
# J20 P1
add("P1","J20","line_mxc","Q17 formula h = mn + c from straight-line graph")
rej("P1","J20","estim","no estimation question"); rej("P1","J20","one_of_another","none")
# J20 P2
query("P2","J20","alg_proof","Q19 show expression in a,b always simplifies to same value")
rej("P2","J20","prop_word","none"); rej("P2","J20","vec_column","Q24 translation by vector is transformations")
# J21 P1
add("P1","J21","line_mxc","Q4 identify equation y=kx of sketched line; Q24a f(x)=cx+d from two values")
add("P1","J21","graph_sketch","Q4 circle the equation of the sketched graph")
rej("P1","J21","polygons","Q27 hexagon area, Q9 octagon symmetry: no polygon angles")
add("P2","J21","speed","Q24 two-stage flight speeds x and x-24 (also Q9 fill rate)")
add("P3","J21","one_of_another","Q22 fraction of sticks that are horizontal, in terms of n")
rej("P3","J21","shape_props","no properties-of-shapes question")
rej("P1","J22","counting","none"); rej("P1","J22","vol_prism","Q15 is faces of a prism")
add("P2","J22","rearrange_once","Q25 finding f⁻¹(x) for f(x)=2x+5 (rearranging)")
# J22 P3 lost averages = Q14 box plot medians/IQR (box plots) -> NOT an averages question; lost rearrange = Q19a forming a quadratic -> no
rej("P3","J22","bestbuy","Q8 is a ratio comparison"); rej("P3","J22","one_of_another","none")
# J23 P2 lost compmeas = Q11 flow rate, Q13 teabags per minute: rates, not speed/density -> no change
# J23 P2 lost factorise = only inside Q25 algebraic fractions (x²-4) -> no change
rej("P2","J23","prop_word","none"); add("P2","J23","without_rep","Q23 two cards from Set A (without replacement)")
# J23 P3 lost averages: no averages question (Q15 histogram, Q14 tax) -> NOT genuine
rej("P3","J23","sim_areavol","Q6 cuboid made of two cuboids: not similar shapes")
add("P2","J24","speed","Q8 lion's speed from distance-time graph")
rej("P2","J24","estim","none"); add("P2","J24","frac_arith","Q21 stand fractions 1/4, 3/10 of crowd")
# J24 P3 lost rearrange: no rearranging question -> no change
rej("P3","J24","frac_arith","Q11 box-filling with ×/÷ is not fraction arithmetic")
add("P2","N24","seq_geo","Q20 recurrence u1,u3 from u2=8")
# N24 P2 lost surds: NO surds question on this paper -> not genuine
add("P1","J25","algfrac_add","Q25 6/n × 5/(n-1) = 1/8 algebraic fractions -> quadratic")
rej("P1","J25","quad_ineq","Q2 is a numerical inequality"); rej("P1","J25","trig_right","Q18 is exact trig values")
add("P3","N24","line_mxc","Q8 triangle formed by lines y=x, x=-2, y=4")
add("P3","N24","fdp_convert","Q1 reciprocal of 10/3 as a decimal")
rej("P2","J25","avg_table","no averages-from-table question"); rej("P2","J25","graph_ineq","Q20 is x²<16 on a number line")
# N17 P1 lost frac_dec: no fraction-arithmetic question -> no change
rej("P1","N17","tree","Q27 two pens without replacement: no tree diagram asked")
# N17 P2 lost indices: none -> no change
add("P2","N17","line_mxc","Q13 intersection point of two straight lines")
# N18 P1 lost averages: Q8 fog day / Q15 box plots -> NOT averages; lost factorise = inside Q12 solving -> no change
# N18 P2 lost bounds, frac_dec: no such questions -> no change
rej("P2","N18","one_of_another","Q19 is a percentage, Q16b cumulative frequency")
# N19 P1 lost averages: only box plots (Q19) -> NOT averages
rej("P1","N19","one_of_another","none"); rej("P1","N19","polygons","Q15 is quadrilateral properties")
# N19 P2 lost indices: none -> no change
rej("P2","N19","shape_props","Q12 is a perimeter problem")
add("P3","N19","avg_list","Q13a mean of 10, 11, 8, 10, 13 to test a hypothesis")
# N19 P3 lost similar: none on this paper -> no change
rej("P3","N19","fact_quad1","Q22 builds (x-5)², not factorising")
add("P1","N22","prop_word","Q14 graph of y : x = 2 : 1 (direct proportion)")
# N22 P1 lost rate_graphs: none -> no change
rej("P1","N22","graph_ineq","Q25 quadratic inequality on number line"); rej("P1","N22","trig_right","Q23 exact trig values")
# N22 P3 lost frac_dec, similar: none -> no change
rej("P3","N22","iteration","none"); rej("P3","N22","one_of_another","none")
# N23 P1, N23 P3 lost averages: no averages question (box plots, histogram) -> NOT genuine
rej("P3","N23","units","none")
add("P2","N23","functions","Q27 g(x)=a×b^x with g(0), g(3), find g(1)")
# J17 P2 resolved from mark scheme: Q20 sine rule; Q25 cosine rule + ½ab sin C + sector
add("P2","J17","sine_rule","Q20 mark scheme: 6/sin x = 14/sin 125"); add("P2","J17","cosine_rule","Q25 mark scheme: 15²+26²-2×15×26cos38"); add("P2","J17","area_sinc","Q25 mark scheme: ½×15×26×sin38")
Q[:]=[q for q in Q if q[1]!="J17"]
# J20 P2 Q19 resolved from mark scheme: (10a+5b)/(4a+2b) factorise and cancel -> algebraic fraction, not proof
Q[:]=[q for q in Q if q[1]!="J20"]; add("P2","J20","algfrac_simp","Q19 (10a+5b)/(4a+2b) = 5/2 by factorising and cancelling")
rej("P1","J24","graph_ineq","Q10 is a number line"); rej("P1","J24","line_plot","none")
add("P1","J24","ratio_combine","Q19 B = 4/7 of A, C = A +150%: C as a fraction of B")
rej("P3","J25","trig_right","Q17 is the sine rule")
Q[:]=[q for q in Q if q[1]!="J19"]
add("P2","J19","area_sinc","Q16 mark scheme: ½×19×11.5×sin36"); add("P2","J19","trig_right","Q19 mark scheme: tan64 = 4/h")
# Identities & equivalence: source-checked (Dec 2026)
for _p,_s,_ev in [("P1","J19","Q18 identity given and used"),("P1","J20","Q13a match coefficients"),("P1","J21","≡ coefficients"),("P1","J22","≡ coefficients"),
  ("P1","N22","Q4 meaning of ≡; Q20 match coefficients"),("P1","J24","Q20 ≡ coefficients incl. a²"),("P1","N23","≡ coefficients"),("P1","N24","Q22 match equivalent expressions"),
  ("P2","J19","≡ coefficients"),("P2","J20","Q1 meaning of ≡"),("P2","J23","≡ coefficients"),("P2","J25","≡ coefficients"),("P2","N18","≡ coefficients"),("P2","N19","≡ coefficients"),
  ("P3","N19","Q22 match coefficients"),("P3","J24","Q4 meaning of ≡"),("P3","N17","Q26 identity given and used")]:
    add(_p,_s,"identities",_ev)
