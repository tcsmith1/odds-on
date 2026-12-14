"""Higher topics 11-13."""
from sympy import Rational as R, symbols, Eq, solve, expand, factor
x, k = symbols("x k")
assert R(2,3)+R(1,5)==R(13,15) and R(5,6)-R(3,8)==R(11,24)
assert R(4,9)*R(3,8)==R(1,6) and R(3,5)/R(9,10)==R(2,3)
assert R(11,4)+R(5,3)==R(53,12) and R(16,5)-R(3,2)==R(17,10)
assert R(5,2)*R(8,5)==4 and R(8,3)/R(10,9)==R(12,5)
left=R(3,4); food=R(2,3)*left; assert left-food==R(1,4)
assert 1-R(1,3)-R(2,5)==R(4,15) and 8/R(4,15)==30
assert (84*R(3,7),84*R(4,7))==(36,48) and [180*R(n,9) for n in (2,3,4)]==[40,60,80]
assert R(36,60)==R(3,5) and R(40,120)==R(1,3) and R(14,4)==R(7,2)
assert 40/5*8==64
assert R(45,5)==9 and 3*9==27
ben=R(3,4)*R(2,3); assert ben==R(1,2) and ben*R(8,10)==R(2,5)
assert solve(Eq(8*k+12,2*(3*k+12)))[0]==6 and (48+12)==2*(18+12)
assert solve(x**3-9*x)==[-3,0,3] and solve((x-3)*(x+2))==[-2,3]
a,b=5,3; assert a*b**0==5 and a*b**2==45
kk=solve(Eq(-4*k,-8))[0]; assert kk==2 and expand(2*(x+1)*(x-4))==2*x**2-6*x-8
D="\\dfrac"
def fr(a,b): return f"{D}{{{a}}}{{{b}}}"
def mx(w,a,b): return f"{w}{D}{{{a}}}{{{b}}}"
T = {
 11: {"name": "Fraction arithmetic", "ex": [
   {"level": "Good", "skill": "Adding and subtracting fractions", "ws": "Q1–5",
    "q": ["Work out, giving each answer in its simplest form.", f"(a) ${fr(2,3)} + {fr(1,5)}$", f"(b) ${fr(5,6)} - {fr(3,8)}$"],
    "a": [f"!(a) ${fr(10,15)} + {fr(3,15)} = {fr(13,15)}$", f"!(b) ${fr(20,24)} - {fr(9,24)} = {fr(11,24)}$"],
    "note": "Use a common denominator (the lowest common multiple). Only add or subtract the numerators."},
   {"level": "Good", "skill": "Multiplying and dividing fractions", "ws": "Q6–10",
    "q": ["Work out, giving each answer in its simplest form.", f"(a) ${fr(4,9)} \\times {fr(3,8)}$", f"(b) ${fr(3,5)} \\div {fr(9,10)}$"],
    "a": [f"!(a) ${fr(12,72)} = {fr(1,6)}$", f"!(b) ${fr(3,5)} \\times {fr(10,9)} = {fr(30,45)} = {fr(2,3)}$"],
    "note": "Multiply: tops times tops, bottoms times bottoms. Divide: keep, change, flip. Cancel first to keep numbers small."},
   {"level": "Great", "skill": "Adding and subtracting mixed numbers", "ws": "Q15–16, 19, 25",
    "q": ["Work out", f"(a) ${mx(2,3,4)} + {mx(1,2,3)}$", f"(b) ${mx(3,1,5)} - {mx(1,1,2)}$"],
    "a": [f"(a) ${fr(33,12)} + {fr(20,12)}$", f"!$= {fr(53,12)} = {mx(4,5,12)}$", f"(b) ${fr(32,10)} - {fr(15,10)}$", f"!$= {fr(17,10)} = {mx(1,7,10)}$"],
    "note": "Changing to improper fractions always works, even when the second fraction part is bigger."},
   {"level": "Great", "skill": "Multiplying and dividing mixed numbers", "ws": "Q17–18, 20–21",
    "q": ["Work out", f"(a) ${mx(2,1,2)} \\times {mx(1,3,5)}$", f"(b) ${mx(2,2,3)} \\div {mx(1,1,9)}$"],
    "a": [f"!(a) ${fr(5,2)} \\times {fr(8,5)} = 4$", f"(b) ${fr(8,3)} \\times {fr(9,10)} = {fr(72,30)}$", f"!$= {mx(2,2,5)}$"],
    "note": f"Always convert mixed numbers to improper fractions before × or ÷. Never multiply the whole numbers separately."},
   {"level": "Killer", "skill": "Fraction of what is left", "ws": "Q32, 39",
    "q": [f"Ella spends ${fr(1,4)}$ of her money on clothes.", f"She spends ${fr(2,3)}$ of what is left on food.", "What fraction of her money does she have left?"],
    "a": [f"After clothes: ${fr(3,4)}$ left", f"Food: ${fr(2,3)} \\times {fr(3,4)} = {fr(1,2)}$", f"!Left: ${fr(3,4)} - {fr(1,2)} = {fr(1,4)}$"],
    "note": "'Of what is left' means multiply by the remaining fraction, not the whole."},
   {"level": "Killer", "skill": "Working back to the whole", "ws": "Q33, 36, 41",
    "q": [f"${fr(1,3)}$ of a class walk to school and ${fr(2,5)}$ come by bus.", "The other 8 students cycle.", "How many students are in the class?"],
    "a": [f"$1 - {fr(1,3)} - {fr(2,5)} = {fr(4,15)}$", f"${fr(4,15)}$ of the class = 8", f"$8 \\div 4 \\times 15$", "!30 students"],
    "note": "Find the fraction that the known amount represents, then scale up: 4 parts = 8, so 15 parts = 30."}]},
 12: {"name": "Sharing in a ratio", "ex": [
   {"level": "Good", "skill": "Sharing an amount", "ws": "Q1–7",
    "q": ["(a) Share £84 in the ratio 3 : 4", "(b) Share £180 in the ratio 2 : 3 : 4"],
    "a": ["(a) 7 parts: 84 ÷ 7 = 12", "!£36 and £48", "(b) 9 parts: 180 ÷ 9 = 20", "!£40, £60 and £80"],
    "note": "Add the parts, find one part, then multiply. Check the shares add up to the total."},
   {"level": "Good", "skill": "Simplifying ratios", "ws": "Q8–12",
    "q": ["(a) Simplify 36 : 60", "(b) Write 40 minutes : 2 hours in its simplest form.", "(c) Write 4 : 14 in the form 1 : n"],
    "a": ["!(a) 3 : 5  (÷ 12)", "(b) 40 : 120", "!1 : 3", "!(c) 1 : 3.5  (÷ 4)"],
    "note": "Same units first. For 1 : n, divide both parts by the first number: n can be a decimal."},
   {"level": "Great", "skill": "When you know one share", "ws": "Q13–14, 20, 24",
    "q": ["Apples : oranges = 5 : 3", "There are 40 apples in a box.", "How many pieces of fruit are in the box altogether?"],
    "a": ["5 parts = 40, so 1 part = 8", "8 parts in total", "!8 × 8 = 64 pieces of fruit"],
    "note": "The 40 is the apples' share, not the total. Use it to find one part."},
   {"level": "Great", "skill": "When you know the difference", "ws": "Q15–17, 23",
    "q": ["Some money is shared between A, B and C in the ratio 2 : 3 : 7", "C gets £45 more than A.", "How much does B get?"],
    "a": ["Difference: 7 − 2 = 5 parts", "5 parts = £45, so 1 part = £9", "!B = 3 × 9 = £27"],
    "note": "The difference between shares is a number of parts too."},
   {"level": "Killer", "skill": "Ratio, fractions and percentages", "ws": "Q27–28",
    "q": [f"Ann gets $\\dfrac{{1}}{{4}}$ of a prize. Ben and Cat share the rest in the ratio 2 : 1.", "Ben spends 20% of his share.", "What fraction of the whole prize does Ben have left?"],
    "a": [f"Rest = $\\dfrac{{3}}{{4}}$; Ben gets $\\dfrac{{2}}{{3}} \\times \\dfrac{{3}}{{4}} = \\dfrac{{1}}{{2}}$", f"He keeps 80%: $0.8 \\times \\dfrac{{1}}{{2}}$", f"!$= \\dfrac{{2}}{{5}}$ of the prize"],
    "note": "Work in fractions of the whole prize throughout. A ratio of 2 : 1 means 2 out of 3 parts."},
   {"level": "Killer", "skill": "Ratios that change over time", "ws": "Q25–26, 29, 35",
    "q": ["The ages of a father and his son are in the ratio 8 : 3", "In 12 years' time, the ratio will be 2 : 1", "How old are they now?"],
    "a": ["Now: 8k and 3k", "8k + 12 = 2(3k + 12)", "8k + 12 = 6k + 24, so k = 6", "!Father 48, son 18"],
    "note": "Both ages go up by 12. Check: 60 : 30 = 2 : 1."}]},
 13: {"name": "Recognising graph shapes", "ex": [
   {"level": "Good", "skill": "Match the equation to the graph", "ws": "Q1–8", "fig": "h13_match",
    "q": ["Match each equation to its graph.", "y = x² − 4", "y = 3 − 2x", "$y = \\dfrac{1}{x}$", "$y = \\dfrac{1}{3}x^{3}$"],
    "a": ["!y = x² − 4: C (quadratic)", "!y = 3 − 2x: A (straight line)", f"!$y = \\dfrac{{1}}{{x}}$: B (reciprocal)", f"!$y = \\dfrac{{1}}{{3}}x^{{3}}$: D (cubic)"],
    "note": "Highest power tells you the family: x (line), x² (U or ∩), x³ (S-shape), 1/x (two separate curves)."},
   {"level": "Good", "skill": "Name the type of graph", "ws": "Q9–11",
    "q": ["What type of graph does each equation give?", "(a) y = 4 − x²", "(b) y = 2x³ + 1", "$\\mathrm{(c)}\\ y = \\dfrac{6}{x}$", "(d) y = 5x − 2"],
    "a": ["!(a) Quadratic: ∩-shaped (−x²)", "!(b) Cubic", "!(c) Reciprocal", "!(d) Straight line"],
    "note": "A negative x² term turns the U upside down."},
   {"level": "Great", "skill": "Where a quadratic crosses the axes", "ws": "Q13–15, 22",
    "q": ["y = (x − 3)(x + 2)", "(a) Where does the graph cross the x-axis?", "(b) Where does it cross the y-axis?"],
    "a": ["(a) y = 0 when x − 3 = 0 or x + 2 = 0", "!(3, 0) and (−2, 0)", "(b) x = 0: y = (−3)(2)", "!(0, −6)"],
    "note": "x-axis: set y = 0, so each bracket = 0 (watch the signs). y-axis: set x = 0."},
   {"level": "Great", "skill": "Roots of a cubic", "ws": "Q17, 28",
    "q": ["Where does y = x³ − 9x cross the x-axis?"],
    "a": ["x³ − 9x = x(x² − 9)", "= x(x − 3)(x + 3)", "!x = 0, 3 and −3"],
    "note": "Take out the common factor x first, then the difference of two squares."},
   {"level": "Killer", "skill": "Exponential graphs", "ws": "Q25–26, 30",
    "q": ["The graph of $y = ab^{x}$ passes through (0, 5) and (2, 45).", "Work out the values of a and b."],
    "a": ["x = 0: $5 = a \\times b^{0} = a$", "x = 2: $45 = 5 \\times b^{2}$", "$b^{2} = 9$", "!a = 5 and b = 3"],
    "note": "Any number to the power 0 is 1, so the point (0, a) gives a straight away. b is positive for exponential growth."},
   {"level": "Killer", "skill": "Equation from roots and intercept", "ws": "Q21, 29, 34",
    "q": ["A quadratic graph crosses the x-axis at −1 and 4.", "It crosses the y-axis at −8.", "Find its equation in the form y = ax² + bx + c."],
    "a": ["y = k(x + 1)(x − 4)", "x = 0: −8 = k × 1 × (−4), so k = 2", "y = 2(x² − 3x − 4)", "!y = 2x² − 6x − 8"],
    "note": "Roots give the brackets (signs swap). The y-intercept gives the multiplier k."}]},
}
