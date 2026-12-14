from qh import *
from sympy import symbols, Eq, solve, Rational as R
x = symbols("x")
META = {"tier": "Higher", "num": 7, "name": "Solving linear equations", "calc": False}
def s(e): return solve(e, x)[0]
assert s(Eq(7*x + 4, 39)) == 5 and s(Eq(x/3 - 2, 5)) == 21
assert s(Eq(15 - 4*x, 3)) == 3 and s(Eq(3*x + 20, 8)) == -4
assert s(Eq(9*x - 7, 4*x + 18)) == 5 and s(Eq(4*(x + 5), 7*x - 1)) == 7
assert s(Eq((3*x - 1)/4, x - 2)) == 7 and s(Eq(2*(x - 3), 10)) == 8
assert s(Eq(2*(3*x - 4) - (x + 2), 3*(x + 1) - 1)) == 6
assert s(Eq((x + 4)/3 + (x - 2)/4, 4))
assert s(Eq((x + 3)/2 - (x - 1)/5, 5)) == 11
assert s(Eq(2*x + 2*(x + 6), 3*x + 20)) == 8
assert s(Eq(x + 2*x + 2*x - 5, 50)) == 11
Q = [
 Q("Good", [2,2], stem("Solve"), part("a", "7x + 4 = 39", 2, ans="x ="), part("b", f"$\\dfrac{{x}}{{3}}$ − 2 = 5".replace("$\\dfrac{x}{3}$", fr("x","3")), 2, ans="x =")),
 Q("Good", [2,2], stem("Solve"), part("a", "15 − 4x = 3", 2, ans="x ="), part("b", "3x + 20 = 8", 2, ans="x =")),
 Q("Good", [2,2], stem("Solve"), part("a", "9x − 7 = 4x + 18", 2, ans="x ="), part("b", "2(x − 3) = 10", 2, ans="x =")),
 Q("Great", [3], stem("Solve"), whole("4(x + 5) = 7x − 1", 3, ans="x =", sp=2)),
 Q("Great", [3], stem("Solve"), whole(f"{fr('3x − 1','4')} = x − 2", 3, ans="x =", sp=2)),
 Q("Great", [3], stem("Solve"), whole("2(3x − 4) − (x + 2) = 3(x + 1) − 1", 3, ans="x =", sp=2)),
 Q("Killer", [4], stem("Solve"), whole(f"{fr('x + 3','2')} − {fr('x − 1','5')} = 5", 4, ans="x =", sp=3)),
 Q("Killer", [5], stem("A rectangle has length (x + 6) cm and width x cm.", "Its perimeter is the same as the perimeter of a triangle with sides x cm, x cm and (x + 20) cm."),
   whole("Work out the length of the rectangle.", 5, ans="Answer ________ cm", sp=3)),
 Q("Killer", [5], stem("Ali has x sweets. Ben has twice as many sweets as Ali. Cara has 5 fewer sweets than Ben.", "Altogether they have 50 sweets."),
   whole("How many sweets does Cara have?", 5, sp=3)),
 Q("Killer", [5], stem("Liz thinks of a number. She multiplies it by 4 and subtracts 7.", "Tom thinks of the same number. He adds 5 and then multiplies by 2.", "They both get the same answer."),
   whole("Work out the number they were thinking of.", 5, sp=3)),
]
assert s(Eq(4*x - 7, 2*(x + 5))) == R(17, 2)
MS = [
 (1,"(a)","x = 5","2","M1 7x = 35. A1 cao."), (1,"(b)","x = 21","2",f"M1 {fr('x','3')} = 7. A1 cao."),
 (2,"(a)","x = 3","2","M1 4x = 12 or −4x = −12. A1 cao."), (2,"(b)","x = −4","2","M1 3x = −12. A1 cao."),
 (3,"(a)","x = 5","2","M1 5x = 25. A1 cao."), (3,"(b)","x = 8","2","M1 2x − 6 = 10 or x − 3 = 5. A1 cao."),
 (4,"","x = 7","3","M1 4x + 20. M1 21 = 3x. A1 cao."),
 (5,"","x = 7","3","M1 3x − 1 = 4(x − 2). M1 3x − 1 = 4x − 8. A1 cao."),
 (6,"","x = 6","3","M1 6x − 8 − x − 2 (= 5x − 10). M1 5x − 10 = 3x + 2. A1 cao."),
 (7,"","x = 11","4","M1 multiply every term by 10. M1 5(x + 3) − 2(x − 1) = 50. M1 3x + 17 = 50. A1 cao."),
 (8,"","14 cm","5","M1 2x + 2(x + 6) or 4x + 12. M1 x + x + x + 20 (= 3x + 20). M1 4x + 12 = 3x + 20. A1 x = 8. A1 14."),
 (9,"","17","5","M1 2x for Ben. M1 2x − 5 for Cara. M1 5x − 5 = 50. A1 x = 11. A1 Cara 17."),
 (10,"",f"8.5 (or {fr(17,2)})","5","M1 4n − 7. M1 2(n + 5). M1 4n − 7 = 2n + 10. M1 2n = 17. A1 8.5."),
]
check(Q, MS)
