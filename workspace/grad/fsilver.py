from gq import *
from fractions import Fraction as F
from sympy import symbols, expand, solve, factor
import math
META = {"tier": "Foundation", "medal": "Silver", "bands": [
  (67, 80, "Silver complete.", "Move on to Gold."),
  (60, 66, "Nearly there.", "Use the topic column in the mark scheme to find the topics where you dropped marks. Fix those, then retake the test."),
  (0, 59, "Not yet.", "Go back to the Silver sections of the worksheets named in the topic column, then retake the test.")]}
x, v, u, t = symbols("x v u t")
assert expand(4*(2*x-3)) == 8*x-12 and expand(3*(x+2)+2*(x-5)) == 5*x-4 and expand(3*(2*x+5)) == 6*x+15
assert solve(3*x-4-11) == [5] and [n for n in range(-5, 6) if -2 <= n < 3] == [-2, -1, 0, 1, 2]
assert math.gcd(18, 24) == 6 and math.lcm(18, 24) == 72 and 2**2*3*7 == 84
assert F(7,3)*F(3,4) == F(7,4) and F(5,6)/F(2,3) == F(5,4)
assert solve(5*(x-2)-3*x-4) == [7] and solve(v-u-5*t, t) == [(v-u)/5]
assert [4*n+1 for n in (1,2,3,4)] == [5, 9, 13, 17] and (100-1)/4 == 24.75
assert 360/5 == 72 and solve(x+2*x+3*x+90-360) == [45]
Aset = {2,4,6,8,10,12}; Bset = {3,6,9,12}; assert Aset & Bset == {6, 12} and F(len(Aset | Bset), 12) == F(2,3)
assert abs((1-0.4)/3 - 0.2) < 1e-12 and expand(3*(x+4)-2*(x+1)) == x+10
assert 24/2*8 == 96
assert (80-68)/80 == 0.15 and 0.045*3200 == 144 and round(3.5+1.8*12, 2) == 25.1 and (21.5-3.5)/1.8 == 10
assert 46/200 == 0.23 and 0.23*500 == 115 and (0*6+1*9+2*4+3*1)/20 == 1
assert (7.2+4.8)/2*5 == 30 and round(math.pi*36, 1) == 113.1 and 240/48 == 5 and round(math.pi*9*10, 1) == 282.7
assert 8*15/12 == 10 and round(2.40/7.5, 4) == 0.32 and round(3.70/12, 4) == 0.3083
assert (3**2+2*4*5)**.5 == 7 and solve(2*(x+5)+2*x-38) == [7] and 12*7 == 84 and 3.5*100000/50000 == 7
assert F(20, 20+30) == F(2,5) and round(80*1.2*0.8, 2) == 76.8
A = [
 G("f-indices", [1,1,1], stem("Simplify"), part("a", "a⁵ × a³", 1, sp=0), part("b", "x⁹ ÷ x³", 1, sp=0), part("c", "(y²)⁴", 1, sp=0)),
 G("f-expand", [1,2,1], part("a", "Expand 4(2x − 3)", 1, sp=0), part("b", "Expand and simplify 3(x + 2) + 2(x − 5)", 2), part("c", "Factorise fully 6x + 15", 1, sp=0)),
 G("f-ineq", [2,1], part("a", "Solve 3x − 4 &lt; 11", 2), part("b", "n is an integer and −2 ≤ n &lt; 3. List all the possible values of n.", 1, sp=0)),
 G("f-factors", [2,2], part("a", "Work out the highest common factor and the lowest common multiple of 18 and 24", 2, ans="HCF ________ &nbsp; LCM"), part("b", "Write 84 as a product of its prime factors.", 2)),
 G("f-fracarith", [2,2], stem("Work out. Give each answer in its simplest form."), part("a", "2" + fr(1, 3) + " × " + fr(3, 4), 2), part("b", fr(5, 6) + " ÷ " + fr(2, 3), 2)),
 G("f-solve", [3], whole("Solve 5(x − 2) = 3x + 4", 3, ans="x =", sp=3)),
 G("f-rearr", [2], whole("Make t the subject of v = u + 5t", 2, ans="t =", sp=2)),
 G("f-sequences", [2,1], stem("Here are the first four terms of a sequence: &nbsp; 5, &nbsp;9, &nbsp;13, &nbsp;17, …"), part("a", "Work out an expression for the nth term.", 2), part("b", "Is 100 a term in the sequence? Give a reason.", 1, ans="", lines=1)),
 G("f-angles", [1,2], part("a", "Work out the size of the exterior angle of a regular pentagon.", 1, ans="Answer ________ °", sp=0),
   part("b", "The angles in a quadrilateral are x°, 2x°, 3x° and 90°. Work out the value of x.", 2, ans="x =")),
 G("f-venn", [1,2], stem("ξ = {integers from 1 to 12} &nbsp;&nbsp; A = {even numbers} &nbsp;&nbsp; B = {multiples of 3}"), part("a", "List the members of A ∩ B.", 1, sp=0),
   part("b", "A number is chosen at random from ξ. Work out P(A ∪ B).", 2)),
 G("f-prob", [3], stem("A spinner can land on red, blue or green. P(red) = 0.4. It is twice as likely to land on green as on blue."), whole("Work out the probability that it lands on green.", 3, sp=2)),
 G("f-algreason", [2], whole("Show that 3(x + 4) − 2(x + 1) ≡ x + 10", 2, ans="", lines=3)),
 G("f-ratioshare", [3], whole("Asha and Ben share some money in the ratio 3 : 5. Ben gets £24 more than Asha. How much money did they share?", 3, ans="Answer £", sp=2)),
]
B = [
 G("f-pctchange", [2,1], part("a", "The price of a bag falls from £80 to £68. Work out the percentage decrease.", 2, ans="Answer ________ %"), part("b", "Work out 4.5% of £3200", 1, ans="Answer £", sp=0)),
 G("f-relfreq", [1,1,1], stem("Lily rolls a dice 200 times. She gets a six 46 times."), part("a", "Work out the relative frequency of getting a six.", 1, sp=0),
   part("b", "Lily says the dice is biased. Is she right? Give a reason.", 1, ans="", lines=1), part("c", "Estimate how many sixes she would get in 500 rolls.", 1, sp=0)),
 G("f-realgraph", [2,2], stem("A taxi charges £3.50 plus £1.80 for each kilometre."), part("a", "Work out the cost of a 12 km journey.", 2, ans="Answer £"), part("b", "A journey costs £21.50. How long was the journey?", 2, ans="Answer ________ km")),
 G("f-scale", [2], whole("A map has a scale of 1 : 50 000. Two villages are 3.5 km apart. How far apart are they on the map?", 2, ans="Answer ________ cm", sp=1)),
 G("f-pctamt", [2], whole("A coat costs £80. The price goes up by 20%. The new price is then reduced by 20%. Work out the final price.", 2, ans="Answer £", sp=1)),
 G("f-area", [2,2], part("a", "A trapezium has parallel sides of 7.2 cm and 4.8 cm. The distance between them is 5 cm. Work out its area.", 2, ans="Answer ________ cm²"),
   part("b", "Work out the area of a circle with radius 6 cm. Give your answer to 1 decimal place.", 2, ans="Answer ________ cm²")),
 G("f-volume", [2,2], part("a", "A cuboid has a volume of 240 cm³. Its base measures 8 cm by 6 cm. Work out its height.", 2, ans="Answer ________ cm"),
   part("b", "Work out the volume of a cylinder with radius 3 cm and height 10 cm. Give your answer to 1 decimal place.", 2, ans="Answer ________ cm³")),
 G("f-averages", [3], stem("The table shows the number of pets owned by 20 students."), T(("Pets", "0", "1", "2", "3"), ("Frequency", "6", "9", "4", "1"), w=[100, 60, 60, 60, 60]),
   whole("Work out the mean number of pets.", 3, sp=2)),
 G("f-proportion", [2,3], part("a", "8 workers take 15 days to build a wall. How long would 12 workers take, working at the same rate?", 2, ans="Answer ________ days"),
   part("b", "A 750 ml bottle of juice costs £2.40. A 1.2 litre bottle costs £3.70. Which is the better value? You must show your working.", 3, sp=2)),
 G("f-subst", [3], whole("v² = u² + 2as. Work out the positive value of v when u = 3, a = 4 and s = 5", 3, ans="v =", sp=2)),
 G("f-freqtree", [3], stem("There are 80 students in a year group. 35 are boys. 20 of the boys have a phone. 30 of the girls have a phone.", "You may use a frequency tree to help."),
   whole("A student who has a phone is chosen at random. Work out the probability that the student is a boy.", 3, sp=3)),
 G("f-forming", [4], whole("A rectangle has length (x + 5) cm and width x cm. Its perimeter is 38 cm. Work out the area of the rectangle.", 4, ans="Answer ________ cm²", sp=3)),
]
MS = [
 (1,"(a)","a⁸","1",""), (1,"(b)","x⁶","1",""), (1,"(c)","y⁸","1",""),
 (2,"(a)","8x − 12","1",""), (2,"(b)","5x − 4","2","M1 3x + 6 + 2x − 10. A1 cao."), (2,"(c)","3(2x + 5)","1",""),
 (3,"(a)","x &lt; 5","2","M1 3x &lt; 15. A1 cao (must be an inequality)."), (3,"(b)","−2, −1, 0, 1, 2","1",""),
 (4,"(a)","HCF 6, LCM 72","2","B1 B1."), (4,"(b)","2 × 2 × 3 × 7 (= 2² × 3 × 7)","2","M1 a correct factor tree or division with at most one error. A1 cao."),
 (5,"(a)",fr(7,4)+" = 1"+fr(3,4),"2","M1 7/3 × 3/4. A1 oe."), (5,"(b)",fr(5,4)+" = 1"+fr(1,4),"2","M1 5/6 × 3/2. A1 oe."),
 (6,"","7","3","M1 5x − 10. M1 2x = 14. A1 cao."),
 (7,"",fr("v − u", 5),"2","M1 5t = v − u. A1 oe."),
 (8,"(a)","4n + 1","2","B1 4n. B1 + 1."), (8,"(b)","No: 4n + 1 = 100 gives n = 24.75, not a whole number","1",""),
 (9,"(a)","72°","1",""), (9,"(b)","45","2","M1 6x + 90 = 360. A1 cao."),
 (10,"(a)","{6, 12}","1",""), (10,"(b)",fr(8,12)+" = "+fr(2,3),"2","M1 8 numbers in A ∪ B. A1 oe."),
 (11,"","0.4","3","M1 blue + green = 0.6. M1 3x = 0.6, x = 0.2. A1 0.4."),
 (12,"","3x + 12 − 2x − 2 = x + 10","2","M1 both expansions. A1 fully shown."),
 (13,"","£96","3","M1 2 parts = 24. M1 1 part = 12. A1 8 × 12."),
 (14,"(a)","15%","2","M1 12 ÷ 80 × 100. A1 cao."), (14,"(b)","£144","1",""),
 (15,"(a)","0.23","1",""), (15,"(b)","Yes (probably): 46 is much more than the 33 or so expected (0.23 is much more than ⅙)","1",""), (15,"(c)","115","1",""),
 (16,"(a)","£25.10","2","M1 3.50 + 1.80 × 12. A1 cao."), (16,"(b)","10","2","M1 (21.50 − 3.50) ÷ 1.80. A1 cao."),
 (17,"","7 cm","2","M1 3.5 km = 350 000 cm and ÷ 50 000. A1 cao."),
 (18,"","£76.80","2","M1 80 × 1.2 (= 96) then × 0.8. A1 cao."),
 (19,"(a)","30","2","M1 ½ × (7.2 + 4.8) × 5. A1 cao."), (19,"(b)","113.1","2","M1 π × 6². A1 113.1 (113.09…)."),
 (20,"(a)","5","2","M1 240 ÷ (8 × 6). A1 cao."), (20,"(b)","282.7","2","M1 π × 3² × 10. A1 282.7 (282.74…)."),
 (21,"","1","3","M1 0 × 6 + 1 × 9 + 2 × 4 + 3 × 1 (= 20). M1 ÷ 20. A1 cao."),
 (22,"(a)","10","2","M1 8 × 15 = 120 worker-days. A1 cao."), (22,"(b)","1.2 litres: 30.8p per 100 ml against 32p","3","M1 a comparable value for one bottle. M1 for both. A1 conclusion from correct values."),
 (23,"","7","3","M1 9 + 40. M1 √49. A1 cao."),
 (24,"",fr(20,50)+" = "+fr(2,5),"3","M1 50 students have a phone. M1 20 out of 50. A1 oe."),
 (25,"","84","4","M1 2(x + 5) + 2x = 38. M1 4x + 10 = 38. A1 x = 7. A1 84."),
]
chk(A, B, MS)
