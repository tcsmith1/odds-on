from qh import *
from math import isclose
from fractions import Fraction as Fr
META = {"tier": "Foundation", "part": "Part 2", "num": 41, "name": "Relative frequency", "calc": True}
t = {"Red": 18, "Blue": 12, "Green": 15, "Yellow": 5}; assert sum(t.values()) == 50 and 18/50 == 0.36 and 5/50 == 0.1 and 12/50*200 == 48
assert isclose(0.15*60, 9) and isclose(0.3*30, 9) and isclose(1 - 0.15, 0.85) and isclose(60 - 9, 51)
assert 46/100 == 0.46 and isclose(0.46*500, 230)
assert 69/200 == 0.345 and 200*0.5 == 100
assert isclose((12 + 100)/440, 0.2545, abs_tol=1e-4)
assert round(32/50*20) == 13 and isclose(32/50*20, 12.8)
assert 0.25*80 == 20 and 1 - 0.25 == 0.75 and isclose(0.75/5, 0.15) and isclose(0.15*80, 12)
assert (40 + 290)/600 == 0.55 and 0.55*1200 == 660
x = (1 - 0.2 - 0.35)/3; assert isclose(x, 0.15) and isclose(2*x*300, 90)
Q = [
 Q("Good", [1,1,1,1], stem("A spinner is spun 50 times. The results are shown in the table."), T(["Colour", "Red", "Blue", "Green", "Yellow"], ["Frequency", "18", "12", "15", "5"]),
   part("a", "Work out the relative frequency of red.", 1, sp=0), part("b", "Work out the relative frequency of yellow.", 1, sp=0),
   part("c", "Which colour is the spinner most likely to land on next?", 1, sp=0), part("d", "The spinner is spun 200 more times. Estimate how many times it lands on blue.", 1, sp=0)),
 Q("Good", [1,1,1,1], part("a", "The probability that Jo wins a game is 0.15. She plays 60 games. Estimate how many she wins.", 1, sp=0),
   part("b", "What is the probability that Jo does not win a game?", 1, sp=0), part("c", "Estimate how many of the 60 games she does not win.", 1, sp=0),
   part("d", "The probability of rain on any day in June is 0.3. Estimate the number of rainy days in June (30 days).", 1, sp=0)),
 Q("Good", [1,1,1], stem("A coin is flipped 100 times. It lands on heads 46 times."), part("a", "Work out the relative frequency of heads.", 1, sp=0),
   part("b", "Estimate how many heads there would be in 500 flips.", 1, sp=0), part("c", "Do you think the coin is fair? Give a reason.", 1, ans="", lines=1)),
 Q("Great", [2,1,1], stem("A different coin is flipped 200 times. It lands on heads 131 times."), part("a", "Do you think this coin is biased? Give a reason.", 2, ans="", lines=2),
   part("b", "Work out an estimate of the probability of tails.", 1, sp=0), part("c", "How many heads would you expect in 200 flips of a fair coin?", 1, sp=0)),
 Q("Great", [2,1], stem("Ola rolls a dice 12 times. She gets a 5 four times. She says the dice is biased."), part("a", "Is she right to say this? Explain.", 2, ans="", lines=2),
   part("b", "What should Ola do to get a better estimate?", 1, ans="", lines=1)),
 Q("Great", [1,2], stem("Sam throws a drawing pin 40 times and it lands point up 12 times.", "Ali throws the same pin 400 times and it lands point up 100 times."),
   part("a", "Whose results give the better estimate of the probability of landing point up? Give a reason.", 1, ans="", lines=1),
   part("b", "Use both sets of results to work out the best estimate of the probability. Give your answer to 2 decimal places.", 2)),
 Q("Killer", [3,1], stem("A bag contains 20 counters, which are red or blue.", "Pam takes a counter at random, records its colour and puts it back. She does this 50 times. She gets red 32 times."),
   part("a", "Estimate the number of red counters in the bag.", 3), part("b", "Can Pam be certain of the number of red counters? Explain.", 1, ans="", lines=1)),
 Q("Killer", [1,1,2,1], stem("A dice is biased. The probability of rolling a 6 is 0.25. The other five numbers are equally likely."),
   part("a", "The dice is rolled 80 times. Estimate the number of sixes.", 1, sp=0), part("b", "Work out the probability of not rolling a 6.", 1, sp=0),
   part("c", "Work out the probability of rolling a 1.", 2), part("d", "Estimate the number of 1s in 80 rolls.", 1, sp=0)),
 Q("Killer", [1,3,1], stem("Two students test the same coin. Kit gets 40 heads in 100 flips. Rae gets 290 heads in 500 flips."),
   part("a", "Whose results are more reliable? Give a reason.", 1, ans="", lines=1), part("b", "Combine their results to estimate the probability of heads.", 3),
   part("c", "Use your answer to (b) to estimate the number of heads in 1200 flips.", 1, sp=0)),
 Q("Killer", [3,2], stem("A four-sided spinner has sections A, B, C and D. The table shows some probabilities."),
   T(["Section", "A", "B", "C", "D"], ["Probability", "0.2", "0.35", "x", "2x"]), part("a", "Work out the value of x.", 3, ans="x ="),
   part("b", "The spinner is spun 300 times. Estimate the number of times it lands on D.", 2)),
]
MS = [
 (1,"(a)","0.36 (" + fr("18","50") + ")","1",""), (1,"(b)","0.1","1",""), (1,"(c)","Red","1",""), (1,"(d)","48","1",""),
 (2,"(a)","9","1",""), (2,"(b)","0.85","1",""), (2,"(c)","51","1",""), (2,"(d)","9","1",""),
 (3,"(a)","0.46","1",""), (3,"(b)","230","1",""), (3,"(c)","Probably fair: 0.46 is close to 0.5","1",""),
 (4,"(a)","Yes: 131 is much more than the 100 expected","2","B1 yes. B1 comparison with 100 (or 0.655 vs 0.5)."), (4,"(b)","0.345","1",""), (4,"(c)","100","1",""),
 (5,"(a)","No: 12 rolls are too few to tell","2","B1 no. B1 reason (small sample; expect 2 but variation is large)."), (5,"(b)","Roll it many more times","1",""),
 (6,"(a)","Ali: he did more trials","1",""), (6,"(b)","0.25","2","M1 (12 + 100) ÷ 440. A1 0.25 (0.2545…)."),
 (7,"(a)","13","3","M1 " + fr("32","50") + " = 0.64. M1 0.64 × 20 = 12.8. A1 13."), (7,"(b)","No: it is only an estimate from 50 trials","1",""),
 (8,"(a)","20","1",""), (8,"(b)","0.75","1",""), (8,"(c)","0.15","2","M1 0.75 ÷ 5. A1 cao."), (8,"(d)","12","1",""),
 (9,"(a)","Rae: more flips","1",""), (9,"(b)","0.55","3","M1 40 + 290 = 330. M1 100 + 500 = 600. A1 " + fr("330","600") + " = 0.55."), (9,"(c)","660","1",""),
 (10,"(a)","x = 0.15","3","M1 0.2 + 0.35 + x + 2x = 1. M1 3x = 0.45. A1 cao."), (10,"(b)","90","2","M1 0.3 × 300. A1 cao."),
]
check(Q, MS)
