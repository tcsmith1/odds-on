"""Foundation lesson examples, topics 5-8. All arithmetic checked below."""
from fractions import Fraction as Fr
from decimal import Decimal as D

# 5 Squares, cubes & roots
assert 9 ** 2 == 81 and 8 ** 2 == 64 and 12 ** 2 == 144
assert 4 ** 3 == 64 and 5 ** 3 == 125 and [n ** 3 for n in range(1, 5)] == [1, 8, 27, 64] and 5 ** 3 > 100
assert 5 ** 3 - 9 ** 2 == 44 and 6 * 3 == 18 and 3 ** 3 == 27
assert D("0.3") ** 2 == D("0.09") and D("0.2") ** 3 == D("0.008") and D("0.7") ** 2 == D("0.49")
assert 8 ** 2 < 70 < 9 ** 2
assert 5 ** 3 == 125 and 6 * 5 * 5 == 150

# 6 Solving equations
assert 8 + 7 == 15 and 6 * 7 == 42 and Fr(12, 4) == 3
assert 3 * 7 - 4 == 17 and 4 * 3 + 8 == 20
assert 7 * 3 - 2 == 3 * 3 + 10
assert 4 * (5 + 3) == 32 and 2 * (-3) + 9 == 3
assert Fr(2 * 8 - 1, 3) == 5
x = 30; assert x + (2 * x + 10) + (3 * x - 10) == 180 and max(x, 2 * x + 10, 3 * x - 10) == 80

# 7 Probability
assert Fr(5, 10) == Fr(1, 2)
assert 1 - D("0.35") == D("0.65") and 1 - Fr(2, 7) == Fr(5, 7)
assert 1 - (D("0.25") + D("0.4") + D("0.15")) == D("0.2") and 1 - D("0.4") == D("0.6")
assert Fr(1, 6) * 240 == 40 and Fr(44, 80) == D("0.55")
x = Fr(1, 5); assert 4 * x + Fr(1, 5) == 1 and 2 * x * 200 == 80
tot = Fr(21, Fr(7, 10)); assert tot == 30 and tot - 21 == 9

# 8 Time
assert (16, 35) == (4 + 12, 35)
m = (12 * 60 + 20) - (9 * 60 + 45); assert divmod(m, 60) == (2, 35)
assert (9 * 60 + 10) - (8 * 60 + 20) == 50
assert D("0.4") * 60 == 24 and Fr(45, 60) == Fr(3, 4)
uk = (21 * 60 + 40 + 9 * 60 + 35) % (24 * 60); assert divmod(uk, 60) == (7, 15) and divmod(uk + 240, 60) == (11, 15)
c = 40 * D("2.5") + 20; assert c == 120 and divmod(18 * 60 + 30 - 120, 60) == (16, 30)

T = {
 5: {"name": "Squares, cubes & roots",
  "ex": [
   {"level": "Good", "skill": "Squares and square roots", "ws": "Q1–6, 13–18, 23, 25",
    "q": ["Work out", "(a) 9²", "(b) √64", "(c) 12²"],
    "a": ["!(a) 9 × 9 = 81", "!(b) 8, because 8 × 8 = 64", "!(c) 12 × 12 = 144"],
    "note": "9² means 9 × 9, not 9 × 2. Learn the squares up to 15² and their square roots."},
   {"level": "Good", "skill": "Cubes and cube roots", "ws": "Q7–12, 19–22, 24, 27",
    "q": ["(a) Work out 4³", "(b) Work out ∛125", "(c) List the cube numbers less than 100."],
    "a": ["!(a) 4 × 4 × 4 = 64", "!(b) 5, because 5 × 5 × 5 = 125", "!(c) 1, 8, 27, 64"],
    "note": "A cube number is a number times itself, three times. ∛ asks: what cubed gives this?"},
   {"level": "Great", "skill": "Combining powers and roots", "ws": "Q29–32, 39",
    "q": ["Work out", "(a) 5³ − 9²", "(b) √36 × ∛27"],
    "a": ["(a) 125 − 81", "!44", "(b) 6 × 3", "!18"],
    "note": "Work out each power or root first, then do the operation between them."},
   {"level": "Great", "skill": "Powers and roots of decimals", "ws": "Q33, 37, 40",
    "q": ["Work out", "(a) 0.3²", "(b) 0.2³", "(c) √0.49"],
    "a": ["(a) 0.3 × 0.3", "!0.09", "(b) 0.2 × 0.2 × 0.2", "!0.008", "!(c) 0.7, because 0.7 × 0.7 = 0.49"],
    "note": "Count decimal places: 0.3 × 0.3 has two, so 3 × 3 = 9 becomes 0.09, not 0.9."},
   {"level": "Killer", "skill": "Estimating a square root", "ws": "Q49, 57",
    "q": ["Between which two whole numbers does √70 lie?", "Explain your answer."],
    "a": ["8² = 64 and 9² = 81", "70 is between 64 and 81", "!So √70 is between 8 and 9"],
    "note": "Find the square numbers either side. The explanation needs both squares written down."},
   {"level": "Killer", "skill": "Using cubes in a problem", "ws": "Q52–53",
    "q": ["A cube has a volume of 125 cm³.", "Work out its total surface area."],
    "a": ["Side = ∛125 = 5 cm", "One face = 5 × 5 = 25 cm²", "6 faces: 6 × 25", "!150 cm²"],
    "note": "Volume of a cube = side³, so the cube root gives the side. A cube has 6 square faces."}]},
 6: {"name": "Solving equations",
  "ex": [
   {"level": "Good", "skill": "One-step equations", "ws": "Q1–8",
    "q": ["Solve", "(a) x + 7 = 15", "(b) 6x = 42", "(c) $\\dfrac{x}{4} = 3$"],
    "a": ["(a) − 7 from both sides", "!x = 8", "(b) ÷ 6 both sides: x = 7", "!(c) × 4 both sides: x = 12"],
    "note": "Do the opposite operation to both sides. Check by putting your answer back in."},
   {"level": "Good", "skill": "Two-step equations", "ws": "Q9–24",
    "q": ["Solve", "(a) 3x − 4 = 17", "(b) 20 = 4x + 8"],
    "a": ["(a) 3x = 21", "!x = 7", "(b) 12 = 4x", "!x = 3"],
    "note": "Undo the + or − first, then the ×. x can be on the right-hand side: that's fine."},
   {"level": "Great", "skill": "Unknowns on both sides", "ws": "Q25–26, 29, 34, 39, 41",
    "q": ["Solve 7x − 2 = 3x + 10"],
    "a": ["Subtract 3x: 4x − 2 = 10", "Add 2: 4x = 12", "!x = 3"],
    "note": "Get the x terms on one side by taking away the smaller x term. Then the numbers on the other side."},
   {"level": "Great", "skill": "Brackets and negative answers", "ws": "Q21–23, 27–28, 31, 36–38",
    "q": ["Solve", "(a) 4(x + 3) = 32", "(b) 2x + 9 = 3"],
    "a": ["(a) 4x + 12 = 32, so 4x = 20", "!x = 5", "(b) 2x = 3 − 9 = −6", "!x = −3"],
    "note": "Expand the bracket first (or divide both sides by 4). Answers can be negative."},
   {"level": "Killer", "skill": "Equations with fractions", "ws": "Q43–47",
    "q": ["Solve $\\dfrac{2x - 1}{3} = 5$"],
    "a": ["Multiply both sides by 3", "2x − 1 = 15", "2x = 16", "!x = 8"],
    "note": "Clear the fraction first by multiplying both sides by the denominator."},
   {"level": "Killer", "skill": "Forming an equation", "ws": "Q48–50, 52",
    "q": ["The angles in a triangle are x, 2x + 10 and 3x − 10.", "Work out the size of the largest angle."],
    "fig": "f06_tri", "alt": "Triangle with angles x, 2x + 10 and 3x − 10",
    "a": ["x + 2x + 10 + 3x − 10 = 180", "6x = 180, so x = 30", "Angles: 30°, 70°, 80°", "!Largest angle = 80°"],
    "note": "Use a fact (angles in a triangle add to 180°) to make an equation. Answer the question: the largest angle, not x."}]},
 7: {"name": "Probability",
  "ex": [
   {"level": "Good", "skill": "Probability as a fraction", "ws": "Q7–17, 21–27",
    "q": ["A bag has 3 red, 5 blue and 2 green counters.", "One counter is taken at random.", "(a) Find P(blue).", "(b) Find P(yellow)."],
    "a": ["(a) 5 blue out of 10 counters", "!$\\dfrac{5}{10} = \\dfrac{1}{2}$", "(b) There are no yellow counters", "!P(yellow) = 0"],
    "note": "P = number of ways it can happen ÷ total number of outcomes. Impossible means 0."},
   {"level": "Good", "skill": "P(not)", "ws": "Q18–20, 24–25",
    "q": ["(a) P(win) = 0.35. Find P(not win).", "(b) P(rain) = $\\dfrac{2}{7}$. Find P(no rain)."],
    "a": ["(a) 1 − 0.35", "!0.65", "(b) 1 − $\\dfrac{2}{7}$", "!$\\dfrac{5}{7}$"],
    "note": "Something either happens or it doesn't, so P(not) = 1 − P."},
   {"level": "Great", "skill": "Probability tables", "ws": "Q29–33",
    "q": ["The table shows the probabilities for a biased spinner.", "(a) Find the value of x.", "(b) Find P(not blue)."],
    "table": [["Colour", "Red", "Blue", "Green", "Yellow"], ["Probability", "0.25", "0.4", "x", "0.15"]],
    "a": ["(a) x = 1 − (0.25 + 0.4 + 0.15)", "!x = 0.2", "(b) 1 − 0.4", "!0.6"],
    "note": "All the probabilities in the table add up to 1."},
   {"level": "Great", "skill": "Expected outcomes and relative frequency", "ws": "Q43–46",
    "q": ["(a) A fair dice is rolled 240 times. Estimate how many times it lands on 5.", "(b) A coin is flipped 80 times. It lands on heads 44 times. Find the relative frequency of heads."],
    "a": ["(a) $\\dfrac{1}{6} \\times 240$", "!40 times", "(b) 44 ÷ 80", "!0.55"],
    "note": "Expected number = probability × number of trials. Relative frequency = frequency ÷ trials."},
   {"level": "Killer", "skill": "Algebra in a probability table", "ws": "Q33, 47, 52",
    "q": ["A spinner can land on four colours.", "(a) Find the value of x.", "(b) The spinner is spun 200 times. Estimate the number of greens."],
    "table": [["Colour", "Red", "Blue", "Green", "Yellow"], ["Probability", "x", "x", "2x", "0.2"]],
    "a": ["(a) x + x + 2x + 0.2 = 1", "4x = 0.8", "!x = 0.2", "(b) P(green) = 2x = 0.4", "!0.4 × 200 = 80"],
    "note": "Add everything in the table and set it equal to 1. That gives an equation to solve."},
   {"level": "Killer", "skill": "Working back from a probability", "ws": "Q49, 51",
    "q": ["A bag contains only red and blue counters.", "P(red) = 0.3", "There are 21 blue counters.", "How many red counters are there?"],
    "a": ["P(blue) = 1 − 0.3 = 0.7", "0.7 of the total is 21, so total = 30", "!30 − 21 = 9 red counters"],
    "note": "Find the probability that matches the number you know. 0.7 of the bag is 21, so 0.1 is 3."}]},
 8: {"name": "Time & timetables",
  "ex": [
   {"level": "Good", "skill": "12- and 24-hour clock", "ws": "Q1–6, 22",
    "q": ["(a) Write 4:35 pm in 24-hour time.", "(b) Write 21:10 in 12-hour time."],
    "a": ["(a) pm: add 12 hours", "!16:35", "(b) Subtract 12 hours", "!9:10 pm"],
    "note": "24-hour times always have four digits. After midday, add 12 to the hour."},
   {"level": "Good", "skill": "Working out durations", "ws": "Q13–18, 21, 24",
    "q": ["How long is it from 09:45 to 12:20?"],
    "a": ["09:45 → 10:00 is 15 min", "10:00 → 12:00 is 2 h", "12:00 → 12:20 is 20 min", "!2 hours 35 minutes"],
    "note": "Count on in jumps to the next o'clock. Never subtract times like ordinary numbers: there are 60 minutes in an hour."},
   {"level": "Great", "skill": "Reading a timetable", "ws": "Q25–30, 37–42",
    "q": ["Part of a bus timetable is shown.", "(a) How long does the bus take from Leeds to Halifax?", "(b) Sam must be in Halifax by 11:00. Which bus from Leeds should he catch?"],
    "table": [["Leeds", "08:20", "09:50", "11:15"], ["Bradford", "08:45", "10:15", "11:40"], ["Halifax", "09:10", "10:40", "12:05"]],
    "a": ["(a) 08:20 → 09:10", "!50 minutes", "(b) The 09:50 arrives at 10:40", "!The 09:50 from Leeds"],
    "note": "Each column is one bus. Read down a column to follow a journey."},
   {"level": "Great", "skill": "Hours as decimals", "ws": "Q32–34, 44–45",
    "q": ["(a) Write 3.4 hours in hours and minutes.", "(b) Write 1 hour 45 minutes in hours, as a decimal."],
    "a": ["(a) 0.4 × 60 = 24 minutes", "!3 hours 24 minutes", "(b) 45 minutes = $\\dfrac{45}{60} = \\dfrac{3}{4}$ hour", "!1.75 hours"],
    "note": "0.4 hours is not 40 minutes. Multiply the decimal part by 60."},
   {"level": "Killer", "skill": "Time zones and crossing midnight", "ws": "Q36, 50",
    "q": ["A plane leaves London at 21:40 UK time.", "The flight takes 9 hours 35 minutes.", "Dubai is 4 hours ahead of the UK.", "What is the local time in Dubai when it lands?"],
    "a": ["21:40 + 9 h = 06:40 (next day)", "06:40 + 35 min = 07:15 UK time", "Add 4 hours", "!11:15 Dubai time"],
    "note": "Work in UK time first, then change to local time at the end. Watch for going past midnight."},
   {"level": "Killer", "skill": "Working backwards from a finish time", "ws": "Q42, 53",
    "q": ["A chicken cooks for 40 minutes per kg, plus 20 minutes.", "A 2.5 kg chicken must be ready at 18:30.", "What time must it go in the oven?"],
    "a": ["40 × 2.5 = 100 minutes", "100 + 20 = 120 minutes = 2 hours", "18:30 − 2 hours", "!16:30"],
    "note": "Work out the total time, then count backwards from the finish time."}]},
}
