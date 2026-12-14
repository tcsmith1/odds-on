"""Higher topics 25-30."""
import math
from sympy import symbols, factor, solve, Eq, sqrt, Rational as R, simplify, nsimplify, expand, radsimp
x = symbols("x")
# 25 transformations
rot = lambda p: (p[1], -p[0]); assert [rot(p) for p in [(1,1),(4,1),(1,3)]] == [(1,-1),(1,-4),(3,-1)]
assert [(-2 - a, b) for a, b in [(-5,1),(-2,1),(-2,4)]] == [(3,1),(0,1),(0,4)]
assert [(-1 + 2*(a+1), 2*b) for a, b in [(0,1),(1,1),(0,3)]] == [(1,2),(3,2),(1,6)]
assert [(a/2, b/2) for a, b in [(2,2),(6,2),(6,4)]] == [(1,1),(3,1),(3,2)]
assert [(-2*a, -2*b) for a, b in [(1,1),(3,1),(1,2)]] == [(-2,-2),(-6,-2),(-2,-4)]
# 26 compound
assert round(400*1.05**2, 2) == 441 and round(12000*0.85**3, 2) == 7369.5
assert round(3200*1.024**6 - 3200, 2) == 489.35
assert round(5000*1.03**4 - 5000, 2) == 627.54 and 5000*0.032*4 == 640
assert 8000*1.035**6 < 10000 < 8000*1.035**7
assert round(6000*1.04**3, 2) == 6749.18
# 27 measures
assert 180/2.25 == 80 and 540/2.7 == 200 and 150/0.6 == 250
assert 400/64*3.6 == 22.5 and 5*4*3*8.5 == 510
assert (60/40 + 90/60) == 3 and 150/3 == 50 and (200*1.4 + 300*0.9)/500 == 1.1
# 28 quadratics
assert expand((x + 4)*(x + 5)) == x**2 + 9*x + 20 and expand((x - 7)*(x + 4)) == x**2 - 3*x - 28
assert sorted(solve(x**2 - 5*x - 24)) == [-3, 8]
assert expand((5*x - 6)*(5*x + 6)) == 25*x**2 - 36 and expand(3*(x - 6)*(x + 2)) == 3*x**2 - 12*x - 36
r = sorted(float(s) for s in solve(2*x**2 + 5*x - 4)); assert [round(v, 2) for v in r] == [-3.14, 0.64]
assert expand((x + 3)*(3*x - 2)) == 3*x**2 + 7*x - 6 and sorted(solve(3*x**2 + 7*x - 6)) == [-3, R(2, 3)]
assert solve(Eq((x + 4)*(x - 1), 36)) == [-8, 5]
# 29 surds
assert sqrt(50) == 5*sqrt(2) and sqrt(108) == 6*sqrt(3) and sqrt(3)*sqrt(15) == 3*sqrt(5)
assert 2*sqrt(5)*3*sqrt(2) == 6*sqrt(10) and sqrt(75)/sqrt(3) == 5
assert sqrt(98) + sqrt(32) == 11*sqrt(2) and 3*sqrt(20) - sqrt(45) == 3*sqrt(5)
assert expand((3 + sqrt(2))*(5 - sqrt(2))) == 13 + 2*sqrt(2)
assert radsimp(10/sqrt(5)) == 2*sqrt(5) and simplify(radsimp(6/(3 - sqrt(3))) - (3 + sqrt(3))) == 0
assert sqrt(98) == 7*sqrt(2) and 7*sqrt(2)*sqrt(2) == 14
# 30 standard form
assert 0.00063 == 6.3e-4 and 7.05e5 == 705000 and 42e3 == 4.2e4
assert sorted([4.2e-3, 3.9e-2, 5e-3, 4.05e-3]) == [4.05e-3, 4.2e-3, 5e-3, 3.9e-2]
assert 4e5*6e3 == 2.4e9 and abs(9e4/3e-2 - 3e6) < 1e-6 and 5.2e4 + 3e3 == 5.5e4
assert round(5000/2.5e-2) == 200000
assert 6e11/1.5e4 == 4e7
def SF(a, b): return f"${a} \\times 10^{{{b}}}$"
S = "\\sqrt"
T = {
 25: {"name": "Transformations", "ex": [
   {"level": "Good", "skill": "Describing a rotation", "ws": "Q1–6, 10–11", "fig": "h25_rot",
    "q": ["Describe fully the single transformation that maps shape A onto shape B."],
    "a": ["!Rotation", "!90° clockwise", "!about (0, 0)"],
    "note": "A rotation needs three things: the word rotation, the angle and direction, and the centre. Use tracing paper to find the centre."},
   {"level": "Good", "skill": "Describing a reflection", "ws": "Q1–6, 8–9", "fig": "h25_ref",
    "q": ["Describe fully the single transformation that maps shape A onto shape B."],
    "a": ["Matching points are equal distances", "either side of x = −1", "!Reflection in the line x = −1"],
    "note": "Find the mirror line halfway between matching points. Vertical lines are x = …, horizontal lines are y = …"},
   {"level": "Great", "skill": "Describing an enlargement", "ws": "Q13–18", "fig": "h25_enl",
    "q": ["Describe fully the single transformation that maps shape A onto shape B."],
    "a": ["B's sides are twice as long", "Ray lines through matching corners", "meet at (−1, 0)", "!Enlargement, scale factor 2,", "!centre (−1, 0)"],
    "note": "Scale factor = new length ÷ old length. Ray lines through matching vertices meet at the centre."},
   {"level": "Great", "skill": "Combined transformations", "ws": "Q21–24",
    "q": ["A shape is reflected in the x-axis. The image is then reflected in the y-axis.", "Describe fully the single transformation that has the same effect."],
    "a": ["(x, y) → (x, −y) → (−x, −y)", "!Rotation of 180° about (0, 0)"],
    "note": "Try it on a simple shape, or follow one point. A 180° rotation needs no direction."},
   {"level": "Killer", "skill": "Fractional scale factors", "ws": "Q18, 25", "fig": "h25_half",
    "q": ["Describe fully the single transformation that maps shape A onto shape B."],
    "a": ["B's sides are half as long", "Ray lines meet at (0, 0)", "!Enlargement, scale factor ½,", "!centre (0, 0)"],
    "note": "A fractional scale factor still counts as an enlargement, even though the shape gets smaller."},
   {"level": "Killer", "skill": "Negative scale factors", "ws": "Q25–27, 32–33", "fig": "h25_neg",
    "q": ["Describe fully the single transformation that maps shape A onto shape B."],
    "a": ["B is twice as big and upside down", "on the opposite side of the centre", "!Enlargement, scale factor −2,", "!centre (0, 0)"],
    "note": "A negative scale factor puts the image on the other side of the centre, rotated 180°."}]},
 26: {"name": "Compound interest, growth & decay", "ex": [
   {"level": "Good", "skill": "Compound interest", "ws": "Q1–8, 10",
    "q": ["£400 is invested at 5% compound interest per year.", "Work out its value after 2 years."],
    "a": ["Multiplier: 1.05", "400 × 1.05²", "!= £441"],
    "note": "Compound interest earns interest on the interest. Amount × multiplier to the power of the number of years."},
   {"level": "Good", "skill": "Depreciation", "ws": "Q4, 6, 9, 12",
    "q": ["A car costs £12 000. It loses 15% of its value each year.", "Work out its value after 3 years."],
    "a": ["Multiplier: 1 − 0.15 = 0.85", "12 000 × 0.85³", "!= £7369.50"],
    "note": "Decay uses a multiplier less than 1. Money: always give 2 decimal places."},
   {"level": "Great", "skill": "Finding the interest", "ws": "Q13–16, 21",
    "q": ["£3200 is invested for 6 years at 2.4% compound interest.", "How much interest does it earn?"],
    "a": ["3200 × 1.024⁶ = 3689.35…", "!Interest = 3689.35 − 3200 = £489.35"],
    "note": "Read the question: the value and the interest are different answers. Subtract the original amount."},
   {"level": "Great", "skill": "Compound versus simple", "ws": "Q17, 31",
    "q": ["£5000 is invested for 4 years.", "Bank A pays 3% compound interest. Bank B pays 3.2% simple interest.", "Which bank pays more interest, and by how much?"],
    "a": ["A: 5000 × 1.03⁴ − 5000 = £627.54", "B: 5000 × 0.032 × 4 = £640", "!Bank B, by £12.46"],
    "note": "Simple interest is the same every year. Compound isn't always better: it depends on the rates and the time."},
   {"level": "Killer", "skill": "How many years?", "ws": "Q25–26",
    "q": ["£8000 is invested at 3.5% compound interest per year.", "After how many years will it first be worth more than £10 000?"],
    "a": ["6 years: 8000 × 1.035⁶ = £9834.04", "7 years: 8000 × 1.035⁷ = £10 178.23", "!7 years"],
    "note": "Trial and improvement, or keep pressing × 1.035 on the calculator. Show the values either side."},
   {"level": "Killer", "skill": "Working backwards", "ws": "Q27–29, 36",
    "q": ["An amount is invested at 4% compound interest.", "After 3 years it is worth £6749.18.", "Work out the amount invested."],
    "a": ["Original × 1.04³ = 6749.18", "Original = 6749.18 ÷ 1.04³", "!= £6000"],
    "note": "Undo the multiplier by dividing. Never subtract 12%: percentages of different amounts don't cancel."}]},
 27: {"name": "Speed, density & pressure", "ex": [
   {"level": "Good", "skill": "Speed with time in hours and minutes", "ws": "Q1–6",
    "q": ["A car travels 180 km in 2 hours 15 minutes.", "Work out its average speed."],
    "a": ["2 hours 15 minutes = 2.25 hours", "!180 ÷ 2.25 = 80 km/h"],
    "note": "15 minutes is 0.25 of an hour, not 0.15. Speed = distance ÷ time."},
   {"level": "Good", "skill": "Density and pressure", "ws": "Q7–12",
    "q": ["(a) A block has mass 540 g and density 2.7 g/cm³. Work out its volume.", "(b) A force of 150 N acts on an area of 0.6 m². Work out the pressure."],
    "a": ["(a) Volume = mass ÷ density", "!540 ÷ 2.7 = 200 cm³", "(b) Pressure = force ÷ area", "!150 ÷ 0.6 = 250 N/m²"],
    "note": "Use the formula triangles. The units tell you the formula: g/cm³ means grams ÷ cm³."},
   {"level": "Great", "skill": "Converting speed units", "ws": "Q13–18",
    "q": ["A runner runs 400 m in 64 seconds.", "Work out her average speed in km/h."],
    "a": ["400 ÷ 64 = 6.25 m/s", "6.25 × 3600 = 22 500 m per hour", "!= 22.5 km/h"],
    "note": "Work in m/s first, then convert: × 3600 gives metres per hour, ÷ 1000 gives km."},
   {"level": "Great", "skill": "Density with volume", "ws": "Q20–22",
    "q": ["A metal cuboid is 5 cm by 4 cm by 3 cm.", "The metal has density 8.5 g/cm³.", "Work out the mass of the cuboid in kg."],
    "a": ["Volume = 5 × 4 × 3 = 60 cm³", "Mass = 60 × 8.5 = 510 g", "!= 0.51 kg"],
    "note": "Find the volume first. Check the units asked for at the end."},
   {"level": "Killer", "skill": "Average speed for a journey", "ws": "Q25–29",
    "q": ["Sam drives 60 km at 40 km/h, then 90 km at 60 km/h.", "Work out his average speed for the whole journey."],
    "a": ["Time: 60 ÷ 40 = 1.5 h and 90 ÷ 60 = 1.5 h", "Total: 150 km in 3 hours", "!Average speed = 50 km/h"],
    "note": "Average speed = total distance ÷ total time. Never average the two speeds."},
   {"level": "Killer", "skill": "Mixing densities", "ws": "Q22, 33",
    "q": ["200 cm³ of liquid A (density 1.4 g/cm³) is mixed with 300 cm³ of liquid B (density 0.9 g/cm³).", "Work out the density of the mixture."],
    "a": ["Mass A = 200 × 1.4 = 280 g", "Mass B = 300 × 0.9 = 270 g", "Total: 550 g in 500 cm³", "!Density = 1.1 g/cm³"],
    "note": "Work out each mass, add the masses and add the volumes, then divide."}]},
 28: {"name": "Factorising & solving quadratics", "ex": [
   {"level": "Good", "skill": "Factorising x² + bx + c", "ws": "Factorising Q3–10",
    "q": ["Factorise", "(a) x² + 9x + 20", "(b) x² − 3x − 28"],
    "a": ["(a) Multiply to 20, add to 9: 4 and 5", "!(x + 4)(x + 5)", "(b) Multiply to −28, add to −3: −7 and 4", "!(x − 7)(x + 4)"],
    "note": "Find two numbers that multiply to c and add to b. Check by expanding."},
   {"level": "Good", "skill": "Solving by factorising", "ws": "Solving Q1–12",
    "q": ["Solve x² − 5x − 24 = 0"],
    "a": ["(x − 8)(x + 3) = 0", "x − 8 = 0 or x + 3 = 0", "!x = 8 or x = −3"],
    "note": "Factorise, then set each bracket equal to 0. The signs swap: (x + 3) gives x = −3."},
   {"level": "Great", "skill": "Difference of two squares, common factors", "ws": "Factorising Q13–24",
    "q": ["Factorise fully", "(a) 25x² − 36", "(b) 3x² − 12x − 36"],
    "a": ["!(a) (5x − 6)(5x + 6)", "(b) 3(x² − 4x − 12)", "!3(x − 6)(x + 2)"],
    "note": "a² − b² = (a − b)(a + b). 'Fully' means take out any common factor first."},
   {"level": "Great", "skill": "The quadratic formula", "ws": "Solving Q17–21",
    "q": ["Solve 2x² + 5x − 4 = 0", "Give your answers to 2 decimal places."],
    "a": ["a = 2, b = 5, c = −4", f"$x = \\dfrac{{-5 \\pm {S}{{25 + 32}}}}{{4}} = \\dfrac{{-5 \\pm {S}{{57}}}}{{4}}$", "!x = 0.64 or x = −3.14"],
    "note": "Write down a, b and c with their signs. b² − 4ac: −4 × 2 × −4 = +32."},
   {"level": "Killer", "skill": "Factorising ax² + bx + c", "ws": "Factorising Q25–32, Solving Q13–16",
    "q": ["(a) Factorise 3x² + 7x − 6", "(b) Hence solve 3x² + 7x − 6 = 0"],
    "a": ["(a) ac = −18: 9 and −2 add to 7", "3x² + 9x − 2x − 6 = 3x(x + 3) − 2(x + 3)", "!(3x − 2)(x + 3)", f"!(b) $x = \\dfrac{{2}}{{3}}$ or x = −3"],
    "note": "Multiply a × c, find the pair that adds to b, split the middle term, then factorise in pairs."},
   {"level": "Killer", "skill": "Form and solve a quadratic", "ws": "Solving Q25–27, 33",
    "q": ["A rectangle is (x + 4) cm long and (x − 1) cm wide.", "Its area is 36 cm².", "Work out the value of x."],
    "a": ["(x + 4)(x − 1) = 36", "x² + 3x − 4 = 36, so x² + 3x − 40 = 0", "(x + 8)(x − 5) = 0", "!x = 5 (a length can't be negative)"],
    "note": "Rearrange to = 0 before factorising. Reject answers that don't make sense, and check: 9 × 4 = 36."}]},
 29: {"name": "Surds", "ex": [
   {"level": "Good", "skill": "Simplifying surds", "ws": "Q1–4, 10",
    "q": ["No calculator. Simplify", f"(a) ${S}{{50}}$", f"(b) ${S}{{108}}$", f"(c) ${S}{{3}} \\times {S}{{15}}$"],
    "a": [f"!(a) ${S}{{25 \\times 2}} = 5{S}{{2}}$", f"!(b) ${S}{{36 \\times 3}} = 6{S}{{3}}$", f"!(c) ${S}{{45}} = 3{S}{{5}}$"],
    "note": "Look for the biggest square factor: 4, 9, 16, 25, 36, 49, …"},
   {"level": "Good", "skill": "Multiplying and dividing surds", "ws": "Q5–9, 11–12",
    "q": ["No calculator. Simplify", f"(a) $2{S}{{5}} \\times 3{S}{{2}}$", f"(b) ${S}{{75}} \\div {S}{{3}}$"],
    "a": [f"!(a) $6{S}{{10}}$", f"!(b) ${S}{{25}} = 5$"],
    "note": "Multiply the numbers outside together and the numbers inside together."},
   {"level": "Great", "skill": "Adding and subtracting surds", "ws": "Q13–15, 22",
    "q": ["No calculator. Simplify", f"(a) ${S}{{98}} + {S}{{32}}$", f"(b) $3{S}{{20}} - {S}{{45}}$"],
    "a": [f"!(a) $7{S}{{2}} + 4{S}{{2}} = 11{S}{{2}}$", f"!(b) $6{S}{{5}} - 3{S}{{5}} = 3{S}{{5}}$"],
    "note": "Simplify each surd first. You can only add like surds, just like collecting like terms."},
   {"level": "Great", "skill": "Expanding brackets with surds", "ws": "Q16–20, 23–24",
    "q": ["No calculator. Expand and simplify", f"$(3 + {S}{{2}})(5 - {S}{{2}})$"],
    "a": [f"$15 - 3{S}{{2}} + 5{S}{{2}} - 2$", f"!$13 + 2{S}{{2}}$"],
    "note": f"Four multiplications, as with algebra. √2 × √2 = 2, a whole number."},
   {"level": "Killer", "skill": "Rationalising the denominator", "ws": "Q25–32",
    "q": ["Rationalise the denominator and simplify", f"(a) $\\dfrac{{10}}{{{S}{{5}}}}$", f"(b) $\\dfrac{{6}}{{3 - {S}{{3}}}}$"],
    "a": [f"!(a) $\\dfrac{{10{S}{{5}}}}{{5}} = 2{S}{{5}}$", f"(b) $\\dfrac{{6(3 + {S}{{3}})}}{{9 - 3}}$", f"!$= 3 + {S}{{3}}$"],
    "note": "Single surd: multiply top and bottom by it. Bracket: multiply by the bracket with the sign changed."},
   {"level": "Killer", "skill": "Surds in problems", "ws": "Q33–35",
    "q": ["A square has an area of 98 cm².", "Work out the length of its diagonal.", "No calculator: show your working."],
    "a": [f"Side = ${S}{{98}} = 7{S}{{2}}$ cm", "Diagonal² = 98 + 98 = 196", "!Diagonal = 14 cm"],
    "note": "Keep surds exact. The answer can come out as a whole number."}]},
 30: {"name": "Standard form", "ex": [
   {"level": "Good", "skill": "Converting to and from standard form", "ws": "Q1–12",
    "q": ["(a) Write 0.000 63 in standard form.", f"(b) Write {SF('7.05', 5)} as an ordinary number.", f"(c) Write {SF('42', 3)} in standard form."],
    "a": [f"!(a) {SF('6.3', -4)}", "!(b) 705 000", f"!(c) {SF('4.2', 4)}"],
    "note": "The first number must be at least 1 and less than 10. Small numbers have negative powers."},
   {"level": "Good", "skill": "Ordering numbers", "ws": "Q13–14",
    "q": ["Write these numbers in order, smallest first.", f"{SF('4.2', -3)}   {SF('3.9', -2)}   {SF('5', -3)}   {SF('4.05', -3)}"],
    "a": ["Compare powers first, then numbers", f"!{SF('4.05', -3)}, {SF('4.2', -3)},", f"!{SF('5', -3)}, {SF('3.9', -2)}"],
    "note": "10⁻² is bigger than 10⁻³. With the same power, compare the front numbers."},
   {"level": "Great", "skill": "Multiplying and dividing", "ws": "Q15–20",
    "q": ["No calculator. Give each answer in standard form.", f"(a) $(4 \\times 10^{{5}}) \\times (6 \\times 10^{{3}})$", f"(b) $(9 \\times 10^{{4}}) \\div (3 \\times 10^{{-2}})$"],
    "a": [f"(a) $24 \\times 10^{{8}}$", f"!$= 2.4 \\times 10^{{9}}$", f"!(b) $3 \\times 10^{{6}}$"],
    "note": "Multiply the numbers, add the powers. Then fix it if the front number isn't between 1 and 10."},
   {"level": "Great", "skill": "Adding in standard form", "ws": "Q21–22, 35",
    "q": ["No calculator. Give your answer in standard form.", f"${'5.2 \\times 10^{4}'} + {'3 \\times 10^{3}'}$"],
    "a": ["52 000 + 3000 = 55 000", f"!{SF('5.5', 4)}"],
    "note": "You can't add the powers. Convert to ordinary numbers (or the same power) first."},
   {"level": "Killer", "skill": "Standard form problems", "ws": "Q27–29, 34",
    "q": [f"A grain of rice has a mass of {SF('2.5', -2)} g.", "How many grains of rice are in a 5 kg bag?", "Give your answer in standard form."],
    "a": ["5 kg = 5000 g", f"$5000 \\div (2.5 \\times 10^{{-2}}) = 200\\,000$", f"!{SF('2', 5)} grains"],
    "note": "Convert the units first, then divide. Check: a small mass means lots of grains."},
   {"level": "Killer", "skill": "Unknown powers", "ws": "Q32–33",
    "q": [f"$(6 \\times 10^{{n}}) \\div (1.5 \\times 10^{{4}}) = 4 \\times 10^{{7}}$", "Work out the value of n."],
    "a": [f"$6 \\div 1.5 = 4$, so $10^{{n - 4}} = 10^{{7}}$", "n − 4 = 7", "!n = 11"],
    "note": "Deal with the numbers and the powers of 10 separately."}]},
}
