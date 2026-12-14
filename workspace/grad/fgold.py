from gq import *
import sys; sys.path.insert(0, "/home/claude/ucheck")
import ufigs, math
from fractions import Fraction as F
from sympy import symbols, expand, solve
ufigs.u15("fg_v", "12", "8", "15", "5"); ufigs.trig("fg_t1", 10, 7, "B", {"BC": "12 cm", "AC": "x"}, "40°"); ufigs.trig("fg_t2", 10, 6.25, "B", {"AB": "8 cm", "AC": "5 cm"}, "θ")
META = {"tier": "Foundation", "medal": "Gold", "bands": [
  (67, 80, "Gold complete.", "You are working securely at grade 5. Keep it sharp with full past papers."),
  (60, 66, "Nearly there.", "Use the topic column in the mark scheme to find the topics where you dropped marks. Fix those, then retake the test."),
  (0, 59, "Not yet.", "Go back to the Killer sections of the worksheets named in the topic column, then retake the test.")]}
x, y = symbols("x y")
assert 4.7e5 == 470000 and abs(3.6e-4 - 0.00036) < 1e-15 and 3e4*4e3 == 1.2e8
assert expand((x+5)*(x-3)) == x**2+2*x-15 and expand((x+2)*(x+5)) == x**2+7*x+10 and sorted(solve(x**2+7*x+10)) == [-5, -2]
assert (11-3)/(3-1) == 4 and 3-4*1 == -1 and 3*4*2 == 24
prods = [a*b for a in (1,2,3) for b in (2,4)]; assert F(sum(p > 5 for p in prods), 6) == F(1,2)
assert F(12+8+15, 40) == F(7,8) and F(8, 20) == F(2,5)
assert ((-2+6)/2, (5-1)/2) == (2, 2) and (2*5-3, 2*4-7) == (7, 1)
assert solve(y-(3*x+2)/5, x) == [(5*y-2)/3]
assert 1 - F(3,8) - F(1,3) == F(7,24) and 14/F(7,24) == 48 and (2*4, 3*4, 5*3) == (8, 12, 15) and solve((2*x+1)/3-(x-1)) == [4]
assert round(12*math.sin(math.radians(40)), 1) == 7.7 and round(math.degrees(math.atan(5/8)), 1) == 32.0
assert round(150/(1+40/60), 9) == 90 and 540/200 == 2.7 and round(600/0.4, 9) == 1500
assert round(2500*1.035**4, 2) == 2868.81 and round(68/0.85, 2) == 80
assert 1.5e11/3e8 == 500 and abs(6.4e6/1.6e-2 - 4e8) < 1e-3
assert (45*6+55*10+65*4)/20 == 54 and round(89/1.27, 2) == 70.08 and round(72-70.08, 2) == 1.92
assert round(500/(25*math.pi), 1) == 6.4 and round(math.pi*25/2, 1) == 39.3 and round(5*math.pi+10, 1) == 25.7
assert 360/(180-156) == 15 and round(0.3*0.6, 2) == 0.18 and round(0.7*0.4, 2) == 0.28
A = [
 G("f-stdform", [1,1,2], part("a", "Write 4.7 × 10<sup>5</sup> as an ordinary number.", 1, sp=0), part("b", "Write 0.00036 in standard form.", 1, sp=0),
   part("c", "Work out (3 × 10<sup>4</sup>) × (4 × 10<sup>3</sup>). Give your answer in standard form.", 2)),
 G("f-counting", [2,2], part("a", "A café menu has 3 starters, 4 mains and 2 desserts. How many different three-course meals can be chosen?", 2),
   part("b", "Spinner A is numbered 1, 2, 3. Spinner B is numbered 2, 4. Both are spun and the numbers are multiplied. Work out the probability that the product is greater than 5", 2)),
 G("f-ratiosimp", [2], whole("a : b = 2 : 3 and b : c = 4 : 5. Write a : b : c in its simplest form.", 2, sp=2)),
 G("f-venn", [1,2], stem("The Venn diagram shows information about 40 students."), img("fg_v", 135), part("a", "A student is chosen at random. Work out P(A ∪ B).", 1, sp=0),
   part("b", "A student in set A is chosen at random. Work out the probability that the student is also in set B.", 2)),
 G("f-coords", [2,2], part("a", "Work out the coordinates of the midpoint of (−2, 5) and (6, −1).", 2, ans="( ______ , ______ )"),
   part("b", "M (5, 4) is the midpoint of PQ. P is (3, 7). Work out the coordinates of Q.", 2, ans="( ______ , ______ )")),
 G("f-expand", [2,2,1], part("a", "Expand and simplify (x + 5)(x − 3)", 2), part("b", "Factorise x² + 7x + 10", 2), part("c", "Hence solve x² + 7x + 10 = 0", 1, ans="x =", sp=0)),
 G("f-lines", [2,3], part("a", "Write down the gradient and the y-intercept of the line y = 3x − 2", 2, ans="Gradient ________ &nbsp; y-intercept"),
   part("b", "A straight line passes through (1, 3) and (3, 11). Work out the equation of the line.", 3, sp=2)),
 G("f-solve", [3], whole("Solve " + fr("2x + 1", 3) + " = x − 1", 3, ans="x =", sp=3)),
 G("f-rearr", [3], whole("Make x the subject of y = " + fr("3x + 2", 5), 3, ans="x =", sp=3)),
 G("f-algreason", [3], whole("Prove that the sum of any three consecutive integers is a multiple of 3", 3, ans="", lines=4)),
 G("f-fracamt", [4], stem("In a class, " + fr(3, 8) + " of the students walk to school and " + fr(1, 3) + " come by bus. The other 14 students come by car."), whole("How many students are in the class?", 4, sp=3)),
]
B = [
 G("f-speed", [2,1,1], part("a", "A car travels 150 km in 1 hour 40 minutes. Work out its average speed in km/h.", 2, ans="Answer ________ km/h"),
   part("b", "A stone has a mass of 540 g and a volume of 200 cm³. Work out its density.", 1, ans="Answer ________ g/cm³", sp=0), part("c", "A force of 600 N acts on an area of 0.4 m². Work out the pressure.", 1, ans="Answer ________ N/m²", sp=0)),
 G("f-stdform", [2,2], part("a", "Light travels at 3 × 10<sup>8</sup> m/s. The Sun is 1.5 × 10<sup>11</sup> m from the Earth. How many seconds does light take to reach the Earth?", 2, ans="Answer ________ s"),
   part("b", "Work out (6.4 × 10<sup>6</sup>) ÷ (1.6 × 10<sup>−2</sup>). Give your answer in standard form.", 2)),
 G("f-rounding", [2,1], part("a", "A length is 7.3 cm, correct to 1 decimal place. Write down the error interval for the length, l cm.", 2, ans="Answer ______ ≤ l &lt; ______"),
   part("b", "A number, x, is truncated to 1 decimal place. The result is 4.6. Write down the error interval for x.", 1, ans="Answer ______ ≤ x &lt; ______", sp=0)),
 G("f-trig", [2,2], img("fg_t1", 135), part("a", "Work out the length x. Give your answer to 1 decimal place.", 2, ans="x = ________ cm"), img("fg_t2", 125),
   part("b", "Work out the size of angle θ. Give your answer to 1 decimal place.", 2, ans="θ = ________ °")),
 G("f-averages", [3], stem("The table shows the masses of 20 parcels."), T(("Mass, m (kg)", "Frequency"), ("40 &lt; m ≤ 50", "6"), ("50 &lt; m ≤ 60", "10"), ("60 &lt; m ≤ 70", "4"), w=[160, 100], hc=False),
   whole("Work out an estimate of the mean mass.", 3, ans="Answer ________ kg", sp=2)),
 G("f-proportion", [3], whole("Headphones cost $89 in the USA and £72 in the UK. The exchange rate is £1 = $1.27. In which country are they cheaper, and by how much in pounds?", 3, sp=2)),
 G("f-perim", [2,2], stem("A shape is a semicircle with radius 5 cm. Give your answers to 1 decimal place."), part("a", "Work out the area of the shape.", 2, ans="Answer ________ cm²"), part("b", "Work out the perimeter of the shape.", 2, ans="Answer ________ cm")),
 G("f-angles", [3], whole("Each interior angle of a regular polygon is 156°. How many sides does the polygon have?", 3, sp=2)),
 G("f-pctchange", [3,2], part("a", "£2500 is invested at 3.5% per year compound interest. Work out its value after 4 years.", 3, ans="Answer £", sp=2),
   part("b", "In a sale, a jacket costs £68 after a 15% reduction. Work out the price before the sale.", 2, ans="Answer £")),
 G("f-volume", [3], whole("A cylinder has a volume of 500 cm³ and a radius of 5 cm. Work out its height. Give your answer to 1 decimal place.", 3, ans="Answer ________ cm", sp=2)),
 G("f-prob", [2,2], stem("The probability that Raj is late for school is 0.3. The probability that it rains is 0.6. The two events are independent."), part("a", "Work out the probability that Raj is late and it rains.", 2),
   part("b", "Work out the probability that Raj is not late and it does not rain.", 2)),
]
MS = [
 (1,"(a)","470 000","1",""), (1,"(b)","3.6 × 10<sup>−4</sup>","1",""), (1,"(c)","1.2 × 10<sup>8</sup>","2","M1 12 × 10<sup>7</sup>. A1 cao."),
 (2,"(a)","24","2","M1 3 × 4 × 2. A1 cao."), (2,"(b)",fr(3,6)+" = "+fr(1,2),"2","M1 six products listed (2, 4, 4, 8, 6, 12). A1 oe."),
 (3,"","8 : 12 : 15","2","M1 b made equal (12). A1 cao."),
 (4,"(a)",fr(35,40)+" = "+fr(7,8),"1",""), (4,"(b)",fr(8,20)+" = "+fr(2,5),"2","M1 denominator 20. A1 oe."),
 (5,"(a)","(2, 2)","2","B1 each coordinate."), (5,"(b)","(7, 1)","2","M1 a step of +2, −3 from P to M. A1 cao."),
 (6,"(a)","x² + 2x − 15","2","M1 four terms with three correct. A1 cao."), (6,"(b)","(x + 2)(x + 5)","2","M1 brackets with two correct terms. A1 cao."), (6,"(c)","−2, −5","1","Ft their (b)."),
 (7,"(a)","Gradient 3, y-intercept −2","2","B1 B1."), (7,"(b)","y = 4x − 1","3","M1 gradient (11 − 3) ÷ (3 − 1). A1 4. A1 y = 4x − 1."),
 (8,"","4","3","M1 2x + 1 = 3(x − 1). M1 2x + 1 = 3x − 3. A1 cao."),
 (9,"",fr("5y − 2", 3),"3","M1 5y = 3x + 2. M1 5y − 2 = 3x. A1 oe."),
 (10,"","n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1), a multiple of 3","3","B1 consecutive integers in algebra. M1 3n + 3. A1 factorised with a conclusion."),
 (11,"","48","4","M1 3/8 + 1/3 = 17/24. M1 car = 7/24. M1 14 ÷ 7 × 24. A1 cao."),
 (12,"(a)","90","2","M1 1 h 40 min = 1⅔ h, then 150 ÷ 1.666…. A1 cao."), (12,"(b)","2.7","1",""), (12,"(c)","1500","1",""),
 (13,"(a)","500","2","M1 1.5 × 10<sup>11</sup> ÷ 3 × 10<sup>8</sup>. A1 cao."), (13,"(b)","4 × 10<sup>8</sup>","2","M1 0.4 × 10<sup>9</sup>, or 4 and 10<sup>8</sup> seen. A1 cao."),
 (14,"(a)","7.25 ≤ l &lt; 7.35","2","B1 B1."), (14,"(b)","4.6 ≤ x &lt; 4.7","1",""),
 (15,"(a)","7.7","2","M1 12 × sin 40. A1 7.7 (7.71…)."), (15,"(b)","32.0","2","M1 tan<sup>−1</sup>(5/8). A1 32.0 (32.005…)."),
 (16,"","54","3","M1 midpoints 45, 55, 65. M1 (270 + 550 + 260) ÷ 20. A1 cao."),
 (17,"","USA, by £1.92","3","M1 89 ÷ 1.27. A1 £70.08. A1 USA, £1.92."),
 (18,"(a)","39.3","2","M1 ½ × π × 5². A1 39.3 (39.26…)."), (18,"(b)","25.7","2","M1 ½ × π × 10 + 10. A1 25.7 (25.70…)."),
 (19,"","15","3","M1 exterior angle 180 − 156 = 24. M1 360 ÷ 24. A1 cao."),
 (20,"(a)","£2868.81","3","M1 1.035. M1 2500 × 1.035⁴. A1 cao."), (20,"(b)","£80","2","M1 68 ÷ 0.85. A1 cao."),
 (21,"","6.4","3","M1 π × 5² × h = 500. M1 500 ÷ (25π). A1 6.4 (6.36…)."),
 (22,"(a)","0.18","2","M1 0.3 × 0.6. A1 cao."), (22,"(b)","0.28","2","M1 0.7 × 0.4. A1 cao."),
]
chk(A, B, MS)
