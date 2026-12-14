"""Higher topics 18-20."""
from sympy import sqrt, symbols, Eq, solve, Rational as R, expand
x, a, b = symbols("x a b")
assert sqrt(12**2 + 9**2) == 15 and round(float(sqrt(10**2 - 7**2)), 1) == 7.1 and 10**2 - 7**2 == 51
assert sqrt(10**2 - 6**2) == 8 and R(1, 2)*12*8 == 48
assert sqrt(8**2 + 6**2) == 10
assert round(float(sqrt(6**2 + 4**2 + 3**2)), 2) == 7.81 and round(float(sqrt(52)), 2) == 7.21
assert [s for s in solve(Eq(x**2 + (x + 2)**2, (x + 4)**2)) if s > 0] == [6]
assert 2*38 == 76 and 180 - 112 == 68 and 360 - 90 - 90 - 46 == 134 and 90 - 34 == 56 and 180 - 72 - 58 == 50 and 180 - 140/2 == 110
f = lambda t: 4*t - 7; assert f(5) == 13 and f(-2) == -15
assert solve(Eq(3*x + 8, 2))[0] == -2 and expand(3*(2*a) + 8) == 6*a + 8
g = lambda t: t**2 + 2; ff = lambda t: 3*t - 1; assert ff(g(3)) == 32 and g(ff(3)) == 66
y = symbols("y"); assert solve(Eq(2*y + 9, x), y)[0] == (x - 9)/2 and (15 - 9)/2 == 3
assert sorted(solve(Eq(3*x**2 - 4, 71))) == [-5, 5]
sol = solve([Eq(2*a + b, 11), Eq(6*a + b, 23)], [a, b]); assert sol == {a: 3, b: 5}
T = {
 18: {"name": "Pythagoras' theorem", "ex": [
   {"level": "Good", "skill": "Finding the hypotenuse", "ws": "Q1–2, 4, 6, 9", "fig": "h18_hyp",
    "q": ["Work out the length x."],
    "a": ["x² = 12² + 9² = 144 + 81 = 225", "!x = √225 = 15 cm"],
    "note": "The hypotenuse is opposite the right angle and is the longest side. For the hypotenuse, add the squares."},
   {"level": "Good", "skill": "Finding a shorter side", "ws": "Q3, 5, 7–8, 10", "fig": "h18_leg",
    "q": ["Work out the length x.", "Give your answer to 1 decimal place."],
    "a": ["x² = 10² − 7² = 100 − 49 = 51", "x = √51 = 7.141…", "!x = 7.1 cm"],
    "note": "For a shorter side, subtract: hypotenuse² minus the other side². Sense check: x must be less than 10."},
   {"level": "Great", "skill": "Two steps: height, then area", "ws": "Q14, 17, 20", "fig": "h18_iso",
    "q": ["The diagram shows an isosceles triangle.", "Work out its area."],
    "a": ["Split it into two right-angled triangles", "Height² = 10² − 6² = 64, so height = 8 cm", "!Area = ½ × 12 × 8 = 48 cm²"],
    "note": "The height of an isosceles triangle cuts the base in half. That's where the right angle comes from."},
   {"level": "Great", "skill": "Distance between two points", "ws": "Q11, 19",
    "q": ["Work out the distance between the points (−3, 4) and (5, −2)."],
    "a": ["Across: 5 − (−3) = 8", "Up/down: 4 − (−2) = 6", "!Distance = √(8² + 6²) = √100 = 10 units"],
    "note": "Sketch the points and draw the right-angled triangle. The differences are the two shorter sides."},
   {"level": "Killer", "skill": "Pythagoras in 3D", "ws": "Q23–27", "fig": "h18_cuboid",
    "q": ["The diagram shows a cuboid.", "Work out the length of the diagonal AG.", "Give your answer to 3 significant figures."],
    "a": ["AC² = 6² + 4² = 52 (the base diagonal)", "AG² = AC² + CG² = 52 + 3²", "AG = √61 = 7.810…", "!AG = 7.81 cm"],
    "note": "Find the diagonal across the base first, then use it with the height. Shortcut: √(6² + 4² + 3²)."},
   {"level": "Killer", "skill": "Pythagoras with algebra", "ws": "Q28–29",
    "q": ["A right-angled triangle has sides x cm, (x + 2) cm and (x + 4) cm.", "Work out the value of x."],
    "a": ["x + 4 is the hypotenuse:", "x² + (x + 2)² = (x + 4)²", "x² + x² + 4x + 4 = x² + 8x + 16", "x² − 4x − 12 = 0, so (x − 6)(x + 2) = 0", "!x = 6 (a length can't be −2)"],
    "note": "The longest expression is the hypotenuse. Check: 6, 8, 10 works."}]},
 19: {"name": "Circle theorems", "ex": [
   {"level": "Good", "skill": "Angle at the centre", "ws": "Q1, 9", "fig": "h19_centre",
    "q": ["A, B and C are points on the circle, centre O.", "Work out the size of angle x.", "Give a reason for your answer."],
    "a": ["!x = 2 × 38 = 76°", "Angle at the centre is twice the angle", "at the circumference"],
    "note": "Both angles must stand on the same arc (AB). Learn the reasons word for word."},
   {"level": "Good", "skill": "Cyclic quadrilaterals", "ws": "Q4, 11", "fig": "h19_cyclic",
    "q": ["A, B, C and D are points on the circle.", "Work out the size of angle x.", "Give a reason for your answer."],
    "a": ["!x = 180 − 112 = 68°", "Opposite angles of a cyclic quadrilateral", "add up to 180°"],
    "note": "All four corners must be on the circle. Opposite means across the diagonal, not next to each other."},
   {"level": "Great", "skill": "Tangents and radii", "ws": "Q15, 17–18", "fig": "h19_tangents",
    "q": ["PA and PB are tangents to the circle, centre O.", "Work out the size of angle x.", "Give reasons for your answer."],
    "a": ["OAP = OBP = 90°: a tangent meets", "a radius at 90°", "!x = 360 − 90 − 90 − 46 = 134°", "Angles in a quadrilateral add up to 360°"],
    "note": "Two theorems plus an angle fact. Mark the right angles on the diagram first."},
   {"level": "Great", "skill": "Angle in a semicircle", "ws": "Q13, 16", "fig": "h19_semi",
    "q": ["AB is a diameter of the circle, centre O.", "Work out the size of angle x.", "Give reasons for your answer."],
    "a": ["ACB = 90°: angle in a semicircle", "is a right angle", "!x = 180 − 90 − 34 = 56°", "Angles in a triangle add up to 180°"],
    "note": "Spot the diameter: any triangle drawn on it has a right angle at the circumference."},
   {"level": "Killer", "skill": "The alternate segment theorem", "ws": "Q21–23, 26", "fig": "h19_altseg",
    "q": ["TAS is a tangent to the circle at A.", "Work out the size of angle x.", "Give reasons for your answer."],
    "a": ["ACB = 58°: alternate segment theorem", "!x = 180 − 72 − 58 = 50°", "Angles in a triangle add up to 180°"],
    "note": "The angle between a tangent and a chord equals the angle in the alternate segment: here SAB and ACB."},
   {"level": "Killer", "skill": "Combining theorems", "ws": "Q24–25", "fig": "h19_cyccentre",
    "q": ["A, B, C and D are points on the circle, centre O.", "Work out the size of angle x.", "Give reasons for each step."],
    "a": ["ABC = 140 ÷ 2 = 70°: angle at the centre", "is twice the angle at the circumference", "!x = 180 − 70 = 110°", "Opposite angles of a cyclic quad = 180°"],
    "note": "Find an angle you aren't asked for first (ABC), then use a second theorem."}]},
 20: {"name": "Functions", "ex": [
   {"level": "Good", "skill": "Substituting into a function", "ws": "Q1–5, 10",
    "q": ["f(x) = 4x − 7", "Work out (a) f(5)  (b) f(−2)"],
    "a": ["(a) 4 × 5 − 7", "!f(5) = 13", "(b) 4 × (−2) − 7", "!f(−2) = −15"],
    "note": "f(5) means replace every x with 5. Brackets around negatives avoid sign errors."},
   {"level": "Good", "skill": "Solving f(x) = k", "ws": "Q6–7, 9, 12",
    "q": ["g(x) = 3x + 8", "(a) Solve g(x) = 2", "(b) Write an expression for g(2a)."],
    "a": ["(a) 3x + 8 = 2, so 3x = −6", "!x = −2", "!(b) g(2a) = 3(2a) + 8 = 6a + 8"],
    "note": "g(x) = 2 is an equation to solve. g(2a) is a substitution: x becomes 2a."},
   {"level": "Great", "skill": "Composite functions", "ws": "Q13–14, 18–21",
    "q": ["f(x) = 3x − 1 and g(x) = x² + 2", "Work out (a) fg(3)  (b) gf(3)"],
    "a": ["(a) g(3) = 11, then f(11) = 33 − 1", "!fg(3) = 32", "(b) f(3) = 8, then g(8) = 64 + 2", "!gf(3) = 66"],
    "note": "fg(3) means do g first, then f: work from the inside (right) outwards. Order matters."},
   {"level": "Great", "skill": "Inverse functions", "ws": "Q15–17, 22–23",
    "q": ["f(x) = 2x + 9", "(a) Find f⁻¹(x).", "(b) Work out f⁻¹(15)."],
    "a": ["(a) y = 2x + 9, so x = $\\dfrac{y - 9}{2}$", "!f⁻¹(x) = $\\dfrac{x - 9}{2}$", "!(b) $\\dfrac{15 - 9}{2} = 3$"],
    "note": "Write y = …, rearrange to make x the subject, then swap y for x. Check: f(3) = 15."},
   {"level": "Killer", "skill": "Solving with composite functions", "ws": "Q25, 30, 32",
    "q": ["f(x) = x − 4 and g(x) = 3x²", "Solve fg(x) = 71"],
    "a": ["fg(x) = f(3x²) = 3x² − 4", "3x² − 4 = 71, so 3x² = 75", "x² = 25", "!x = 5 or x = −5"],
    "note": "Build the composite as an expression first, then solve. Square roots give two answers."},
   {"level": "Killer", "skill": "Finding unknowns", "ws": "Q29, 31",
    "q": ["f(x) = ax + b", "f(2) = 11 and f⁻¹(23) = 6", "Work out the values of a and b."],
    "a": ["f⁻¹(23) = 6 means f(6) = 23", "2a + b = 11 and 6a + b = 23", "Subtract: 4a = 12", "!a = 3 and b = 5"],
    "note": "An inverse fact is a forwards fact in disguise. Two facts give simultaneous equations."}]},
}
