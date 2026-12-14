from qh import *
from sympy import symbols, expand
x, n = symbols("x n")
META = {"tier": "Higher", "part": "Part 2", "num": 34, "name": "Identities & equivalence", "calc": False}
E = lambda a, b: expand(a - b) == 0
assert E(5*(x + 7), 5*x + 35) and E(4*(2*x - 3), 8*x - 12) and E(3*(x + 4) + 8, 3*x + 20)
assert E(2*(x + 4) + 3*(x + 2), 5*x + 14) and E(4*(2*x - 5), 8*x - 20)
assert E(4*(2*x + 5) + 3, 8*x + 23) and E(2*x*(x - 3) + 4*(x + 5), 2*x**2 - 2*x + 20)
assert E(3*(4*x + 2) + 2*(x + 5), 14*x + 16) and E(x*(5*x + 4) + 3*(x + 2), 5*x**2 + 7*x + 6)
assert E((x + 5)*(x + 4), x**2 + 9*x + 20) and E((x + 7)*(x - 3), x**2 + 4*x - 21)
assert E((2*x - 5)*(x + 4), 2*x**2 + 3*x - 20)
assert E((n + 3)**2 - (n - 1)*(n + 7), 16)
assert E(2*(x - 3)**2 + 5, 2*x**2 - 12*x + 23)
Q = [
 Q("Good", [2], stem("Write <b>identity</b>, <b>equation</b>, <b>formula</b> or <b>expression</b> next to each."),
   T(["3(x + 2) ≡ 3x + 6", ""], ["3x + 2 = 11", ""], ["v = u + at", ""], ["5x − 2y", ""], w=[220, 200], hr=False, hc=True), '<div class="mkrow">' + mk(2) + "</div>"),
 Q("Good", [1,1,1], stem("Work out the value of a in each identity."), part("a", "5(x + a) ≡ 5x + 35", 1, ans="a =", sp=0),
   part("b", "a(2x − 3) ≡ 8x − 12", 1, ans="a =", sp=0), part("c", "3(x + 4) + a ≡ 3x + 20", 1, ans="a =", sp=0)),
 Q("Good", [2,2], part("a", "2(x + 4) + 3(x + b) ≡ 5x + 14 &nbsp;&nbsp; Work out the value of b.", 2, ans="b =", sp=1),
   part("b", "4(2x − b) ≡ ax − 20 &nbsp;&nbsp; Work out the values of a and b.", 2, ans="a = ________ &nbsp; b =", sp=1)),
 Q("Great", [3], whole("a(2x + 5) + b ≡ 8x + 23 &nbsp;&nbsp; Work out the values of a and b.", 3, ans="a = ________ &nbsp; b =", sp=2)),
 Q("Great", [3], whole("ax² + bx + c ≡ 2x(x − 3) + 4(x + 5) &nbsp;&nbsp; Work out the values of a, b and c.", 3, ans="a = ______ &nbsp; b = ______ &nbsp; c =", sp=2)),
 Q("Great", [3,3], stem("Work out the value of each letter."), part("a", "3(ax + 2) + 2(x + b) ≡ 14x + 16", 3, ans="a = ________ &nbsp; b =", sp=2),
   part("b", "x(ax + b) + c(x + 2) ≡ 5x² + 7x + 6", 3, ans="a = ______ &nbsp; b = ______ &nbsp; c =", sp=2)),
 Q("Killer", [3,3], stem("Work out the values of a and b."), part("a", "(x + a)(x + 4) ≡ x² + bx + 20", 3, ans="a = ________ &nbsp; b =", sp=2),
   part("b", "(x + a)(x − 3) ≡ x² + bx − 21", 3, ans="a = ________ &nbsp; b =", sp=2)),
 Q("Killer", [4], stem("(2x + a)(x − b) ≡ 2x² + 3x − 20, &nbsp; where a and b are integers."), whole("Work out the values of a and b.", 4, ans="a = ________ &nbsp; b =", sp=3)),
 Q("Killer", [3], whole("Show that &nbsp; (n + 3)² − (n − 1)(n + 7) ≡ 16", 3, ans="", sp=3)),
 Q("Killer", [4,2], stem("a(x − b)² + c ≡ 2x² − 12x + 23"), part("a", "Work out the values of a, b and c.", 4, ans="a = ______ &nbsp; b = ______ &nbsp; c =", sp=3),
   part("b", "Hence write down the minimum value of 2x² − 12x + 23, and the value of x where it occurs.", 2, ans="minimum ________ &nbsp; at x =", sp=1)),
]
MS = [
 (1,"","identity; equation; formula; expression","2","B2 all four correct. B1 two or three correct."),
 (2,"(a)","7","1",""), (2,"(b)","4","1",""), (2,"(c)","8","1",""),
 (3,"(a)","b = 2","2","M1 8 + 3b = 14. A1 cao."), (3,"(b)","a = 8, b = 5","2","B1 a = 8. B1 b = 5."),
 (4,"","a = 4, b = 3","3","M1 2a = 8. A1 a = 4. A1 b = 3."),
 (5,"","a = 2, b = −2, c = 20","3","M1 2x² − 6x + 4x + 20. A1 two correct. A1 all three."),
 (6,"(a)","a = 4, b = 5","3","M1 3ax + 6 + 2x + 2b. A1 a = 4. A1 b = 5."), (6,"(b)","a = 5, b = 4, c = 3","3","M1 ax² + (b + c)x + 2c. A1 a = 5 and c = 3. A1 b = 4."),
 (7,"(a)","a = 5, b = 9","3","M1 4a = 20. A1 a = 5. A1 b = 9."), (7,"(b)","a = 7, b = 4","3","M1 −3a = −21. A1 a = 7. A1 b = 4."),
 (8,"","a = −5, b = −4","4","M1 2x² + (a − 2b)x − ab. M1 a − 2b = 3 and ab = 20. M1 substitutes to get 2b² + 3b − 20 = 0 or tries integer pairs. A1 both (check: (2x − 5)(x + 4))."),
 (9,"","Shown","3","M1 n² + 6n + 9. M1 n² + 6n − 7. A1 9 − (−7) = 16 with brackets handled correctly."),
 (10,"(a)","a = 2, b = 3, c = 5","4","M1 a(x² − 2bx + b²) + c. A1 a = 2. A1 b = 3 (from 4b = 12). A1 c = 5."),
 (10,"(b)","Minimum 5, at x = 3","2","B1 5. B1 x = 3. Ft their c and b."),
]
check(Q, MS)
