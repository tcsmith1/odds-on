from qh import *
from sympy import symbols, solve, Rational as R
import ufigs; ufigs.u17_nl(); ufigs.u17_blank()
x = symbols("x")
META = {"tier": "Higher", "num": 17, "name": "Linear inequalities", "calc": False}
def lo(e): return solve(e, x).as_set()
assert lo(5*x + 2 > 27).inf == 5 and lo(x/4 - 3 <= 2).sup == 20
assert [n for n in range(-5, 6) if -2 < n <= 3] == [-1, 0, 1, 2, 3] and max(n for n in range(0, 10) if 3*n < 20) == 6 and 2*4 + 1 >= 9
assert lo(8*x - 5 < 3*x + 20).sup == 5 and lo(7 - 3*x >= 19).sup == -4
assert [n for n in range(-10, 10) if -5 <= 2*n + 3 < 11] == [-4, -3, -2, -1, 0, 1, 2, 3]
assert lo(3*(x - 2) >= x + 4).inf == 5
assert int((25 - 3.5)/1.8) == 11 and 3.5 + 1.8*12 > 25
assert [n for n in range(-10, 20) if 3*n - 1 > 8 and 2*n + 5 <= 19] == [4, 5, 6, 7]
assert lo((x + 1)/3 > (x - 2)/2).sup == 8
assert [n for n in range(0, 20) if 2*(2*n + 3) + 2*n <= 48 and 2*n + 3 > 12] == [5, 6, 7]
Q = [
 Q("Good", [1,1,1], img("u17_nl", 80), part("a", "Write down the inequality shown on the number line.", 1, sp=0), part("b", "List the integers that satisfy the inequality.", 1, sp=0),
   part("c", "Show the inequality x > 1 on the number line below.", 1, ans="", sp=0), img("u17_blank", 55)),
 Q("Good", [2,2], stem("Solve"), part("a", "5x + 2 > 27", 2, ans=""), part("b", f"{fr('x','4')} − 3 ≤ 2", 2, ans="")),
 Q("Good", [1,1,1], part("a", "n is an integer and −2 < n ≤ 3. List all the possible values of n.", 1, sp=0),
   part("b", "Write down the largest integer that satisfies 3x < 20", 1, sp=0), part("c", "Is x = 4 a solution of 2x + 1 ≥ 9? Show how you decide.", 1, lines=1)),
 Q("Great", [2,2], stem("Solve"), part("a", "8x − 5 < 3x + 20", 2, ans=""), part("b", "7 − 3x ≥ 19", 2, ans="")),
 Q("Great", [2,1,1], stem("−5 ≤ 2x + 3 < 11"), part("a", "Solve the inequality.", 2, ans=""), part("b", "List the integers that satisfy the inequality.", 1, sp=0),
   part("c", "How many integers satisfy the inequality?", 1, sp=0)),
 Q("Great", [3,1], part("a", "Solve 3(x − 2) ≥ x + 4", 3, ans="", sp=2), part("b", "Write down the smallest integer that satisfies 3(x − 2) ≥ x + 4", 1, sp=0)),
 Q("Killer", [4,1], stem("A taxi charges £3.50 plus £1.80 for each mile. Dan has £25."),
   part("a", "Form and solve an inequality to work out the greatest whole number of miles Dan can travel.", 4, sp=3),
   part("b", "Explain why your answer is not 12, even though 21.5 ÷ 1.8 = 11.9…", 1, lines=1)),
 Q("Killer", [4], stem("x satisfies both 3x − 1 > 8 and 2x + 5 ≤ 19"), whole("List all the possible integer values of x.", 4, sp=3)),
 Q("Killer", [3,1], part("a", f"Solve {fr('x + 1','3')} > {fr('x − 2','2')}", 3, ans="", sp=2), part("b", "Write down the largest integer that satisfies the inequality.", 1, sp=0)),
 Q("Killer", [5], stem("A rectangle has length (2x + 3) cm and width x cm, where x is an integer.", "Its perimeter is at most 48 cm. Its length is more than 12 cm."),
   whole("Work out all the possible values of x.", 5, sp=3)),
]
MS = [
 (1,"(a)","−3 ≤ x < 4","1",""), (1,"(b)","−3, −2, −1, 0, 1, 2, 3","1",""), (1,"(c)","Open circle at 1, arrow to the right","1",""),
 (2,"(a)","x > 5","2","M1 5x > 25. A1 cao."), (2,"(b)","x ≤ 20","2","M1 "+fr('x','4')+" ≤ 5. A1 cao."),
 (3,"(a)","−1, 0, 1, 2, 3","1",""), (3,"(b)","6","1",""), (3,"(c)","Yes: 2 × 4 + 1 = 9, and 9 ≥ 9","1",""),
 (4,"(a)","x < 5","2","M1 5x < 25. A1 cao."), (4,"(b)","x ≤ −4","2","M1 −3x ≥ 12 or 7 − 19 ≥ 3x. A1 cao (sign must be correct)."),
 (5,"(a)","−4 ≤ x < 4","2","M1 −8 ≤ 2x < 8. A1 cao."), (5,"(b)","−4, −3, −2, −1, 0, 1, 2, 3","1","Ft their (a)."), (5,"(c)","8","1","Ft their (b)."),
 (6,"(a)","x ≥ 5","3","M1 3x − 6. M1 2x ≥ 10. A1 cao."), (6,"(b)","5","1",""),
 (7,"(a)","11 miles","4","M1 3.50 + 1.80m ≤ 25. M1 1.80m ≤ 21.50. A1 m ≤ 11.9… A1 11."), (7,"(b)","12 miles would cost £25.10, more than £25","1",""),
 (8,"","4, 5, 6, 7","4","M1 x > 3. M1 x ≤ 7. A1 3 < x ≤ 7. A1 integers."),
 (9,"(a)","x < 8","3","M1 2(x + 1) > 3(x − 2). M1 2x + 2 > 3x − 6. A1 cao."), (9,"(b)","7","1",""),
 (10,"","5, 6, 7","5","M1 2(2x + 3) + 2x ≤ 48. A1 x ≤ 7. M1 2x + 3 > 12. A1 x > 4.5. A1 5, 6, 7."),
]
check(Q, MS)
