"""Build data.json for the match-mine and mini-blurt decks."""
import json, re, sys
sys.path.insert(0, "/home/claude/blurt"); sys.path.insert(0, "/home/claude/mm")
from PIL import Image
import bl_all
from sel import MB

# (file, title, higher_only, words-to-use note)
MM = [
 ("mm_parallel", "Angles in parallel lines", False, "Two parallel lines (arrows), a line crossing both, an angle of 62° and three angles a, b and c. Words: parallel, transversal, alternate, corresponding, co-interior."),
 ("mm_isosceles", "Isosceles triangle and an exterior angle", False, "Triangle ABC with AB = AC (tick marks), 40° at A, BC extended to D, angle x outside at C. Words: isosceles, equal sides, base angles, extended, exterior angle."),
 ("mm_line", "Straight-line graph: y = 2x − 1", False, "Axes, the line y = 2x − 1, crossing the y-axis at −1, a gradient triangle 1 across and 2 up. Words: y-intercept, gradient, across, up, steep."),
 ("mm_graphs", "Graph shapes", False, "Four small graphs: A a U-shaped quadratic, B a cubic, C a reciprocal in two parts, D a straight line going down. Words: quadratic, cubic, reciprocal, linear, negative gradient."),
 ("mm_ineq", "Inequalities on a number line", False, "Two number lines from −5 to 5. A: open circle at −2, filled circle at 3, joined. B: filled circle at 1, arrow to the right. Words: open (not included), filled (included), arrow."),
 ("mm_venn", "Venn diagram", False, "A rectangle (ξ) with two overlapping circles A and B: 7 in A only, 4 in the overlap, 9 in B only, 5 outside. Words: universal set, overlap, intersection, outside both."),
 ("mm_pythag", "Pythagoras' theorem", False, "A right-angled triangle: 6 cm up, 8 cm across, the sloping side x. Right angle in the bottom left. Words: right angle, hypotenuse, opposite the right angle."),
 ("mm_soh", "SOH CAH TOA", False, "Right-angled triangle, right angle bottom right, 35° at the bottom left, the sloping side 12 cm, the vertical side x. Words: hypotenuse, opposite, adjacent, angle."),
 ("mm_enlarge", "Enlargement", False, "A grid. Small triangle A, bigger triangle B (scale factor 2), centre of enlargement C with dashed rays through the corners. Words: centre, scale factor, rays, corresponding corners."),
 ("mm_prism", "Prism", False, "A triangular prism: right-angled triangle cross-section 6 cm by 4 cm at the front, length 10 cm going back, hidden edges dashed. Words: cross-section, prism, length, hidden edges."),
 ("mm_ftree", "Frequency tree", False, "80 people split into 50 adults and 30 children. Adults: 35 tea, 15 coffee. Children: 12 tea, 18 coffee. Words: branches, splits into, boxes."),
 ("mm_tree", "Tree diagram", False, "Two spins. First branches R 0.3 and B 0.7; each splits again into R 0.3 and B 0.7. Words: first spin, second spin, branch, probability on each branch."),
 ("mm_area", "Area: triangle and parallelogram", False, "(a) A triangle, base 10 cm, dashed perpendicular height 6 cm. (b) A parallelogram, base 9 cm, dashed perpendicular height 4 cm. Words: base, perpendicular height, right angle, dashed."),
 ("mm_ftree60", "Factor tree", False, "60 splits into 6 and 10. 6 splits into 2 and 3; 10 splits into 2 and 5. The primes are circled. Words: splits into, branches, circled primes."),
 ("mm_dtime", "Distance–time graph", False, "Time (minutes) across to 60, distance from home (km) up to 10. Straight up to 8 km at 20 minutes, flat until 35 minutes, straight back to 0 at 60. Words: horizontal, slope, axes, scale."),
 ("mm_scatter", "Scatter graph", False, "Hours of revision across (0 to 20), test score up (0 to 22), crosses rising left to right, a line of best fit. Words: positive correlation, line of best fit, crosses, axes."),
 ("mm_bearing", "Bearings", False, "Point A with a North arrow, line from A up and right to B (bearing 065°), North arrow at B too. Words: North line, clockwise, bearing, three figures."),
 ("mm_polygon", "Polygon angles", False, "A regular hexagon, flat at the top. At the top-right corner: interior angle i inside, exterior angle e outside, made by extending the top side. Words: regular, hexagon, interior, exterior, extend."),
 ("mm_loci", "Constructions: perpendicular bisector", False, "Line AB, a pair of arcs from A and from B crossing above and below, a straight line through both crossings. Words: arcs, compass, crossing points, at right angles, halfway."),
 ("mm_ct_centre", "Circle theorem: angle at the centre", True, "Circle with centre O. A and B at the bottom, P at the top. Lines PA, PB, OA, OB. Angle x at P, angle 2x at O. Words: centre, circumference, twice, arc."),
 ("mm_ct_semi", "Circle theorem: angle in a semicircle", True, "Diameter AB through the centre O. C on the circle at the top left. Triangle ABC with a right angle at C. Words: diameter, semicircle, right angle, centre."),
 ("mm_ct_segment", "Circle theorem: angles in the same segment", True, "Chord AB at the bottom. C and D on the top arc. Lines from C and from D to A and B, crossing. Equal angles x at C and D. Words: chord, same segment, equal angles."),
 ("mm_ct_cyclic", "Circle theorem: cyclic quadrilateral", True, "Quadrilateral ABCD with all four corners on the circle. Angle x at A, angle 180° − x opposite at C. Words: cyclic, opposite angles, add to 180°."),
 ("mm_ct_tangent", "Circle theorem: tangent and radius", True, "Circle with centre O, a radius OP to the right, a vertical tangent touching at P, right angle between them. Words: radius, tangent, touches, 90°."),
 ("mm_ct_twotan", "Circle theorem: two tangents from a point", True, "Circle centre O, a point T outside on the right, tangents TA and TB (equal: tick marks), radii OA and OB with right angles at A and B. Words: tangents, equal length, right angles, kite."),
 ("mm_ct_altseg", "Circle theorem: alternate segment", True, "A tangent along the bottom touching at A. Triangle ABC inside the circle. Angle x between the tangent and AB, equal angle x at C. Words: tangent, chord, alternate segment."),
 ("mm_ct_chord", "Circle theorem: chord and centre", True, "Chord AB below the centre O. A line from O down to M, the middle of AB, at right angles. Equal tick marks on AM and MB. Words: perpendicular, bisects, chord, midpoint."),
 ("mm_hist", "Histogram", True, "Time t (minutes) across: bars 0–10 (height 1.2), 10–15 (3.2), 15–20 (2.6), 20–40 (0.8). Frequency density up, to 3.5. Words: frequency density, unequal widths, class, bar."),
 ("mm_cfbox", "Cumulative frequency and box plot", True, "An S-shaped curve: crosses at (10, 6), (20, 22), (30, 48), (40, 72), (50, 80). Below it, a box plot on the same scale. Words: cumulative frequency, plotted at the end of each class, median, quartiles, whiskers."),
 ("mm_vectors", "Vectors", True, "Parallelogram OACB: OA is vector a along the bottom, OB is vector b up and right. M is the midpoint of AC; a line from O to M. Words: vector, arrow, parallel (arrow marks), midpoint."),
]
mm = []
for i, (f, t, h, note) in enumerate(MM, 1):
    w, hh = Image.open(f"/home/claude/mm/fig/{f}.png").size
    mm.append(dict(n=i, file=f"/home/claude/mm/fig/{f}.png", title=t, H=h, note=note, w=w, h=hh))

def runs(html):
    html = html.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
    out = []
    for part in re.split(r"(<sup>.*?</sup>)", html):
        if not part: continue
        m = re.fullmatch(r"<sup>(.*?)</sup>", part)
        out.append({"t": re.sub("<[^>]+>", "", m.group(1)), "sup": True} if m else {"t": re.sub("<[^>]+>", "", part), "sup": False})
    return out
SHEET = {k: f"{v[0]['tier']} {v[0]['title']}" for k, v in bl_all.BL.items()}
mb = []
for i, (k, t, d, h) in enumerate(MB, 1):
    it = [x for x in bl_all.BL[k][1] if x[0] == t][0]
    w, hh = Image.open(f"/home/claude/mm/cards/mb{i:02d}.png").size
    mb.append(dict(n=i, title=d, H=h, prompt=runs(it[1]), card=f"/home/claude/mm/cards/mb{i:02d}.png", w=w, h=hh, sheet=SHEET[k]))
json.dump(dict(mm=mm, mb=mb), open("/home/claude/mm/data.json", "w"), ensure_ascii=False, indent=1)
print(len(mm), sum(x["H"] for x in mm), len(mb), sum(x["H"] for x in mb))
