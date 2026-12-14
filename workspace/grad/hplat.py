from gq import *
import math
from fractions import Fraction as F
from sympy import symbols, expand, solve, Rational as Rr
META = {"tier": "Higher", "medal": "Platinum", "bands": [
  (67, 80, "Platinum complete.", "Move on to Diamond."),
  (60, 66, "Nearly there.", "Use the topic column in the mark scheme to find the topics where you dropped marks. Fix those, then retake the test."),
  (0, 59, "Not yet.", "Go back to the Platinum sections of the worksheets named in the topic column, then retake the test.")]}
x, y, n, k = symbols("x y n k")
assert Rr(25)**Rr(1,2) == 5 and Rr(8)**Rr(-1,3) == Rr(1,2) and Rr(27,8)**Rr(2,3) == Rr(9,4)
f = lambda v: 2*v-3; g = lambda v: v*v; assert f(g(4)) == 29
assert expand((x+2)*(x-3)*(x+1)) == x**3-7*x-6 and expand((n+5)**2-(n+1)**2) == 8*(n+3)
assert solve(4*(3*k+6)-3*5*k) == [8] and 24+40 == 64 and 5-4*2 == -3
assert 10*9*8*7 == 5040 and 26**2*10**3 == 676000 and F(4,10)*F(3,9)+F(6,10)*F(5,9) == F(7,15)
assert [(-p[0]/2, -p[1]/2) for p in [(2,2),(6,2),(2,4)]] == [(-1,-1),(-3,-1),(-1,-2)] and F(52+72, 200) == F(62,100)
assert F(45, 99) == F(5, 11) and solve(7-3*n+50) == [19]
assert solve([2*x+3*y-12, 3*x-2*y-5], [x, y]) == {x: 3, y: 2}
assert round(24000*0.85*0.91**3, 2) == 15372.85 and round(96*math.pi, 1) == 301.6 and round(108*math.pi, 1) == 339.3
assert round(2*math.pi*10*72/360+20, 1) == 32.6 and round(35/math.tan(math.radians(28)), 1) == 65.8 and 40/0.0025 == 16000
assert (8*15+2*20)/10 == 16 and round(5.97e24/7.35e22, 1) == 81.2
assert [m for m in range(-10, 20) if 3*m-4 < 20 and 2*m+5 >= 9] == list(range(2, 8)) and 360/(180/5) == 10
assert 30*18+10*18*0.6 == 648 and round((648-500)/500*100, 1) == 29.6 and round(96+8*math.pi, 1) == 121.1
A = [
 G("h-negidx", [1,1,2], stem("Work out the value of"), part("a", "25<sup>½</sup>", 1, sp=0), part("b", "8<sup>−⅓</sup>", 1, sp=0), part("c", "(" + fr(27, 8) + ")<sup>⅔</sup>", 2)),
 G("h-functions", [2,2], stem("f(x) = 2x − 3 &nbsp;&nbsp;&nbsp; g(x) = x²"), part("a", "Work out fg(4).", 2), part("b", "Find f<sup>−1</sup>(x).", 2, ans="f<sup>−1</sup>(x) =")),
 G("h-lines", [2], whole("Work out the equation of the line that passes through (2, 5) and is parallel to y = 4x + 1", 2, sp=1)),
 G("h-fdp", [3], whole("Write 0.4̇5̇ as a fraction in its simplest form.", 3, sp=2)),
 G("h-sequences", [2], whole("The nth term of a sequence is 7 − 3n. Is −50 a term of the sequence? Show how you decide.", 2, ans="", sp=1)),
 G("h-relfreq", [2], stem("Ali flips a coin 80 times and gets 52 heads. Ben flips the same coin 120 times and gets 72 heads."), whole("Work out the best estimate for the probability that the coin lands on heads.", 2, sp=1)),
 G("h-expand", [3], whole("Expand and simplify (x + 2)(x − 3)(x + 1)", 3, sp=3)),
 G("h-identities", [3], whole("Show that (n + 5)² − (n + 1)² ≡ 8(n + 3)", 3, ans="", lines=4)),
 G("h-counting", [2,2], part("a", "A 4-digit code uses the digits 0 to 9. No digit can be used more than once. How many different codes are possible?", 2),
   part("b", "A car number plate has 2 letters followed by 3 digits. Letters and digits can repeat. How many different plates are possible?", 2)),
 G("h-transform", [2], whole("A triangle has vertices (2, 2), (6, 2) and (2, 4). It is enlarged by scale factor −½, centre (0, 0). Write down the coordinates of the vertices of the image.", 2, sp=1)),
 G("h-trees", [3], whole("A bag has 4 red and 6 blue counters. Two counters are taken at random without replacement. Work out the probability that they are the same colour.", 3, sp=3)),
 G("h-simul", [4], stem("Solve the simultaneous equations"), '<p style="margin-left:28px">2x + 3y = 12<br>3x − 2y = 5</p>', whole("", 4, ans="x = ______ , y =", sp=3)),
 G("h-ratiocombine", [4], whole("A bag contains red and blue counters in the ratio 3 : 5. 6 more red counters are added. The ratio is now 3 : 4. How many counters were in the bag at the start?", 4, sp=3)),
]
B = [
 G("h-averages", [2], whole("The mean of 8 numbers is 15. Two more numbers with a mean of 20 are added. Work out the mean of all 10 numbers.", 2, sp=1)),
 G("h-stdform", [2,1], stem("The mass of the Earth is 5.97 × 10<sup>24</sup> kg. The mass of the Moon is 7.35 × 10<sup>22</sup> kg."), part("a", "How many times heavier is the Earth than the Moon? Give your answer to 1 decimal place.", 2),
   part("b", "Write the mass of the Moon in tonnes, in standard form. (1 tonne = 1000 kg)", 1, sp=0)),
 G("h-graphs", [1,1], stem("Here are four equations: &nbsp; y = x² &nbsp;&nbsp; y = " + fr(1, "x") + " &nbsp;&nbsp; y = x³ &nbsp;&nbsp; y = 2<sup>x</sup>"), part("a", "Which graph never crosses either axis?", 1, sp=0), part("b", "Which graph passes through (0, 1)?", 1, sp=0)),
 G("h-measures", [3], whole("A box has a weight of 40 N. The face it rests on has an area of 25 cm². Work out the pressure in N/m².", 3, ans="Answer ________ N/m²", sp=2)),
 G("h-trig", [3], whole("From a point on level ground, the angle of elevation of the top of a 35 m tower is 28°. How far is the point from the foot of the tower? Give your answer to 1 decimal place.", 3, ans="Answer ________ m", sp=2)),
 G("h-inequalities", [3], whole("n is an integer. 3n − 4 &lt; 20 and 2n + 5 ≥ 9. List all the possible values of n.", 3, sp=2)),
 G("polygons", [3], whole("The interior angle of a regular polygon is 4 times the size of its exterior angle. How many sides does the polygon have?", 3, sp=2)),
 G("h-cumfreq", [2,2], stem("Two groups sat the same test.", "Group A: median 34, interquartile range 12 &nbsp;&nbsp;&nbsp; Group B: median 41, interquartile range 20"),
   part("a", "Compare the scores of the two groups.", 2, ans="", lines=2), part("b", "Which group's scores were more consistent? Give a reason.", 2, ans="", lines=1)),
 G("area", [3], whole("A shape is made from a rectangle 12 cm by 8 cm with a semicircle on one of its 8 cm sides. Work out the area of the shape. Give your answer to 1 decimal place.", 3, ans="Answer ________ cm²", sp=2)),
 G("h-circlearea", [3], whole("A sector has radius 10 cm and angle 72°. Work out its perimeter. Give your answer to 1 decimal place.", 3, ans="Answer ________ cm", sp=2)),
 G("h-volume", [2,2], stem("Give each answer to 1 decimal place."), part("a", "A cone has base radius 6 cm and height 8 cm. Work out its volume.", 2, ans="Answer ________ cm³"),
   part("b", "A solid hemisphere has radius 6 cm. Work out its total surface area.", 2, ans="Answer ________ cm²")),
 G("h-compound", [3], whole("A car costs £24 000. Its value falls by 15% in the first year and by 9% in each year after that. Work out its value after 4 years.", 3, ans="Answer £", sp=2)),
 G("pctchange", [4], whole("A shop buys 40 scarves for £12.50 each. It sells 30 of them at £18 each and the rest at 40% off £18. Work out the percentage profit.", 4, ans="Answer ________ %", sp=3)),
]
MS = [
 (1,"(a)","5","1",""), (1,"(b)",fr(1,2),"1",""), (1,"(c)",fr(9,4),"2","M1 cube root (3/2) or squaring (729/64). A1 cao."),
 (2,"(a)","29","2","M1 g(4) = 16. A1 cao."), (2,"(b)",fr("x + 3", 2),"2","M1 x = 2y − 3 or a reversed flow chart. A1 oe."),
 (3,"","y = 4x − 3","2","M1 gradient 4 and substituting (2, 5). A1 cao."),
 (4,"",fr(5,11),"3","M1 100x − x = 45. A1 45/99. A1 5/11."),
 (5,"","Yes: 7 − 3n = −50 gives n = 19","2","M1 7 − 3n = −50. A1 yes with n = 19."),
 (6,"","0.62","2","M1 (52 + 72) ÷ 200. A1 oe. Must use all 200 flips."),
 (7,"","x³ − 7x − 6","3","M1 two brackets expanded (x² − x − 6). M1 multiplied by the third. A1 cao."),
 (8,"","n² + 10n + 25 − (n² + 2n + 1) = 8n + 24 = 8(n + 3)","3","M1 one expansion. M1 both, with the bracket handled. A1 fully shown."),
 (9,"(a)","5040","2","M1 10 × 9 × 8 × 7. A1 cao."), (9,"(b)","676 000","2","M1 26 × 26 × 10 × 10 × 10. A1 cao."),
 (10,"","(−1, −1), (−3, −1), (−1, −2)","2","B1 two correct."),
 (11,"",fr(42,90)+" = "+fr(7,15),"3","M1 4/10 × 3/9 or 6/10 × 5/9. M1 adding both. A1 oe."),
 (12,"","x = 3, y = 2","4","M1 coefficients matched. M1 eliminating a variable. A1 x = 3. A1 y = 2."),
 (13,"","64","4","M1 3k red, 5k blue. M1 (3k + 6) : 5k = 3 : 4. A1 k = 8. A1 64."),
 (14,"","16","2","M1 8 × 15 + 2 × 20 (= 160). A1 cao."),
 (15,"(a)","81.2","2","M1 5.97 × 10²⁴ ÷ 7.35 × 10²². A1 81.2."), (15,"(b)","7.35 × 10<sup>19</sup>","1",""),
 (16,"(a)","y = " + fr(1, "x"),"1",""), (16,"(b)","y = 2<sup>x</sup>","1",""),
 (17,"","16 000","3","M1 25 cm² = 0.0025 m². M1 40 ÷ 0.0025. A1 cao."),
 (18,"","65.8","3","M1 tan 28 = 35/d. M1 35 ÷ tan 28. A1 65.8 (65.82…)."),
 (19,"","2, 3, 4, 5, 6, 7","3","B1 n &lt; 8. B1 n ≥ 2. B1 the list."),
 (20,"","10","3","M1 e + 4e = 180. A1 e = 36. A1 10."),
 (21,"(a)","eg Group B scored higher on average (higher median)","2","B1 a comparison of medians. B1 in context."), (21,"(b)","Group A: smaller interquartile range","2","B1 Group A. B1 reason."),
 (22,"","121.1","3","M1 12 × 8 = 96. M1 ½ × π × 4² (= 25.1…). A1 121.1."),
 (23,"","32.6","3","M1 72/360 × 2π × 10 (= 12.56…). M1 + 20. A1 32.6."),
 (24,"(a)","301.6","2","M1 ⅓ × π × 6² × 8. A1 301.6 (96π)."), (24,"(b)","339.3","2","M1 2π × 6² + π × 6². A1 339.3 (108π)."),
 (25,"","£15 372.85","3","M1 24 000 × 0.85. M1 × 0.91³. A1 cao."),
 (26,"","29.6%","4","M1 cost 40 × 12.50 = £500. M1 income 30 × 18 + 10 × 10.80 = £648. M1 148 ÷ 500 × 100. A1 cao."),
]
chk(A, B, MS)
