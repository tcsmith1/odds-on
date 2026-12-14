"""Higher topics 3-7. Arithmetic checked with sympy."""
from sympy import symbols, Eq, solve, expand, Rational as R, simplify
x, y, k, a, b = symbols("x y k a b")

# ---- 3 y = mx + c
assert R(4 - (-2), 3 - 0) == 2                                   # G1 line through (0,-2),(3,4)
assert R(-2 - 6, 3 - (-1)) == -2                                 # G2b
assert solve(Eq(4*x + 2*y, 10), y)[0] == -2*x + 5 and solve(Eq(-2*x + 5, 0), x)[0] == R(5, 2)
m = R(10 - 1, 5 - 2); assert m == 3 and 1 - m*2 == -5             # Gr2
assert R(10 - 4, 3 - 1) == 3 and 3*7 + 1 == 22                   # K1: y = 3x + 1
c = 4 - R(-1, 2)*6; assert c == 7 and solve(Eq(-x/2 + 7, 0), x)[0] == 14 and R(1, 2)*14*7 == 49

# ---- 4 percentages
assert R(35, 100)*240 == 84 and 160*R(115, 100) == 184
assert R(27, 45)*100 == 60 and R(28, 80)*100 == 35
assert R(385)*R(88, 100) == R(33880, 100)
assert R(72 - 64, 64)*100 == R(25, 2)
assert R(125, 100)*R(80, 100) == 1
assert R(60, 100)*R(35, 100) + R(40, 100)*R(30, 100) == R(33, 100)

# ---- 5 expanding
assert expand(4*(2*x - 3) - 3*(x - 5)) == 5*x + 3
assert expand((x + 6)*(x - 4)) == x**2 + 2*x - 24 and expand((x - 5)**2) == x**2 - 10*x + 25
assert expand((3*x - 2)*(2*x + 5)) == 6*x**2 + 11*x - 10
assert expand((x + 5)**2 - (x - 1)**2) == 12*x + 24
assert expand((x + 2)*(x - 3)*(x + 4)) == x**3 + 3*x**2 - 10*x - 24
assert expand((4*x + 3)*(2*x - 5)) == 8*x**2 - 14*x - 15

# ---- 6 units
assert 54000 / 3600 == 15 and 80*50*45 == 180000 and abs(28*3.6 - 100.8) < 1e-9
assert round(60*1.15, 2) == 69 and round(92/1.15, 2) == 80 and 3.2*10000 == 32000

# ---- 7 equations
assert solve(Eq(5*x - 8, 27))[0] == 7 and solve(Eq(x/4 + 3, 9))[0] == 24
assert solve(Eq(12 - 3*x, 3))[0] == 3 and solve(Eq(4*x + 11, 3))[0] == -2
assert solve(Eq(6*x - 5, 2*x + 19))[0] == 6 and solve(Eq(5*(x - 3), 2*x + 9))[0] == 8
assert solve(Eq((2*x + 1)/3, x - 2))[0] == 7
assert solve(Eq(x + 3*x - 10 + 2*x + 40, 180))[0] == 25
assert solve(Eq((x + 1)/3 + (x - 1)/5, 6))[0] == 11

F = "\\dfrac"
T = {
 3: {"name": "Straight-line graphs: y = mx + c", "ex": [
   {"level": "Good", "skill": "Gradient and equation from a graph", "ws": "Q1–6",
    "q": ["The graph shows the straight line L.", "(a) Work out the gradient of L.", "(b) Write down the equation of L."], "fig": "h03_line",
    "a": ["Through (0, −2) and (3, 4)", "Gradient = 6 ÷ 3 = 2", "!(a) Gradient = 2", "!(b) y = 2x − 2"],
    "note": "Gradient = change in y ÷ change in x. The y-intercept is where the line crosses the y-axis."},
   {"level": "Good", "skill": "Reading y = mx + c, and gradient from two points", "ws": "Q7–16",
    "q": ["(a) Write down the gradient and the y-intercept of y = 5 − 3x", "(b) Work out the gradient of the line through (−1, 6) and (3, −2)."],
    "a": ["!(a) Gradient −3, y-intercept (0, 5)", "(b) Change in y: −2 − 6 = −8", "Change in x: 3 − (−1) = 4", "!Gradient = −8 ÷ 4 = −2"],
    "note": "In y = 5 − 3x the gradient is the number in front of x, sign included: −3. Watch the double negative in 3 − (−1)."},
   {"level": "Great", "skill": "Rearrange into y = mx + c", "ws": "Q17–19, 26–27",
    "q": ["A line has equation 4x + 2y = 10", "(a) Find its gradient and y-intercept.", "(b) Where does it cross the x-axis?"],
    "a": ["2y = −4x + 10", "y = −2x + 5", "!(a) Gradient −2, y-intercept (0, 5)", "!(b) y = 0: x = 2.5, so (2.5, 0)"],
    "note": "Get y on its own before reading off m and c. On the x-axis, y = 0."},
   {"level": "Great", "skill": "Equation of a line through two points", "ws": "Q20–25",
    "q": ["Find the equation of the line through (2, 1) and (5, 10)."],
    "a": ["Gradient = (10 − 1) ÷ (5 − 2) = 3", "y = 3x + c, and (2, 1) is on it", "1 = 6 + c, so c = −5", "!y = 3x − 5"],
    "note": "Find m first, then substitute one point to find c. Check with the other point: 3 × 5 − 5 = 10."},
   {"level": "Killer", "skill": "Points on the same line", "ws": "Q29–31, 35–36",
    "q": ["A(1, 4), B(3, 10) and C(7, k) lie on a straight line.", "Find the value of k."],
    "a": ["Gradient AB = 6 ÷ 2 = 3", "4 = 3 × 1 + c, so y = 3x + 1", "!k = 3 × 7 + 1 = 22"],
    "note": "Use two known points to get the equation, then substitute the third point's x."},
   {"level": "Killer", "skill": "Intercepts and area", "ws": "Q32, 34, 38",
    "q": [f"Line L has gradient $-{F}{{1}}{{2}}$ and passes through (6, 4).", "Work out the area of the triangle formed by L and the two axes."],
    "a": [f"4 = $-{F}{{1}}{{2}} \\times 6 + c$, so c = 7", "Crosses the y-axis at (0, 7)", "y = 0: x = 14, so (14, 0)", "!Area = ½ × 14 × 7 = 49 square units"],
    "note": "Sketch it. The triangle's base and height are the two intercepts."}]},
 4: {"name": "Percentages of amounts & percentage change", "ex": [
   {"level": "Good", "skill": "Percentages without a calculator", "ws": "Percentages of amounts Q1–12",
    "q": ["No calculator.", "(a) Work out 35% of 240", "(b) Increase 160 by 15%"],
    "a": ["(a) 10% = 24, so 30% = 72 and 5% = 12", "!35% = 72 + 12 = 84", "(b) 10% = 16 and 5% = 8, so 15% = 24", "!160 + 24 = 184"],
    "note": "Build from 10%, 5% and 1%. Increase means add the percentage on."},
   {"level": "Good", "skill": "One amount as a percentage of another", "ws": "Percentage change Q1–12",
    "q": ["(a) Write 27 out of 45 as a percentage.", "(b) What percentage of 80 is 28?"],
    "a": ["(a) 27 ÷ 45 = 0.6", "!0.6 × 100 = 60%", "(b) 28 ÷ 80 = 0.35", "!35%"],
    "note": "Divide the part by the whole, then multiply by 100."},
   {"level": "Great", "skill": "Multipliers", "ws": "Percentages of amounts Q13–24",
    "q": ["(a) Write down the multiplier for a 12% decrease.", "(b) A TV costs £385. In a sale it has 12% off. Work out the sale price."],
    "a": ["!(a) 100% − 12% = 88%, so 0.88", "!(b) 385 × 0.88 = £338.80"],
    "note": "Increase by r%: multiply by 1 + r/100. Decrease: 1 − r/100. One calculation, no adding back."},
   {"level": "Great", "skill": "Percentage change", "ws": "Percentage change Q13–24",
    "q": ["A ticket price rises from £64 to £72.", "Work out the percentage increase."],
    "a": ["Change = 72 − 64 = £8", "8 ÷ 64 × 100", "!= 12.5% increase"],
    "note": "Percentage change = change ÷ original × 100. Always divide by the original amount."},
   {"level": "Killer", "skill": "Successive percentage changes", "ws": "Percentages of amounts Q26, Percentage change Q26–27",
    "q": ["A price rises by 25%. The new price then falls by 20%.", "Work out the overall percentage change."],
    "a": ["Multipliers: 1.25 and 0.8", "1.25 × 0.8 = 1", "!No overall change (0%)"],
    "note": "Never add or subtract the percentages. Multiply the multipliers. Try £100 to convince the class."},
   {"level": "Killer", "skill": "Percentages of percentages", "ws": "Percentages of amounts Q29, Percentage change Q29, 35",
    "q": ["60% of the members of a club are adults. The rest are children.", "35% of the adults are women. 30% of the children are girls.", "What percentage of the members are female?"],
    "a": ["Women: 0.6 × 0.35 = 0.21", "Girls: 0.4 × 0.3 = 0.12", "!0.21 + 0.12 = 0.33, so 33%"],
    "note": "Multiply along each branch, then add. Imagine 100 members: 60 adults, so 21 women; 40 children, so 12 girls."}]},
 5: {"name": "Expanding brackets", "ex": [
   {"level": "Good", "skill": "Single brackets", "ws": "Q1–7",
    "q": ["Expand and simplify", "4(2x − 3) − 3(x − 5)"],
    "a": ["8x − 12 − 3x + 15", "!5x + 3"],
    "note": "−3 × −5 = +15: the sign in front of the bracket multiplies everything inside."},
   {"level": "Good", "skill": "Double brackets", "ws": "Q8–12",
    "q": ["Expand and simplify", "(a) (x + 6)(x − 4)", "(b) (x − 5)²"],
    "a": ["(a) x² − 4x + 6x − 24", "!x² + 2x − 24", "(b) (x − 5)(x − 5) = x² − 5x − 5x + 25", "!x² − 10x + 25"],
    "note": "Four multiplications every time. (x − 5)² is not x² + 25: write it as two brackets."},
   {"level": "Great", "skill": "Coefficients in front of x", "ws": "Q13–18",
    "q": ["Expand and simplify", "(3x − 2)(2x + 5)"],
    "a": ["6x² + 15x − 4x − 10", "!6x² + 11x − 10"],
    "note": "Use a grid or FOIL: 3x × 2x = 6x², then the two middle terms, then −2 × 5."},
   {"level": "Great", "skill": "Show that", "ws": "Q19–24",
    "q": ["Show that", "(x + 5)² − (x − 1)² = 12x + 24"],
    "a": ["(x + 5)² = x² + 10x + 25", "(x − 1)² = x² − 2x + 1", "x² + 10x + 25 − x² + 2x − 1", "!= 12x + 24 ✓"],
    "note": "Expand each square in full, then subtract the whole bracket: every sign in the second one changes."},
   {"level": "Killer", "skill": "Triple brackets", "ws": "Q25–30",
    "q": ["Expand and simplify", "(x + 2)(x − 3)(x + 4)"],
    "a": ["(x + 2)(x − 3) = x² − x − 6", "(x² − x − 6)(x + 4)", "= x³ + 4x² − x² − 4x − 6x − 24", "!x³ + 3x² − 10x − 24"],
    "note": "Expand two brackets first, then multiply each of the three terms by both terms of the last bracket: 6 products."},
   {"level": "Killer", "skill": "Identities: find the unknowns", "ws": "Q33–34",
    "q": ["(ax + 3)(2x − b) ≡ 8x² − 14x − 15", "Find the values of a and b."],
    "a": ["x² terms: 2a = 8, so a = 4", "Numbers: −3b = −15, so b = 5", "Check x terms: −20x + 6x = −14x ✓", "!a = 4 and b = 5"],
    "note": "≡ means true for every x, so match the x², x and number terms. Use the third to check."}]},
 6: {"name": "Units & conversions", "ex": [
   {"level": "Good", "skill": "Metric units and time", "ws": "Q1–10",
    "q": ["Convert", "(a) 2.75 km to metres", "(b) 640 ml to litres", "(c) 1 hour 24 minutes to hours"],
    "a": ["!(a) 2.75 × 1000 = 2750 m", "!(b) 640 ÷ 1000 = 0.64 litres", "(c) 24 ÷ 60 = 0.4", "!1.4 hours"],
    "note": "1 hour 24 minutes is not 1.24 hours: divide the minutes by 60."},
   {"level": "Good", "skill": "Exchange rates", "ws": "Q11–12, 22",
    "q": ["£1 = €1.15", "(a) Change £60 to euros.", "(b) Change €92 to pounds."],
    "a": ["!(a) 60 × 1.15 = €69", "!(b) 92 ÷ 1.15 = £80"],
    "note": "Pounds to euros: multiply. Euros to pounds: divide. Sense check: you get more euros than pounds."},
   {"level": "Great", "skill": "Area and volume units", "ws": "Q13–17",
    "q": ["(a) Change 3.2 m² to cm²", "(b) Change 6500 cm³ to litres (1 litre = 1000 cm³)"],
    "a": ["(a) 1 m² = 100 × 100 = 10 000 cm²", "!3.2 × 10 000 = 32 000 cm²", "!(b) 6500 ÷ 1000 = 6.5 litres"],
    "note": "Square the length factor for area (100² = 10 000) and cube it for volume (100³ = 1 000 000)."},
   {"level": "Great", "skill": "Compound units", "ws": "Q19–20, 23–24",
    "q": ["Change 54 km/h to m/s."],
    "a": ["54 km/h = 54 000 m in 3600 s", "!54 000 ÷ 3600 = 15 m/s"],
    "note": "Convert the distance and the time separately. Shortcut: km/h ÷ 3.6 = m/s."},
   {"level": "Killer", "skill": "Convert inside a problem", "ws": "Q25, 28, 34",
    "q": ["A fish tank is a cuboid 80 cm long, 0.5 m wide and 45 cm high.", "How many litres of water does it hold when full?"],
    "a": ["0.5 m = 50 cm", "80 × 50 × 45 = 180 000 cm³", "!180 000 ÷ 1000 = 180 litres"],
    "note": "Get every length into the same unit before multiplying, then convert cm³ to litres."},
   {"level": "Killer", "skill": "Compare speeds", "ws": "Q30–31",
    "q": ["A cheetah runs at 28 m/s. A car travels at 95 km/h.", "Which is faster? Show how you know."],
    "a": ["28 m/s × 3600 = 100 800 m per hour", "= 100.8 km/h", "!The cheetah: 100.8 km/h > 95 km/h"],
    "note": "Put both speeds in the same unit before comparing, and say which is faster."}]},
 7: {"name": "Solving linear equations", "ex": [
   {"level": "Good", "skill": "Two-step equations", "ws": "Q1–12",
    "q": ["Solve", "(a) 5x − 8 = 27", f"(b) ${F}{{x}}{{4}} + 3 = 9$"],
    "a": ["(a) 5x = 35", "!x = 7", "(b) $\\dfrac{x}{4} = 6$", "!x = 24"],
    "note": "Undo in reverse order: deal with + and − first, then × and ÷."},
   {"level": "Good", "skill": "Negatives", "ws": "Q5, 8, 12",
    "q": ["Solve", "(a) 12 − 3x = 3", "(b) 4x + 11 = 3"],
    "a": ["(a) 12 = 3 + 3x, so 9 = 3x", "!x = 3", "(b) 4x = −8", "!x = −2"],
    "note": "With −3x, add 3x to both sides to keep x positive. Answers can be negative."},
   {"level": "Great", "skill": "Unknowns on both sides and brackets", "ws": "Q13–23",
    "q": ["Solve", "(a) 6x − 5 = 2x + 19", "(b) 5(x − 3) = 2x + 9"],
    "a": ["(a) 4x = 24", "!x = 6", "(b) 5x − 15 = 2x + 9, so 3x = 24", "!x = 8"],
    "note": "Expand first, then collect x terms on the side with more x."},
   {"level": "Great", "skill": "Equations with fractions", "ws": "Q16, 24",
    "q": ["Solve", f"${F}{{2x + 1}}{{3}} = x - 2$"],
    "a": ["× 3: 2x + 1 = 3(x − 2)", "2x + 1 = 3x − 6", "!x = 7"],
    "note": "Multiply both sides by the denominator first. Put the whole right-hand side in a bracket."},
   {"level": "Killer", "skill": "Form and solve", "ws": "Q25–34",
    "q": ["The angles of a triangle are x, 3x − 10 and 2x + 40, in degrees.", "Work out the size of the largest angle."],
    "a": ["x + 3x − 10 + 2x + 40 = 180", "6x + 30 = 180, so x = 25", "Angles: 25°, 65°, 90°", "!Largest angle = 90°"],
    "note": "Form the equation from a fact (angles in a triangle sum to 180°), solve, then answer the actual question."},
   {"level": "Killer", "skill": "Two fractions", "ws": "Q27, 35",
    "q": ["Solve", f"${F}{{x + 1}}{{3}} + {F}{{x - 1}}{{5}} = 6$"],
    "a": ["× 15: 5(x + 1) + 3(x − 1) = 90", "5x + 5 + 3x − 3 = 90", "8x = 88", "!x = 11"],
    "note": "Multiply every term by the common denominator (15), including the right-hand side."}]},
}
