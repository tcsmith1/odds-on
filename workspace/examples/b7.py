"""Higher topics 21-24."""
import math
from sympy import symbols, expand, factor, Rational as R, pi, sqrt, solve, Eq, simplify
n, x = symbols("n x")
d = math.radians
assert round(12*math.sin(d(35)), 1) == 6.9 and round(math.degrees(math.atan(0.7)), 1) == 35.0
assert round(40*math.tan(d(28)), 1) == 21.3 and round(9/math.cos(d(50)), 1) == 14.0
BD = 14*math.sin(d(40)); assert round(BD, 2) == 9.0 and round(math.degrees(math.atan(BD/6)), 1) == 56.3
assert round(math.degrees(math.atan(5/10)), 1) == 26.6 and math.hypot(8, 6) == 10
assert R(1, 2)*6*4*10 == 120 and round(float(144*pi), 1) == 452.4
assert R(1, 3)*36*8 == 96 and round(float(96*pi), 1) == 301.6 and round(float(60*pi), 1) == 188.5
assert 2*25 + 25 == 75 and round(float(75*pi), 1) == 235.6
assert 9*10 + R(2, 3)*27 == 108 and round(float(108*pi), 1) == 339.3
assert R(4, 3)*216 == 288 and R(288, 16) == 18
assert round(9.45/7*12, 2) == 16.2 and 5*12/6 == 10
assert R(48, 16) == 3 and 3*49 == 147
assert 18*4 == 72 and 72/2 == 36
assert R(3, 2)**3 == R(27, 8) and (R(27, 8) - 1)*100 == R(475, 2)
assert R(12, 4) == 3 and (R(21, 3))**2 == 49
assert expand(4*(n + 3) + 2*(n - 1)) == 6*n + 10
assert expand(n + n + 1 + n + 2) == 3*n + 3
assert expand(2*n + 2*n + 2 + 2*n + 4) == 6*n + 6
assert expand((n + 6)**2 - (n + 2)**2) == 8*n + 32
assert expand((2*n + 1)**2 - (2*n - 1)**2) == 8*n
assert expand((x + 4)**2 + 4) == x**2 + 8*x + 20
T = {
 21: {"name": "Trigonometry: SOH CAH TOA", "ex": [
   {"level": "Good", "skill": "Finding a side", "ws": "Q1–6, 12", "fig": "h21_sin",
    "q": ["Work out the length x.", "Give your answer to 1 decimal place."],
    "a": ["Opposite and hypotenuse: SOH", "x = 12 × sin 35°", "!x = 6.9 cm"],
    "note": "Label the sides O, A and H from the angle, choose the ratio, then rearrange."},
   {"level": "Good", "skill": "Finding an angle", "ws": "Q7–11", "fig": "h21_tan",
    "q": ["Work out the size of angle θ.", "Give your answer to 1 decimal place."],
    "a": ["Opposite and adjacent: TOA", "tan θ = 7 ÷ 10 = 0.7", "θ = tan⁻¹(0.7)", "!θ = 35.0°"],
    "note": "For an angle, use the inverse button (shift, then tan). Check the calculator is in degrees."},
   {"level": "Great", "skill": "Angle of elevation", "ws": "Q13–14, 16, 19", "fig": "h21_tree",
    "q": ["From a point 40 m from the foot of a tree, the angle of elevation of the top is 28°.", "Work out the height of the tree, h.", "Give your answer to 1 decimal place."],
    "a": ["Opposite and adjacent: TOA", "h = 40 × tan 28°", "!h = 21.3 m"],
    "note": "The angle of elevation is measured up from the horizontal. Draw the right-angled triangle."},
   {"level": "Great", "skill": "When x is on the bottom", "ws": "Q1–6, 17", "fig": "h21_cos",
    "q": ["Work out the length x.", "Give your answer to 1 decimal place."],
    "a": ["Adjacent and hypotenuse: CAH", "cos 50° = 9 ÷ x", "x = 9 ÷ cos 50°", "!x = 14.0 cm"],
    "note": "If x is the hypotenuse it ends up dividing. Sense check: the hypotenuse is the longest side."},
   {"level": "Killer", "skill": "Two triangles", "ws": "Q27–30", "fig": "h21_two",
    "q": ["Work out the size of angle θ.", "Give your answer to 1 decimal place."],
    "a": ["Triangle ABD: BD = 14 × sin 40° = 8.999…", "Triangle BCD: tan θ = BD ÷ 6", "θ = tan⁻¹(8.999… ÷ 6)", "!θ = 56.3°"],
    "note": "Find the shared side (BD) first. Keep its unrounded value in the calculator."},
   {"level": "Killer", "skill": "Trigonometry in 3D", "ws": "Q21–26", "fig": "h21_cuboid",
    "q": ["The diagram shows a cuboid.", "Work out the angle between AG and the base ABCD.", "Give your answer to 1 decimal place."],
    "a": ["AC = √(8² + 6²) = 10 cm", "Triangle ACG: tan(GAC) = 5 ÷ 10", "!Angle GAC = 26.6°"],
    "note": "The angle with the base is between the line and its shadow on the base (AC). Pythagoras first."}]},
 22: {"name": "Volume & surface area", "ex": [
   {"level": "Good", "skill": "Volume of a prism", "ws": "Q1–4, 11", "fig": "h22_prism",
    "q": ["The diagram shows a triangular prism.", "Work out its volume."],
    "a": ["Cross-section: ½ × 6 × 4 = 12 cm²", "!Volume = 12 × 10 = 120 cm³"],
    "note": "Volume of any prism = area of cross-section × length."},
   {"level": "Good", "skill": "Volume of a cylinder", "ws": "Q5, 8, 12",
    "q": ["A cylinder has radius 4 cm and height 9 cm.", "Work out its volume.", "(a) in terms of π  (b) to 1 decimal place"],
    "a": ["V = πr²h = π × 4² × 9", "!(a) 144π cm³", "!(b) 452.4 cm³"],
    "note": "Square the radius only. 'In terms of π' means leave π as a symbol."},
   {"level": "Great", "skill": "Cones: volume and surface", "ws": "Q13, 16–17, 22", "fig": "h22_cone",
    "q": [f"Cone volume = $\\dfrac{{1}}{{3}}\\pi r^{{2}}h$", "Curved surface area = πrl", "Work out (a) the volume  (b) the curved surface area.", "Give your answers to 1 decimal place."],
    "a": [f"(a) $\\dfrac{{1}}{{3}} \\times \\pi \\times 6^{{2}} \\times 8 = 96\\pi$", "!301.6 cm³", "(b) π × 6 × 10 = 60π", "!188.5 cm²"],
    "note": "h is the vertical height, l is the slant height. Don't mix them up: if one is missing, use Pythagoras."},
   {"level": "Great", "skill": "Spheres and hemispheres", "ws": "Q14–15, 19, 21",
    "q": ["Surface area of a sphere = 4πr²", "A solid hemisphere has radius 5 cm.", "Work out its total surface area, to 1 decimal place."],
    "a": ["Curved part: ½ × 4π × 5² = 50π", "Flat circle: π × 5² = 25π", "Total = 75π", "!235.6 cm²"],
    "note": "A solid hemisphere has a flat circular face too. Half the sphere's surface plus one circle."},
   {"level": "Killer", "skill": "Compound solids", "ws": "Q25–26, 31", "fig": "h22_comp",
    "q": [f"Volume of a sphere = $\\dfrac{{4}}{{3}}\\pi r^{{3}}$", "The solid is a cylinder with a hemisphere on top.", "Work out its volume. Give your answer to 1 decimal place."],
    "a": ["Cylinder: π × 3² × 10 = 90π", f"Hemisphere: $\\dfrac{{1}}{{2}} \\times \\dfrac{{4}}{{3}} \\times \\pi \\times 3^{{3}} = 18\\pi$", "Total = 108π", "!339.3 cm³"],
    "note": "Split into shapes you know. Keep answers in terms of π until the end."},
   {"level": "Killer", "skill": "Melt and recast", "ws": "Q27–29",
    "q": ["A solid metal sphere has radius 6 cm.", "It is melted down and recast as a cylinder of radius 4 cm.", "Work out the height of the cylinder."],
    "a": [f"Sphere: $\\dfrac{{4}}{{3}} \\times \\pi \\times 6^{{3}} = 288\\pi$", "Cylinder: π × 4² × h = 16πh", "16πh = 288π", "!h = 18 cm"],
    "note": "The volume stays the same. Set the two volume expressions equal: the π's cancel."}]},
 23: {"name": "Direct & inverse proportion", "ex": [
   {"level": "Good", "skill": "Direct proportion", "ws": "Q1–2, 4, 7, 9",
    "q": ["7 notebooks cost £9.45.", "Work out the cost of 12 notebooks."],
    "a": ["1 notebook: 9.45 ÷ 7 = £1.35", "!12 notebooks: 12 × 1.35 = £16.20"],
    "note": "Find the cost of one (the unitary method), then multiply."},
   {"level": "Good", "skill": "Inverse proportion", "ws": "Q3, 5, 8, 10, 12",
    "q": ["5 workers take 12 days to build a wall.", "How long would 6 workers take, working at the same rate?"],
    "a": ["Total work: 5 × 12 = 60 worker-days", "!60 ÷ 6 = 10 days"],
    "note": "More workers means less time. Multiply to find the total, then divide."},
   {"level": "Great", "skill": "Proportion with squares", "ws": "Q13, 16, 21, 24",
    "q": ["$y \\propto x^{2}$", "y = 48 when x = 4", "Work out y when x = 7."],
    "a": ["y = kx²", "48 = k × 16, so k = 3", "y = 3x²", "!y = 3 × 49 = 147"],
    "note": "Write the equation with k, find k, rewrite the equation, then use it."},
   {"level": "Great", "skill": "Inverse square proportion", "ws": "Q15, 17–18",
    "q": [f"F is inversely proportional to the square of d.", "F = 18 when d = 2", "Work out the positive value of d when F = 2."],
    "a": [f"$F = \\dfrac{{k}}{{d^{{2}}}}$, so $18 = \\dfrac{{k}}{{4}}$", "k = 72", f"$2 = \\dfrac{{72}}{{d^{{2}}}}$, so $d^{{2}} = 36$", "!d = 6"],
    "note": "Inversely proportional means k goes on top and the variable goes underneath."},
   {"level": "Killer", "skill": "Percentage change", "ws": "Q22–23, 29–30, 36",
    "q": ["$y \\propto x^{3}$", "x increases by 50%.", "Work out the percentage increase in y."],
    "a": ["x is multiplied by 1.5", "y is multiplied by 1.5³ = 3.375", "!y increases by 237.5%"],
    "note": "Use a multiplier. 3.375 means 337.5% of the original, which is an increase of 237.5%."},
   {"level": "Killer", "skill": "Proportion with roots", "ws": "Q19, 27, 35",
    "q": ["y is directly proportional to the square root of x.", "y = 12 when x = 16", "Work out x when y = 21."],
    "a": ["y = k√x, so 12 = k × 4", "k = 3", "21 = 3√x, so √x = 7", "!x = 49"],
    "note": "Same method as before. To undo a square root at the end, square both sides."}]},
 24: {"name": "Algebraic proof", "ex": [
   {"level": "Good", "skill": "Show it is even", "ws": "Q5–7, 11",
    "q": ["n is an integer.", "Show that 4(n + 3) + 2(n − 1) is always even."],
    "a": ["4n + 12 + 2n − 2", "= 6n + 10", "= 2(3n + 5)", "!2 × an integer, so it is always even"],
    "note": "To show 'even', factorise out a 2. Always finish with a sentence."},
   {"level": "Good", "skill": "Consecutive integers", "ws": "Q3, 9",
    "q": ["Show that the sum of any three consecutive integers is a multiple of 3."],
    "a": ["Let the integers be n, n + 1 and n + 2", "n + n + 1 + n + 2 = 3n + 3", "= 3(n + 1)", "!3 × an integer, so a multiple of 3"],
    "note": "Consecutive integers: n, n + 1, n + 2. Using numbers only checks examples; it isn't a proof."},
   {"level": "Great", "skill": "Even numbers", "ws": "Q13–14, 22",
    "q": ["Prove that the sum of three consecutive even numbers is a multiple of 6."],
    "a": ["Let them be 2n, 2n + 2 and 2n + 4", "2n + 2n + 2 + 2n + 4 = 6n + 6", "= 6(n + 1)", "!6 × an integer, so a multiple of 6"],
    "note": "Even: 2n. Odd: 2n + 1. Next even number: add 2."},
   {"level": "Great", "skill": "Expand, then factorise", "ws": "Q15–16, 19",
    "q": ["Prove that (n + 6)² − (n + 2)² is a multiple of 8 for all integers n."],
    "a": ["n² + 12n + 36 − (n² + 4n + 4)", "= 8n + 32", "= 8(n + 4)", "!8 × an integer, so a multiple of 8"],
    "note": "Bracket the second square before subtracting. Then factorise to show the multiple."},
   {"level": "Killer", "skill": "Consecutive odd numbers", "ws": "Q25, 31–32",
    "q": ["Prove that the difference between the squares of two consecutive odd numbers is a multiple of 8."],
    "a": ["Let them be 2n − 1 and 2n + 1", "(2n + 1)² − (2n − 1)²", "= 4n² + 4n + 1 − 4n² + 4n − 1 = 8n", "!8 × an integer, so a multiple of 8"],
    "note": "Choose expressions that make the algebra easy: 2n − 1 and 2n + 1 are symmetrical."},
   {"level": "Killer", "skill": "Always positive", "ws": "Q29, 34",
    "q": ["Prove that x² + 8x + 20 > 0 for all values of x."],
    "a": ["Complete the square:", "x² + 8x + 20 = (x + 4)² + 4", "(x + 4)² ≥ 0 for all x", "!So (x + 4)² + 4 ≥ 4 > 0"],
    "note": "A square is never negative. Completing the square shows the smallest possible value."}]},
}
