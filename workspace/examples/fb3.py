"""Foundation lesson examples, topics 9-12. All arithmetic checked below."""
from fractions import Fraction as Fr
from decimal import Decimal as D

# 9 Substitution
a, b, c = 3, 5, 2
assert 4 * a + b == 17 and a * b * c == 30 and 2 * b - c == 8
assert a ** 2 + b == 14 and 3 * (a + b) == 24 and (a + b) ** 2 == 64
x, y = -2, 4; assert 3 * x + y == -2 and x ** 2 == 4 and x * y == -8
assert 6 + 3 * 5 == 21 and Fr(1, 2) * 10 * 7 == 35
assert (120 - 30) / 15 == 6
n = -5; assert n ** 2 == 25; n = -3; assert 2 * n ** 2 + n == 15

# 10 Metric units
assert D("4.5") * 10 == 45 and D(350) / 100 == D("3.5") and D("2.6") * 1000 == 2600
assert D("1.8") * 1000 == 1800 and D(750) / 1000 == D("0.75") and D(3500) / 1000 == D("3.5")
assert sorted([("1.3 m", 130), ("125 cm", 125), ("1350 mm", 135)], key=lambda t: t[1])[0][0] == "125 cm"
assert 100 * 100 == 10000 and 4 * 10000 == 40000
assert 1500 // 200 == 7
assert 60 * 40 * 25 == 60000 and 60000 // 1000 == 60

# 11 Percentages of amounts
assert 70 // 10 == 7 and 120 // 4 == 30 and 80 * 5 // 100 == 4
assert Fr(9, 20) * 100 == 45 and Fr(12, 50) * 100 == 24
assert 8 * 3 + 4 == 28 == Fr(35, 100) * 80 and 24 + 12 == 36 == Fr(15, 100) * 240
assert Fr(27, 60) * 100 == 45 and Fr(350, 2000) * 100 == D("17.5")
assert Fr(36, 48) * 100 == 75 and Fr(39, 50) * 100 == 78
assert Fr(35, 100) * 320 == 112 and Fr(1, 4) * 320 == 80 and 320 - 112 - 80 == 128

# 12 Fractions of amounts
assert Fr(1, 4) * 48 == 12 and Fr(1, 6) * 42 == 7
assert Fr(3, 4) * 60 == 45 and Fr(2, 5) * 35 == 14
assert Fr(3, 8) * 40 == 15 and 40 - 15 == 25
assert Fr(45, 60) == Fr(3, 4) and Fr(18, 30) == Fr(3, 5)
n = 24 / Fr(2, 5); assert n == 60 and Fr(3, 4) * n == 45
left = 72 - Fr(1, 3) * 72; assert left == 48 and left - Fr(1, 4) * left == 36

T = {
 9: {"name": "Substitution",
  "ex": [
   {"level": "Good", "skill": "Substituting positive numbers", "ws": "Q1–8, 10–15",
    "q": ["a = 3, b = 5 and c = 2. Work out", "(a) 4a + b", "(b) abc", "(c) 2b − c"],
    "a": ["!(a) 4 × 3 + 5 = 17", "!(b) 3 × 5 × 2 = 30", "!(c) 2 × 5 − 2 = 8"],
    "note": "Replace each letter with its number. 4a means 4 × a, and abc means a × b × c."},
   {"level": "Good", "skill": "Powers and brackets", "ws": "Q9, 16–24",
    "q": ["a = 3 and b = 5. Work out", "(a) a² + b", "(b) 3(a + b)", "(c) (a + b)²"],
    "a": ["!(a) 3 × 3 + 5 = 14", "!(b) 3 × 8 = 24", "!(c) 8 × 8 = 64"],
    "note": "Use BIDMAS: brackets first, then powers. a² means a × a, not 2 × a."},
   {"level": "Great", "skill": "Substituting negative numbers", "ws": "Q25–32, 39",
    "q": ["x = −2 and y = 4. Work out", "(a) 3x + y", "(b) x²", "(c) xy"],
    "a": ["!(a) −6 + 4 = −2", "!(b) (−2) × (−2) = 4", "!(c) (−2) × 4 = −8"],
    "note": "Put negative numbers in brackets. Negative × negative is positive, so x² is positive."},
   {"level": "Great", "skill": "Using a formula", "ws": "Q33–41",
    "q": ["(a) v = u + at. Find v when u = 6, a = 3 and t = 5.", "(b) $A = \\dfrac{1}{2}bh$. Find A when b = 10 and h = 7."],
    "a": ["(a) v = 6 + 3 × 5", "!v = 21", "(b) A = $\\dfrac{1}{2}$ × 10 × 7", "!A = 35"],
    "note": "Multiply before adding: 6 + 3 × 5 is 6 + 15, not 9 × 5."},
   {"level": "Killer", "skill": "Working backwards", "ws": "Q43–44, 47–48, 51",
    "q": ["A plumber's charge, £C, is given by C = 30 + 15h,", "where h is the number of hours worked.", "A bill is £120. How many hours did the plumber work?"],
    "a": ["120 = 30 + 15h", "90 = 15h", "!h = 6 hours"],
    "note": "Put in the value you know, then solve the equation that's left."},
   {"level": "Killer", "skill": "Reasoning with negatives", "ws": "Q46, 49, 52",
    "q": ["(a) Jay says that when n = −5, n² = −25. Is he right? Explain.", "(b) Work out 2n² + n when n = −3."],
    "a": ["(a) No: n² = (−5) × (−5)", "!n² = 25", "(b) 2 × 9 + (−3) = 18 − 3", "!15"],
    "note": "Square the negative number first, then multiply by 2."}]},
 10: {"name": "Metric units",
  "ex": [
   {"level": "Good", "skill": "Converting lengths", "ws": "Q1–6, 11–12, 14–15, 17–18, 21–24",
    "q": ["Convert", "(a) 4.5 cm to mm", "(b) 350 cm to m", "(c) 2.6 km to m"],
    "a": ["!(a) 4.5 × 10 = 45 mm", "!(b) 350 ÷ 100 = 3.5 m", "!(c) 2.6 × 1000 = 2600 m"],
    "note": "Going to a smaller unit: multiply (more of them). Going to a bigger unit: divide."},
   {"level": "Good", "skill": "Converting mass and capacity", "ws": "Q7–10, 13, 16, 19–20, 23",
    "q": ["Convert", "(a) 1.8 kg to g", "(b) 750 ml to litres", "(c) 3500 g to kg"],
    "a": ["!(a) 1.8 × 1000 = 1800 g", "!(b) 750 ÷ 1000 = 0.75 litres", "!(c) 3500 ÷ 1000 = 3.5 kg"],
    "note": "1 kg = 1000 g and 1 litre = 1000 ml. Kilo means 1000."},
   {"level": "Great", "skill": "Ordering mixed units", "ws": "Q31–34, 41, 43",
    "q": ["Put these lengths in order, smallest first.", "1.3 m      125 cm      1350 mm"],
    "a": ["Change all to cm:", "1.3 m = 130 cm, 1350 mm = 135 cm", "!125 cm, 1.3 m, 1350 mm"],
    "note": "Change everything to the same unit, then compare. Give the answer in the original units."},
   {"level": "Great", "skill": "Area units", "ws": "Q35, 37–39",
    "q": ["(a) How many cm² are there in 1 m²?", "(b) Change 4 m² to cm²."],
    "fig": "f10_sq", "alt": "A square 1 m by 1 m, which is 100 cm by 100 cm",
    "a": ["(a) 1 m² is 100 cm by 100 cm", "!10 000 cm²", "(b) 4 × 10 000", "!40 000 cm²"],
    "note": "1 m = 100 cm, but 1 m² = 100 × 100 = 10 000 cm². Area conversions are squared."},
   {"level": "Killer", "skill": "Converting inside a problem", "ws": "Q45–48, 53",
    "q": ["A jug holds 1.5 litres of juice.", "How many 200 ml glasses can be filled completely from the jug?"],
    "a": ["1.5 litres = 1500 ml", "1500 ÷ 200 = 7.5", "!7 glasses"],
    "note": "Change to the same units first. Only 7 glasses can be filled completely, so round down."},
   {"level": "Killer", "skill": "Volume and litres", "ws": "Q49, 51, 54",
    "q": ["A fish tank is a cuboid, 60 cm by 40 cm by 25 cm.", "How many litres of water does it hold?", "(1 litre = 1000 cm³)"],
    "a": ["Volume = 60 × 40 × 25 = 60 000 cm³", "60 000 ÷ 1000", "!60 litres"],
    "note": "Find the volume in cm³ first, then divide by 1000 to change to litres."}]},
 11: {"name": "Percentages of amounts",
  "ex": [
   {"level": "Good", "skill": "Percentages without a calculator", "ws": "Q1–16",
    "q": ["Work out", "(a) 10% of 70", "(b) 25% of 120", "(c) 5% of 80"],
    "a": ["!(a) 70 ÷ 10 = 7", "!(b) 120 ÷ 4 = 30", "!(c) 10% = 8, so 5% = 4"],
    "note": "Know the key ones: 50% is half, 25% is a quarter, 10% is ÷ 10, and 5% is half of 10%."},
   {"level": "Good", "skill": "Writing as a percentage", "ws": "Q17–28",
    "q": ["Write as a percentage", "(a) 9 out of 20", "(b) 12 out of 50"],
    "a": ["(a) $\\dfrac{9}{20} = \\dfrac{45}{100}$", "!45%", "(b) $\\dfrac{12}{50} = \\dfrac{24}{100}$", "!24%"],
    "note": "Make the denominator 100. Percent means 'out of 100'."},
   {"level": "Great", "skill": "Building up a percentage", "ws": "Q29–40",
    "q": ["Work out", "(a) 35% of 80", "(b) 15% of 240"],
    "a": ["(a) 10% = 8, 30% = 24, 5% = 4", "!24 + 4 = 28", "(b) 10% = 24, 5% = 12", "!24 + 12 = 36"],
    "note": "Build any percentage from 10%, 5% and 1%. Write each step down."},
   {"level": "Great", "skill": "One amount as a percentage of another", "ws": "Q41–48",
    "q": ["(a) Write 27 as a percentage of 60.", "(b) Write 350 g as a percentage of 2 kg."],
    "a": ["(a) $\\dfrac{27}{60} \\times 100$", "!45%", "(b) 2 kg = 2000 g: $\\dfrac{350}{2000} \\times 100$", "!17.5%"],
    "note": "Make a fraction (part over whole), then × 100. Use the same units on top and bottom."},
   {"level": "Killer", "skill": "Comparing percentages", "ws": "Q49, 53, 55",
    "q": ["Amy scores 36 out of 48 in a test.", "Ben scores 39 out of 50 in a different test.", "Who has the higher percentage? Show your working."],
    "a": ["Amy: $\\dfrac{36}{48} = \\dfrac{3}{4}$ = 75%", "Ben: $\\dfrac{39}{50} = \\dfrac{78}{100}$ = 78%", "!Ben has the higher percentage"],
    "note": "Change both to percentages so you can compare fairly. Write a conclusion."},
   {"level": "Killer", "skill": "Multi-step percentage problems", "ws": "Q50–52, 54, 56–58",
    "q": ["320 people were surveyed about how they travel to work.", "35% walk and $\\dfrac{1}{4}$ catch a bus.", "The rest come by car. How many come by car?"],
    "a": ["Walk: 10% = 32, so 35% = 96 + 16 = 112", "Bus: 320 ÷ 4 = 80", "320 − 112 − 80", "!128 people"],
    "note": "Find each group, then subtract from the total. Watch out for a mix of fractions and percentages."}]},
 12: {"name": "Fractions of amounts",
  "ex": [
   {"level": "Good", "skill": "Unit fractions of amounts", "ws": "Q1–12",
    "q": ["Work out", "(a) $\\dfrac{1}{4}$ of 48", "(b) $\\dfrac{1}{6}$ of 42"],
    "a": ["(a) 48 ÷ 4", "!12", "(b) 42 ÷ 6", "!7"],
    "note": "To find one part, divide by the denominator."},
   {"level": "Good", "skill": "Non-unit fractions of amounts", "ws": "Q13–22",
    "q": ["Work out", "(a) $\\dfrac{3}{4}$ of 60", "(b) $\\dfrac{2}{5}$ of 35"],
    "a": ["(a) 60 ÷ 4 = 15, then × 3", "!45", "(b) 35 ÷ 5 = 7, then × 2", "!14"],
    "note": "Divide by the bottom, multiply by the top."},
   {"level": "Great", "skill": "Fractions in context", "ws": "Q29–40",
    "q": ["There are 40 students in a club.", "$\\dfrac{3}{8}$ of them walk to the club.", "How many students do not walk?"],
    "a": ["40 ÷ 8 = 5, then × 3 = 15 walk", "40 − 15", "!25 students"],
    "note": "Read carefully: the question asks for the students who do NOT walk."},
   {"level": "Great", "skill": "One amount as a fraction of another", "ws": "Q41–47",
    "q": ["(a) Write 45 minutes as a fraction of an hour.", "(b) Write 18 as a fraction of 30, in its simplest form."],
    "a": ["(a) $\\dfrac{45}{60}$", "!$\\dfrac{3}{4}$", "(b) $\\dfrac{18}{30}$, divide by 6", "!$\\dfrac{3}{5}$"],
    "note": "Part over whole, in the same units, then simplify."},
   {"level": "Killer", "skill": "Working back from a fraction", "ws": "Q49, 52",
    "q": ["$\\dfrac{2}{5}$ of a number is 24.", "Work out $\\dfrac{3}{4}$ of the number."],
    "a": ["$\\dfrac{2}{5}$ is 24, so $\\dfrac{1}{5}$ is 12", "The number is 12 × 5 = 60", "!$\\dfrac{3}{4}$ of 60 = 45"],
    "note": "Find one part first, then the whole. Then answer the question that was asked."},
   {"level": "Killer", "skill": "A fraction of what is left", "ws": "Q50–51, 53, 55",
    "q": ["Jo has £72.", "She spends $\\dfrac{1}{3}$ of it on a game.", "She then spends $\\dfrac{1}{4}$ of what is left on food.", "How much money does she have left?"],
    "a": ["Game: £72 ÷ 3 = £24, so £48 left", "Food: £48 ÷ 4 = £12", "!£48 − £12 = £36"],
    "note": "'Of what is left' means use the new amount, £48, not the £72 you started with."}]},
}
