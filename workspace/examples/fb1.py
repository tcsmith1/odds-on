"""Foundation lesson examples, topics 1-4. 2 Good, 2 Great, 2 Killer each. All arithmetic checked below."""
from fractions import Fraction as Fr
from decimal import Decimal as D

# ---------- 1 Money
assert D("20") - D("13.45") == D("6.55") and D("245") / 100 == D("2.45")
assert D("2.35") * 4 == D("9.40") and round(8.62) == 9
assert D("11.40") * 25 == D("285.00") and 26 * 250 == 6500
assert D("3.60") / 2 == D("1.80") and D("8.50") / 5 == D("1.70")
assert D("2.40") / 3 == D("0.80") and D("3.75") / 5 == D("0.75") and D("7.20") / 10 == D("0.72")
assert 4 + D("1.50") * 8 == 16 and D("2.50") * 8 == 20

# ---------- 2 Decimals
assert D("6.4") + D("2.85") == D("9.25") and 12 - D("4.7") == D("7.3")
assert D("3.47") * 100 == D("347") and D("8.4") / 4 == D("2.1") and D("0.6") * 4 == D("2.4")
assert D("0.3") * D("0.4") == D("0.12") and D("2.4") * D("1.5") == D("3.6")
assert D("7.2") / D("0.4") == 18 and D("1.5") / D("0.03") == 50
assert 34 * 26 == 884 and D("3.4") * D("2.6") == D("8.84") and D("0.34") * 260 == D("88.4") and D("884") / D("2.6") == 340
assert int(D("5") / D("0.35")) == 14 and 5 - 14 * D("0.35") == D("0.10")

# ---------- 3 Written methods
assert 2847 + 596 == 3443 and 5003 - 1768 == 3235
assert 238 * 6 == 1428 and 852 // 4 == 213 and 852 % 4 == 0
assert 56 * 30 == 1680 and 56 * 4 == 224 and 56 * 34 == 1904
assert 1152 // 18 == 64 and 1152 % 18 == 0
assert 250 // 16 == 15 and 250 % 16 == 10
assert 24 * 36 == 864 and 864 - 715 == 149

# ---------- 4 Algebraic notation
x = 7; a, b, p, q, y = 3, 5, 2, 11, 4
assert 5 * x + 3 * x - 2 * x == 6 * x and 4 * a + 3 * b + 2 * a - b == 6 * a + 2 * b
assert 3 * a * 5 * b == 15 * a * b and 4 * x * 2 * x == 8 * x ** 2 and 2 * p * 3 * q * p == 6 * p ** 2 * q
assert Fr(15 * x * y, 3 * x) == 5 * y and Fr(12 * a ** 2, 4 * a) == 3 * a
for x in range(1, 9): assert 2 * (2 * x + 5) + 2 * (x - 1) == 6 * x + 8
assert 6 * 5 + 8 == 38
for a in range(1, 6):
    for b in range(1, 6): assert 3 * (2 * a) + 2 * (a + b) - b == 8 * a + b

T = {
 1: {"name": "Money & best buys",
  "ex": [
   {"level": "Good", "skill": "Change, and pounds and pence", "ws": "Q1–16, 20",
    "q": ["(a) Work out the change from £20 after spending £13.45.", "(b) Write 245p in pounds."],
    "a": ["(a) £20.00 − £13.45", "!£6.55", "(b) 100p = £1, so divide by 100", "!£2.45"],
    "note": "Write £20 as £20.00 so the decimal points line up. To change pence to pounds, divide by 100."},
   {"level": "Good", "skill": "Multiplying money and rounding", "ws": "Q7–10, 17–19",
    "q": ["(a) A comic costs £2.35. Work out the cost of 4 comics.", "(b) Round £8.62 to the nearest pound."],
    "a": ["(a) £2.35 × 4", "!£9.40", "(b) 62p is more than 50p, so round up", "!£9"],
    "note": "Money answers have 2 decimal places: write £9.40, not £9.4."},
   {"level": "Great", "skill": "Wages and bills", "ws": "Q29–38",
    "q": ["(a) Amy earns £11.40 an hour. She works 25 hours. Work out her pay.", "(b) Electricity costs 26p a unit. Work out the cost of 250 units, in pounds."],
    "a": ["(a) £11.40 × 25", "!£285", "(b) 26 × 250 = 6500p", "!£65"],
    "note": "Pence × units gives an answer in pence. Divide by 100 to get pounds."},
   {"level": "Great", "skill": "Best buys", "ws": "Q39–46",
    "q": ["Rice is sold in two sizes.", "2 kg for £3.60, or 5 kg for £8.50", "Which is the better buy? Show your working."],
    "a": ["2 kg: £3.60 ÷ 2 = £1.80 per kg", "5 kg: £8.50 ÷ 5 = £1.70 per kg", "!5 kg is the better buy"],
    "note": "Find the cost of the same amount for each (here 1 kg), then compare. Always write a conclusion."},
   {"level": "Killer", "skill": "Best value from three sizes", "ws": "Q49, 56",
    "q": ["Shampoo is sold in three sizes.", "300 ml for £2.40,  500 ml for £3.75,  1 litre for £7.20", "Which size is the best value? Show your working."],
    "a": ["Cost per 100 ml:", "300 ml: £2.40 ÷ 3 = 80p", "500 ml: £3.75 ÷ 5 = 75p", "1 litre = 1000 ml: £7.20 ÷ 10 = 72p", "!1 litre is the best value"],
    "note": "Pick an amount that all three divide into easily, like 100 ml. Convert 1 litre to 1000 ml first."},
   {"level": "Killer", "skill": "Comparing two prices", "ws": "Q50–57",
    "q": ["Taxi A charges £4 plus £1.50 per mile.", "Taxi B charges £2.50 per mile.", "Sam travels 8 miles. Which taxi is cheaper, and by how much?"],
    "a": ["A: £4 + £1.50 × 8 = £4 + £12 = £16", "B: £2.50 × 8 = £20", "!Taxi A, by £4"],
    "note": "Work out the full cost for each option, then answer both parts: which, and by how much."}]},
 2: {"name": "Calculating with decimals",
  "ex": [
   {"level": "Good", "skill": "Adding and subtracting decimals", "ws": "Q1–4, 14–29",
    "q": ["Work out", "(a) 6.4 + 2.85", "(b) 12 − 4.7"],
    "a": ["(a) Line up the points: 6.40 + 2.85", "!9.25", "(b) 12.0 − 4.7", "!7.3"],
    "note": "Line up the decimal points. Fill gaps with zeros: 6.4 = 6.40 and 12 = 12.0."},
   {"level": "Good", "skill": "× and ÷ by 10 and 100, and simple products", "ws": "Q5–30",
    "q": ["Work out", "(a) 3.47 × 100", "(b) 8.4 ÷ 4", "(c) 0.6 × 4"],
    "a": ["!(a) 347", "(b) 8 ÷ 4 = 2 and 0.4 ÷ 4 = 0.1", "!2.1", "(c) 6 × 4 = 24, one decimal place", "!2.4"],
    "note": "× 100 moves the digits two places to the left. For 0.6 × 4, do 6 × 4 then put the point back."},
   {"level": "Great", "skill": "Multiplying decimals", "ws": "Q31–34, 41–44",
    "q": ["Work out", "(a) 0.3 × 0.4", "(b) 2.4 × 1.5"],
    "a": ["(a) 3 × 4 = 12, two decimal places", "!0.12", "(b) 24 × 15 = 360. Two decimal places", "!3.60 = 3.6"],
    "note": "Ignore the points, multiply, then count the decimal places in the question. The answer has the same number."},
   {"level": "Great", "skill": "Dividing by a decimal", "ws": "Q35–38, 45–50",
    "q": ["Work out", "(a) 7.2 ÷ 0.4", "(b) 1.5 ÷ 0.03"],
    "a": ["(a) × 10 both: 72 ÷ 4", "!18", "(b) × 100 both: 150 ÷ 3", "!50"],
    "note": "Multiply both numbers by 10 or 100 until you are dividing by a whole number. The answer stays the same."},
   {"level": "Killer", "skill": "Using a given fact", "ws": "Q51",
    "q": ["Given that 34 × 26 = 884, write down the value of", "(a) 3.4 × 2.6", "(b) 0.34 × 260", "(c) 884 ÷ 2.6"],
    "a": ["!(a) 8.84", "(b) 0.34 × 260 = 3.4 × 26", "!88.4", "(c) 884 ÷ 26 = 34, then × 10", "!340"],
    "note": "Use the digits from the fact, then check the size with an estimate: 3 × 3 = 9, so 8.84 makes sense."},
   {"level": "Killer", "skill": "Decimal word problems", "ws": "Q52–58",
    "q": ["Pens cost £0.35 each. Max has £5.", "How many pens can he buy, and how much change will he get?"],
    "a": ["Count up in 35p: 10 pens = £3.50", "4 more pens = £1.40, so 14 pens = £4.90", "!14 pens, with 10p change"],
    "note": "You can't buy part of a pen, so round down. Then find the change."}]},
 3: {"name": "Written methods",
  "ex": [
   {"level": "Good", "skill": "Column addition and subtraction", "ws": "Q1–4, 11–22",
    "q": ["Work out", "(a) 2847 + 596", "(b) 5003 − 1768"],
    "a": ["(a) Line up the units and carry", "!3443", "(b) Exchange across the zeros", "!3235"],
    "note": "Line up the place values on the right. Check a subtraction by adding: 3235 + 1768 = 5003."},
   {"level": "Good", "skill": "Short multiplication and division", "ws": "Q5–10, 13–16, 23–24",
    "q": ["Work out", "(a) 238 × 6", "(b) 852 ÷ 4"],
    "a": ["(a) 8 × 6 = 48, carry 4, and so on", "!1428", "(b) Bus stop: 8 ÷ 4, 5 ÷ 4 r1, 12 ÷ 4", "!213"],
    "note": "Estimate first: 240 × 6 = 1440, so 1428 is about right."},
   {"level": "Great", "skill": "Long multiplication", "ws": "Q25–27, 31, 33, 35",
    "q": ["Work out 56 × 34"],
    "a": ["56 × 30 = 1680", "56 × 4 = 224", "1680 + 224", "!1904"],
    "note": "Split 34 into 30 + 4. A grid or the column method both work: show every step."},
   {"level": "Great", "skill": "Long division", "ws": "Q28–30, 32, 34, 36",
    "q": ["Work out 1152 ÷ 18"],
    "a": ["115 ÷ 18 = 6, remainder 7", "72 ÷ 18 = 4", "!64", "Check: 64 × 18 = 1152"],
    "note": "Write out the 18 times table first (18, 36, 54, 72, 90, 108...). Check by multiplying back."},
   {"level": "Killer", "skill": "Remainders in context", "ws": "Q41–45, 49",
    "q": ["A minibus holds 16 people.", "250 people are going on a trip.", "How many minibuses are needed?"],
    "a": ["250 ÷ 16 = 15 remainder 10", "15 buses leave 10 people behind", "!16 minibuses"],
    "note": "Read the context: here the remainder means you round up. For 'how many full boxes', you round down."},
   {"level": "Killer", "skill": "Multi-step problems", "ws": "Q44, 46–47",
    "q": ["A cinema has 24 rows of 36 seats.", "715 tickets are sold for a film.", "How many seats are empty?"],
    "a": ["Seats: 24 × 36 = 864", "864 − 715", "!149 seats"],
    "note": "Plan the steps: total seats first, then subtract. Show each calculation."}]},
 4: {"name": "Algebraic notation & simplifying",
  "ex": [
   {"level": "Good", "skill": "Collecting like terms", "ws": "Q1–8, 14–30",
    "q": ["Simplify", "(a) 5x + 3x − 2x", "(b) 4a + 3b + 2a − b"],
    "a": ["!(a) 6x", "(b) a terms: 4a + 2a = 6a", "b terms: 3b − b = 2b", "!6a + 2b"],
    "note": "Only like terms join together. 6a + 2b cannot be simplified any further."},
   {"level": "Good", "skill": "Writing without × and ÷", "ws": "Q9–13, 18–27",
    "q": ["Write in its simplest form", "(a) 4 × n      (b) a × b × 3", "(c) y × y      (d) m ÷ 5"],
    "a": ["!(a) 4n", "!(b) 3ab", "!(c) y²", "!(d) $\\dfrac{m}{5}$"],
    "note": "Number first, then letters in alphabetical order. y × y is y squared, not 2y."},
   {"level": "Great", "skill": "Multiplying terms", "ws": "Q34–36, 42, 44, 50",
    "q": ["Simplify", "(a) 3a × 5b", "(b) 4x × 2x", "(c) 2p × 3q × p"],
    "a": ["!(a) 15ab", "(b) 4 × 2 = 8 and x × x = x²", "!8x²", "!(c) 6p²q"],
    "note": "Multiply the numbers, then the letters. A letter times itself gives a square."},
   {"level": "Great", "skill": "Dividing terms", "ws": "Q37–38, 45–46",
    "q": ["Simplify", "(a) $\\dfrac{15xy}{3x}$          (b) $\\dfrac{12a^2}{4a}$"],
    "a": ["(a) 15 ÷ 3 = 5 and the x's cancel", "!5y", "(b) 12 ÷ 4 = 3 and a² ÷ a = a", "!3a"],
    "note": "Divide the numbers, then cancel letters that are on the top and the bottom."},
   {"level": "Killer", "skill": "Expressions from shapes", "ws": "Q51–52, 60",
    "q": ["A rectangle has length 2x + 5 and width x − 1.", "(a) Write a simplified expression for its perimeter.", "(b) The perimeter is 38 cm. Find x."],
    "fig": "f04_rect", "alt": "Rectangle with length 2x + 5 and width x − 1",
    "a": ["(a) 2x + 5 + 2x + 5 + x − 1 + x − 1", "!6x + 8", "(b) 6x + 8 = 38, so 6x = 30", "!x = 5"],
    "note": "Perimeter: add all four sides. A rectangle has two lengths and two widths."},
   {"level": "Killer", "skill": "Explain and show that", "ws": "Q54–55, 59",
    "q": ["(a) Ella simplifies 4a + 3b to 7ab. Explain why she is wrong.", "(b) Show that 3(2a) + 2(a + b) − b = 8a + b"],
    "a": ["(a) a and b are not like terms,", "so 4a + 3b cannot be simplified", "(b) 6a + 2a + 2b − b", "!= 8a + b"],
    "note": "'Show that' means write every step, ending with the expression you were given."}]},
}
