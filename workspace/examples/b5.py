"""Higher topics 14-17."""
from sympy import Rational as R, symbols, Eq, solve, sqrt, Integer as I
x = symbols("x")
assert abs(24.65/3.115 - 7.913) < 1e-3 and abs(24.55/3.125 - 7.856) < 1e-3
assert 9.5*6.5 == 61.75 and 2*(8.5 + 5.5) == 28
assert round(200.5/24.55, 2) == 8.17 and int(495/32.5) == 15 and int((15 - 3.4)/0.45) == 25
assert 9 + 5 + 7 == 21 and R(5, 25) == R(1, 5) and R(7 + 4, 25) == R(11, 25)
A = {3, 6, 9, 12}; B = {1, 2, 3, 4, 6, 12}; U = set(range(1, 13))
assert A & B == {3, 6, 12} and A | B == {1, 2, 3, 4, 6, 9, 12} and U - A == {1, 2, 4, 5, 7, 8, 10, 11}
assert 28 - 8 == 20 and 19 - 8 == 11 and 50 - 20 - 8 - 11 == 11
assert R(12, 30) == R(2, 5) and R(4, 30) == R(2, 15) and R(6 + 8 + 4, 30) == R(3, 5)
assert R(6, 14) == R(3, 7) and R(6, 18) == R(1, 3)
xv = solve(Eq(3*x + x + 2*x + 4 + 8, 60))[0]; assert xv == 8 and R(8 + 2*8 + 4, 60) == R(7, 15)
assert I(6)**0 == 1 and I(5)**-1 == R(1, 5) and I(2)**-3 == R(1, 8)
assert R(2, 3)**-1 == R(3, 2) and R(1, 4)**-2 == 16
assert I(36)**R(1, 2) == 6 and I(125)**R(1, 3) == 5 and I(81)**R(1, 4) == 3
assert I(49)**R(-1, 2) == R(1, 7) and R(8, 27)**R(1, 3) == R(2, 3)
assert I(8)**R(2, 3) == 4 and I(16)**R(3, 4) == 8 and I(25)**R(-3, 2) == R(1, 125)
assert R(27, 64)**R(-2, 3) == R(16, 9) and solve(Eq(4**x, R(1, 32)))[0] == R(-5, 2)
assert solve(4*x - 3 >= 13, x).as_set().inf == 4
assert solve(x/2 + 1 < 6, x).as_set().sup == 10
assert solve(7*x - 4 > 3*x + 10, x).as_set().inf == R(7, 2) and solve(5 - 2*x <= 11, x).as_set().inf == -3
assert [n for n in range(-10, 10) if -7 < 3*n + 2 <= 14] == [-2, -1, 0, 1, 2, 3, 4]
assert [n for n in range(-10, 10) if 2*n + 3 > 9 and 5*n - 4 <= 21] == [4, 5]
def p(b, e): return f"${b}^{{{e}}}$"
F = "\\frac"
T = {
 14: {"name": "Bounds & error intervals", "ex": [
   {"level": "Good", "skill": "Error intervals from rounding", "ws": "Q1–7, 10–12",
    "q": ["Write down the error interval for each value.", "(a) x = 6.3, rounded to 1 decimal place", "(b) y = 450, rounded to the nearest 10"],
    "a": ["!(a) 6.25 ≤ x < 6.35", "!(b) 445 ≤ y < 455", "Half a unit either side"],
    "note": "Lower bound ≤ x < upper bound: the upper bound itself would round up, so it gets <."},
   {"level": "Good", "skill": "Significant figures and truncation", "ws": "Q5, 8–9, 12",
    "q": ["Write down the error interval for each value.", "(a) x = 3000, rounded to 1 significant figure", "(b) x = 5.7, truncated to 1 decimal place"],
    "a": ["(a) The unit is 1000, so ± 500", "!2500 ≤ x < 3500", "(b) Truncated: chopped, not rounded", "!5.7 ≤ x < 5.8"],
    "note": "Truncation only ever chops digits off, so the value could be anything up to the next step."},
   {"level": "Great", "skill": "Bounds of a calculation", "ws": "Q13–16, 20",
    "q": ["A rectangle is 9 cm by 6 cm, both measured to the nearest cm.", "(a) Work out the upper bound of its area.", "(b) Work out the lower bound of its perimeter."],
    "a": ["Bounds: 8.5 to 9.5, and 5.5 to 6.5", "!(a) 9.5 × 6.5 = 61.75 cm²", "!(b) 2 × (8.5 + 5.5) = 28 cm"],
    "note": "To make an answer as big as possible when adding or multiplying, use the upper bounds."},
   {"level": "Great", "skill": "Bounds with division", "ws": "Q17–19, 21",
    "q": ["A runner covers 200 m, to the nearest metre, in 24.6 seconds, to 1 d.p.", "Work out the upper bound of her average speed."],
    "a": ["Distance: upper bound 200.5 m", "Time: lower bound 24.55 s", "200.5 ÷ 24.55 = 8.167…", "!8.17 m/s (3 s.f.)"],
    "note": "To make a division as big as possible: biggest top ÷ smallest bottom."},
   {"level": "Killer", "skill": "Bounds in context", "ws": "Q25, 34",
    "q": ["A lift can carry 500 kg, to the nearest 10 kg.", "Boxes weigh 32 kg each, to the nearest kg.", "What is the greatest number of boxes the lift can definitely carry?"],
    "a": ["Worst case: lift limit 495 kg", "Worst case: box 32.5 kg", "495 ÷ 32.5 = 15.2…", "!15 boxes"],
    "note": "'Definitely' means plan for the worst case: the lowest limit and the heaviest boxes. Round down."},
   {"level": "Killer", "skill": "A suitable degree of accuracy", "ws": "Q26",
    "q": ["a = 24.6 to 1 d.p. and b = 3.12 to 2 d.p.", "Work out a ÷ b to a suitable degree of accuracy.", "Give a reason for your answer."],
    "a": ["Upper: 24.65 ÷ 3.115 = 7.913…", "Lower: 24.55 ÷ 3.125 = 7.856", "Both round to 7.9 (2 s.f.)", "!a ÷ b = 7.9"],
    "note": "Find both bounds. The suitable accuracy is the most precise rounding where they agree."}]},
 15: {"name": "Venn diagrams & set notation", "ex": [
   {"level": "Good", "skill": "Reading a Venn diagram", "ws": "Q1–9", "fig": "h15_v1",
    "q": ["The Venn diagram shows 25 people.", "(a) Find n(A ∪ B).", "(b) Find P(A ∩ B).", "(c) Find P(A′)."],
    "a": ["!(a) 9 + 5 + 7 = 21", f"!(b) $\\dfrac{{5}}{{25}} = \\dfrac{{1}}{{5}}$", f"!(c) $\\dfrac{{7 + 4}}{{25}} = \\dfrac{{11}}{{25}}$"],
    "note": "∪ union: in A or B or both. ∩ intersection: in both. A′: not in A, including outside both circles."},
   {"level": "Good", "skill": "Listing sets", "ws": "Q10–12",
    "q": ["ξ = {1, 2, 3, …, 12}", "A = multiples of 3, B = factors of 12", "List the members of (a) A ∩ B  (b) A ∪ B  (c) A′"],
    "a": ["!(a) {3, 6, 12}", "!(b) {1, 2, 3, 4, 6, 9, 12}", "!(c) {1, 2, 4, 5, 7, 8, 10, 11}"],
    "note": "Write A and B out in full first. Each number appears once in a union."},
   {"level": "Great", "skill": "Drawing a Venn diagram from information", "ws": "Q19–20, 23–24",
    "q": ["There are 50 students. 28 study French, 19 study Spanish and 8 study both.", "(a) Draw a Venn diagram.", "(b) A student is chosen at random. Find P(neither)."],
    "a": ["(a) Both: 8; French only: 28 − 8 = 20", "Spanish only: 19 − 8 = 11", "Neither: 50 − 20 − 8 − 11 = 11", f"!(b) P(neither) = $\\dfrac{{11}}{{50}}$"],
    "note": "Always fill the overlap first, then subtract it from each circle's total."},
   {"level": "Great", "skill": "Harder set notation", "ws": "Q13–18", "fig": "h15_v2",
    "q": ["The Venn diagram shows 30 people.", "Find (a) P(A ∩ B′)  (b) P((A ∪ B)′)  (c) P(A′ ∪ B)"],
    "a": [f"!(a) A only: $\\dfrac{{12}}{{30}} = \\dfrac{{2}}{{5}}$", f"!(b) Outside both: $\\dfrac{{4}}{{30}} = \\dfrac{{2}}{{15}}$", f"(c) Not A, or in B: 6 + 8 + 4", f"!$\\dfrac{{18}}{{30}} = \\dfrac{{3}}{{5}}$"],
    "note": "Shade each part separately (A′, then B), then combine: ∩ is where both are shaded, ∪ is anything shaded."},
   {"level": "Killer", "skill": "Conditional probability", "ws": "Q25–28, 30, 34", "fig": "h15_v2",
    "q": ["The Venn diagram shows 30 people.", "(a) A person in B is chosen at random. Find the probability they are also in A.", "(b) A person in A is chosen at random. Find the probability they are also in B."],
    "a": [f"!(a) $\\dfrac{{6}}{{6 + 8}} = \\dfrac{{6}}{{14}} = \\dfrac{{3}}{{7}}$", f"!(b) $\\dfrac{{6}}{{12 + 6}} = \\dfrac{{6}}{{18}} = \\dfrac{{1}}{{3}}$"],
    "note": "'Given B' means the denominator is only the people in B. Same overlap, different denominators."},
   {"level": "Killer", "skill": "Algebra in a Venn diagram", "ws": "Q29, 33", "fig": "h15_v3",
    "q": ["There are 60 members of ξ.", "(a) Work out the value of x.", "(b) Find P(B)."],
    "a": ["3x + x + 2x + 4 + 8 = 60", "6x + 12 = 60", "!(a) x = 8", "B: 8 + 2 × 8 + 4 = 28", f"!(b) $\\dfrac{{28}}{{60}} = \\dfrac{{7}}{{15}}$"],
    "note": "Everything in the diagram adds up to n(ξ). B includes the overlap."}]},
 16: {"name": "Negative, zero & fractional indices", "ex": [
   {"level": "Good", "skill": "Zero and negative powers", "ws": "Q1–3, 9–12",
    "q": ["No calculator. Work out", f"(a) {p(6,0)}", f"(b) {p(5,-1)}", f"(c) {p(2,-3)}"],
    "a": ["!(a) 1", f"!(b) $\\dfrac{{1}}{{5}}$", f"!(c) $\\dfrac{{1}}{{2^{{3}}}} = \\dfrac{{1}}{{8}}$"],
    "note": "A negative power means 'one over' (the reciprocal). Anything to the power 0 is 1."},
   {"level": "Good", "skill": "Negative powers of fractions", "ws": "Q4–5, 13–15",
    "q": ["No calculator. Work out", "(a) $\\left(\\dfrac{2}{3}\\right)^{-1}$", "(b) $\\left(\\dfrac{1}{4}\\right)^{-2}$"],
    "a": [f"!(a) $\\dfrac{{3}}{{2}}$", "!(b) Flip: $4^{2} = 16$"],
    "note": "Flip the fraction to make the power positive, then apply the power."},
   {"level": "Great", "skill": "Fractional powers are roots", "ws": "Q17–18, 25–30",
    "q": ["No calculator. Work out", f"(a) $36^{{{F}{{1}}{{2}}}}$", f"(b) $125^{{{F}{{1}}{{3}}}}$", f"(c) $81^{{{F}{{1}}{{4}}}}$"],
    "a": ["!(a) √36 = 6", "!(b) ∛125 = 5", "!(c) 4th root of 81 = 3"],
    "note": "A power of 1/n means the nth root."},
   {"level": "Great", "skill": "Negative fractional powers", "ws": "Q19–24, 31",
    "q": ["No calculator. Work out", f"(a) $49^{{-{F}{{1}}{{2}}}}$", f"(b) $\\left(\\dfrac{{8}}{{27}}\\right)^{{{F}{{1}}{{3}}}}$"],
    "a": [f"!(a) $\\dfrac{{1}}{{\\sqrt{{49}}}} = \\dfrac{{1}}{{7}}$", "!(b) Cube roots 2 and 3: $\\dfrac{2}{3}$"],
    "note": "Deal with each part of the power separately: the minus flips, the denominator is a root."},
   {"level": "Killer", "skill": "Roots then powers", "ws": "Q32–36, 40",
    "q": ["No calculator. Work out", f"(a) $8^{{{F}{{2}}{{3}}}}$", f"(b) $16^{{{F}{{3}}{{4}}}}$", f"(c) $25^{{-{F}{{3}}{{2}}}}$"],
    "a": ["!(a) ∛8 = 2, then 2² = 4", "!(b) 4th root of 16 = 2, then 2³ = 8", f"!(c) √25 = 5, 5³ = 125, so $\\dfrac{{1}}{{125}}$"],
    "note": "Root first (denominator), then power (numerator), then flip if negative. The numbers stay small."},
   {"level": "Killer", "skill": "Fractions and equations", "ws": "Q37–39, 44–46",
    "q": [f"(a) Work out $\\left(\\dfrac{{27}}{{64}}\\right)^{{-{F}{{2}}{{3}}}}$", f"(b) Solve $4^{{x}} = \\dfrac{{1}}{{32}}$"],
    "a": ["(a) Flip: 64 over 27; cube root: 4 over 3", f"!Square: $\\dfrac{{16}}{{9}}$", f"(b) $2^{{2x}} = 2^{{-5}}$, so 2x = −5", f"!$x = -\\dfrac{{5}}{{2}}$"],
    "note": "For equations, write both sides as powers of the same base (here 2), then equate the powers."}]},
 17: {"name": "Linear inequalities", "ex": [
   {"level": "Good", "skill": "Number lines and integers", "ws": "Q1–4, 9–10, 12", "fig": "h17_nl",
    "q": ["(a) Write down the inequality shown on the number line.", "(b) List the integers that satisfy it."],
    "a": ["Open: not included; filled: included", "!(a) −2 < x ≤ 3", "!(b) −1, 0, 1, 2, 3"],
    "note": "Open circle means < or >. Filled circle means ≤ or ≥."},
   {"level": "Good", "skill": "Solving inequalities", "ws": "Q5–8, 11",
    "q": ["Solve", "(a) 4x − 3 ≥ 13", f"(b) $\\dfrac{{x}}{{2}} + 1 < 6$"],
    "a": ["(a) 4x ≥ 16", "!x ≥ 4", f"(b) $\\dfrac{{x}}{{2}} < 5$", "!x < 10"],
    "note": "Solve like an equation, keeping the inequality sign throughout. The answer is a range, not one number."},
   {"level": "Great", "skill": "Both sides, and negative x", "ws": "Q13–15, 19–20",
    "q": ["Solve", "(a) 7x − 4 > 3x + 10", "(b) 5 − 2x ≤ 11"],
    "a": ["(a) 4x > 14", "!x > 3.5", "(b) −2x ≤ 6", "!x ≥ −3  (sign flips)"],
    "note": "Dividing or multiplying by a negative flips the sign. Or add 2x to both sides to avoid it."},
   {"level": "Great", "skill": "Double inequalities", "ws": "Q17–18, 24",
    "q": ["Solve −7 < 3x + 2 ≤ 14", "List the integers that satisfy the inequality."],
    "a": ["−9 < 3x ≤ 12", "!−3 < x ≤ 4", "!Integers: −2, −1, 0, 1, 2, 3, 4"],
    "note": "Do the same thing to all three parts. Check the ends: −3 is not included, 4 is."},
   {"level": "Killer", "skill": "Form and solve in context", "ws": "Q25–26, 32–33",
    "q": ["Jo has £15. She buys a magazine for £3.40 and some stickers costing 45p each.", "What is the greatest number of stickers she can buy?"],
    "a": ["3.40 + 0.45n ≤ 15", "0.45n ≤ 11.60", "n ≤ 25.7…", "!25 stickers"],
    "note": "Form the inequality, solve, then interpret: a whole number of stickers, rounded down."},
   {"level": "Killer", "skill": "Two inequalities together", "ws": "Q27, 30, 36",
    "q": ["x satisfies both 2x + 3 > 9 and 5x − 4 ≤ 21", "List the possible integer values of x."],
    "a": ["2x > 6, so x > 3", "5x ≤ 25, so x ≤ 5", "3 < x ≤ 5", "!x = 4 or 5"],
    "note": "Solve each separately, then find where both are true. A number line sketch helps."}]},
}
