"""Higher topics 8-10."""
from sympy import symbols, Eq, solve
x = symbols("x")
assert 360 - 140 - 95 == 125
assert (180 - 40) / 2 == 70 and 180 - 70 == 110
assert solve(Eq(2*x + x + 30 + 3*x - 10 + 100, 360))[0] == 40 and sorted([80, 70, 110, 100]) == [70, 80, 100, 110]
assert 40 + 65 == 105
assert 180 - 52 - 52 == 76
assert (6 + 10) / 2 * 5 == 40 and 10*3 + 4*5 == 50 and 10 + 3 + 6 + 5 + 4 + 8 == 36
assert 2*36/8 == 9 and (26/4)**2 == 42.25
assert 150*80 == 12000
assert 9*7 - 6*4 == 39
area = 5*2.4 - 0.9*2; assert abs(area - 10.2) < 1e-9 and abs(2*area/6 - 3.4) < 1e-9 and 2*14 == 28
assert solve(Eq(x + 2*x + 2, 11))[0] == 3 and 3**3 * 9**4 == 3**11
assert 4**3 * 8**2 == 2**12
T = {
 8: {"name": "Angle facts with reasons", "ex": [
   {"level": "Good", "skill": "Angles around a point", "ws": "Q1–12", "fig": "h08_point",
    "q": ["Work out the size of angle x.", "Give a reason for your answer."],
    "a": ["360 − 140 − 95", "!x = 125°", "Angles around a point add up to 360°"],
    "note": "Every answer needs the reason written as a full rule, not just 'around a point'."},
   {"level": "Good", "skill": "Angles in parallel lines", "ws": "Q1–12", "fig": "h08_alt",
    "q": ["The two lines with arrows are parallel.", "Work out the size of angle x.", "Give a reason for your answer."],
    "a": ["!x = 58°", "Alternate angles are equal"],
    "note": "Name the pair: alternate (Z), corresponding (F) or co-interior (C, adding to 180°). 'Z angles' won't get the mark."},
   {"level": "Great", "skill": "Isosceles triangle and exterior angle", "ws": "Q13–17", "fig": "h08_isoext",
    "q": ["AB = AC. BCD is a straight line.", "Work out the size of angle x.", "Give reasons for each step."],
    "a": ["Angle B = angle C = (180 − 40) ÷ 2 = 70°", "Base angles of an isosceles triangle", "are equal; angles in a triangle = 180°", "!x = 180 − 70 = 110°", "Angles on a straight line add up to 180°"],
    "note": "One reason per step. The tick marks tell you which two sides are equal, so which two angles are equal."},
   {"level": "Great", "skill": "Algebra with angles", "ws": "Q18–20", "fig": "h08_quad",
    "q": ["The diagram shows a quadrilateral.", "(a) Work out the value of x.", "(b) Work out the size of the largest angle."],
    "a": ["2x + x + 30 + 3x − 10 + 100 = 360", "6x + 120 = 360", "!(a) x = 40", "Angles: 80°, 70°, 110°, 100°", "!(b) Largest angle = 110°"],
    "note": "Angles in a quadrilateral add up to 360°. Substitute x back in to answer part (b)."},
   {"level": "Killer", "skill": "Parallel lines: the extra line trick", "ws": "Q21–22", "fig": "h08_zz",
    "q": ["The two lines with arrows are parallel.", "Work out the size of angle x.", "Give reasons."],
    "a": ["Draw a line through P parallel to both", "It splits x into 40° and 65°", "Alternate angles are equal (twice)", "!x = 40 + 65 = 105°"],
    "note": "When an angle sits between two parallel lines, draw a third parallel line through its vertex."},
   {"level": "Killer", "skill": "Several rules together", "ws": "Q21, 23–25", "fig": "h08_isopar",
    "q": ["DAE is parallel to BC, and AB = AC.", "Work out the size of angle x.", "Give reasons for each step."],
    "a": ["ABC = 52° (alternate angles are equal)", "ACB = 52° (base angles of an isosceles", "triangle are equal)", "!x = 180 − 52 − 52 = 76°", "Angles in a triangle add up to 180°"],
    "note": "Find angles you aren't asked for first, and label them on the diagram as you go."}]},
 9: {"name": "Area & perimeter", "ex": [
   {"level": "Good", "skill": "Area of a trapezium", "ws": "Q1–7", "fig": "h09_trap",
    "q": ["Work out the area of the trapezium."],
    "a": ["Area = ½(a + b)h", "½ × (6 + 10) × 5", "!= 40 cm²"],
    "note": "Add the parallel sides, halve, then multiply by the perpendicular height. The formula is not on the formula sheet."},
   {"level": "Good", "skill": "Compound shapes", "ws": "Q8, 12", "fig": "h09_L",
    "q": ["The diagram shows an L-shape.", "(a) Work out its area.", "(b) Work out its perimeter."],
    "a": ["Missing sides: 6 cm and 5 cm", "Area = 10 × 3 + 4 × 5", "!(a) 50 cm²", "10 + 3 + 6 + 5 + 4 + 8", "!(b) 36 cm"],
    "note": "Split into rectangles for area. For perimeter, find the missing sides first and count every edge once."},
   {"level": "Great", "skill": "Working backwards", "ws": "Q9–17, 19",
    "q": ["(a) A triangle has area 36 cm² and perpendicular height 8 cm. Work out its base.", "(b) A square has perimeter 26 cm. Work out its area."],
    "a": ["(a) ½ × b × 8 = 36, so 4b = 36", "!b = 9 cm", "(b) Side = 26 ÷ 4 = 6.5 cm", "!Area = 6.5² = 42.25 cm²"],
    "note": "Write the formula, substitute what you know, then solve for what you don't."},
   {"level": "Great", "skill": "Mixed units", "ws": "Q15, 18",
    "q": ["A rectangle is 1.5 m long and 80 cm wide.", "Work out its area in cm²."],
    "a": ["1.5 m = 150 cm", "!150 × 80 = 12 000 cm²"],
    "note": "Convert the lengths to the same unit first. Converting m² to cm² afterwards means × 10 000, not × 100."},
   {"level": "Killer", "skill": "Paths and borders", "ws": "Q21, 30",
    "q": ["A rectangular pond is 6 m by 4 m.", "A path 1.5 m wide goes all the way round the pond.", "Work out the area of the path."],
    "a": ["Outer rectangle: 9 m by 7 m", "9 × 7 = 63 m²", "Pond: 6 × 4 = 24 m²", "!Path = 63 − 24 = 39 m²"],
    "note": "The path adds 1.5 m on both sides, so add 3 m to each length. Big rectangle minus small rectangle."},
   {"level": "Killer", "skill": "Multi-step cost problems", "ws": "Q22, 25–26, 29",
    "q": ["A wall is 5 m by 2.4 m. It has a door 0.9 m by 2 m, which is not painted.", "The wall needs two coats of paint. 1 litre covers 6 m².", "Paint comes in 2.5 litre tins costing £14 each. Work out the cost of the paint."],
    "a": ["Wall: 5 × 2.4 − 0.9 × 2 = 10.2 m²", "Two coats: 20.4 m²", "20.4 ÷ 6 = 3.4 litres", "3.4 ÷ 2.5 = 1.36, so 2 tins", "!Cost = 2 × £14 = £28"],
    "note": "Plan the steps: area, coats, litres, tins (round up), cost."}]},
 10: {"name": "Laws of indices", "ex": [
   {"level": "Good", "skill": "The three index laws", "ws": "Q1–6",
    "q": ["Write each as a single power.", "(a) $7^{5} \\times 7^{3}$", "(b) $5^{9} \\div 5^{4}$", "(c) $(2^{3})^{4}$"],
    "a": ["!(a) $7^{8}$", "!(b) $5^{5}$", "!(c) $2^{12}$"],
    "note": "Multiply: add the powers. Divide: subtract. Power of a power: multiply. The base stays the same."},
   {"level": "Good", "skill": "Letters and the power zero", "ws": "Q7–12",
    "q": ["Simplify", "(a) $a^{6} \\times a$", "(b) $x^{7} \\div x^{7}$", "(c) $(y^{5})^{2}$"],
    "a": ["!(a) $a^{7}$  (a means $a^{1}$)", "!(b) $x^{0} = 1$", "!(c) $y^{10}$"],
    "note": "A letter on its own has power 1. Anything to the power 0 is 1."},
   {"level": "Great", "skill": "Numbers in front", "ws": "Q17–20",
    "q": ["Simplify", "(a) $3x^{4} \\times 5x^{2}$", "(b) $20a^{8} \\div 4a^{3}$"],
    "a": ["!(a) $15x^{6}$", "!(b) $5a^{5}$"],
    "note": "Deal with the numbers normally (× or ÷), then use the index laws on the letters."},
   {"level": "Great", "skill": "More than one law", "ws": "Q13–16, 21–24",
    "q": ["Simplify fully", "(a) $\\dfrac{(x^{3})^{4} \\times x^{2}}{x^{5}}$", "(b) $(2y^{3})^{4}$"],
    "a": ["(a) $\\dfrac{x^{12} \\times x^{2}}{x^{5}} = \\dfrac{x^{14}}{x^{5}}$", "!$x^{9}$", "(b) $2^{4} \\times y^{12}$", "!$16y^{12}$"],
    "note": "Work top to bottom, one law at a time. In (2y³)⁴ the 2 is raised to the power 4 as well."},
   {"level": "Killer", "skill": "Change to the same base", "ws": "Q25–31",
    "q": ["Write $4^{3} \\times 8^{2}$ as a power of 2."],
    "a": ["$4 = 2^{2}$ and $8 = 2^{3}$", "$(2^{2})^{3} \\times (2^{3})^{2} = 2^{6} \\times 2^{6}$", "!$2^{12}$"],
    "note": "Rewrite every number as a power of the base you're asked for before using the laws."},
   {"level": "Killer", "skill": "Index equations", "ws": "Q32–35",
    "q": ["$3^{x} \\times 9^{x + 1} = 3^{11}$", "Work out the value of x."],
    "a": ["$9^{x + 1} = 3^{2x + 2}$", "$3^{x + 2x + 2} = 3^{11}$", "3x + 2 = 11", "!x = 3"],
    "note": "Same base on both sides, so the powers must be equal. That gives an ordinary equation."}]},
}
