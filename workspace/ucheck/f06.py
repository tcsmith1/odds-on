from qh import *
from sympy import symbols, solve, Rational as R
META = {"tier": "Foundation", "num": 6, "name": "Solving equations", "calc": False}
x = symbols("x")
S = lambda e: solve(e, x)
assert S(x+7-12) == [5] and S(4*x-28) == [7] and S(x/3-6) == [18] and S(2*x+5-17) == [6] and S(6-x-2) == [4]
assert S(5*x-3-22) == [5] and S(x/4+1-3) == [8] and S(3*(x+4)-27) == [5] and S(7*x+2-3*x-18) == [4]
assert S((x+5)/2-9) == [13] and S(10-2*x-4) == [3] and S(x+2*x+3*x-180) == [30]
assert S(4*(2*x-1)-3*(x+2)) == [2] and S(2*(2*x+3)+2*x-36) == [5] and 13*5 == 65
assert S(x+x+3+2*x-47) == [11] and S((3*x-1)/4-(x-2)) == [7] and S(x/2+x/3-10) == [12]
Q = [
 Q("Good", [1,1,1], stem("Solve"), part("a", "x + 7 = 12", 1, ans="x =", sp=0), part("b", "4x = 28", 1, ans="x =", sp=0), part("c", fr("x", 3) + " = 6", 1, ans="x =", sp=0)),
 Q("Good", [2,1], stem("Solve"), part("a", "2x + 5 = 17", 2, ans="x ="), part("b", "6 − x = 2", 1, ans="x =", sp=0)),
 Q("Good", [2,2], stem("Solve"), part("a", "5x − 3 = 22", 2, ans="x ="), part("b", fr("x", 4) + " + 1 = 3", 2, ans="x =")),
 Q("Great", [2,2], stem("Solve"), part("a", "3(x + 4) = 27", 2, ans="x ="), part("b", "7x + 2 = 3x + 18", 2, ans="x =")),
 Q("Great", [2,2], stem("Solve"), part("a", fr("x + 5", 2) + " = 9", 2, ans="x ="), part("b", "10 − 2x = 4", 2, ans="x =")),
 Q("Great", [3,1], stem("The angles in a triangle are x°, 2x° and 3x°."), part("a", "Form an equation and solve it to find x.", 3, ans="x =", sp=2), part("b", "Write down the size of the largest angle.", 1, ans="Answer ________ °", sp=0)),
 Q("Killer", [3], whole("Solve 4(2x − 1) = 3(x + 2)", 3, ans="x =", sp=3)),
 Q("Killer", [3,2], stem("A rectangle has length (2x + 3) cm and width x cm. Its perimeter is 36 cm."), part("a", "Work out the value of x.", 3, ans="x =", sp=2), part("b", "Work out the area of the rectangle.", 2, ans="Answer ________ cm²")),
 Q("Killer", [1,3], stem("Amy is x years old. Ben is 3 years older than Amy. Cara is twice as old as Amy."), part("a", "Write an expression, in terms of x, for the total of their ages.", 1, sp=1),
   part("b", "The total of their ages is 47. How old is Cara?", 3, ans="Answer ________ years", sp=2)),
 Q("Killer", [3,3], stem("Solve"), part("a", fr("3x − 1", 4) + " = x − 2", 3, ans="x =", sp=2), part("b", fr("x", 2) + " + " + fr("x", 3) + " = 10", 3, ans="x =", sp=2)),
]
MS = [
 (1,"(a)","5","1",""), (1,"(b)","7","1",""), (1,"(c)","18","1",""),
 (2,"(a)","6","2","M1 2x = 12. A1 cao."), (2,"(b)","4","1",""),
 (3,"(a)","5","2","M1 5x = 25. A1 cao."), (3,"(b)","8","2","M1 x/4 = 2. A1 cao."),
 (4,"(a)","5","2","M1 3x + 12 = 27 or x + 4 = 9. A1 cao."), (4,"(b)","4","2","M1 4x = 16. A1 cao."),
 (5,"(a)","13","2","M1 x + 5 = 18. A1 cao."), (5,"(b)","3","2","M1 2x = 6 or −2x = −6. A1 cao."),
 (6,"(a)","x = 30","3","M1 x + 2x + 3x = 180. M1 6x = 180. A1 cao."), (6,"(b)","90°","1","Ft 3 × their x."),
 (7,"","2","3","M1 8x − 4 = 3x + 6. M1 5x = 10. A1 cao."),
 (8,"(a)","5","3","M1 2(2x + 3) + 2x = 36. M1 6x + 6 = 36. A1 cao."), (8,"(b)","65 cm²","2","M1 13 × 5 (ft their x). A1 cao."),
 (9,"(a)","4x + 3","1","Accept x + x + 3 + 2x."), (9,"(b)","22","3","M1 4x + 3 = 47. A1 x = 11. A1 22."),
 (10,"(a)","7","3","M1 3x − 1 = 4(x − 2). M1 3x − 1 = 4x − 8. A1 cao."), (10,"(b)","12","3","M1 × 6: 3x + 2x = 60. M1 5x = 60. A1 cao."),
]
check(Q, MS)
