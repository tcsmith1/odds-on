from qh import *
from sympy import symbols, solve, Eq, simplify, sqrt, pi, Rational as R
x, y, P_, s, A, l, w, V, I, Rr, C, d, T, W, F, Cc, h, a, b = symbols("x y P s A l w V I R C d T w2 F C2 h a b", positive=True)
META = {"tier": "Foundation", "part": "Part 2", "num": 44, "name": "Rearranging formulae", "calc": False}
ok = lambda sol, ans: simplify(sol - ans) == 0
assert ok(solve(Eq(y, x + 7), x)[0], y - 7) and ok(solve(Eq(y, x - 2), x)[0], y + 2) and ok(solve(Eq(y, 5*x), x)[0], y/5) and ok(solve(Eq(y, x/3), x)[0], 3*y)
assert ok(solve(Eq(y, 2*x/3), x)[0], 3*y/2)
assert ok(solve(Eq(P_, 4*s), s)[0], P_/4) and ok(solve(Eq(A, l*w), w)[0], A/l) and ok(solve(Eq(V, I*Rr), Rr)[0], V/I)
assert ok(solve(Eq(C, pi*d), d)[0], C/pi) and ok(solve(Eq(y, 10 - x), x)[0], 10 - y) and ok(solve(Eq(y, x**2), x)[0], sqrt(y))
assert ok(solve(Eq(y, 3*x + 4), x)[0], (y - 4)/3) and ok(solve(Eq(y, 6*x - 5), x)[0], (y + 5)/6)
assert ok(solve(Eq(P_, 2*l + 2*w), l)[0], (P_ - 2*w)/2) and ok(solve(Eq(y, (x + 3)/2), x)[0], 2*y - 3) and ok(solve(Eq(y, 4*(x - 1)), x)[0], y/4 + 1)
assert ok(solve(Eq(T, 30*W + 25), W)[0], (T - 25)/30) and R(100 - 25, 30) == R(5, 2) and 30*R(3, 2) + 25 == 70
assert ok(solve(Eq(F, R(9, 5)*Cc + 32), Cc)[0], R(5, 9)*(F - 32)) and R(5, 9)*(77 - 32) == 25
assert R(30 - 10, 5) == 4
assert ok(solve(Eq(A, R(1, 2)*(a + b)*h), h)[0], 2*A/(a + b)) and R(2*40, 16) == 5 and ok(solve(Eq(A, R(1, 2)*(a + b)*h), a)[0], 2*A/h - b)
F_ = fr
Q = [
 Q("Good", [1,1,1,1,1], stem("Make x the subject of each formula."), part("a", "y = x + 7", 1, ans="x =", sp=0), part("b", "y = x − 2", 1, ans="x =", sp=0), part("c", "y = 5x", 1, ans="x =", sp=0),
   part("d", "y = " + F_("x", "3"), 1, ans="x =", sp=0), part("e", "y = " + F_("2x", "3"), 1, ans="x =", sp=0)),
 Q("Good", [1,1,1], part("a", "P = 4s &nbsp;&nbsp; Make s the subject.", 1, ans="s =", sp=0), part("b", "A = lw &nbsp;&nbsp; Make w the subject.", 1, ans="w =", sp=0),
   part("c", "V = IR &nbsp;&nbsp; Make R the subject.", 1, ans="R =", sp=0)),
 Q("Good", [1,1,1], part("a", "C = πd &nbsp;&nbsp; Make d the subject.", 1, ans="d =", sp=0), part("b", "y = 10 − x &nbsp;&nbsp; Make x the subject.", 1, ans="x =", sp=0),
   part("c", "y = x², where x is positive. &nbsp;&nbsp; Make x the subject.", 1, ans="x =", sp=0)),
 Q("Great", [2,2], stem("Make x the subject of each formula."), part("a", "y = 3x + 4", 2, ans="x ="), part("b", "y = 6x − 5", 2, ans="x =")),
 Q("Great", [2,2], part("a", "P = 2l + 2w &nbsp;&nbsp; Make l the subject.", 2, ans="l ="), part("b", "v = u + at &nbsp;&nbsp; Make t the subject.", 2, ans="t =")),
 Q("Great", [2,2], stem("Make x the subject of each formula."), part("a", "y = " + F_("x + 3", "2"), 2, ans="x ="), part("b", "y = 4(x − 1)", 2, ans="x =")),
 Q("Killer", [2,1,1], stem("The time, T minutes, to cook a joint of meat weighing w kg is given by T = 30w + 25"),
   part("a", "Make w the subject.", 2, ans="w ="), part("b", "A joint takes 100 minutes to cook. Work out its weight.", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; kg", sp=0),
   part("c", "Work out the cooking time for a 1.5 kg joint.", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; minutes", sp=0)),
 Q("Killer", [3,1], stem("F = " + F_("9C", "5") + " + 32 &nbsp; changes a temperature in °C into °F."), part("a", "Make C the subject.", 3, ans="C ="),
   part("b", "Change 77 °F into °C.", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; °C", sp=0)),
 Q("Killer", [2,1], stem("Sam rearranges y = 5x + 10 and writes x = y − 10 ÷ 5"), part("a", "Explain his mistake and write the correct formula.", 2, ans="x ="),
   part("b", "Check the correct formula using y = 30", 1, ans="x =", sp=0)),
 Q("Killer", [3,1,2], stem("The area of a trapezium is A = " + F_("1", "2") + "(a + b)h"), part("a", "Make h the subject.", 3, ans="h ="),
   part("b", "Work out h when A = 40, a = 6 and b = 10", 1, ans="h =", sp=0), part("c", "Make a the subject.", 2, ans="a =")),
]
MS = [
 (1,"(a)","x = y − 7","1",""), (1,"(b)","x = y + 2","1",""), (1,"(c)","x = " + F_("y","5"),"1",""), (1,"(d)","x = 3y","1",""), (1,"(e)","x = " + F_("3y","2"),"1",""),
 (2,"(a)","s = " + F_("P","4"),"1",""), (2,"(b)","w = " + F_("A","l"),"1",""), (2,"(c)","R = " + F_("V","I"),"1",""),
 (3,"(a)","d = " + F_("C","π"),"1",""), (3,"(b)","x = 10 − y","1",""), (3,"(c)","x = " + rt("y"),"1",""),
 (4,"(a)","x = " + F_("y − 4","3"),"2","M1 y − 4 = 3x. A1 oe."), (4,"(b)","x = " + F_("y + 5","6"),"2","M1 y + 5 = 6x. A1 oe."),
 (5,"(a)","l = " + F_("P − 2w","2"),"2","M1 P − 2w = 2l. A1 oe."), (5,"(b)","t = " + F_("v − u","a"),"2","M1 v − u = at. A1 oe."),
 (6,"(a)","x = 2y − 3","2","M1 2y = x + 3. A1 cao."), (6,"(b)","x = " + F_("y","4") + " + 1","2","M1 " + F_("y","4") + " = x − 1. A1 oe."),
 (7,"(a)","w = " + F_("T − 25","30"),"2","M1 T − 25 = 30w. A1 oe."), (7,"(b)","2.5 kg","1",""), (7,"(c)","70 minutes","1",""),
 (8,"(a)","C = " + F_("5(F − 32)","9"),"3","M1 F − 32 = " + F_("9C","5") + ". M1 5(F − 32) = 9C. A1 oe."), (8,"(b)","25 °C","1",""),
 (9,"(a)","x = " + F_("y − 10","5"),"2","B1 he must divide all of y − 10 by 5 (brackets needed). B1 correct formula."), (9,"(b)","x = 4","1","Check: 5 × 4 + 10 = 30."),
 (10,"(a)","h = " + F_("2A","a + b"),"3","M1 2A = (a + b)h. M1 divides by (a + b). A1 oe."), (10,"(b)","5","1",""),
 (10,"(c)","a = " + F_("2A","h") + " − b","2","M1 " + F_("2A","h") + " = a + b. A1 oe."),
]
check(Q, MS)
