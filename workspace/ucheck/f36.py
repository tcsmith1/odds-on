from qh import *
from sympy import symbols, expand
x, n = symbols("x n")
META = {"tier": "Foundation", "part": "Part 2", "num": 36, "name": "Algebraic reasoning: show that", "calc": False}
E = lambda p, q: expand(p - q) == 0
assert all((o1 + o2) % 2 == 0 for o1 in (1, 3, 5) for o2 in (1, 7)) and (2*3) % 2 == 0 and (3*5) % 2 == 1 and (2 + 4) % 2 == 0
assert E(3*(x + 4) + 2*(x - 1), 5*x + 10) and E(5*(x + 2), 5*x + 10) and E(2*(3*n + 4), 6*n + 8)
assert (5*2 + 1) % 2 == 1 and (5*1 + 1) % 2 == 0
x0 = 35; assert x0 + (2*x0 + 10) + (3*x0 - 40) == 180 and sorted([x0, 2*x0 + 10, 3*x0 - 40]) == [35, 65, 80]
assert E(2*(2*x + 1) + 2*(x + 3), 6*x + 8)
assert E(n + (n + 1) + (n + 2), 3*(n + 1)) and E(n + (n + 1) + (n + 2) + (n + 3), 4*n + 6)
assert E((2*n + 1) + (2*n + 3), 4*(n + 1))
Q = [
 Q("Good", [1,1,1,1], stem("Is each answer always odd or always even?"), part("a", "odd + odd", 1, sp=0), part("b", "even × odd", 1, sp=0), part("c", "odd × odd", 1, sp=0), part("d", "even + even", 1, sp=0)),
 Q("Good", [1,1,1,1], stem("Give a counter-example to show that each statement is false."), part("a", "All prime numbers are odd.", 1, sp=0),
   part("b", "Multiplying a number always makes it bigger.", 1, sp=0), part("c", "The square of a number is always bigger than the number.", 1, sp=0),
   part("d", "A quadrilateral with four equal sides must be a square.", 1, sp=0)),
 Q("Good", [2,1], stem("n is a whole number."), part("a", "Explain why 3n + 3 is always a multiple of 3.", 2, ans="", lines=2), part("b", "Is 4n + 2 always even? Explain.", 1, ans="", lines=1)),
 Q("Great", [2,1], part("a", "Show that 3(x + 4) + 2(x − 1) simplifies to 5x + 10", 2, ans="", sp=2), part("b", "Hence explain why 3(x + 4) + 2(x − 1) is a multiple of 5 when x is a whole number.", 1, ans="", lines=1)),
 Q("Great", [2,1,1], stem("n is a whole number."), part("a", "Show that 2(3n + 4) is always even.", 2, ans="", sp=1), part("b", "Explain why 2n + 1 is always odd.", 1, ans="", lines=1),
   part("c", "Is 5n + 1 always, sometimes or never odd? Give a reason.", 1, ans="", lines=1)),
 Q("Great", [1,1,1,1], stem("Write <b>always</b>, <b>sometimes</b> or <b>never</b> true for each statement."), part("a", "n + 5 is bigger than n", 1, sp=0), part("b", "2n is bigger than n", 1, sp=0),
   part("c", "n² is negative", 1, sp=0), part("d", "x + x = 2x", 1, sp=0)),
 Q("Killer", [3,1,1], stem("The angles of a triangle are x°, (2x + 10)° and (3x − 40)°."), part("a", "Show that x = 35", 3, ans="", sp=2),
   part("b", "Is the triangle isosceles? Give a reason.", 1, ans="", lines=1), part("c", "Write down the size of the largest angle.", 1, sp=0)),
 Q("Killer", [2,2], stem("A rectangle has length (2x + 1) cm and width (x + 3) cm."), part("a", "Show that its perimeter is (6x + 8) cm.", 2, ans="", sp=2),
   part("b", "A square has the same perimeter as the rectangle. Write an expression for the side length of the square.", 2)),
 Q("Killer", [3,2], part("a", "Show that the sum of any three consecutive whole numbers is a multiple of 3.", 3, ans="", sp=3),
   part("b", "Show that the sum of four consecutive whole numbers is never a multiple of 4.", 2, ans="", sp=2)),
 Q("Killer", [4], whole("Show that the sum of two consecutive odd numbers is always a multiple of 4.", 4, ans="", sp=3)),
]
MS = [
 (1,"(a)","Even","1",""), (1,"(b)","Even","1",""), (1,"(c)","Odd","1",""), (1,"(d)","Even","1",""),
 (2,"(a)","2","1",""), (2,"(b)","e.g. 10 × 0.5 = 5","1",""), (2,"(c)","e.g. 0.5² = 0.25 or 1² = 1","1",""), (2,"(d)","A rhombus","1",""),
 (3,"(a)","3n + 3 = 3(n + 1)","2","M1 factorises. A1 3 × a whole number."), (3,"(b)","Yes: 4n + 2 = 2(2n + 1)","1",""),
 (4,"(a)","Shown","2","M1 3x + 12 + 2x − 2. A1 5x + 10."), (4,"(b)","5x + 10 = 5(x + 2)","1",""),
 (5,"(a)","2(3n + 4) = 2 × whole number, so even","2","M1 6n + 8 or 2 × (…). A1 conclusion."), (5,"(b)","2n is even, so 2n + 1 is odd","1",""), (5,"(c)","Sometimes: odd when n is even (e.g. n = 2 gives 11), even when n is odd","1",""),
 (6,"(a)","Always","1",""), (6,"(b)","Sometimes","1",""), (6,"(c)","Never","1",""), (6,"(d)","Always","1",""),
 (7,"(a)","Shown","3","M1 x + 2x + 10 + 3x − 40 = 180. M1 6x − 30 = 180. A1 x = 35."), (7,"(b)","No: angles 35°, 80°, 65° are all different","1",""), (7,"(c)","80°","1",""),
 (8,"(a)","Shown","2","M1 2(2x + 1) + 2(x + 3). A1 6x + 8."), (8,"(b)","(6x + 8) ÷ 4 = 1.5x + 2","2","M1 divides by 4. A1 oe."),
 (9,"(a)","n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1)","3","M1 three consecutive in algebra. M1 3n + 3. A1 3(n + 1)."),
 (9,"(b)","4n + 6 = 4(n + 1) + 2: always 2 more than a multiple of 4","2","M1 4n + 6. A1 explanation."),
 (10,"","(2n + 1) + (2n + 3) = 4n + 4 = 4(n + 1)","4","B1 an odd number as 2n + 1. B1 the next as 2n + 3. M1 adds: 4n + 4. A1 4(n + 1), a multiple of 4."),
]
check(Q, MS)
