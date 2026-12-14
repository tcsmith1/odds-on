"""Lesson intro examples: 2 Good, 2 Great, 2 Killer per worksheet. All arithmetic checked below."""
import json
from fractions import Fraction as Fr

# ---------- Topic 1 checks
# E1 two 1-4 spinners, total 5
tot = [a + b for a in range(1, 5) for b in range(1, 5)]
assert len(tot) == 16 and tot.count(5) == 4 and Fr(4, 16) == Fr(1, 4)
# E2
assert round(1 - (0.15 + 0.4 + 0.3), 10) == 0.15 and round(0.4 * 300) == 120
# E3 two-way: 70 students, 32 Y10, 19 Y10 walk, 30 bus
y10w, y10 = 19, 32; y10b = y10 - y10w; y11 = 70 - y10; bus = 30; y11b = bus - y10b; y11w = y11 - y11b; walk = y10w + y11w
assert (y10b, y11, y11b, y11w, walk) == (13, 38, 17, 21, 40) and walk + bus == 70 and Fr(y11w, y11) == Fr(21, 38)
# E4
assert Fr(265, 500) == Fr(53, 100) and round(0.53 * 2000) == 1060
# E5
assert round(0.15 * 0.2, 10) == 0.03 and round(0.15 * 0.8, 10) == 0.12 and round(0.85 * 0.2, 10) == 0.17 and round(0.12 + 0.17, 10) == 0.29
# E6
assert Fr(2, 5) * Fr(1, 5) == Fr(2, 25) and Fr(2, 25) * 150 == 12

# ---------- Topic 2 checks
from math import gcd
def simp(*r):
    g = 0
    for x in r: g = gcd(g, x)
    return tuple(x // g for x in r)
assert simp(3, 4, 14) == (3, 4, 14) and (2 * 2, 7 * 2) == (4, 14)                      # E1
assert (5 * 3, 2 * 3, 3 * 2, 4 * 2) == (15, 6, 6, 8) and simp(15, 8) == (15, 8)          # E2
x, y = 3, 5; assert 5 * x == 3 * y; assert (6, 10, 35) == (3 * 2, 5 * 2, 7 * 5) and simp(6, 35) == (6, 35)  # E3
assert Fr(14, 4) == Fr(7, 2) and (7 * 2, Fr(3, 2) * 2) == (14, 3)                        # E4
k = 5; assert 5 * k - 8 == 3 * k + 2 and 5 * k + 3 * k == 40                             # E5
x, y = 9, 2; assert Fr(2 * x + y, x + 3 * y) == Fr(4, 3)                                 # E6

T = {
 1: {"name": "Probability essentials", "papers": 45, "sittings": 15, "p1": True,
  "ex": [
   {"level": "Good", "skill": "Sample space diagrams", "ws": "Q1–4",
    "q": ["Two fair spinners are each numbered 1 to 4. Both are spun and the scores are added.", "(a) Complete the sample space diagram.", "(b) Work out P(total of 5)."],
    "table": [["+", "1", "2", "3", "4"], ["1", "2", "", "", ""], ["2", "", "", "", ""], ["3", "", "", "", ""], ["4", "", "", "", "8"]],
    "a": ["(a) 16 outcomes in the grid", "(b) Totals of 5: 1+4, 2+3, 3+2, 4+1", "!P(total of 5) = $\\dfrac{4}{16} = \\dfrac{1}{4}$"],
    "note": "Count every cell in the grid: there are 16 equally likely outcomes, not 7 possible totals."},
   {"level": "Good", "skill": "Probabilities add to 1, then expected outcomes", "ws": "Q5–10",
    "q": ["The table shows the probabilities of a biased spinner landing on each colour.", "(a) Work out the value of x.", "(b) The spinner is spun 300 times. Estimate the number of times it lands on blue."],
    "table": [["Colour", "Red", "Blue", "Green", "Yellow"], ["Probability", "0.15", "0.4", "0.3", "x"]],
    "a": ["(a) x = 1 − (0.15 + 0.4 + 0.3)", "!x = 0.15", "!(b) 0.4 × 300 = 120 times"],
    "note": "All the probabilities add up to 1. Expected number = probability × number of trials."},
   {"level": "Great", "skill": "Two-way tables", "ws": "Q13–15, 21",
    "q": ["70 students either walk or take the bus to school. 32 of them are in Year 10. 19 of the Year 10 students walk. 30 students take the bus.", "(a) Complete the two-way table.", "(b) A Year 11 student is chosen at random. Work out the probability that they walk."],
    "table": [["", "Walk", "Bus", "Total"], ["Year 10", "", "", ""], ["Year 11", "", "", ""], ["Total", "", "", "70"]],
    "a": ["(a) Year 10: 19 walk, 13 bus (32)", "Year 11: 21 walk, 17 bus (38)", "Total: 40 walk, 30 bus", "!(b) $\\dfrac{21}{38}$  (out of the 38 Year 11s)"],
    "note": "'A Year 11 student is chosen' means the denominator is the Year 11 total, not 70."},
   {"level": "Great", "skill": "Relative frequency", "ws": "Q11–12, 16, 19–22",
    "q": ["A drawing pin is dropped. The table shows how often it landed point up.", "(a) Write down the best estimate of P(point up). Give a reason.", "(b) The pin is dropped 2000 times. Estimate how many times it lands point up."],
    "table": [["Number of drops", "20", "100", "500"], ["Lands point up", "12", "54", "265"]],
    "a": ["(a) 265 ÷ 500 = 0.53", "!Best estimate: 0.53", "Reason: it uses the most drops", "!(b) 0.53 × 2000 = 1060 times"],
    "note": "Relative frequency = frequency ÷ number of trials. More trials give a more reliable estimate."},
   {"level": "Killer", "skill": "AND and OR rules", "ws": "Q23–27",
    "q": ["The probability that Ali's bus is late is 0.15. The probability that his train is late is 0.2. The two events are independent.", "(a) Work out the probability that both are late.", "(b) Work out the probability that exactly one of them is late."],
    "a": ["!(a) 0.15 × 0.2 = 0.03", "(b) Only the bus late: 0.15 × 0.8 = 0.12", "Only the train late: 0.85 × 0.2 = 0.17", "!0.12 + 0.17 = 0.29"],
    "note": "AND: multiply (independent events). OR: add the separate ways. 'Exactly one' has two ways."},
   {"level": "Killer", "skill": "Problem solving: ratio to probability", "ws": "Q29–34",
    "q": ["Bag A holds red and blue counters in the ratio 2 : 3. Bag B holds red and blue counters in the ratio 1 : 4.", "In each game, one counter is taken at random from each bag, then both are put back. A game is won if both counters are red.", "Estimate the number of wins in 150 games."],
    "a": ["P(red): bag A $\\dfrac{2}{5}$, bag B $\\dfrac{1}{5}$", "P(both red) = $\\dfrac{2}{5} \\times \\dfrac{1}{5} = \\dfrac{2}{25}$", "!$\\dfrac{2}{25} \\times 150 = 12$ wins"],
    "note": "Turn each ratio into a probability first: 2 : 3 means 2 out of every 5 are red."}]},
 2: {"name": "Combining & changing ratios", "papers": 37, "sittings": 15, "p1": True,
  "ex": [
   {"level": "Good", "skill": "Combine two ratios", "ws": "Q1–6, 11",
    "q": ["a : b = 3 : 4 and b : c = 2 : 7", "Find a : b : c"],
    "a": ["b is 4 and 2: make it 4 in both", "b : c = 2 : 7 = 4 : 14", "!a : b : c = 3 : 4 : 14"],
    "note": "Make the shared letter the same number in both ratios, then join them."},
   {"level": "Good", "skill": "Combine, then compare the outside parts", "ws": "Q7–10, 12",
    "q": ["Apples : pears = 5 : 2 and pears : plums = 3 : 4", "Find apples : plums"],
    "a": ["Pears are 2 and 3: the LCM is 6", "Apples : pears = 15 : 6", "Pears : plums = 6 : 8", "Apples : pears : plums = 15 : 6 : 8", "!Apples : plums = 15 : 8"],
    "note": "Use the lowest common multiple of the shared part. Check whether the answer simplifies."},
   {"level": "Great", "skill": "Ratio from an equation", "ws": "Q13–17",
    "q": ["5x = 3y and y : z = 2 : 7", "Find x : z"],
    "a": ["5x = 3y, so x : y = 3 : 5", "x : y = 6 : 10 and y : z = 10 : 35", "!x : z = 6 : 35"],
    "note": "If 5x = 3y, then x : y = 3 : 5. Check: x = 3 and y = 5 gives 15 = 15."},
   {"level": "Great", "skill": "Decimals and the form n : 1", "ws": "Q18–22",
    "q": ["P : Q = 7 : 1.5 and Q : R = 3 : 4", "Write P : R in the form n : 1"],
    "a": ["× 2 to clear the decimal: P : Q = 14 : 3", "Q is 3 in both: 14 : 3 : 4", "P : R = 14 : 4", "!P : R = 3.5 : 1  (÷ 4)"],
    "note": "Clear decimals first. For n : 1, divide both parts by the second number."},
   {"level": "Killer", "skill": "Ratios that change", "ws": "Q24–27, 32",
    "q": ["In a club, boys : girls = 5 : 3", "8 boys leave and 2 girls join. Now boys : girls = 1 : 1", "How many members were in the club at first?"],
    "a": ["Boys = 5k, girls = 3k", "5k − 8 = 3k + 2", "2k = 10, so k = 5", "!At first: 25 + 15 = 40 members"],
    "note": "Write each part as a multiple of k, apply the change, then form an equation from the new ratio."},
   {"level": "Killer", "skill": "Algebraic ratios", "ws": "Q28–31",
    "q": ["(2x + y) : (x + 3y) = 4 : 3", "Find x : y in its simplest form."],
    "a": ["Cross-multiply: 3(2x + y) = 4(x + 3y)", "6x + 3y = 4x + 12y", "2x = 9y", "!x : y = 9 : 2"],
    "note": "If A : B = 4 : 3, then 3A = 4B. Cross-multiply, expand, then collect the x terms on one side and the y terms on the other."}]}}
json.dump(T, open("/home/claude/examples/examples.json", "w"), ensure_ascii=False, indent=1)
print("ok")
