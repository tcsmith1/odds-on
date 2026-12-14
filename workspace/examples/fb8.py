"""Foundation lesson examples, topics 28-30 (two sheets tie at No. 30; Fraction operations is key 31, label 30). All checked below."""
from fractions import Fraction as Fr
from decimal import Decimal as D

# 28 Percentage change
assert 80 * Fr(125, 100) == 100 and 60 * Fr(80, 100) == 48
assert 400 * 3 // 100 == 12 and 12 * 4 == 48 and 400 + 48 == 448
assert D("6400") * D("0.83") == 5312
assert Fr(8000 - 6800, 8000) * 100 == 15
assert round(2000 * D("1.03") ** 2, 2) == D("2121.80")
assert D(42) / D("0.7") == 60

# 29 Index laws
assert 2 ** 4 == 16
assert 3 ** 4 * 3 ** 2 == 3 ** 6 and 7 ** 8 // 7 ** 3 == 7 ** 5
assert (4 ** 2) ** 3 == 4 ** 6 and 7 ** 0 == 1
x, y = 3, 2; assert 2 * x ** 3 * 4 * x ** 2 == 8 * x ** 5 and Fr(12 * y ** 8, 4 * y ** 3) == 3 * y ** 5 and (3 * y ** 4) ** 2 == 9 * y ** 8
assert 4 ** 7 * 4 ** 3 == 4 ** 10 and 5 ** 8 // 5 ** 6 == 5 ** 2
assert 8 * 2 ** 5 == 2 ** 8 and 3 ** 4 * 3 ** 2 == 3 ** 6 != 9 ** 6

# 30 Sequences
assert [20 - 3 * k for k in range(6)][4:] == [8, 5] and [2 * 3 ** k for k in range(6)][4:] == [162, 486]
assert 4 + 9 * 3 == 31
assert [3 * n + 2 for n in range(1, 5)] == [5, 8, 11, 14]
assert [20 - 3 * n for n in (1, 2, 3)] == [17, 14, 11] and (61 - 1) % 4 == 0 and (61 - 1) // 4 == 15
a, b = 3, 5; assert a + b == 8 and b + 8 == 13 and 8 + 13 == 21
assert [3 * n + 1 for n in (1, 2, 3)] == [4, 7, 10] and 3 * 30 + 1 == 91

# 31 Fraction operations (No. 30)
assert Fr(3, 7) + Fr(2, 7) == Fr(5, 7) and Fr(3, 4) - Fr(1, 8) == Fr(5, 8)
assert Fr(2, 3) * Fr(1, 5) == Fr(2, 15) and 6 * Fr(2, 3) == 4
assert Fr(2, 3) + Fr(1, 4) == Fr(11, 12) and Fr(3, 5) - Fr(1, 3) == Fr(4, 15)
assert Fr(2, 3) / Fr(4, 5) == Fr(5, 6) and Fr(4, 5) / 2 == Fr(2, 5)
assert Fr(5, 3) * Fr(9, 4) == Fr(45, 12) == Fr(15, 4) == 3 + Fr(3, 4)
assert Fr(21, 4) / Fr(3, 4) == 7

T = {
 28: {"name": "Percentage change",
  "ex": [
   {"level": "Good", "skill": "Increase and decrease", "ws": "Q1–16",
    "q": ["(a) Increase 80 by 25%.", "(b) A £60 game has 20% off. Work out the sale price."],
    "a": ["(a) 25% of 80 = 20", "!80 + 20 = 100", "(b) 20% of £60 = £12", "!£60 − £12 = £48"],
    "note": "Find the percentage first, then add it on (increase) or take it off (decrease)."},
   {"level": "Good", "skill": "Simple interest", "ws": "Q17–20",
    "q": ["£400 is invested at 3% simple interest for 4 years.", "(a) Work out the interest.", "(b) Work out the total value after 4 years."],
    "a": ["3% of £400 = £12 each year", "!(a) £12 × 4 = £48", "!(b) £400 + £48 = £448"],
    "note": "Simple interest is the same amount every year. Read whether the question wants the interest or the total."},
   {"level": "Great", "skill": "Using a multiplier", "ws": "Q21–26, 35–38",
    "q": ["(a) Write down the multiplier for a 15% increase.", "(b) Decrease £6400 by 17%."],
    "a": ["!(a) 100% + 15% = 115% → 1.15", "(b) 100% − 17% = 83% → 0.83", "!6400 × 0.83 = £5312"],
    "note": "Increase: 1 + the percentage as a decimal. Decrease: 1 − it. One calculation does the whole job."},
   {"level": "Great", "skill": "Percentage change", "ws": "Q27–32",
    "q": ["A car bought for £8000 is sold for £6800.", "Work out the percentage loss."],
    "a": ["Change: 8000 − 6800 = £1200", "$\\dfrac{1200}{8000} \\times 100$", "!15% loss"],
    "note": "Percentage change = change ÷ original × 100. Always divide by the original amount."},
   {"level": "Killer", "skill": "Compound interest", "ws": "Q39–40, 43",
    "q": ["£2000 is invested at 3% compound interest.", "Work out its value after 2 years."],
    "a": ["Multiplier: 1.03", "2000 × 1.03²", "!£2121.80"],
    "note": "Compound interest is added to the new total each year, so use the power. The formula is on the formula sheet."},
   {"level": "Killer", "skill": "Reverse percentages", "ws": "Q41–42, 44",
    "q": ["In a sale, prices are cut by 30%.", "A coat now costs £42.", "What was the original price?"],
    "a": ["£42 is 70% of the original", "42 ÷ 0.7", "!£60"],
    "note": "Don't take 30% of £42. Work out what percentage £42 is, then divide by that multiplier."}]},
 29: {"name": "Index laws",
  "ex": [
   {"level": "Good", "skill": "Writing as a power", "ws": "Q1–4, 15–16, 21–22",
    "q": ["(a) Write 5 × 5 × 5 × 5 as a power of 5.", "(b) Write y × y × y using a power.", "(c) Work out $2^4$"],
    "a": ["!(a) $5^4$", "!(b) $y^3$", "(c) 2 × 2 × 2 × 2", "!16"],
    "note": "The power counts how many times the number is multiplied by itself."},
   {"level": "Good", "skill": "Multiplying and dividing powers", "ws": "Q5–12, 17–19",
    "q": ["Simplify", "(a) $3^4 \\times 3^2$          (b) $7^8 \\div 7^3$          (c) $x^3 \\times x^4$"],
    "a": ["(a) Add the powers", "!$3^6$", "(b) Subtract the powers", "!$7^5$", "!(c) $x^7$"],
    "note": "Same base: multiplying adds the powers, dividing subtracts them."},
   {"level": "Great", "skill": "Power of a power, and power zero", "ws": "Q13–14, 20, 29–30",
    "q": ["Simplify", "(a) $(4^2)^3$          (b) $(x^2)^5$          (c) $7^0$"],
    "a": ["(a) Multiply the powers", "!$4^6$", "!(b) $x^{10}$", "(c) Anything to the power 0", "!1"],
    "note": "A power of a power: multiply. Anything (except 0) to the power 0 is 1."},
   {"level": "Great", "skill": "Numbers and letters together", "ws": "Q23–26, 31–36",
    "q": ["Simplify", "(a) $2x^3 \\times 4x^2$          (b) $\\dfrac{12y^8}{4y^3}$          (c) $(3y^4)^2$"],
    "a": ["(a) 2 × 4 = 8, and add the powers", "!$8x^5$", "(b) 12 ÷ 4 = 3, and subtract the powers", "!$3y^5$", "(c) 3² = 9 and 4 × 2 = 8", "!$9y^8$"],
    "note": "Deal with the numbers normally, then use the index laws on the letters."},
   {"level": "Killer", "skill": "Find the missing power", "ws": "Q41–43, 50",
    "q": ["Find the value of n.", "(a) $4^n \\times 4^3 = 4^{10}$", "(b) $5^8 \\div 5^n = 5^2$"],
    "a": ["(a) n + 3 = 10", "!n = 7", "(b) 8 − n = 2", "!n = 6"],
    "note": "Write the index law as an equation with the powers, then solve it."},
   {"level": "Killer", "skill": "Same base first", "ws": "Q37–39, 44–45, 48",
    "q": ["(a) Write $8 \\times 2^5$ as a single power of 2.", "(b) Jo says $3^4 \\times 3^2 = 9^6$. Explain her mistake."],
    "a": ["(a) 8 = $2^3$, so $2^3 \\times 2^5$", "!$2^8$", "(b) Keep the base as 3", "!$3^4 \\times 3^2 = 3^6$"],
    "note": "The index laws only work when the bases match. Rewrite numbers like 8 as a power first."}]},
 30: {"name": "Sequences",
  "ex": [
   {"level": "Good", "skill": "Continuing sequences", "ws": "Q1–12",
    "q": ["Write down the next two terms.", "(a) 20, 17, 14, 11, ...", "(b) 2, 6, 18, 54, ..."],
    "a": ["(a) Subtract 3 each time", "!8, 5", "(b) Multiply by 3 each time", "!162, 486"],
    "note": "Look at the gap between terms. If the gaps keep growing, try multiplying."},
   {"level": "Good", "skill": "Rules and later terms", "ws": "Q13–24",
    "q": ["(a) Write down the term-to-term rule for 4, 10, 16, 22, ...", "(b) Find the 10th term of 4, 7, 10, 13, ..."],
    "a": ["!(a) Add 6", "(b) 1st to 10th term: 9 jumps of 3", "!4 + 27 = 31"],
    "note": "The 10th term is 9 steps after the first term, not 10."},
   {"level": "Great", "skill": "Finding the nth term", "ws": "Q25–30, 40, 42–43",
    "q": ["Find an expression for the nth term of", "5, 8, 11, 14, ..."],
    "a": ["Goes up by 3, so start with 3n", "3n: 3, 6, 9, 12", "Each term is 2 more", "!3n + 2"],
    "note": "The difference gives the number in front of n. Then compare with that times table."},
   {"level": "Great", "skill": "Using the nth term", "ws": "Q31–39",
    "q": ["(a) Write down the first 3 terms of the sequence 20 − 3n.", "(b) Is 61 a term of the sequence 4n + 1? Explain."],
    "a": ["!(a) 17, 14, 11", "(b) 4n + 1 = 61, so 4n = 60", "n = 15, a whole number", "!Yes: 61 is the 15th term"],
    "note": "Set the nth term equal to the number and solve. A whole-number answer means it's in the sequence."},
   {"level": "Killer", "skill": "Fibonacci-type sequences", "ws": "Q45, 47",
    "q": ["In a sequence, each term is the sum of the two terms before it.", "The 3rd, 4th and 5th terms are 8, 13, 21.", "Find the first two terms."],
    "a": ["2nd term + 8 = 13, so 2nd term = 5", "1st term + 5 = 8, so 1st term = 3", "!3, 5"],
    "note": "Work backwards by subtracting. Check: 3 + 5 = 8, 5 + 8 = 13."},
   {"level": "Killer", "skill": "Pattern problems", "ws": "Q48, 53",
    "q": ["Matchstick patterns use 4, 7, 10, ... sticks.", "(a) Find the nth term.", "(b) Which pattern uses 91 sticks?"],
    "fig": "f30_match", "alt": "Matchstick patterns: 1, 2 and 3 squares in a row using 4, 7 and 10 sticks",
    "a": ["!(a) 3n + 1", "(b) 3n + 1 = 91", "3n = 90", "!Pattern 30"],
    "note": "Find the nth term first, then set it equal to 91 and solve."}]},
 31: {"name": "Fraction operations", "label": "30",
  "ex": [
   {"level": "Good", "skill": "Adding and subtracting", "ws": "Q1–16",
    "q": ["Work out", "(a) $\\dfrac{3}{7} + \\dfrac{2}{7}$          (b) $\\dfrac{3}{4} - \\dfrac{1}{8}$"],
    "a": ["(a) Same denominator: add the tops", "!$\\dfrac{5}{7}$", "(b) $\\dfrac{6}{8} - \\dfrac{1}{8}$", "!$\\dfrac{5}{8}$"],
    "note": "The denominators must be the same. Never add the bottoms."},
   {"level": "Good", "skill": "Multiplying", "ws": "Q17–28",
    "q": ["Work out", "(a) $\\dfrac{2}{3} \\times \\dfrac{1}{5}$          (b) $6 \\times \\dfrac{2}{3}$"],
    "a": ["(a) Tops × tops, bottoms × bottoms", "!$\\dfrac{2}{15}$", "(b) $\\dfrac{2}{3}$ of 6", "!4"],
    "note": "Multiplying fractions is the easy one: no common denominator needed."},
   {"level": "Great", "skill": "Different denominators", "ws": "Q29–33",
    "q": ["Work out", "(a) $\\dfrac{2}{3} + \\dfrac{1}{4}$          (b) $\\dfrac{3}{5} - \\dfrac{1}{3}$"],
    "a": ["(a) $\\dfrac{8}{12} + \\dfrac{3}{12}$", "!$\\dfrac{11}{12}$", "(b) $\\dfrac{9}{15} - \\dfrac{5}{15}$", "!$\\dfrac{4}{15}$"],
    "note": "Find a common denominator (a common multiple), change both fractions, then add or subtract the tops."},
   {"level": "Great", "skill": "Dividing", "ws": "Q36–40",
    "q": ["Work out", "(a) $\\dfrac{2}{3} \\div \\dfrac{4}{5}$          (b) $\\dfrac{4}{5} \\div 2$"],
    "a": ["(a) $\\dfrac{2}{3} \\times \\dfrac{5}{4} = \\dfrac{10}{12}$", "!$\\dfrac{5}{6}$", "(b) $\\dfrac{4}{5} \\times \\dfrac{1}{2}$", "!$\\dfrac{2}{5}$"],
    "note": "Keep the first, flip the second, multiply. Simplify at the end."},
   {"level": "Killer", "skill": "Mixed numbers: show that", "ws": "Q41–49",
    "q": ["Show that $1\\dfrac{2}{3} \\times 2\\dfrac{1}{4} = 3\\dfrac{3}{4}$"],
    "a": ["$\\dfrac{5}{3} \\times \\dfrac{9}{4} = \\dfrac{45}{12}$", "$= \\dfrac{15}{4}$", "!$= 3\\dfrac{3}{4}$"],
    "note": "Change mixed numbers to improper fractions first. Show every step to get the marks."},
   {"level": "Killer", "skill": "Fraction problems", "ws": "Q50–57",
    "q": ["A rope is $5\\dfrac{1}{4}$ m long.", "How many pieces of length $\\dfrac{3}{4}$ m can be cut from it?"],
    "a": ["$5\\dfrac{1}{4} = \\dfrac{21}{4}$", "$\\dfrac{21}{4} \\div \\dfrac{3}{4} = \\dfrac{21}{4} \\times \\dfrac{4}{3}$", "!7 pieces"],
    "note": "'How many pieces fit' is a division. 21 quarters split into 3 quarters each."}]},
}
