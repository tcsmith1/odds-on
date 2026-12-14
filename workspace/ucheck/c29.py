from qh import *
from sympy import sqrt, expand, nsimplify, radsimp, simplify, Rational as R, symbols, solve
META = {"tier": "Higher", "num": 29, "name": "Surds", "calc": False}
assert sqrt(50) == 5*sqrt(2) and sqrt(12)*sqrt(3) == 6 and sqrt(48) == 4*sqrt(3)
assert sqrt(20)+sqrt(45) == 5*sqrt(5) and sqrt(75)-sqrt(27) == 2*sqrt(3)
assert radsimp(6/sqrt(3)) == 2*sqrt(3) and radsimp(sqrt(2)/sqrt(6)) == sqrt(3)/3
assert expand((3+sqrt(2))*(3-sqrt(2))) == 7 and expand((2+sqrt(3))**2) == 7+4*sqrt(3)
assert simplify(radsimp(4/(3-sqrt(5))) - (3+sqrt(5))) == 0
assert expand((sqrt(5)+1)*(sqrt(5)-1)) == 4 and expand(2*(2*sqrt(5))) == 4*sqrt(5) and sqrt(expand((sqrt(5)+1)**2+(sqrt(5)-1)**2)) == 2*sqrt(3)
assert expand((sqrt(8)+sqrt(18))**2) == 50
assert sqrt(3+6) == 3 and R(1,2)*sqrt(3)*sqrt(6) == 3*sqrt(2)/2
assert expand(radsimp((5+sqrt(3))/(2-sqrt(3)))) == 13+7*sqrt(3)
x = symbols("x"); assert radsimp(solve(x*sqrt(2)+3-(x*sqrt(8)-1))[0]) == 2*sqrt(2)
assert sqrt(27)+sqrt(75)-sqrt(12) == 6*sqrt(3)
Q = [
 Q("Good", [1,1,1], stem("Simplify"), part("a", rt(50), 1, sp=0), part("b", rt(12) + " × " + rt(3), 1, sp=0), part("c", rt(48), 1, sp=0)),
 Q("Good", [2,2], stem("Simplify"), part("a", rt(20) + " + " + rt(45), 2), part("b", rt(75) + " − " + rt(27), 2)),
 Q("Good", [2,2], stem("Rationalise the denominator and simplify"), part("a", fr(6, rt(3)), 2), part("b", fr(rt(2), rt(6)), 2)),
 Q("Great", [2,2], stem("Expand and simplify"), part("a", "(3 + " + rt(2) + ")(3 − " + rt(2) + ")", 2), part("b", "(2 + " + rt(3) + ")²", 2)),
 Q("Great", [3], whole("Rationalise the denominator and simplify " + fr(4, "3 − " + rt(5)), 3, sp=3)),
 Q("Great", [2,1,2], stem("A rectangle has length (" + rt(5) + " + 1) cm and width (" + rt(5) + " − 1) cm."), part("a", "Work out the area of the rectangle.", 2, ans="Answer ________ cm²"),
   part("b", "Work out the perimeter of the rectangle. Give your answer in its simplest form.", 1, ans="Answer ________ cm", sp=1), part("c", "Work out the length of a diagonal of the rectangle. Give your answer in its simplest form.", 2, ans="Answer ________ cm", sp=2)),
 Q("Killer", [3], whole("Show that (" + rt(8) + " + " + rt(18) + ")² = 50", 3, ans="", lines=4)),
 Q("Killer", [2,2], stem("A right-angled triangle has shorter sides of length " + rt(3) + " cm and " + rt(6) + " cm."), part("a", "Work out the length of the hypotenuse.", 2, ans="Answer ________ cm"),
   part("b", "Work out the area of the triangle. Give your answer in the form " + fr("a" + rt("b"), "c") + ".", 2, ans="Answer ________ cm²")),
 Q("Killer", [4], whole("Write " + fr("5 + " + rt(3), "2 − " + rt(3)) + " in the form a + b" + rt(3) + ", where a and b are integers.", 4, sp=3)),
 Q("Killer", [4,2], part("a", "Solve x" + rt(2) + " + 3 = x" + rt(8) + " − 1<br>Give your answer in the form a" + rt(2) + ".", 4, ans="x =", sp=3), part("b", "Simplify " + rt(27) + " + " + rt(75) + " − " + rt(12), 2)),
]
MS = [
 (1,"(a)","5√2","1",""), (1,"(b)","6","1",""), (1,"(c)","4√3","1",""),
 (2,"(a)","5√5","2","M1 2√5 or 3√5. A1 cao."), (2,"(b)","2√3","2","M1 5√3 or 3√3. A1 cao."),
 (3,"(a)","2√3","2","M1 × √3/√3. A1 cao."), (3,"(b)",fr("√3", 3),"2","M1 √(2/6) = 1/√3, or × √6/√6 giving √12/6. A1 oe."),
 (4,"(a)","7","2","M1 9 − 3√2 + 3√2 − 2. A1 cao."), (4,"(b)","7 + 4√3","2","M1 4 + 2√3 + 2√3 + 3. A1 cao."),
 (5,"","3 + √5","3","M1 × (3 + √5)/(3 + √5). M1 denominator 9 − 5 = 4. A1 cao."),
 (6,"(a)","4","2","M1 5 − √5 + √5 − 1. A1 cao."), (6,"(b)","4√5","1",""), (6,"(c)","2√3","2","M1 (√5 + 1)² + (√5 − 1)² = 12. A1 cao."),
 (7,"","√8 = 2√2 and √18 = 3√2, so the sum is 5√2 and (5√2)² = 25 × 2 = 50","3","M1 one surd simplified. M1 5√2. A1 fully shown. Alternative: M1 8 + 2√144 + 18. M1 2√144 = 24. A1."),
 (8,"(a)","3 cm","2","M1 (√3)² + (√6)² = 9. A1 cao."), (8,"(b)",fr("3√2", 2),"2","M1 ½ × √18. A1 cao."),
 (9,"","13 + 7√3","4","M1 × (2 + √3)/(2 + √3). M1 denominator 1. M1 numerator 10 + 5√3 + 2√3 + 3. A1 cao."),
 (10,"(a)","2√2","4","M1 √8 = 2√2. M1 √2 x = 4. M1 x = 4/√2. A1 2√2."), (10,"(b)","6√3","2","M1 3√3, 5√3, 2√3 (two correct). A1 cao."),
]
check(Q, MS)
