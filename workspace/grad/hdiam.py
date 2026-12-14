from gq import *
import math
from fractions import Fraction as F
from sympy import symbols, expand, solve, sqrt, radsimp, simplify, Rational as Rr
META = {"tier": "Higher", "medal": "Diamond", "bands": [
  (60, 80, "Diamond complete.", "Move on to Elite."),
  (52, 59, "Nearly there.", "Use the topic column in the mark scheme to find the topics where you dropped marks. Fix those, then retake the test."),
  (0, 51, "Not yet.", "Go back to the Diamond sections of the worksheets named in the topic column, then retake the test.")]}
x, y, n = symbols("x y n"); r = math.radians
assert sqrt(48)+sqrt(27) == 7*sqrt(3) and radsimp(10/sqrt(5)) == 2*sqrt(5)
assert expand((3*x-2)*(x+4)) == 3*x**2+10*x-8 and sorted(solve(3*x**2+10*x-8)) == [-4, Rr(2,3)]
assert simplify((x**2-9)/(x**2+x-6) - (x-3)/(x-2)) == 0 and 3 - Rr(-1,2)*4 == 5
assert expand((x-4)**2-13) == x**2-8*x+3 and solve(2*x+10+3*x-5-180) == [35]
assert [2*k*k+k+1 for k in (1,2,3,4)] == [4, 11, 22, 37] and (2*3+2, 2*-1-4) == (8, -6) 
assert expand((3*x+1)**2-2) == 9*x**2+6*x-1 and sorted(solve(3*(x**2-2)+1-10)) == [-sqrt(5), sqrt(5)]
assert expand((2*n+1)**2-(2*n-1)**2) == 8*n and F(21,90) == F(7,30) and F(12, 26) == F(6,13)
assert 5*16 == 80 and (80/20)**.5 == 2 and (-2-3, 4+1) == (-5, 5)
assert round(9.2*math.sin(r(67))/math.sin(r(48)), 1) == 11.4 and round(math.sqrt(49+81-126*math.cos(r(52))), 1) == 7.2 and round(0.5*63*math.sin(r(52)), 1) == 24.8
assert round(math.sqrt(105), 1) == 10.2 and round(math.degrees(math.atan(4/math.sqrt(89))), 1) == 23.0
assert round(122.5/14.15, 2) == 8.66 and round(117.5/14.25, 2) == 8.25 and 4.2*5 == 21 and round(1.5*2+4.2*2, 1) == 11.4
assert 120*1.5**3 == 405 and (5*3**2, 5*3**4) == (45, 405)
assert [round(float(v), 2) for v in sorted(solve(2*x**2-5*x-4))] == [-0.64, 3.14] and simplify(solve(y-(2*x+3)/(x-1), x)[0] - (y+3)/(y-2)) == 0
assert round(0.3*0.4+0.7*0.2, 2) == 0.26
A = [
 G("h-surds", [2,2], part("a", "Simplify " + rt(48) + " + " + rt(27), 2), part("b", "Rationalise the denominator and simplify " + fr(10, rt(5)), 2)),
 G("h-factorise", [2,1], part("a", "Factorise 3x² + 10x − 8", 2), part("b", "Hence solve 3x² + 10x − 8 = 0", 1, ans="x =", sp=0)),
 G("h-vectors", [2,1], stem("a = " + cv(3, "−1") + " &nbsp;&nbsp; b = " + cv("−2", 4)), part("a", "Work out 2a − b as a column vector.", 2), part("b", "Work out the column vector c such that a + c = b.", 1, sp=1)),
 G("h-cts", [2,1], part("a", "Write x² − 8x + 3 in the form (x + a)² + b", 2), part("b", "Write down the coordinates of the turning point of y = x² − 8x + 3", 1, ans="( ______ , ______ )", sp=0)),
 G("h-circles", [3], whole("ABCD is a cyclic quadrilateral. Angle ABC = (2x + 10)° and angle ADC = (3x − 5)°. Work out the value of x. Give a reason for your working.", 3, ans="x =", sp=2)),
 G("h-perp", [3], whole("Work out the equation of the line that is perpendicular to y = 2x + 1 and passes through (4, 3).", 3, sp=2)),
 G("h-algfrac", [3], whole("Simplify fully " + fr("x² − 9", "x² + x − 6"), 3, sp=3)),
 G("h-venn", [2], stem("50 people were asked whether they drink tea or coffee. 18 drink only tea, 12 drink both, 14 drink only coffee and 6 drink neither."),
   whole("A person who drinks coffee is chosen at random. Work out the probability that they also drink tea.", 2, sp=1)),
 G("h-sequences", [3], whole("Work out an expression for the nth term of the quadratic sequence 4, &nbsp;11, &nbsp;22, &nbsp;37, …", 3, sp=3)),
 G("h-fdp", [3], whole("Write 0.23̇ as a fraction in its simplest form.", 3, sp=2)),
 G("h-proportion", [3], whole("y is inversely proportional to x². When x = 4, y = 5. Work out the positive value of x when y = 20", 3, ans="x =", sp=2)),
 G("h-identities", [3], whole("Prove that (2n + 1)² − (2n − 1)² is a multiple of 8 for all integer values of n.", 3, ans="", lines=4)),
 G("h-functions", [2,2], stem("f(x) = 3x + 1 &nbsp;&nbsp;&nbsp; g(x) = x² − 2"), part("a", "Find gf(x). Give your answer in its simplest form.", 2), part("b", "Solve fg(x) = 10", 2, ans="x =")),
]
B = [
 G("h-area", [2], whole("A triangle has sides of 7 cm and 9 cm with an angle of 52° between them. Work out its area. Give your answer to 1 decimal place.", 2, ans="Answer ________ cm²", sp=1)),
 G("h-cosrule", [3], whole("For the same triangle, work out the length of the third side. Give your answer to 1 decimal place.", 3, ans="Answer ________ cm", sp=2)),
 G("h-sinerule", [3], whole("In triangle ABC, angle A = 48°, angle B = 67° and BC = 9.2 cm. Work out the length of AC. Give your answer to 1 decimal place.", 3, ans="Answer ________ cm", sp=2)),
 G("h-pythag", [3], whole("A cuboid measures 8 cm by 5 cm by 4 cm. Work out the length of its longest diagonal. Give your answer to 1 decimal place.", 3, ans="Answer ________ cm", sp=2)),
 G("h-trig", [3], whole("For the same cuboid, work out the angle between the longest diagonal and the 8 cm by 5 cm base. Give your answer to 1 decimal place.", 3, ans="Answer ________ °", sp=2)),
 G("h-histograms", [1,2], stem("The table shows information about some times."), T(("Time, t (s)", "Frequency", "Frequency density"), ("0 &lt; t ≤ 10", "15", "1.5"), ("10 &lt; t ≤ 15", "", "4.2"), w=[130, 100, 150], hc=False),
   part("a", "Work out the missing frequency.", 1, sp=0), part("b", "Estimate how many of the times were between 8 and 12 seconds.", 2)),
 G("h-bounds", [3,1], stem("A runner covers 120 m, correct to the nearest 5 m, in 14.2 seconds, correct to 1 decimal place."), part("a", "Work out the upper bound of her average speed. Give your answer to 2 decimal places.", 3, ans="Answer ________ m/s", sp=2),
   part("b", "Work out the lower bound of her average speed. Give your answer to 2 decimal places.", 1, ans="Answer ________ m/s", sp=1)),
 G("h-similar", [2,1], stem("Two cylinders are mathematically similar. Their heights are 6 cm and 9 cm."), part("a", "The smaller cylinder has a volume of 120 cm³. Work out the volume of the larger cylinder.", 2, ans="Answer ________ cm³"),
   part("b", "Write down the ratio of their surface areas.", 1, sp=0)),
 G("h-graphs", [3,1], stem("The graph of y = ab<sup>x</sup> passes through (0, 5) and (2, 45). b is positive."), part("a", "Work out the values of a and b.", 3, ans="a = ______ &nbsp; b =", sp=2), part("b", "Work out the value of y when x = 4", 1, ans="y =", sp=0)),
 G("h-solvequad", [3], whole("Solve 2x² − 5x − 4 = 0. Give your answers to 2 decimal places.", 3, ans="x = ____________ or x =", sp=3)),
 G("rearrange", [3], whole("Make x the subject of y = " + fr("2x + 3", "x − 1"), 3, ans="x =", sp=3)),
 G("h-trees", [3], whole("The probability that it rains on Monday is 0.3. If it rains on Monday, the probability that it rains on Tuesday is 0.6. If it does not rain on Monday, the probability that it rains on Tuesday is 0.2. Work out the probability that it rains on exactly one of the two days.", 3, sp=3)),
 G("h-congruence", [3], whole("ABCD is a parallelogram. Prove that triangle ABC is congruent to triangle CDA.", 3, ans="", lines=4)),
]
MS = [
 (1,"(a)","7√3","2","M1 4√3 or 3√3. A1 cao."), (1,"(b)","2√5","2","M1 × √5/√5. A1 cao."),
 (2,"(a)","(3x − 2)(x + 4)","2","M1 (3x ± a)(x ± b) with ab = 8. A1 cao."), (2,"(b)",fr(2,3)+", −4","1","Ft their factors."),
 (3,"(a)",cv(8,"−6"),"2","B1 each component."), (3,"(b)",cv("−5", 5),"1","c = b − a."),
 (4,"(a)","(x − 4)² − 13","2","B1 (x − 4)². B1 −13."), (4,"(b)","(4, −13)","1","Ft their (a)."),
 (5,"","35","3","M1 (2x + 10) + (3x − 5) = 180. A1 35. B1 reason: opposite angles of a cyclic quadrilateral add up to 180°."),
 (6,"","y = −½x + 5","3","B1 gradient −½. M1 substituting (4, 3). A1 oe."),
 (7,"",fr("x − 3", "x − 2"),"3","B1 (x − 3)(x + 3). B1 (x + 3)(x − 2). B1 cao."),
 (8,"",fr(12,26)+" = "+fr(6,13),"2","M1 denominator 26. A1 oe."),
 (9,"","2n² + n + 1","3","M1 second difference 4, so 2n². M1 residual sequence 2, 3, 4, … A1 cao."),
 (10,"",fr(7,30),"3","M1 100x − 10x = 21 (or 23.33… − 2.33…). A1 21/90. A1 7/30."),
 (11,"","2","3","M1 y = k/x². A1 k = 80. A1 cao."),
 (12,"","4n² + 4n + 1 − (4n² − 4n + 1) = 8n, a multiple of 8","3","M1 one expansion. M1 both, with the bracket handled. A1 8n with a conclusion."),
 (13,"(a)","9x² + 6x − 1","2","M1 (3x + 1)² − 2. A1 cao."), (13,"(b)","±√5","2","M1 3(x² − 2) + 1 = 10. A1 both."),
 (14,"","24.8","2","M1 ½ × 7 × 9 × sin 52. A1 24.8 (24.82…)."),
 (15,"","7.2","3","M1 7² + 9² − 2 × 7 × 9 × cos 52. A1 52.4… A1 7.2 (7.24…)."),
 (16,"","11.4","3","M1 AC/sin 67 = 9.2/sin 48. M1 rearranged. A1 11.4 (11.39…)."),
 (17,"","10.2","3","M1 8² + 5² + 4². M1 √105. A1 10.2 (10.24…)."),
 (18,"","23.0","3","M1 base diagonal √89. M1 tan<sup>−1</sup>(4/√89). A1 23.0 (22.97…)."),
 (19,"(a)","21","1",""), (19,"(b)","11.4 (accept 11)","2","M1 1.5 × 2 + 4.2 × 2. A1 cao."),
 (20,"(a)","8.66","3","B1 122.5 and 14.15 used. M1 122.5 ÷ 14.15. A1 8.66 (8.657…)."), (20,"(b)","8.25","1","117.5 ÷ 14.25."),
 (21,"(a)","405","2","M1 scale factor 1.5 and 1.5³. A1 cao."), (21,"(b)","4 : 9","1",""),
 (22,"(a)","a = 5, b = 3","3","B1 a = 5. M1 5b² = 45. A1 b = 3."), (22,"(b)","405","1",""),
 (23,"","3.14, −0.64","3","M1 correct substitution into the formula. M1 (5 ± √57)/4. A1 both."),
 (24,"",fr("y + 3", "y − 2"),"3","M1 xy − y = 2x + 3. M1 x(y − 2) = y + 3. A1 oe."),
 (25,"","0.26","3","M1 0.3 × 0.4. M1 0.7 × 0.2 and adding. A1 cao."),
 (26,"","AB = CD and BC = DA (opposite sides of a parallelogram), AC is common, so the triangles are congruent (SSS)","3","B1 two pairs of equal sides with reasons. B1 common side. B1 SSS stated."),
]
chk(A, B, MS)
