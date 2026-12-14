from gq import *
import math
from fractions import Fraction as F
from sympy import symbols, expand, solve, sqrt, radsimp, simplify, Rational as Rr
META = {"tier": "Higher", "medal": "Elite", "bands": [
  (62, 80, "Grade 9 territory.", "You have the knowledge for a 9. Now prove it on full past papers: aim for 72+ out of 80 on each paper, and fix every slip."),
  (52, 61, "Grade 8 secure.", "Use the topic column in the mark scheme to tidy up the topics where you dropped marks, then retake."),
  (40, 51, "Working at grade 8.", "A real achievement. Keep going with the Elite worksheets for the topics in the topic column."),
  (0, 39, "Not yet.", "Go back to the Elite and Diamond worksheets named in the topic column, then retake.")]}
x, y, n = symbols("x y n"); r = math.radians
assert simplify(radsimp((3+sqrt(5))/(3-sqrt(5))) - (7+3*sqrt(5))/2) == 0 and expand((2*sqrt(3)+sqrt(2))**2) == 14+4*sqrt(6)
assert sorted(solve(3*(x-2)+2*(x+1)-(x+1)*(x-2))) == [3-sqrt(7), 3+sqrt(7)]
assert expand((n-1)**2+n**2+(n+1)**2) == 3*n**2+2 and simplify(solve(y-(2*x+1)/(x-3), x)[0] - (3*y+1)/(y-2)) == 0
assert sorted(solve(x**2-2*x-15)) == [-3, 5] and sqrt(3)/2*1/sqrt(3) == Rr(1,2)
assert expand((x+3)**2+4) == x**2+6*x+13 and solve(4*y+3*x-25, y)[0].subs(x, 3) == 4
a, b = symbols("a b"); OP = a + Rr(1,3)*(b-a); assert expand(OP) == Rr(2,3)*a + Rr(1,3)*b and expand(3*OP) == 2*a + b
assert solve([y-x-1, x**2+y**2-13], [x, y]) == [(-3, -2), (2, 3)]
assert round(math.hypot(12, 8), 1) == 14.4 and round(50+math.degrees(math.atan(8/12))) == 84
assert 1+4-7 < 0 < 8+8-7
xs = [1.0]
for _ in range(3): xs.append(7/(xs[-1]**2+4))
assert [round(v, 4) for v in xs[1:]] == [1.4, 1.1745, 1.3013]
assert 0.5*4*12+10*12+0.5*6*12 == 180 and 12/4 == 3 and 180/20 == 9
c = (64+121-196)/(2*8*11); assert round(math.degrees(math.acos(c)), 1) == 93.6 and round(0.5*88*math.sin(math.acos(c)), 1) == 43.9
assert round(110/360*math.pi*81 - 0.5*81*math.sin(r(110)), 1) == 39.7 and round(7.25/2.45, 3) == 2.959 and round(7.15/2.55, 3) == 2.804 and round(((9500/8000)**0.25-1)*100, 1) == 4.4
assert round(math.degrees(math.atan(8/(3*math.sqrt(2)))), 1) == 62.1 and F(1)-F(5,8)*F(4,7)*F(3,6) == F(23,28)
assert 5*2+10*3.6+15*1.2 == 64 and round(5+22/36*10, 1) == 11.1
A = [
 G("h-surds", [3,2], part("a", "Write " + fr("3 + " + rt(5), "3 − " + rt(5)) + " in the form " + fr("a + b" + rt(5), "c") + ", where a, b and c are integers.", 3, sp=3),
   part("b", "Show that (2" + rt(3) + " + " + rt(2) + ")² = 14 + 4" + rt(6), 2, ans="", lines=2)),
 G("h-graphtrans", [1,1,1], stem("The graph of y = f(x) has a maximum point at (2, 5). Write down the coordinates of the turning point of"), part("a", "y = f(x + 3)", 1, ans="( ______ , ______ )", sp=0),
   part("b", "y = −f(x)", 1, ans="( ______ , ______ )", sp=0), part("c", "y = 2f(x) − 1", 1, ans="( ______ , ______ )", sp=0)),
 G("Rest of the spec: quadratic inequalities", [3], whole("Solve x² − 2x − 15 &lt; 0", 3, sp=2)),
 G("h-exacttrig", [2], whole("Work out the exact value of sin 60° × tan 30°", 2, sp=1)),
 G("Rest of the spec: trigonometric graphs", [2], whole("sin 30° = 0.5. Write down all the solutions of sin x = 0.5 for 0° ≤ x ≤ 360°.", 2, sp=1)),
 G("h-algproof", [3], whole("Prove that the sum of the squares of any three consecutive integers is always 2 more than a multiple of 3", 3, ans="", lines=4)),
 G("h-cts", [3], whole("By completing the square, show that x² + 6x + 13 = 0 has no real solutions.", 3, ans="", lines=4)),
 G("h-functions", [3], whole("f(x) = " + fr("2x + 1", "x − 3") + ". Find f<sup>−1</sup>(x).", 3, ans="f<sup>−1</sup>(x) =", sp=3)),
 G("h-algfrac", [4], whole("Solve " + fr(3, "x + 1") + " + " + fr(2, "x − 2") + " = 1. Give your answers in the form p ± " + rt("q") + ".", 4, ans="x =", sp=3)),
 G("h-perp", [4], whole("The point (3, 4) lies on the circle x² + y² = 25. Work out the equation of the tangent to the circle at (3, 4). Give your answer in the form ay + bx = c.", 4, sp=3)),
 G("h-vectors", [2,2], stem("In triangle OAB, OA = a and OB = b. P lies on AB with AP : PB = 1 : 2. OQ = 2a + b."), part("a", "Find OP in terms of a and b. Give your answer in its simplest form.", 2, sp=2),
   part("b", "Prove that O, P and Q lie on a straight line.", 2, ans="", lines=2)),
 G("h-simul", [4], stem("Solve the simultaneous equations"), '<p style="margin-left:28px">y = x + 1<br>x² + y² = 13</p>', whole("", 4, ans="x = ______ , y = ______ &nbsp; or &nbsp; x = ______ , y =", sp=3)),
]
B = [
 G("Rest of the spec: bearings with trigonometry", [2,2], stem("A ship sails 12 km on a bearing of 050°. It then sails 8 km on a bearing of 140°."), part("a", "Work out the distance of the ship from its starting point. Give your answer to 1 decimal place.", 2, ans="Answer ________ km"),
   part("b", "Work out the bearing of the ship from its starting point. Give your answer to the nearest degree.", 2, ans="Answer ________ °")),
 G("Rest of the spec: iteration", [2,3], stem("x³ + 4x − 7 = 0"), part("a", "Show that the equation has a solution between x = 1 and x = 2", 2, ans="", lines=2),
   part("b", "Using x<sub>n+1</sub> = " + fr(7, "x<sub>n</sub>² + 4") + " with x<sub>0</sub> = 1, work out x<sub>1</sub>, x<sub>2</sub> and x<sub>3</sub>. Give x<sub>3</sub> to 4 decimal places.", 3, ans="x<sub>3</sub> =", sp=3)),
 G("h-reallife", [1,2,1], stem("A car starts from rest and accelerates steadily to 12 m/s in 4 seconds. It travels at 12 m/s for 10 seconds, then slows steadily to rest in 6 seconds. You may sketch a velocity–time graph."),
   part("a", "Work out the acceleration in the first 4 seconds.", 1, ans="Answer ________ m/s²", sp=0), part("b", "Work out the total distance travelled.", 2, ans="Answer ________ m"), part("c", "Work out the average speed for the whole journey.", 1, ans="Answer ________ m/s", sp=0)),
 G("h-cosrule", [3,2], stem("A triangle has sides of 8 cm, 11 cm and 14 cm. Give each answer to 1 decimal place."), part("a", "Work out the size of the largest angle.", 3, ans="Answer ________ °", sp=2), part("b", "Work out the area of the triangle.", 2, ans="Answer ________ cm²")),
 G("h-circlearea", [4], whole("A segment is cut from a circle of radius 9 cm by a chord. The chord subtends an angle of 110° at the centre. Work out the area of the segment. Give your answer to 1 decimal place.", 4, ans="Answer ________ cm²", sp=3)),
 G("h-bounds", [3,1], stem("a = 7.2 and b = 2.5, both correct to 1 decimal place. Give each answer to 3 decimal places."), part("a", "Work out the upper bound of " + fr("a", "b") + ".", 3, sp=2), part("b", "Work out the lower bound of " + fr("a", "b") + ".", 1, sp=1)),
 G("h-compound", [3], whole("A town's population grows from 8000 to 9500 in 4 years. Assuming the same percentage growth each year, work out the annual rate of growth. Give your answer to 1 decimal place.", 3, ans="Answer ________ %", sp=2)),
 G("h-pythag", [4], whole("A pyramid has a square base of side 6 cm. Its apex is 8 cm directly above the centre of the base. Work out the angle between a sloping edge and the base. Give your answer to 1 decimal place.", 4, ans="Answer ________ °", sp=3)),
 G("h-trees", [3], whole("A bag contains 5 red and 3 green counters. Three counters are taken at random without replacement. Work out the probability that at least one of them is green.", 3, sp=3)),
 G("h-histograms", [4], stem("The table shows information about the times taken by some students to finish a task."), T(("Time, t (min)", "Frequency density"), ("0 &lt; t ≤ 5", "2"), ("5 &lt; t ≤ 15", "3.6"), ("15 &lt; t ≤ 30", "1.2"), w=[150, 160], hc=False),
   whole("Work out an estimate of the median time.", 4, ans="Answer ________ minutes", sp=3)),
]
MS = [
 (1,"(a)",fr("7 + 3√5", 2),"3","M1 × (3 + √5)/(3 + √5). M1 numerator 14 + 6√5, denominator 4. A1 oe."), (1,"(b)","12 + 4√6 + 2 = 14 + 4√6","2","M1 three or four correct terms. A1 fully shown."),
 (2,"(a)","(−1, 5)","1",""), (2,"(b)","(2, −5)","1",""), (2,"(c)","(2, 9)","1",""),
 (3,"","−3 &lt; x &lt; 5","3","M1 (x − 5)(x + 3). A1 critical values −3 and 5. A1 cao."),
 (4,"",fr(1,2),"2","B1 √3/2 and 1/√3 (or √3/3). B1 cao."),
 (5,"","30°, 150°","2","B1 B1."),
 (6,"","(n − 1)² + n² + (n + 1)² = 3n² + 2, which is 2 more than a multiple of 3","3","B1 consecutive integers in algebra. M1 expansion. A1 3n² + 2 with a conclusion."),
 (7,"","(x + 3)² + 4 = 0 needs (x + 3)² = −4, but a square cannot be negative","3","B1 (x + 3)². B1 + 4. B1 conclusion."),
 (8,"",fr("3x + 1", "x − 2"),"3","M1 x(y − 3) = 2y + 1 (with x and y swapped). M1 collecting terms. A1 oe."),
 (9,"","3 ± √7","4","M1 3(x − 2) + 2(x + 1) = (x + 1)(x − 2). A1 x² − 6x + 2 = 0. M1 formula or completing the square. A1 cao."),
 (10,"","4y + 3x = 25","4","B1 radius gradient 4/3. M1 tangent gradient −3/4. M1 substituting (3, 4). A1 oe."),
 (11,"(a)","⅔a + ⅓b","2","M1 a + ⅓(b − a). A1 cao."), (11,"(b)","OQ = 2a + b = 3OP, so OQ is a multiple of OP and they share the point O","2","M1 OQ = 3OP. A1 conclusion with both facts."),
 (12,"","x = 2, y = 3 and x = −3, y = −2","4","M1 x² + (x + 1)² = 13. M1 x² + x − 6 = 0. A1 both x values. A1 both pairs."),
 (13,"(a)","14.4","2","M1 angle between the legs is 90°, so √(12² + 8²). A1 14.4 (14.42…)."), (13,"(b)","084°","2","M1 tan<sup>−1</sup>(8/12) = 33.7. A1 084."),
 (14,"(a)","x = 1 gives −2 &lt; 0; x = 2 gives 9 &gt; 0; sign change so a root between","2","M1 both values. A1 conclusion."), (14,"(b)","x₁ = 1.4, x₂ = 1.1745…, x₃ = 1.3013","3","M1 x₁ = 1.4. M1 x₂ = 1.1745… A1 1.3013."),
 (15,"(a)","3","1",""), (15,"(b)","180","2","M1 area under the graph: 24 + 120 + 36. A1 cao."), (15,"(c)","9","1",""),
 (16,"(a)","93.6","3","M1 cos C = (8² + 11² − 14²)/(2 × 8 × 11). A1 −0.0625. A1 93.6."), (16,"(b)","43.9","2","M1 ½ × 8 × 11 × sin 93.6. A1 43.9."),
 (17,"","39.7","4","M1 sector 110/360 × π × 81 (= 77.75…). M1 triangle ½ × 81 × sin 110 (= 38.05…). M1 subtracting. A1 39.7."),
 (18,"(a)","2.959","3","B1 7.25. B1 2.45. A1 2.959 (2.9591…)."), (18,"(b)","2.804","1","7.15 ÷ 2.55."),
 (19,"","4.4","3","M1 8000 × m⁴ = 9500. M1 m = (9500/8000)<sup>¼</sup> (= 1.0439). A1 4.4."),
 (20,"","62.1","4","M1 half the base diagonal = 3√2 (4.24…). M1 tan θ = 8 ÷ 4.24… A1 62.06… A1 62.1."),
 (21,"",fr(23,28),"3","M1 P(no green) = 5/8 × 4/7 × 3/6. M1 1 − 60/336. A1 oe."),
 (22,"","11.1","4","M1 frequencies 10, 36, 18 (total 64). M1 median is the 32nd value, in 5 &lt; t ≤ 15. M1 5 + 22/36 × 10. A1 11.1."),
]
chk(A, B, MS)
