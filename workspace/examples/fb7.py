"""Foundation lesson examples, topics 24-27. All arithmetic checked below."""
from fractions import Fraction as Fr
from math import gcd

def lcm(a, b): return a * b // gcd(a, b)

# 24 Factors, multiples & primes
assert [d for d in range(1, 19) if 18 % d == 0] == [1, 2, 3, 6, 9, 18] and [7 * k for k in range(1, 6)] == [7, 14, 21, 28, 35]
assert 51 == 3 * 17 and gcd(12, 18) == 6 and lcm(4, 6) == 12
assert 2 ** 2 * 3 * 5 == 60
assert 2 ** 3 * 3 == 24 and 2 ** 2 * 3 ** 2 == 36 and gcd(24, 36) == 12 == 2 ** 2 * 3 and lcm(24, 36) == 72 == 2 ** 3 * 3 ** 2
assert lcm(12, 18) == 36
assert lcm(6, 8) == 24 and 24 // 6 == 4 and 24 // 8 == 3

# 25 Equivalent & simplifying fractions
assert Fr(2, 3) == Fr(8, 12) and Fr(3, 5) == Fr(12, 20)
assert Fr(6, 8) == Fr(3, 4) and Fr(4, 10) == Fr(2, 5)
assert Fr(24, 36) == Fr(2, 3)
assert divmod(17, 5) == (3, 2) and 3 * 7 + 2 == 23
assert sorted([Fr(5, 6), Fr(3, 4), Fr(2, 3)]) == [Fr(2, 3), Fr(3, 4), Fr(5, 6)] and (Fr(5, 6) * 12, Fr(3, 4) * 12, Fr(2, 3) * 12) == (10, 9, 8)
k = 60 // 10; assert (3 * k, 7 * k) == (18, 42) and Fr(18, 42) == Fr(3, 7)

# 26 Perimeter
assert 2 * (7 + 9) == 32 and 6 * 4 == 24
assert 36 // 4 == 9 and (30 - 2 * 9) // 2 == 6
assert 10 + 8 + 6 + 3 + 4 + 5 == 36 and 6 + 4 == 10 and 3 + 5 == 8
assert 40 // 8 == 5 and 2 * (8 + 5) == 26
assert 2 * (12 + 7) - 1 == 37 and 37 * 15 == 555
w = 7; assert 2 * (w + 2 * w) == 42 and w * 2 * w == 98

# 27 Coordinates & midpoints
assert (Fr(-2 + 4, 2), Fr(1 + 5, 2)) == (1, 3) and (Fr(3 - 4, 2), Fr(2 - 3, 2)) == (Fr(-1, 2), Fr(-1, 2))
assert (3 - (-2)) * (2 - (-1)) == 15
P, M = (1, -3), (4, 1); Q = (2 * M[0] - P[0], 2 * M[1] - P[1]); assert Q == (7, 5)
A, B, C = (1, 1), (5, 1), (7, 4); Dp = (A[0] + C[0] - B[0], A[1] + C[1] - B[1]); assert Dp == (3, 4)

T = {
 24: {"name": "Factors, multiples & primes",
  "ex": [
   {"level": "Good", "skill": "Factors and multiples", "ws": "Q1–6, 10, 22",
    "q": ["(a) List all the factors of 18.", "(b) Write down the first five multiples of 7."],
    "a": ["(a) Factor pairs: 1 × 18, 2 × 9, 3 × 6", "!1, 2, 3, 6, 9, 18", "!(b) 7, 14, 21, 28, 35"],
    "note": "Find factors in pairs so you don't miss any. Multiples are the times table."},
   {"level": "Good", "skill": "Primes, HCF and LCM by listing", "ws": "Q7–9, 11–13, 18–21",
    "q": ["(a) Is 51 a prime number? Explain.", "(b) Find the HCF of 12 and 18.", "(c) Find the LCM of 4 and 6."],
    "a": ["!(a) No: 51 = 3 × 17", "(b) Factors in common: 1, 2, 3, 6", "!HCF = 6", "(c) Multiples: 4, 8, 12... and 6, 12...", "!LCM = 12"],
    "note": "HCF: the biggest factor they share. LCM: the smallest multiple they share."},
   {"level": "Great", "skill": "Product of prime factors", "ws": "Q25–29, 39",
    "q": ["Write 60 as a product of its prime factors.", "Give your answer in index form."],
    "fig": "f24_tree", "alt": "Factor tree for 60: 60 splits into 6 and 10, 6 into 2 and 3, 10 into 2 and 5",
    "a": ["60 = 2 × 2 × 3 × 5", "!60 = 2² × 3 × 5"],
    "note": "Keep splitting until every end of the tree is prime. Then write them in order."},
   {"level": "Great", "skill": "HCF and LCM from prime factors", "ws": "Q30–38",
    "q": ["24 = 2³ × 3 and 36 = 2² × 3²", "Find (a) the HCF of 24 and 36", "(b) the LCM of 24 and 36"],
    "a": ["(a) Lowest powers: 2² × 3", "!HCF = 12", "(b) Highest powers: 2³ × 3²", "!LCM = 72"],
    "note": "HCF: take the primes they share, with the lower power. LCM: take every prime, with the higher power."},
   {"level": "Killer", "skill": "When do they happen together?", "ws": "Q41, 45, 47",
    "q": ["Bus A leaves the station every 12 minutes.", "Bus B leaves every 18 minutes.", "Both buses leave at 9:00. When do they next leave together?"],
    "a": ["Multiples of 12: 12, 24, 36...", "Multiples of 18: 18, 36...", "LCM = 36 minutes", "!9:36"],
    "note": "'Next time together' is an LCM question. Add the LCM to the start time."},
   {"level": "Killer", "skill": "Buying in packs", "ws": "Q42, 50",
    "q": ["Rolls come in packs of 6. Burgers come in packs of 8.", "Sam wants the same number of rolls and burgers.", "What is the smallest number of packs of each he can buy?"],
    "a": ["LCM of 6 and 8 = 24", "Rolls: 24 ÷ 6 = 4 packs", "Burgers: 24 ÷ 8 = 3 packs", "!4 packs of rolls and 3 packs of burgers"],
    "note": "Find the LCM, then divide to answer the actual question: how many packs."}]},
 25: {"name": "Equivalent & simplifying fractions",
  "ex": [
   {"level": "Good", "skill": "Equivalent fractions", "ws": "Q7–16",
    "q": ["Find the missing numbers.", "(a) $\\dfrac{2}{3} = \\dfrac{?}{12}$          (b) $\\dfrac{3}{5} = \\dfrac{12}{?}$"],
    "a": ["(a) 3 × 4 = 12, so 2 × 4", "!8", "(b) 3 × 4 = 12, so 5 × 4", "!20"],
    "note": "Whatever you do to the bottom, do the same to the top."},
   {"level": "Good", "skill": "Simplifying fractions", "ws": "Q17–28",
    "q": ["Simplify", "(a) $\\dfrac{6}{8}$          (b) $\\dfrac{4}{10}$"],
    "a": ["(a) Divide top and bottom by 2", "!$\\dfrac{3}{4}$", "(b) Divide top and bottom by 2", "!$\\dfrac{2}{5}$"],
    "note": "Divide the top and bottom by the same number."},
   {"level": "Great", "skill": "Simplifying fully", "ws": "Q29–36, 55",
    "q": ["Simplify fully $\\dfrac{24}{36}$"],
    "a": ["÷ 2: $\\dfrac{12}{18}$", "÷ 2: $\\dfrac{6}{9}$", "÷ 3: $\\dfrac{2}{3}$", "!$\\dfrac{2}{3}$ (or ÷ 12 in one go)"],
    "note": "'Fully' means keep going until no number divides both. Dividing by the HCF does it in one step."},
   {"level": "Great", "skill": "Mixed numbers and improper fractions", "ws": "Q43–46",
    "q": ["(a) Write $\\dfrac{17}{5}$ as a mixed number.", "(b) Write $3\\dfrac{2}{7}$ as an improper fraction."],
    "a": ["(a) 17 ÷ 5 = 3 remainder 2", "!$3\\dfrac{2}{5}$", "(b) 3 × 7 + 2 = 23", "!$\\dfrac{23}{7}$"],
    "note": "The remainder becomes the new numerator. The denominator stays the same."},
   {"level": "Killer", "skill": "Ordering fractions", "ws": "Q41–42, 47–49",
    "q": ["Write these fractions in order, smallest first.", "$\\dfrac{5}{6}$          $\\dfrac{3}{4}$          $\\dfrac{2}{3}$"],
    "a": ["Common denominator 12:", "$\\dfrac{10}{12}$, $\\dfrac{9}{12}$, $\\dfrac{8}{12}$", "!$\\dfrac{2}{3}$, $\\dfrac{3}{4}$, $\\dfrac{5}{6}$"],
    "note": "Make the denominators the same, then compare the tops. Write the answer using the original fractions."},
   {"level": "Killer", "skill": "Reasoning with equivalent fractions", "ws": "Q52, 56",
    "q": ["A fraction is equivalent to $\\dfrac{3}{7}$.", "Its numerator and denominator add up to 60.", "Find the fraction."],
    "a": ["3 + 7 = 10, and 60 ÷ 10 = 6", "3 × 6 = 18 and 7 × 6 = 42", "!$\\dfrac{18}{42}$"],
    "note": "This is like sharing 60 in the ratio 3 : 7. Check: 18 + 42 = 60, and it simplifies to 3 over 7."}]},
 26: {"name": "Perimeter",
  "ex": [
   {"level": "Good", "skill": "Perimeter of rectangles and regular shapes", "ws": "Q5–22, 24",
    "q": ["Work out the perimeter of", "(a) a rectangle 7 m by 9 m", "(b) a regular hexagon with sides of 4 cm"],
    "a": ["(a) 7 + 9 + 7 + 9", "!32 m", "(b) A hexagon has 6 equal sides: 6 × 4", "!24 cm"],
    "note": "Perimeter is the distance all the way round. Regular means all the sides are equal."},
   {"level": "Good", "skill": "Working backwards", "ws": "Q23, 27–30",
    "q": ["(a) A square has a perimeter of 36 cm. Find the length of one side.", "(b) A rectangle has a perimeter of 30 cm and a length of 9 cm. Find its width."],
    "a": ["(a) 36 ÷ 4", "!9 cm", "(b) 30 − 9 − 9 = 12", "!12 ÷ 2 = 6 cm"],
    "note": "For the rectangle, take away both lengths, then halve what's left for the two widths."},
   {"level": "Great", "skill": "Missing sides on a compound shape", "ws": "Q25–26",
    "q": ["Work out the perimeter of this shape."],
    "fig": "f26_L", "alt": "L-shape: bottom 10 cm, left 8 cm, top 6 cm, right side 5 cm; two unlabelled sides",
    "a": ["Missing across: 10 − 6 = 4 cm", "Missing up: 8 − 5 = 3 cm", "10 + 8 + 6 + 3 + 4 + 5", "!36 cm"],
    "note": "Find the missing sides first, then add all six sides. Tick each side as you add it."},
   {"level": "Great", "skill": "From area to perimeter", "ws": "Q35, 38",
    "q": ["A rectangle has an area of 40 cm² and a length of 8 cm.", "Work out its perimeter."],
    "a": ["Width = 40 ÷ 8 = 5 cm", "8 + 5 + 8 + 5", "!26 cm"],
    "note": "Use the area to find the missing side first. Don't mix up area and perimeter."},
   {"level": "Killer", "skill": "Fencing costs", "ws": "Q41, 48",
    "q": ["A garden is a rectangle, 12 m by 7 m.", "Fencing costs £15 per metre.", "A 1 m gap is left for a gate.", "Work out the cost of the fence."],
    "a": ["Perimeter: 12 + 7 + 12 + 7 = 38 m", "Fence: 38 − 1 = 37 m", "!37 × £15 = £555"],
    "note": "Break it into steps: perimeter, take off the gate, then the cost."},
   {"level": "Killer", "skill": "Perimeter with algebra", "ws": "Q39, 43–44",
    "q": ["A rectangle's length is twice its width.", "Its perimeter is 42 cm.", "Work out its area."],
    "a": ["Width w, length 2w", "w + 2w + w + 2w = 6w = 42, so w = 7", "Length = 14 cm", "!Area = 14 × 7 = 98 cm²"],
    "note": "Use a letter for the width. Solve for it, then answer the real question: the area."}]},
 27: {"name": "Coordinates & midpoints",
  "ex": [
   {"level": "Good", "skill": "Reading coordinates", "ws": "Q1–8",
    "q": ["Write down the coordinates of", "(a) A", "(b) C", "(c) E"],
    "fig": "f27_grid", "alt": "Coordinate grid from −5 to 5 with points A(3, 2), B(−4, 1), C(2, −3), D(−3, 0), E(−2, −4)",
    "a": ["!(a) (3, 2)", "!(b) (2, −3)", "!(c) (−2, −4)"],
    "note": "Across first, then up: (x, y). Along the corridor, then up (or down) the stairs."},
   {"level": "Good", "skill": "Negatives and the axes", "ws": "Q9–14",
    "q": ["Use the same grid.", "(a) Which point is at (−4, 1)?", "(b) Which point is on the x-axis?", "(c) Which point has both coordinates negative?"],
    "fig": "f27_grid", "alt": "Coordinate grid from −5 to 5 with points A(3, 2), B(−4, 1), C(2, −3), D(−3, 0), E(−2, −4)",
    "a": ["!(a) B", "(b) y-coordinate is 0", "!D", "!(c) E"],
    "note": "Points on the x-axis have y = 0. Points on the y-axis have x = 0."},
   {"level": "Great", "skill": "Midpoints", "ws": "Q15–20",
    "q": ["Find the midpoint of", "(a) (−2, 1) and (4, 5)", "(b) (3, 2) and (−4, −3)"],
    "a": ["(a) $(\\dfrac{-2 + 4}{2}, \\dfrac{1 + 5}{2})$", "!(1, 3)", "(b) $(\\dfrac{3 - 4}{2}, \\dfrac{2 - 3}{2})$", "!(−0.5, −0.5)"],
    "note": "Add the x's and halve. Add the y's and halve. It's the mean of the coordinates."},
   {"level": "Great", "skill": "Missing corners and lengths", "ws": "Q21–26",
    "q": ["A rectangle has corners at (−2, −1), (3, −1) and (3, 2).", "(a) Find the coordinates of the fourth corner.", "(b) Work out the area of the rectangle."],
    "a": ["!(a) (−2, 2)", "(b) Width: 3 − (−2) = 5", "Height: 2 − (−1) = 3", "!Area = 15 square units"],
    "note": "Sketch it. Lengths along a grid line: subtract the coordinates that change."},
   {"level": "Killer", "skill": "Midpoint backwards", "ws": "Q27, 29",
    "q": ["M(4, 1) is the midpoint of the line PQ.", "P is the point (1, −3).", "Find the coordinates of Q."],
    "a": ["P to M: x goes up 3, y goes up 4", "Do the same again from M", "!Q = (7, 5)"],
    "note": "The midpoint is halfway, so the step from P to M is the same as the step from M to Q."},
   {"level": "Killer", "skill": "The fourth corner of a parallelogram", "ws": "Q28, 32",
    "q": ["ABCD is a parallelogram.", "A is (1, 1), B is (5, 1) and C is (7, 4).", "Find the coordinates of D."],
    "a": ["B to C: right 2, up 3", "A to D is the same move", "!D = (3, 4)"],
    "note": "Opposite sides of a parallelogram are the same length and direction. Sketch it to check."}]},
}
