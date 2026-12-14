# Upgrades applied on import of bl_all (diagrams + worked examples). Executed at the end of bl_all.py.
def _up(key, title, image=None, add=(), q=None, a=None, newtitle=None):
    meta, items = BL[key]
    for i, it in enumerate(items):
        if it[0] == title:
            t, qq, aa = it[0], it[1], it[2]
            if a is not None: aa = a
            if add:
                extra = "".join(f"<li>{x}</li>" for x in add)
                j = aa.rfind("</ul>"); aa = aa[:j] + extra + aa[j:] if j >= 0 else aa + ul(*add)
            if image: aa = image + aa
            items[i] = (newtitle or t, q or qq, aa) + tuple(it[3:])
            return
    raise KeyError((key, title))

# ---------- Foundation: Bronze 1
_up("fb1", "Probability", img("p_scale", "92%"))
_up("fb1", "Money", add=["Eg 6 cans for £2.40 is 40p each; 10 cans for £3.80 is 38p each, so 10 cans is the best buy."])

# ---------- Bronze 2
_up("fb2", "Area", img("areas", "88%"))
_up("fb2", "Negative numbers", img("numline", "78%"))
_up("fb2", "Percentages of amounts", add=["Eg 35% of 80: 10% = 8, so 30% = 24 and 5% = 4. 24 + 4 = 28."])

# ---------- Bronze 3
_up("fb3", "Perimeter and circles", img("circ_rd", "40%"), add=["Check: the circumference is a bit more than 3 × the diameter."])
_up("fb3", "Coordinates and lines", img("coord", "52%"))
_up("fb3", "Shapes and volume", img("quads", "92%"))
_up("fb3", "Order of operations and sequences", add=["Eg 3 + 4 × 2 = 3 + 8 = 11, not 14.", "Eg 5, 8, 11, 14: the term-to-term rule is add 3."])
_up("fb3", "Charts and pie charts", add=["Eg 12 people out of 60: " + fr(12, 60) + " × 360° = 72°."])
_up("fb3", "Averages and range", add=["Eg 2, 3, 3, 7, 10: mean 25 ÷ 5 = 5, median 3, mode 3, range 8."])

# ---------- Silver 1
_up("fs1", "Venn diagrams", img("venn", "95%"))
_up("fs1", "Inequalities", img("ineq_nl", "88%"))
_up("fs1", "Real-life graphs", img("dt", "68%"))
_up("fs1", "Sample spaces", img("samp", "80%"))
_up("fs1", "Harder equations", add=["Eg " + fr("x + 4", 3) + " = 5 → x + 4 = 15 → x = 11."])

# ---------- Silver 2
_up("fs2", "Angles in polygons", img("poly", "42%"), add=["Eg pentagon: (5 − 2) × 180° = 540°. Regular: exterior 360 ÷ 5 = 72°, interior 108°."])
_up("fs2", "Frequency trees", img("ftree", "80%"))
_up("fs2", "HCF and LCM", img("hcf", "72%"))
_up("fs2", "Percentage change", add=["Eg £40 to £46: change £6, " + fr(6, 40) + " × 100 = 15% increase."])
_up("fs2", "Inverse proportion", add=["Eg 3 workers take 8 days: 24 worker-days in total, so 4 workers take 24 ÷ 4 = 6 days."])

# ---------- Foundation Gold
_up("fg", "Straight-line graphs", img("line", "46%"))
_up("fg", "Coordinates and midpoints", add=["Eg (1, 4) and (7, 10): midpoint (4, 7).", "Eg end (2, 3), midpoint (5, 4): the step is +3, +1, so the other end is (8, 5)."])
_up("fg", "Harder rearranging", add=["Eg y = " + fr("3x − 1", 4) + " → 4y = 3x − 1 → 4y + 1 = 3x → x = " + fr("4y + 1", 3) + "."])
_up("fg", "Venn diagrams and 'given'", add=["Eg 12 in A only and 8 in A and B: given A, P(B) = " + fr(8, 20) + "."])

# ---------- Foundation Best of the rest
_up("frest", "Circle words and sectors", img("circ_parts", "58%"))
_up("frest", "Bearings", img("bearing", "58%"))
_up("frest", "Constructions and loci", img("loci", "100%"))
_up("frest", "3D shapes, plans and elevations", img("plan", "100%"))
_up("frest", "Tree diagrams", img("tree", "82%"))
_up("frest", "Scatter graphs and sampling", img("scatter", "92%"))
_up("frest", "Special sequences", add=["Eg Fibonacci: 1, 1, 2, 3, 5, 8. Geometric: 3, 6, 12, 24 (× 2)."])

# ---------- Higher Gold 2
_up("hg2", "Venn diagrams and set notation", img("venn", "78%"))
_up("hg2", "Linear inequalities", img("ineq_nl", "70%"), add=["Eg 5 − 2x > 11 → −2x > 6 → x < −3 (divided by −2, so the sign flips)."])
_up("hg2", "Laws of indices", add=["Eg (3a²b)³ = 27a⁶b³. 12x⁵ ÷ 4x² = 3x³."])
_up("hg2", "Sharing in a ratio", add=["Eg 3 : 5 and B gets £24 more: 2 parts = £24, so 1 part = £12. A gets £36, B gets £60."])
_up("hg2", "Bounds and error intervals", add=["Eg 7.3 rounded to 1 d.p.: 7.25 ≤ x < 7.35."])
_up("hg2", "Direct and inverse proportion", add=["Eg y ∝ x², and y = 12 when x = 2: 12 = k × 4, so k = 3 and y = 3x²."])
_up("hg2", "Fraction arithmetic", add=["Eg 1⅔ × 2¼ = " + fr(5, 3) + " × " + fr(9, 4) + " = " + fr(45, 12) + " = 3¾."])

# ---------- Higher Gold 3
_up("hg3", "Transformations", add=["Eg rotation 90° clockwise about (1, 2). Enlargement, scale factor 3, centre (0, 0).", "Describe a single transformation, never two."])
_up("hg3", "Compound interest, growth and decay", add=["Eg £2000 at 3% for 4 years: 2000 × 1.03⁴ = £2251.02."])
_up("hg3", "Solving quadratics", add=["Eg x² − x − 12 = 0: (x − 4)(x + 3) = 0, so x = 4 or x = −3."])
_up("hg3", "Standard form", add=["Eg (3 × 10⁴) × (5 × 10³) = 15 × 10⁷ = 1.5 × 10⁸."])
_up("hg3", "Estimation", add=["Eg " + fr("6.8 × 412", "0.49") + " ≈ " + fr("7 × 400", "0.5") + " = 5600."])
_up("hg3", "Identities", add=["Eg (x + 3)² − 9 ≡ x(x + 6): left side = x² + 6x + 9 − 9 = x² + 6x = x(x + 6)."])
_up("hg3", "Primes, HCF and LCM", img("hcf", "70%"))

# ---------- Higher Gold 4
_up("hg4", "Tree diagrams", img("tree", "80%"))
_up("hg4", "Circles, arcs and sectors", img("sector", "40%"), add=["Eg r = 6, θ = 60°: arc = " + fr(60, 360) + " × 2π × 6 = 2π cm."])
_up("hg4", "Angles in polygons", img("poly", "38%"))
_up("hg4", "Real-life graphs", img("vt", "70%"))
_up("hg4", "Vectors", img("vecadd", "48%"))
_up("hg4", "Similar shapes", img("similar", "80%"))
_up("hg4", "Properties of shapes", img("quads_d", "90%"))

# ---------- Platinum
_up("hp", "Cumulative frequency and box plots", img("cf_box", "70%"))
_up("hp", "Negative and fractional enlargements", img("neg_enl", "50%"))
_up("hp", "Tree diagrams without replacement", img("tree_wr", "85%"))
_up("hp", "Functions", add=["Eg f(x) = 2x + 1, g(x) = x²: fg(3) = f(9) = 19. f<sup>−1</sup>(x) = " + fr("x − 1", 2) + "."])
_up("hp", "Ratio problems", add=["Eg 3 : 5, then 6 more are added to the first, making 1 : 1: 3k + 6 = 5k, so k = 3."])
_up("hp", "Expanding three brackets", add=["Eg (x + 1)(x + 2)(x − 3) = (x² + 3x + 2)(x − 3) = x³ − 7x − 6."])
_up("hp", "Hemispheres and composite solids", add=["Eg solid hemisphere, r = 3: 2π × 3² + π × 3² = 18π + 9π = 27π."])

# ---------- Diamond 1
_up("hd1", "Histograms", img("hist", "72%"))
_up("hd1", "Non-right-angled triangles: which rule?", img("abc", "40%"))
_up("hd1", "Completing the square", img("cts", "42%"))
_up("hd1", "Perpendicular lines", img("perp", "38%"), add=["Eg perpendicular to y = 2x + 1 through (4, 1): m = −½, then 1 = −½ × 4 + c, so c = 3 and y = −½x + 3."])

# ---------- Diamond 2
_up("hd2", "Exponential graphs", img("expo", "40%"), add=["Eg through (0, 3) and (2, 12): a = 3, then 3b² = 12, so b = 2 and y = 3 × 2ˣ."])
_up("hd2", "Pythagoras and trig in 3D", img("cuboid3d", "58%"), add=["Eg cuboid 3 × 4 × 12: diagonal = √(9 + 16 + 144) = √169 = 13."])
_up("hd2", "Inverse proportion", add=["Eg y = 5 when x = 2: 5 = " + fr("k", 4) + ", so k = 20 and y = " + fr(20, "x²") + ". When x = 4, y = 1.25."])
_up("hd2", "Non-monic quadratics", add=["Eg 2x² + 7x + 3: ac = 6, use 6 and 1. 2x² + 6x + x + 3 = 2x(x + 3) + 1(x + 3) = (2x + 1)(x + 3)."])
_up("hd2", "Quadratic sequences", add=["Eg 3, 9, 17, 27: second difference 2, so n². Subtract n²: 2, 5, 8, 11 = 3n − 1. nth term: n² + 3n − 1."])
_up("hd2", "Vector paths and parallel vectors", img("vpath", "52%"),
    a=ul("Go round via points you know, adding the vectors on the way. Going against an arrow: change the sign.",
         "AB = AO + OB = −a + b = b − a.",
         "Midpoint M of AB: OM = OA + " + fr(1, 2) + "AB = a + " + fr(1, 2) + "(b − a) = " + fr(1, 2) + "a + " + fr(1, 2) + "b.",
         "Parallel vectors are multiples of each other: 2a + 4b = 2(a + 2b)."))
_up("hg4", "Recurring decimals", add=["Eg x = 0.2727…: 100x = 27.2727…. Subtract: 99x = 27, so x = " + fr(27, 99) + " = " + fr(3, 11) + "."])
_up("hg4", "Simultaneous equations", add=["Eg 3x + 2y = 16 and x − 2y = 0: different signs, so add. 4x = 16, x = 4, then y = 2."])
_up("hg4", "Rearranging formulae", add=["Eg A = πr²: divide by π, then square root. r = √(" + fr("A", "π") + ")."])
