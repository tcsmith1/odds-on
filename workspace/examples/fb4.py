"""Foundation lesson examples, topics 13-16. All arithmetic checked below."""
from fractions import Fraction as Fr
from decimal import Decimal as D
from math import gcd

# 13 Ratios
assert (12 // gcd(12, 18), 18 // gcd(12, 18)) == (2, 3) and 8 // 2 * 5 == 20
assert (14 // 7, 21 // 7) == (2, 3) and (36 // 12, 24 // 12) == (3, 2)
assert (50 // 50, 200 // 50) == (1, 4) and (45 // 15, 120 // 15) == (3, 8)
assert Fr(7, 10) == Fr(7, 3 + 7) and Fr(3, 10) * 100 == 30
assert 8 // 2 == 4 and 5 * 4 == 20 and 20 * 8 == 160
assert 180 // 9 == 20 and 6 * 20 == 120

# 14 Negatives
assert sorted([4, -6, 1, -3]) == [-6, -3, 1, 4] and -4 + 9 == 5
assert -3 + 8 == 5 and 2 - 9 == -7 and -5 - 4 == -9
assert 6 - (-4) == 10 and -3 - (-7) == 4 and -2 + (-5) == -7
assert -6 * 4 == -24 and -5 * -3 == 15 and -24 // -8 == 3 and (-4) ** 2 == 16
assert sum([-4, 6, -9, 3, -1]) == -5 and Fr(-5, 5) == -1
assert 5 * -3 == -15 and 5 + -3 == 2 and -3 * -4 == 12 and -3 + -4 == -7

# 15 Place value
assert sorted([D("0.5"), D("0.05"), D("0.55"), D("5")]) == [D("0.05"), D("0.5"), D("0.55"), D("5")] and D("2.8") > D("2.08")
assert sorted([D("1.09"), D("1.9"), D("1.1"), D("1.019")]) == [D("1.019"), D("1.09"), D("1.1"), D("1.9")]
assert D("0.37") * 100 == 37 and D(52) / 1000 == D("0.052") and D("2.45") * 10 ** 6 == 2450000
assert 48 * 25 == 1200 and D("4.8") * D("2.5") == 12 and D(1200) / D("2.5") == 480 and D("0.48") * 250 == 120
assert D("0.3") > D("0.25") and abs(2 - D("1.98")) < abs(D("2.03") - 2)

# 16 Forming expressions & equations
m = 7; assert 3 + 2 * m == 17
n = 7; assert 3 * n + 4 == 25
x = 6; assert 2 * (x + 5) + 2 * x == 34
b = 12; assert (b + 5) + (2 * b + 5) == 46 and 2 * b == 24
m = 200; assert 1200 + 4 * m == 600 + 7 * m

T = {
 13: {"name": "Writing & simplifying ratios",
  "ex": [
   {"level": "Good", "skill": "Writing ratios", "ws": "Q1–4, 23–24",
    "q": ["(a) A class has 12 boys and 18 girls. Write boys : girls in its simplest form.", "(b) For every 2 cats there are 5 dogs. There are 8 cats. How many dogs are there?"],
    "a": ["(a) 12 : 18, divide both by 6", "!2 : 3", "(b) 8 cats is 2 × 4, so dogs = 5 × 4", "!20 dogs"],
    "note": "Keep the order the question asks for: boys first, then girls."},
   {"level": "Good", "skill": "Simplifying ratios", "ws": "Q5–20",
    "q": ["Simplify", "(a) 14 : 21", "(b) 36 : 24"],
    "a": ["(a) Divide both by 7", "!2 : 3", "(b) Divide both by 12", "!3 : 2"],
    "note": "Divide both parts by the highest common factor. If you use a smaller factor, keep going."},
   {"level": "Great", "skill": "Ratios with units", "ws": "Q28–32",
    "q": ["Write each ratio in its simplest form.", "(a) 50 cm : 2 m", "(b) 45 minutes : 2 hours"],
    "a": ["(a) 50 cm : 200 cm", "!1 : 4", "(b) 45 minutes : 120 minutes", "!3 : 8"],
    "note": "Change to the same units first, then simplify. The final ratio has no units."},
   {"level": "Great", "skill": "Ratios as fractions and percentages", "ws": "Q21–22, 37–38, 42–43",
    "q": ["Red counters : blue counters = 3 : 7", "(a) What fraction of the counters are blue?", "(b) What percentage of the counters are red?"],
    "a": ["3 + 7 = 10 parts", "!(a) $\\dfrac{7}{10}$", "(b) $\\dfrac{3}{10}$ = 30%", "!30%"],
    "note": "Add the parts to find the total. A ratio of 3 : 7 means 3 out of every 10, not 3 out of 7."},
   {"level": "Killer", "skill": "Ratio with a shape", "ws": "Q48",
    "q": ["The length and width of a rectangle are in the ratio 5 : 2.", "The width is 8 cm.", "Work out the area of the rectangle."],
    "a": ["2 parts = 8 cm, so 1 part = 4 cm", "Length = 5 × 4 = 20 cm", "Area = 20 × 8", "!160 cm²"],
    "note": "Find one part from the length you know, then the other length. Then use it."},
   {"level": "Killer", "skill": "Angles in a ratio", "ws": "Q49, 54",
    "q": ["The angles in a triangle are in the ratio 1 : 2 : 6.", "Work out the size of the largest angle."],
    "a": ["1 + 2 + 6 = 9 parts", "180° ÷ 9 = 20° per part", "!Largest = 6 × 20° = 120°"],
    "note": "Angles in a triangle add to 180°. Share 180° in the ratio, then pick the largest."}]},
 14: {"name": "Negative numbers",
  "ex": [
   {"level": "Good", "skill": "Ordering and temperatures", "ws": "Q1–12",
    "q": ["(a) Put these temperatures in order, coldest first:", "4°C   −6°C   1°C   −3°C", "(b) The temperature is −4°C. It rises by 9 degrees. Find the new temperature."],
    "a": ["!(a) −6°C, −3°C, 1°C, 4°C", "(b) −4 + 9", "!5°C"],
    "note": "On a number line, numbers further left are smaller. −6 is colder than −3."},
   {"level": "Good", "skill": "Adding and subtracting", "ws": "Q13–28",
    "q": ["Work out", "(a) −3 + 8", "(b) 2 − 9", "(c) −5 − 4"],
    "fig": "f14_nl", "alt": "Number line from −10 to 10",
    "a": ["!(a) 5", "!(b) −7", "!(c) −9"],
    "note": "Use a number line: adding moves right, subtracting moves left."},
   {"level": "Great", "skill": "Subtracting a negative", "ws": "Q29–32, 39–40",
    "q": ["Work out", "(a) 6 − (−4)", "(b) −3 − (−7)", "(c) −2 + (−5)"],
    "a": ["!(a) 6 + 4 = 10", "!(b) −3 + 7 = 4", "!(c) −2 − 5 = −7"],
    "note": "Subtracting a negative is the same as adding. Adding a negative is the same as subtracting."},
   {"level": "Great", "skill": "Multiplying and dividing", "ws": "Q33–45",
    "q": ["Work out", "(a) −6 × 4", "(b) −5 × (−3)", "(c) −24 ÷ (−8)", "(d) (−4)²"],
    "a": ["!(a) −24", "!(b) 15", "!(c) 3", "(d) (−4) × (−4)", "!16"],
    "note": "Same signs give a positive answer. Different signs give a negative answer."},
   {"level": "Killer", "skill": "Mean of negative numbers", "ws": "Q57–58",
    "q": ["Work out the mean of these numbers.", "−4    6    −9    3    −1"],
    "a": ["Total: −4 + 6 − 9 + 3 − 1 = −5", "−5 ÷ 5", "!Mean = −1"],
    "note": "Add carefully: group the positives (9) and the negatives (−14) first."},
   {"level": "Killer", "skill": "Two numbers: product and sum", "ws": "Q52–56",
    "q": ["(a) Two numbers multiply to give −15 and add to give 2. Find them.", "(b) Two numbers multiply to give 12 and add to give −7. Find them."],
    "a": ["(a) Negative product: one is negative", "!5 and −3", "(b) Both must be negative", "!−3 and −4"],
    "note": "List factor pairs, then use the signs. This skill is used again for factorising quadratics."}]},
 15: {"name": "Place value & ordering",
  "ex": [
   {"level": "Good", "skill": "The value of a digit", "ws": "Q1–6",
    "q": ["Write down the value of", "(a) the 7 in 3742", "(b) the 3 in 4.37", "(c) the 8 in 2.508"],
    "a": ["!(a) 700 (seven hundred)", "!(b) 0.3 (three tenths)", "!(c) 0.008 (eight thousandths)"],
    "note": "After the decimal point: tenths, hundredths, thousandths."},
   {"level": "Good", "skill": "Comparing and ordering", "ws": "Q13–22",
    "q": ["(a) Which is bigger, 2.08 or 2.8?", "(b) Order, smallest first: 0.5, 0.05, 0.55, 5"],
    "a": ["(a) 2.80 has 8 tenths; 2.08 has 0 tenths", "!2.8", "!(b) 0.05, 0.5, 0.55, 5"],
    "note": "Compare digit by digit from the left. Adding zeros to the end helps: 2.80 against 2.08."},
   {"level": "Great", "skill": "Ordering decimals", "ws": "Q29–32, 48",
    "q": ["Put these numbers in order, smallest first.", "1.09     1.9     1.1     1.019"],
    "a": ["Write with 3 decimal places:", "1.090, 1.900, 1.100, 1.019", "!1.019, 1.09, 1.1, 1.9"],
    "note": "Give every number the same number of decimal places, then compare them like whole numbers."},
   {"level": "Great", "skill": "× and ÷ by powers of 10, and millions", "ws": "Q33–42",
    "q": ["(a) Work out 0.37 × 100", "(b) Work out 52 ÷ 1000", "(c) Write 2.45 million in figures."],
    "a": ["!(a) 37", "!(b) 0.052", "(c) 2.45 × 1 000 000", "!2 450 000"],
    "note": "× 100 moves the digits 2 places left; ÷ 1000 moves them 3 places right."},
   {"level": "Killer", "skill": "Using a given fact", "ws": "Q49",
    "q": ["Given that 48 × 25 = 1200, write down the value of", "(a) 4.8 × 2.5", "(b) 1200 ÷ 2.5", "(c) 0.48 × 250"],
    "a": ["!(a) 12", "(b) 1200 ÷ 25 = 48, then × 10", "!480", "!(c) 120"],
    "note": "Track how many times bigger or smaller each number is. Check with an estimate: 5 × 2.5 is about 12."},
   {"level": "Killer", "skill": "Explaining place value", "ws": "Q52, 54, 56",
    "q": ["(a) Ella says 0.25 is bigger than 0.3 because 25 is bigger than 3. Explain why she is wrong.", "(b) Which is closer to 2: 1.98 or 2.03?"],
    "a": ["(a) 0.3 = 0.30: 30 hundredths", "0.25 is 25 hundredths, so 0.3 is bigger", "(b) 2 − 1.98 = 0.02 and 2.03 − 2 = 0.03", "!1.98"],
    "note": "Explanations need numbers: compare both decimals with the same number of places."}]},
 16: {"name": "Forming expressions & equations",
  "ex": [
   {"level": "Good", "skill": "Writing expressions", "ws": "Q1–12, 16–20",
    "q": ["Write an expression for", "(a) 5 more than n", "(b) double y, then subtract 3", "(c) the number of sweets in p bags of 12"],
    "a": ["!(a) n + 5", "!(b) 2y − 3", "!(c) 12p"],
    "note": "Test it with a number: if p = 2, then 2 bags of 12 is 24, and 12 × 2 = 24."},
   {"level": "Good", "skill": "Writing a formula", "ws": "Q13–15",
    "q": ["A taxi charges £3 plus £2 per mile.", "Write a formula for the cost, £C, of a journey of m miles."],
    "a": ["Cost = 3 + 2 × miles", "!C = 3 + 2m"],
    "note": "A formula starts with 'C =' . An expression like 3 + 2m on its own is not a formula."},
   {"level": "Great", "skill": "Think of a number", "ws": "Q21–22, 35",
    "q": ["I think of a number. I multiply it by 3 and add 4.", "The answer is 25.", "Find the number."],
    "a": ["Let the number be n", "3n + 4 = 25", "3n = 21", "!n = 7"],
    "note": "Turn the words into an equation, then solve it. Check: 7 × 3 + 4 = 25."},
   {"level": "Great", "skill": "Equations from shapes", "ws": "Q23–24, 28–29, 33–34",
    "q": ["A rectangle has length x + 5 and width x.", "Its perimeter is 34 cm.", "Find x."],
    "fig": "f16_rect", "alt": "Rectangle with length x + 5 and width x",
    "a": ["x + 5 + x + x + 5 + x = 34", "4x + 10 = 34", "4x = 24", "!x = 6"],
    "note": "Add all four sides for the perimeter, set it equal to 34, then solve."},
   {"level": "Killer", "skill": "Age problems", "ws": "Q25, 39, 45",
    "q": ["Jo is twice as old as Ben.", "In 5 years' time, their ages will add up to 46.", "How old is Jo now?"],
    "a": ["Ben = b, Jo = 2b", "(b + 5) + (2b + 5) = 46", "3b + 10 = 46, so b = 12", "!Jo is 24"],
    "note": "Both people get 5 years older. Answer the question: Jo's age, not b."},
   {"level": "Killer", "skill": "When do two plans cost the same?", "ws": "Q41, 43",
    "q": ["Phone plan A costs £12 a month plus 4p a minute.", "Plan B costs £6 a month plus 7p a minute.", "For how many minutes do the plans cost the same?"],
    "a": ["In pence: 1200 + 4m = 600 + 7m", "600 = 3m", "!m = 200 minutes"],
    "note": "Work in pence so all the units match. Then set the two costs equal."}]},
}
