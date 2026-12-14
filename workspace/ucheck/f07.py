from qh import *
from fractions import Fraction as F
META = {"tier": "Foundation", "num": 7, "name": "Probability", "calc": False}
assert F(3,10) and F(5,10) == F(1,2) and round(1-0.35, 2) == 0.65 and round(1-0.2-0.35-0.15, 2) == 0.3 and round(0.2+0.35, 2) == 0.55
assert round((1-0.1-0.3)/3, 2) == 0.2 and round(2*0.2, 2) == 0.4
assert 0.2*150 == 30 and 60/6 == 10 and 90/2 == 45
pairs = [(a, b) for a in (1, 2, 3) for b in (1, 2)]; assert F(sum(a+b == 4 for a, b in pairs), 6) == F(1, 3)
assert 20*3/5 == 12 and F(12, 20) == F(3, 5) and F(8+4, 24) == F(1, 2) and F(12+4, 20+4) == F(2, 3)
assert (22-12, 50-22, 28-14, 12+14, 10+14) == (10, 28, 14, 26, 24) and F(14, 50) == F(7, 25)
assert round(0.3+0.45, 2) == 0.75 and round(1-0.75, 2) == 0.25 and F(1,2)*F(1,6) == F(1,12)
assert 200*0.15 == 30 and 200*0.20 == 40 and 30 - 40 == -10 and round(1-0.15, 2) == 0.85
Q = [
 Q("Good", [1,1,1], stem("A bag has 3 red, 5 blue and 2 green counters. A counter is taken at random."), part("a", "Work out P(red).", 1, sp=0), part("b", "Work out P(not blue).", 1, sp=0), part("c", "Work out P(yellow).", 1, sp=0)),
 Q("Good", [1,1,1], stem("Choose the word from the list that best describes each event.", "<b>impossible &nbsp;&nbsp; unlikely &nbsp;&nbsp; evens &nbsp;&nbsp; likely &nbsp;&nbsp; certain</b>"),
   part("a", "Rolling a 7 on an ordinary six-sided dice.", 1, sp=0), part("b", "Getting a head when you flip a fair coin.", 1, sp=0), part("c", "The day after Monday being Tuesday.", 1, sp=0)),
 Q("Good", [1,2,1], part("a", "The probability that Ali wins a game is 0.35. Work out the probability that Ali does not win.", 1, sp=0),
   stem("A spinner can land on red, blue, green or yellow."), T(("Colour", "Red", "Blue", "Green", "Yellow"), ("Probability", "0.2", "0.35", "", "0.15"), w=[110, 70, 70, 70, 70]),
   part("b", "Work out the probability that it lands on green.", 2), part("c", "Work out the probability that it lands on red or blue.", 1, sp=0)),
 Q("Great", [3], stem("A four-sided spinner is numbered 1 to 4. The table shows some of the probabilities."), T(("Number", "1", "2", "3", "4"), ("Probability", "0.1", "0.3", "x", "2x"), w=[110, 70, 70, 70, 70]),
   whole("Work out the probability that the spinner lands on 4.", 3, sp=2)),
 Q("Great", [2,1,1], part("a", "The probability that a spinner lands on red is 0.2. It is spun 150 times. How many times would you expect it to land on red?", 2),
   part("b", "A fair dice is rolled 60 times. How many sixes would you expect?", 1, sp=0), part("c", "A fair coin is flipped 90 times. How many heads would you expect?", 1, sp=0)),
 Q("Great", [2,2], stem("Spinner A is numbered 1, 2, 3. Spinner B is numbered 1, 2. Both are spun and the two numbers are added."),
   part("a", "Complete the table of possible totals.", 2, ans="", sp=0), T(("+", "1", "2", "3"), ("1", "", "", ""), ("2", "", "", ""), w=[60, 60, 60, 60]),
   part("b", "Work out the probability that the total is 4", 2)),
 Q("Killer", [2,2,2], stem("A bag contains 20 counters. Each counter is red or blue. The ratio of red to blue is 2 : 3"), part("a", "A counter is taken at random. Work out the probability that it is blue.", 2),
   part("b", "4 red counters are added to the bag. Work out the new probability of taking a red counter.", 2), part("c", "Instead, how many blue counters would need to be added to the original bag to make P(blue) = " + fr(2, 3) + "?", 2, sp=1)),
 Q("Killer", [3,1], stem("50 students were asked if they like maths."), part("a", "Complete the two-way table.", 3, ans="", sp=0),
   T(("", "Like maths", "Don't like maths", "Total"), ("Boys", "12", "", "22"), ("Girls", "14", "", ""), ("Total", "", "", "50"), w=[80, 110, 130, 80]),
   part("b", "A student is chosen at random. Work out the probability that the student is a girl who likes maths.", 1, sp=0)),
 Q("Killer", [1,1,2], stem("A and B are two events that cannot happen at the same time. P(A) = 0.3 and P(B) = 0.45"),
   part("a", "Work out P(A or B).", 1, sp=0), part("b", "Work out the probability that neither A nor B happens.", 1, sp=0),
   part("c", "A fair coin is flipped and a fair dice is rolled. Work out the probability of getting a head and a 6", 2)),
 Q("Killer", [4,1], stem("A game costs 20p a go. The probability of winning is 0.15. Each win pays £1.", "Ali plays the game 200 times."), part("a", "Work out how much money Ali would expect to win or lose overall.", 4, sp=3),
   part("b", "Write down the probability of not winning a game.", 1, sp=0)),
]
MS = [
 (1,"(a)",fr(3,10),"1",""), (1,"(b)",fr(5,10)+" = "+fr(1,2),"1",""), (1,"(c)","0","1",""),
 (2,"(a)","impossible","1",""), (2,"(b)","evens","1",""), (2,"(c)","certain","1",""),
 (3,"(a)","0.65","1",""), (3,"(b)","0.3","2","M1 1 − (0.2 + 0.35 + 0.15). A1 cao."), (3,"(c)","0.55","1",""),
 (4,"","0.4","3","M1 0.1 + 0.3 + 3x = 1. M1 x = 0.2. A1 0.4."),
 (5,"(a)","30","2","M1 0.2 × 150. A1 cao."), (5,"(b)","10","1",""), (5,"(c)","45","1",""),
 (6,"(a)","Row 1: 2, 3, 4. Row 2: 3, 4, 5","2","B1 four or five correct."), (6,"(b)",fr(2,6)+" = "+fr(1,3),"2","M1 denominator 6 or 2 favourable. A1 oe."),
 (7,"(a)",fr(12,20)+" = "+fr(3,5),"2","M1 8 red and 12 blue. A1 oe."), (7,"(b)",fr(12,24)+" = "+fr(1,2),"2","M1 12 red out of 24. A1 oe."), (7,"(c)","4","2","M1 (12 + b)/(20 + b) = 2/3, or trying a value of b. A1 cao."),
 (8,"(a)","Boys: 10 don't like. Girls: 14 don't like, total 28. Totals: 26 like, 24 don't like","3","B3 all correct. B2 four correct. B1 two correct."), (8,"(b)",fr(14,50)+" = "+fr(7,25),"1",""),
 (9,"(a)","0.75","1",""), (9,"(b)","0.25","1",""), (9,"(c)",fr(1,12),"2","M1 ½ × ⅙ or a sample space with 12 outcomes. A1 cao."),
 (10,"(a)","Loses £10","4","M1 200 × 0.15 = 30 wins. M1 winnings £30. M1 cost 200 × 20p = £40. A1 loses £10."), (10,"(b)","0.85","1",""),
]
check(Q, MS)
