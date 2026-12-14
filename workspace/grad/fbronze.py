from gq import *
from fractions import Fraction as F
from statistics import mean, median
META = {"tier": "Foundation", "medal": "Bronze", "bands": [
  (67, 80, "Bronze complete.", "Move on to Silver."),
  (60, 66, "Nearly there.", "Use the topic column in the mark scheme to find the topics where you dropped marks. Fix those, then retake the test."),
  (0, 59, "Not yet.", "Go back to the Bronze sections of the worksheets named in the topic column, then retake the test.")]}
assert F("0.3") == F(3,10) and (6-9, -4*5, -12/-3) == (-3, -20, 4) and 34*23 == 782 and 952 == 7*136
assert 3+4*5 == 23 and (8-2)**2/4 == 9 and F(3,4)*60 == 45 and F(12,18) == F(2,3) and (35*2/7, 35*5/7) == (10, 25)
assert 4-9 == -5 and (23-3)/4 == 5 and 3*4+2*-1 == 10 and F(4,10) == F(2,5) and round(1-0.35, 2) == 0.65
assert 0.1*340 == 34 and round(0.35*60, 6) == 21 and (40-4) % 3 == 0 and 400*20/4 == 2000 and F(2,5)+F(1,3) == F(11,15)
assert round(3*2.85+2*3.40, 2) == 15.35 and round(20-15.35, 2) == 4.65 and round(4.2**2, 2) == 17.64 and 2.5**3 == 15.625
assert (16*60+15) - (14*60+48) == 87 and mean([12,15,9,15,19]) == 14 and median([12,15,9,15,19]) == 15
assert 7.5*4 == 30 and 9*6/2 == 27 and 450/6*10 == 750 and round(250*1.16, 2) == 290 and 180-73 == 107 and 180-48-75 == 57
assert round(64*1.15, 2) == 73.6 and 26/4 == 6.5 and round(2*3.14159265*4, 1) == 25.1
assert [d for d in range(1, 29) if 28 % d == 0] == [1, 2, 4, 7, 14, 28] and (395-80)/45 == 7 and 6*25000/100000 == 1.5 and 15/60*360 == 90
A = [
 G("f-fdp", [1,1], part("a", "Write 0.3 as a fraction.", 1, sp=0), part("b", "Write " + fr(3, 4) + " as a percentage.", 1, ans="Answer ________ %", sp=0)),
 G("f-negatives", [1,1,1], stem("Work out"), part("a", "6 − 9", 1, sp=0), part("b", "−4 × 5", 1, sp=0), part("c", "−12 ÷ −3", 1, sp=0)),
 G("f-notation", [1,1], stem("Simplify"), part("a", "3a + 5a − 2a", 1, sp=0), part("b", "4 × p × q", 1, sp=0)),
 G("f-place", [1,1], part("a", "Write down the value of the 6 in 4.062", 1, sp=0), part("b", "Write these numbers in order of size. Start with the smallest.<br>0.5 &nbsp;&nbsp; 0.45 &nbsp;&nbsp; 0.405 &nbsp;&nbsp; 0.054", 1, sp=0)),
 G("f-written", [2,2], stem("Work out"), part("a", "34 × 23", 2, sp=2), part("b", "952 ÷ 7", 2, sp=2)),
 G("f-bidmas", [1,2], stem("Work out"), part("a", "3 + 4 × 5", 1, sp=0), part("b", "(8 − 2)² ÷ 4", 2)),
 G("f-fracamt", [1,1], part("a", "Work out " + fr(3, 4) + " of 60", 1, sp=0), part("b", "Write " + fr(12, 18) + " in its simplest form.", 1, sp=0)),
 G("f-ratioshare", [1,2], part("a", "Write 18 : 24 in its simplest form.", 1, sp=0), part("b", "Share £35 in the ratio 2 : 5", 2, ans="Answer £______ and £")),
 G("f-solve", [1,2], stem("Solve"), part("a", "x + 9 = 4", 1, ans="x =", sp=0), part("b", "4x + 3 = 23", 2, ans="x =")),
 G("f-subst", [2], whole("T = 3a + 2b. Work out the value of T when a = 4 and b = −1", 2, ans="T =", sp=1)),
 G("f-prob", [1,1,1], stem("A bag contains 4 red counters and 6 blue counters. A counter is taken at random."), part("a", "Work out the probability that it is red.", 1, sp=0),
   part("b", "Write down the probability that it is green.", 1, sp=0), part("c", "The probability that a spinner lands on 3 is 0.35. Work out the probability that it does not land on 3.", 1, sp=0)),
 G("f-pctamt", [1,2], part("a", "Work out 10% of 340", 1, sp=0), part("b", "Work out 35% of 60", 2)),
 G("f-sequences", [1,2], stem("Here are the first four terms of a sequence: &nbsp; 4, &nbsp;7, &nbsp;10, &nbsp;13, …"), part("a", "Write down the next term.", 1, sp=0),
   part("b", "Is 40 a term in this sequence? Show how you decide.", 2, ans="", sp=1)),
 G("f-rounding", [3], whole("By rounding each number to 1 significant figure, work out an estimate for " + fr("398 × 21", "4.1"), 3, sp=2)),
 G("f-fracarith", [2], whole("Work out " + fr(2, 5) + " + " + fr(1, 3) + ". Give your answer as a fraction.", 2, sp=2)),
]
B = [
 G("f-money", [2,1], stem("Kai buys 3 coffees at £2.85 each and 2 cakes at £3.40 each."), part("a", "Work out the total cost.", 2, ans="Answer £"), part("b", "He pays with a £20 note. How much change should he get?", 1, ans="Answer £", sp=0)),
 G("f-units", [1,1], part("a", "Change 2.4 km into metres.", 1, ans="Answer ________ m", sp=0), part("b", "Change 3500 g into kilograms.", 1, ans="Answer ________ kg", sp=0)),
 G("f-powers", [1,1,1], stem("Work out"), part("a", "4.2²", 1, sp=0), part("b", rt(196), 1, sp=0), part("c", "2.5³", 1, sp=0)),
 G("f-time", [2], whole("A bus leaves at 14:48 and arrives at 16:15. How long is the journey? Give your answer in hours and minutes.", 2, ans="Answer ______ h ______ min", sp=1)),
 G("f-averages", [2,1,1], stem("Here are five numbers: &nbsp; 12 &nbsp; 15 &nbsp; 9 &nbsp; 15 &nbsp; 19"), part("a", "Work out the mean.", 2), part("b", "Work out the median.", 1, sp=0), part("c", "Work out the range.", 1, sp=0)),
 G("f-area", [1,2], part("a", "Work out the area of a rectangle 7.5 cm long and 4 cm wide.", 1, ans="Answer ________ cm²", sp=0), part("b", "Work out the area of a triangle with base 9 cm and perpendicular height 6 cm.", 2, ans="Answer ________ cm²")),
 G("f-shapes", [1,1], part("a", "Write down the name of a quadrilateral with exactly one pair of parallel sides.", 1, sp=0), part("b", "How many lines of symmetry does a regular hexagon have?", 1, sp=0)),
 G("f-proportion", [2,1], part("a", "A recipe for 6 people uses 450 g of flour. How much flour is needed for 10 people?", 2, ans="Answer ________ g"), part("b", "£1 = €1.16. Change £250 into euros.", 1, ans="Answer €", sp=0)),
 G("f-angles", [1,1,1], part("a", "Two angles lie on a straight line. One of them is 73°. Work out the other.", 1, ans="Answer ________ °", sp=0), part("b", "Two angles in a triangle are 48° and 75°. Work out the third angle.", 1, ans="Answer ________ °", sp=0),
   part("c", "What type of angle is 135°?", 1, sp=0)),
 G("f-pctchange", [2], whole("Increase £64 by 15%", 2, ans="Answer £", sp=1)),
 G("f-perim", [1,2], part("a", "A square has a perimeter of 26 cm. Work out the length of one side.", 1, ans="Answer ________ cm", sp=0), part("b", "Work out the circumference of a circle with radius 4 cm. Give your answer to 1 decimal place.", 2, ans="Answer ________ cm")),
 G("f-factors", [2,1], part("a", "Write down all the factors of 28", 2), part("b", "Write down the two prime numbers between 30 and 40", 1, sp=0)),
 G("f-forming", [1,2], stem("Pens cost 45p each. A ruler costs 80p. Jo buys x pens and one ruler."), part("a", "Write an expression for the total cost in pence.", 1, sp=0), part("b", "Jo pays £3.95. How many pens does she buy?", 2)),
 G("f-scale", [2], whole("A map has a scale of 1 : 25 000. Two towns are 6 cm apart on the map. How far apart are they in real life? Give your answer in kilometres.", 2, ans="Answer ________ km", sp=1)),
 G("f-charts", [2], whole("60 students were asked how they get to school. 15 of them walk. The results are shown in a pie chart. Work out the angle for 'walk'.", 2, ans="Answer ________ °", sp=1)),
]
MS = [
 (1,"(a)",fr(3,10),"1",""), (1,"(b)","75%","1",""),
 (2,"(a)","−3","1",""), (2,"(b)","−20","1",""), (2,"(c)","4","1",""),
 (3,"(a)","6a","1",""), (3,"(b)","4pq","1",""),
 (4,"(a)","6 hundredths (0.06)","1",""), (4,"(b)","0.054, 0.405, 0.45, 0.5","1",""),
 (5,"(a)","782","2","M1 a complete method with at most one error. A1 cao."), (5,"(b)","136","2","M1 a complete method. A1 cao."),
 (6,"(a)","23","1",""), (6,"(b)","9","2","M1 6² = 36. A1 cao."),
 (7,"(a)","45","1",""), (7,"(b)",fr(2,3),"1",""),
 (8,"(a)","3 : 4","1",""), (8,"(b)","£10 and £25","2","M1 35 ÷ 7 = 5. A1 both."),
 (9,"(a)","−5","1",""), (9,"(b)","5","2","M1 4x = 20. A1 cao."),
 (10,"","10","2","M1 12 + (−2). A1 cao."),
 (11,"(a)",fr(4,10)+" = "+fr(2,5),"1",""), (11,"(b)","0","1",""), (11,"(c)","0.65","1",""),
 (12,"(a)","34","1",""), (12,"(b)","21","2","M1 a correct build-up, eg 30% = 18, 5% = 3. A1 cao."),
 (13,"(a)","16","1",""), (13,"(b)","Yes: 4 + 3 × 12 = 40 (or continuing the sequence to 40)","2","M1 (40 − 4) ÷ 3 = 12, or listing terms. A1 yes with working."),
 (14,"","2000","3","B1 400. B1 20 and 4. B1 2000."),
 (15,"",fr(11,15),"2","M1 a common denominator, eg 6/15 + 5/15. A1 cao."),
 (16,"(a)","£15.35","2","M1 3 × 2.85 + 2 × 3.40. A1 cao."), (16,"(b)","£4.65","1","Ft 20 − their (a)."),
 (17,"(a)","2400","1",""), (17,"(b)","3.5","1",""),
 (18,"(a)","17.64","1",""), (18,"(b)","14","1",""), (18,"(c)","15.625","1",""),
 (19,"","1 h 27 min","2","M1 a correct method, eg counting on 12 min to 15:00. A1 cao."),
 (20,"(a)","14","2","M1 70 ÷ 5. A1 cao."), (20,"(b)","15","1",""), (20,"(c)","10","1",""),
 (21,"(a)","30","1",""), (21,"(b)","27","2","M1 ½ × 9 × 6. A1 cao."),
 (22,"(a)","Trapezium","1",""), (22,"(b)","6","1",""),
 (23,"(a)","750","2","M1 450 ÷ 6 = 75 per person. A1 cao."), (23,"(b)","€290","1",""),
 (24,"(a)","107°","1",""), (24,"(b)","57°","1",""), (24,"(c)","Obtuse","1",""),
 (25,"","£73.60","2","M1 64 × 1.15 or 15% = 9.60. A1 cao."),
 (26,"(a)","6.5","1",""), (26,"(b)","25.1","2","M1 2 × π × 4. A1 25.1 (25.13…)."),
 (27,"(a)","1, 2, 4, 7, 14, 28","2","B1 five correct with no extras."), (27,"(b)","31 and 37","1",""),
 (28,"(a)","45x + 80","1",""), (28,"(b)","7","2","M1 (395 − 80) ÷ 45. A1 cao."),
 (29,"","1.5 km","2","M1 6 × 25 000 = 150 000 cm. A1 cao."),
 (30,"","90°","2","M1 15/60 × 360. A1 cao."),
]
chk(A, B, MS)
