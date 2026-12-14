from gq import *
import math
from fractions import Fraction as F
from sympy import symbols, expand, solve
META = {"tier": "Higher", "medal": "Gold", "bands": [
  (67, 80, "Gold complete.", "Move on to Platinum."),
  (60, 66, "Nearly there.", "Use the topic column in the mark scheme to find the topics where you dropped marks. Fix those, then retake the test."),
  (0, 59, "Not yet.", "Go back to the Gold sections of the worksheets named in the topic column, then retake the test.")]}
x, y = symbols("x y")
assert (2*x**3)**2 == 4*x**6 and (2+F(2,3))*(1+F(1,2)) == 4 and F(3,4)-F(2,5) == F(7,20) and 0.35*260 == 91
assert expand((x+4)*(x-6)) == x**2-2*x-24 and solve(7*x-3-4*x-15) == [6] and solve((x+3)/4-5) == [17]
assert (3*3, 4*3, 5*2) == (9, 12, 10) and (14-2)/(3+1) == 3 and 2-3*-1 == 5
assert 2**3*3**2*5 == 360 and math.gcd(360, 84) == 12 and abs(4e6*5e-2 - 2e5) < 1e-6 and 50*3/0.2 == 750
P = {2,3,5,7,11,13}; O = set(range(1,16,2)); assert P - O == {2} and F(len(P | O), 15) == F(3,5)
assert solve(5-2*x-11, x) == [-3] and sorted(solve(x**2-5*x-14)) == [-2, 7] and 180-360/10 == 144
assert (282-240)/240*100 == 17.5 and round(4000*1.028**5, 2) == 4592.25 and round(392/1.12, 2) == 350
assert math.hypot(7.2, 9.6) == 12 and round(math.degrees(math.asin(6.5/11)), 1) == 36.2 and round(8.4*math.tan(math.radians(52)), 1) == 10.8
assert round(210/(2+20/60), 9) == 90 and 350*8.9 == 3115 and 3.6*10000 == 36000 and 15*3.6 == 54
assert (5*5+15*12+30*8)/25 == 17.8 and F(3,8)**2 == F(9,64)
assert round(16*math.pi*9, 1) == 452.4 and round(36*math.pi, 1) == 113.1 and round(64*math.pi*135/360, 1) == 75.4 and round(16*math.pi*135/360, 1) == 18.8
assert solve([3*x+2*y-16, 5*x-2*y-8], [x, y]) == {x: 3, y: F(7,2)} and 18/4*10 == 45
A = [
 G("indices", [1,2], stem("Simplify"), part("a", "a⁴ × a⁵", 1, sp=0), part("b", "(2x³)²", 2)),
 G("fractions", [2,2], stem("Work out. Give each answer in its simplest form."), part("a", "2" + fr(2, 3) + " × 1" + fr(1, 2), 2), part("b", fr(3, 4) + " − " + fr(2, 5), 2)),
 G("percentages", [2], whole("Work out 35% of 260", 2, sp=1)),
 G("h-expand", [2], whole("Expand and simplify (x + 4)(x − 6)", 2, sp=1)),
 G("equations", [2,2], stem("Solve"), part("a", "7x − 3 = 4x + 15", 2, ans="x ="), part("b", fr("x + 3", 4) + " = 5", 2, ans="x =")),
 G("h-ratiocombine", [2], whole("a : b = 3 : 4 and b : c = 6 : 5. Write a : b : c in its simplest form.", 2, sp=2)),
 G("h-lines", [3], whole("A straight line passes through (−1, 2) and (3, 14). Work out the equation of the line.", 3, sp=2)),
 G("h-primes", [2,1], part("a", "Write 360 as a product of its prime factors. Give your answer in index form.", 2), part("b", "84 = 2² × 3 × 7. Work out the highest common factor of 360 and 84", 1, sp=0)),
 G("h-stdform", [2], whole("Work out (4 × 10<sup>6</sup>) × (5 × 10<sup>−2</sup>). Give your answer in standard form.", 2, sp=1)),
 G("h-estim", [3], whole("Work out an estimate for " + fr("49.7 × 3.08", "0.198"), 3, sp=2)),
 G("h-venn", [1,2], stem("ξ = {integers from 1 to 15} &nbsp;&nbsp; A = {prime numbers} &nbsp;&nbsp; B = {odd numbers}"), part("a", "List the members of A ∩ B′.", 1, sp=0),
   part("b", "A number is chosen at random from ξ. Work out P(A ∪ B).", 2)),
 G("h-inequalities", [2], whole("Solve 5 − 2x ≥ 11", 2, sp=1)),
 G("h-solvequad", [3], whole("Solve x² − 5x − 14 = 0", 3, ans="x =", sp=2)),
 G("polygons", [2], whole("Work out the size of each interior angle of a regular decagon (10 sides).", 2, ans="Answer ________ °", sp=1)),
 G("h-exacttrig", [1,1], stem("Write down the exact value of"), part("a", "sin 30°", 1, sp=0), part("b", "tan 45°", 1, sp=0)),
]
B = [
 G("pctchange", [2], whole("The price of a ticket rises from £240 to £282. Work out the percentage increase.", 2, ans="Answer ________ %", sp=1)),
 G("h-units", [2], whole("Change 15 m/s into km/h.", 2, ans="Answer ________ km/h", sp=1)),
 G("h-pythag", [2], whole("A right-angled triangle has shorter sides of 7.2 cm and 9.6 cm. Work out the length of the hypotenuse.", 2, ans="Answer ________ cm", sp=1)),
 G("h-measures", [2,2], part("a", "A train travels 210 km in 2 hours 20 minutes. Work out its average speed.", 2, ans="Answer ________ km/h"),
   part("b", "A metal has a density of 8.9 g/cm³. Work out the mass of 350 cm³ of the metal. Give your answer in kilograms.", 2, ans="Answer ________ kg")),
 G("h-proportion", [2], whole("y is directly proportional to x. When x = 4, y = 18. Work out the value of y when x = 10", 2, ans="y =", sp=1)),
 G("h-compound", [3], whole("£4000 is invested at 2.8% per year compound interest. Work out its value after 5 years.", 3, ans="Answer £", sp=2)),
 G("reverse", [3], whole("After a 12% increase, the price of a bike is £392. Work out the price before the increase.", 3, ans="Answer £", sp=2)),
 G("h-trig", [2,2], stem("Give each answer to 1 decimal place."), part("a", "In a right-angled triangle, the side opposite angle θ is 6.5 cm and the hypotenuse is 11 cm. Work out θ.", 2, ans="θ = ________ °"),
   part("b", "In another right-angled triangle, the side adjacent to an angle of 52° is 8.4 cm. Work out the length of the side opposite the 52° angle.", 2, ans="Answer ________ cm")),
 G("h-bounds", [2], whole("The length of a rod is 6.4 m, correct to 1 decimal place. Write down the error interval for the length, l m.", 2, ans="Answer ______ ≤ l &lt; ______", sp=1)),
 G("h-averages", [3], stem("The table shows the times taken by 25 people to finish a puzzle."), T(("Time, t (min)", "Frequency"), ("0 &lt; t ≤ 10", "5"), ("10 &lt; t ≤ 20", "12"), ("20 &lt; t ≤ 40", "8"), w=[160, 100], hc=False),
   whole("Work out an estimate of the mean time.", 3, ans="Answer ________ minutes", sp=2)),
 G("h-volume", [2,2], stem("Give each answer to 1 decimal place."), part("a", "Work out the volume of a cylinder with radius 4 cm and height 9 cm.", 2, ans="Answer ________ cm³"),
   part("b", "Work out the surface area of a sphere with radius 3 cm.", 2, ans="Answer ________ cm²")),
 G("h-circlearea", [2,1], stem("A sector of a circle has radius 8 cm and angle 135°. Give each answer to 1 decimal place."), part("a", "Work out the area of the sector.", 2, ans="Answer ________ cm²"),
   part("b", "Work out the length of the arc.", 1, ans="Answer ________ cm", sp=0)),
 G("h-trees", [2], whole("A bag contains 3 red and 5 blue counters. A counter is taken at random and replaced. A second counter is then taken. Work out the probability that both counters are red.", 2, sp=2)),
 G("h-simul", [3], stem("Solve the simultaneous equations"), '<p style="margin-left:28px">3x + 2y = 16<br>5x − 2y = 8</p>', whole("", 3, ans="x = ______ , y =", sp=2)),
 G("h-relfreq", [1], whole("The probability that a spinner lands on red is 0.2. It is spun 350 times. How many times would you expect it to land on red?", 1, sp=0)),
]
MS = [
 (1,"(a)","a⁹","1",""), (1,"(b)","4x⁶","2","B1 4. B1 x⁶."),
 (2,"(a)","4","2","M1 8/3 × 3/2. A1 cao."), (2,"(b)",fr(7,20),"2","M1 15/20 − 8/20. A1 cao."),
 (3,"","91","2","M1 a correct build-up, eg 10% = 26, 5% = 13. A1 cao."),
 (4,"","x² − 2x − 24","2","M1 four terms with three correct. A1 cao."),
 (5,"(a)","6","2","M1 3x = 18. A1 cao."), (5,"(b)","17","2","M1 x + 3 = 20. A1 cao."),
 (6,"","9 : 12 : 10","2","M1 b made equal (12). A1 cao."),
 (7,"","y = 3x + 5","3","M1 gradient 12 ÷ 4. A1 3. A1 cao."),
 (8,"(a)","2³ × 3² × 5","2","M1 a correct factor tree or division with at most one error. A1 cao."), (8,"(b)","12","1",""),
 (9,"","2 × 10<sup>5</sup>","2","M1 20 × 10⁴. A1 cao."),
 (10,"","750","3","M1 50. M1 3 and 0.2. A1 750 from correct roundings."),
 (11,"(a)","{2}","1",""), (11,"(b)",fr(9,15)+" = "+fr(3,5),"2","M1 9 numbers in A ∪ B. A1 oe."),
 (12,"","x ≤ −3","2","M1 −2x ≥ 6. A1 cao (inequality sign reversed)."),
 (13,"","7, −2","3","M1 (x − 7)(x + 2). A1 one root. A1 both."),
 (14,"","144°","2","M1 exterior angle 360 ÷ 10 = 36, or (10 − 2) × 180 ÷ 10. A1 cao."),
 (15,"(a)",fr(1,2),"1",""), (15,"(b)","1","1",""),
 (16,"","17.5%","2","M1 42 ÷ 240 × 100. A1 cao."),
 (17,"","54","2","M1 15 × 3600 ÷ 1000. A1 cao."),
 (18,"","12","2","M1 √(7.2² + 9.6²). A1 cao."),
 (19,"(a)","90","2","M1 210 ÷ 2⅓. A1 cao."), (19,"(b)","3.115","2","M1 8.9 × 350 (= 3115 g). A1 cao."),
 (20,"","45","2","M1 y = 4.5x. A1 cao."),
 (21,"","£4592.25","3","M1 1.028. M1 4000 × 1.028⁵. A1 cao."),
 (22,"","£350","3","M1 £392 = 112%. M1 392 ÷ 1.12. A1 cao."),
 (23,"(a)","36.2°","2","M1 sin<sup>−1</sup>(6.5/11). A1 36.2 (36.22…)."), (23,"(b)","10.8","2","M1 8.4 × tan 52. A1 10.8 (10.75…)."),
 (24,"","6.35 ≤ l &lt; 6.45","2","B1 B1."),
 (25,"","17.8","3","M1 midpoints 5, 15, 30. M1 (25 + 180 + 240) ÷ 25. A1 cao."),
 (26,"(a)","452.4","2","M1 π × 4² × 9. A1 452.4 (452.38…)."), (26,"(b)","113.1","2","M1 4 × π × 3². A1 113.1 (113.09…)."),
 (27,"(a)","75.4","2","M1 135/360 × π × 8². A1 75.4 (75.39…)."), (27,"(b)","18.8","1",""),
 (28,"",fr(9,64),"2","M1 3/8 × 3/8. A1 cao."),
 (29,"","x = 3, y = 3.5","3","M1 adding to eliminate y (8x = 24). A1 x = 3. A1 y = 3.5."),
 (30,"","70","1",""),
]
chk(A, B, MS)
