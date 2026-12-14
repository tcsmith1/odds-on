from qh import *
from sympy import symbols, solve_univariate_inequality as sui, Interval, oo, S
x = symbols("x", real=True)
META = {"tier": "Foundation", "part": "Part 2", "num": 49, "name": "Inequalities", "calc": False}
I = lambda e: sui(e, x, relational=False)
assert [n for n in range(-5, 6) if -3 < n <= 2] == [-2, -1, 0, 1, 2] and max(n for n in range(10) if n < 4.5) == 4 and min(n for n in range(-5, 5) if n > -2.5) == -2
assert I(x + 4 > 9) == Interval.open(5, oo) and I(3*x <= 12) == Interval(-oo, 4) and I(x/2 >= 3) == Interval(6, oo) and I(x - 7 < -2) == Interval.open(-oo, 5)
assert I(4*x - 3 > 13) == Interval.open(4, oo) and I(5*x + 2 <= 3*x + 10) == Interval(-oo, 4)
assert I(3*(x - 2) < 12) == Interval.open(-oo, 6) and I(2*x + 1 > -5).intersect(I(2*x + 1 <= 9)) == Interval.Lopen(-3, 4)
assert I(2*(x + 3) + 10 < 40) == Interval.open(-oo, 12) and max(n for n in range(1, 20) if 2*(n + 3) + 10 < 40) == 11
assert max(n for n in range(30) if 4.5 + 1.2*n <= 20) == 12 and round(20 - 4.5 - 12*1.2, 2) == 1.1
assert [n for n in range(-5, 20) if 3*n - 2 > 7 and n + 5 <= 11] == [4, 5, 6]
assert I(7 - 2*x >= 1) == Interval(-oo, 3) and min(n for n in range(10) if 5*n > 23) == 5 and I(x/3 + 2 > 5) == Interval.open(9, oo)
Q = [
 Q("Good", [1,1,1,1], stem("Write down the inequality shown on each number line."), img("nf49_read", 230),
   part("a", "", 1, sp=0), part("b", "", 1, sp=0), part("c", "", 1, sp=0), part("d", "", 1, sp=0)),
 Q("Good", [2,1,1], part("a", "List all the integers n such that −3 < n ≤ 2", 2, sp=0), part("b", "Write down the largest integer n such that n < 4.5", 1, sp=0),
   part("c", "Write down the smallest integer n such that n > −2.5", 1, sp=0)),
 Q("Good", [1,1,1,1], stem("Solve"), part("a", "x + 4 > 9", 1, sp=0), part("b", "3x ≤ 12", 1, sp=0), part("c", fr("x", "2") + " ≥ 3", 1, sp=0), part("d", "x − 7 < −2", 1, sp=0)),
 Q("Great", [2,2], stem("Solve"), part("a", "4x − 3 > 13", 2), part("b", "5x + 2 ≤ 3x + 10", 2)),
 Q("Great", [2,2], stem("Solve"), part("a", "3(x − 2) < 12", 2), part("b", "−5 < 2x + 1 ≤ 9", 2)),
 Q("Great", [1,1,1], stem("Show each inequality on a number line."), part("a", "x > 2", 1, ans="", sp=0), part("b", "x ≤ −1", 1, ans="", sp=0), part("c", "−1 < x ≤ 3", 1, ans="", sp=0), img("nf49_blank", 170)),
 Q("Killer", [3,1], stem("A rectangle is (x + 3) cm long and 5 cm wide. Its perimeter is less than 40 cm."),
   part("a", "Write an inequality in x and solve it.", 3), part("b", "x is a whole number. Write down the largest possible value of x.", 1, sp=0)),
 Q("Killer", [3,1], stem("Sam has £20. He buys a book for £4.50 and some pens that cost £1.20 each."),
   part("a", "Work out the greatest number of pens he can buy.", 3), part("b", "How much money does he have left?", 1, ans="£", sp=0)),
 Q("Killer", [4], whole("x is an integer. &nbsp; 3x − 2 > 7 &nbsp; and &nbsp; x + 5 ≤ 11<br>Work out all the possible values of x.", 4, sp=3)),
 Q("Killer", [2,1,1,1], part("a", "Solve 7 − 2x ≥ 1", 2), part("b", "Jo says the answer to (a) is x ≥ 3. Explain her mistake.", 1, ans="", lines=1),
   part("c", "Write down the smallest integer n such that 5n > 23", 1, sp=0), part("d", "Solve " + fr("x", "3") + " + 2 > 5", 1, sp=0)),
]
MS = [
 (1,"(a)","x > −1","1",""), (1,"(b)","x ≤ 3","1",""), (1,"(c)","−2 ≤ x < 4","1",""), (1,"(d)","x ≥ 0","1",""),
 (2,"(a)","−2, −1, 0, 1, 2","2","B2 all five, no extras. B1 four correct, or includes −3."), (2,"(b)","4","1",""), (2,"(c)","−2","1",""),
 (3,"(a)","x > 5","1",""), (3,"(b)","x ≤ 4","1",""), (3,"(c)","x ≥ 6","1",""), (3,"(d)","x < 5","1",""),
 (4,"(a)","x > 4","2","M1 4x > 16. A1 cao."), (4,"(b)","x ≤ 4","2","M1 2x ≤ 8. A1 cao."),
 (5,"(a)","x < 6","2","M1 3x − 6 < 12 or x − 2 < 4. A1 cao."), (5,"(b)","−3 < x ≤ 4","2","M1 −6 < 2x ≤ 8. A1 cao."),
 (6,"(a)","Open circle at 2, arrow right","1",""), (6,"(b)","Closed circle at −1, arrow left","1",""), (6,"(c)","Open at −1, closed at 3, joined","1",""),
 (7,"(a)","2(x + 3) + 10 < 40, so x < 12","3","M1 perimeter 2(x + 3) + 2 × 5. M1 2x + 16 < 40. A1 x < 12."), (7,"(b)","11","1",""),
 (8,"(a)","12","3","M1 20 − 4.50 = 15.50. M1 15.50 ÷ 1.20 = 12.9… A1 12."), (8,"(b)","£1.10","1",""),
 (9,"","4, 5, 6","4","M1 3x > 9. A1 x > 3. M1 x ≤ 6. A1 4, 5, 6."),
 (10,"(a)","x ≤ 3","2","M1 −2x ≥ −6 or 6 ≥ 2x. A1 cao."), (10,"(b)","Dividing by −2 reverses the inequality (or rearrange to keep x positive)","1",""), (10,"(c)","5","1",""), (10,"(d)","x > 9","1",""),
]
check(Q, MS)
