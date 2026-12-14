from qh import *
from sympy import symbols, solve, simplify, sqrt, pi, Rational as R, Eq
x, y, r, h, V, A, C, v, u, a, t, s, T, L, g, f, W = symbols("x y r h V A C v u a t s T L g f W", positive=True)
xx, yy = symbols("xx yy")
META = {"tier": "Higher", "part": "Part 2", "num": 49, "name": "Rearranging formulae", "calc": False}
ok = lambda expr, sol: simplify(expr - sol) == 0
assert ok(solve(Eq(y, 4*x - 3), x)[0], (y + 3)/4) and ok(solve(Eq(y, x/5 + 2), x)[0], 5*(y - 2))
assert ok(solve(Eq(C, 2*pi*r), r)[0], C/(2*pi)) and ok(solve(Eq(A, pi*r**2), r)[0], sqrt(A/pi)) and ok(solve(Eq(V, R(4, 3)*pi*r**3), r)[0], (3*V/(4*pi))**R(1, 3))
assert ok(solve(Eq(v, u + a*t), a)[0], (v - u)/t) and ok(solve(Eq(v, u + a*t), t)[0], (v - u)/a)
assert ok(solve(Eq(3*(xx + 2*yy), 5 - xx), xx)[0], (5 - 6*yy)/4)
assert ok(solve(Eq(V, R(1, 3)*pi*r**2*h), h)[0], 3*V/(pi*r**2)) and ok(solve(Eq(V, R(1, 3)*pi*r**2*h), r)[0], sqrt(3*V/(pi*h)))
assert ok(solve(Eq(T, 2*pi*sqrt(L/g)), L)[0], g*T**2/(4*pi**2))
assert ok(solve(Eq(yy, (2*xx + 3)/(xx - 1)), xx)[0], (yy + 3)/(yy - 2)) and R(5 + 3, 5 - 2) == R(8, 3)
assert ok(solve(Eq(1/x + 1/yy, 1/f), yy)[0], f*x/(x - f))
assert ok(solve(Eq(v**2, u**2 + 2*a*s), a)[0], (v**2 - u**2)/(2*s)) and R(10**2 - 4**2, 2*7) == 6 and ok(solve(Eq(v**2, u**2 + 2*a*s), s)[0], (v**2 - u**2)/(2*a))
k = symbols("k", positive=True)
sol = solve(Eq(yy**2, (xx + k)/(xx - k)), xx)[0]; assert ok(sol, k*(yy**2 + 1)/(yy**2 - 1))
F = fr
Q = [
 Q("Good", [2,2], stem("Make x the subject of each formula."), part("a", "y = 4x − 3", 2, ans="x ="), part("b", "y = " + F("x", "5") + " + 2", 2, ans="x =")),
 Q("Good", [1,2,2], stem("Make r the subject of each formula."), part("a", "C = 2πr", 1, ans="r =", sp=0), part("b", "A = πr²", 2, ans="r ="),
   part("c", "V = " + F("4", "3") + "πr³", 2, ans="r =")),
 Q("Good", [2,1], stem("v = u + at"), part("a", "Make a the subject.", 2, ans="a ="), part("b", "Make t the subject.", 1, ans="t =", sp=0)),
 Q("Great", [3], whole("Make x the subject of &nbsp; 3(x + 2y) = 5 − x", 3, ans="x =", sp=2)),
 Q("Great", [2,2], stem("V = " + F("1", "3") + "πr²h"), part("a", "Make h the subject.", 2, ans="h ="), part("b", "Make r the subject.", 2, ans="r =")),
 Q("Great", [3], whole("Make L the subject of &nbsp; T = 2π" + rt(F("L", "g")), 3, ans="L =", sp=2)),
 Q("Killer", [4,1], stem("y = " + F("2x + 3", "x − 1")), part("a", "Make x the subject.", 4, ans="x =", sp=3), part("b", "Use your answer to find the value of x when y = 5", 1, ans="x =", sp=0)),
 Q("Killer", [4], whole("Make y the subject of &nbsp; " + F("1", "x") + " + " + F("1", "y") + " = " + F("1", "f"), 4, ans="y =", sp=3)),
 Q("Killer", [2,1,1], stem("v² = u² + 2as"), part("a", "Make a the subject.", 2, ans="a ="), part("b", "Work out a when v = 10, u = 4 and s = 7", 1, sp=0),
   part("c", "Make s the subject.", 1, ans="s =", sp=0)),
 Q("Killer", [5], whole("Make x the subject of &nbsp; y = " + rt(F("x + k", "x − k")), 5, ans="x =", sp=3)),
]
MS = [
 (1,"(a)","x = " + F("y + 3","4"),"2","M1 y + 3 = 4x. A1 oe."), (1,"(b)","x = 5(y − 2)","2","M1 y − 2 = " + F("x","5") + ". A1 oe (5y − 10)."),
 (2,"(a)","r = " + F("C","2π"),"1",""), (2,"(b)","r = " + rt(F("A","π")),"2","M1 r² = " + F("A","π") + ". A1 cao."),
 (2,"(c)","r = ∛" + F("3V","4π"),"2","M1 r³ = " + F("3V","4π") + ". A1 cao."),
 (3,"(a)","a = " + F("v − u","t"),"2","M1 v − u = at. A1 cao."), (3,"(b)","t = " + F("v − u","a"),"1",""),
 (4,"","x = " + F("5 − 6y","4"),"3","M1 3x + 6y = 5 − x. M1 4x = 5 − 6y. A1 oe."),
 (5,"(a)","h = " + F("3V","πr²"),"2","M1 3V = πr²h. A1 cao."), (5,"(b)","r = " + rt(F("3V","πh")),"2","M1 r² = " + F("3V","πh") + ". A1 cao."),
 (6,"","L = " + F("gT²","4π²"),"3","M1 " + F("T","2π") + " = " + rt(F("L","g")) + ". M1 squares: " + F("T²","4π²") + " = " + F("L","g") + ". A1 cao."),
 (7,"(a)","x = " + F("y + 3","y − 2"),"4","M1 y(x − 1) = 2x + 3. M1 xy − 2x = y + 3. M1 x(y − 2) = y + 3. A1 oe."), (7,"(b)",F("8","3"),"1","Ft their (a)."),
 (8,"","y = " + F("fx","x − f"),"4","M1 " + F("1","y") + " = " + F("1","f") + " − " + F("1","x") + ". M1 " + F("x − f","fx") + ". M1 inverts. A1 oe."),
 (9,"(a)","a = " + F("v² − u²","2s"),"2","M1 v² − u² = 2as. A1 cao."), (9,"(b)","6","1","(100 − 16) ÷ 14"), (9,"(c)","s = " + F("v² − u²","2a"),"1",""),
 (10,"","x = " + F("k(y² + 1)","y² − 1"),"5","M1 y² = " + F("x + k","x − k") + ". M1 y²(x − k) = x + k. M1 xy² − x = ky² + k. M1 x(y² − 1) = k(y² + 1). A1 oe."),
]
check(Q, MS)
