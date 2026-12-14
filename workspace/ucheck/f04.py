from qh import *
from sympy import symbols, simplify, expand
META = {"tier": "Foundation", "num": 4, "name": "Algebraic notation & simplifying", "calc": False}
a, b, c, m, p, q, x, y = symbols("a b c m p q x y")
assert a+a+a+a == 4*a and m*m == m**2 and 5*x+3*x-2*x == 6*x and 4*a+3*b-a+2*b == 3*a+5*b and 3*c-8*c == -5*c
assert 2*p*q == 2*p*q and 12*y/3 == 4*y and a*a*a == a**3
assert 7*x+4*y-3*x-9*y == 4*x-5*y and 3*a*4*b == 12*a*b and 2*p*q*5*p == 10*p**2*q
assert 2*x**2+5*x-x**2-7*x == x**2-2*x and 6*a*b+2*b*a == 8*a*b and 4*x**2*y-x**2*y == 3*x**2*y
assert expand(2*(3*x+2) + 2*(x-1)) == 8*x+2 and (8*x+2).subs(x, 5) == 42
assert simplify(15*a**2*b/(5*a*b)) == 3*a and 4*x*3*x**2 == 12*x**3 and (2*y)**3 == 8*y**3
assert 9*a-b - (5*a+3*b) == 4*a-4*b and 12*x**2*y/(3*x*y) == 4*x and a**5/a**2 == a**3
assert (2*a+3*b)+(a-b)+(4*a+b) == 7*a+3*b and 7*4+3*1 == 31
L = lambda n: '<div class="lines">' + "<div></div>"*n + "</div>"
Q = [
 Q("Good", [1,1,1], stem("Simplify"), part("a", "a + a + a + a", 1, sp=0), part("b", "3 × b", 1, sp=0), part("c", "m × m", 1, sp=0)),
 Q("Good", [1,2,1], stem("Simplify"), part("a", "5x + 3x − 2x", 1, sp=0), part("b", "4a + 3b − a + 2b", 2, sp=1), part("c", "3c − 8c", 1, sp=0)),
 Q("Good", [1,1,1], stem("Simplify"), part("a", "2 × p × q", 1, sp=0), part("b", "12y ÷ 3", 1, sp=0), part("c", "a × a × a", 1, sp=0)),
 Q("Great", [2,1,1], stem("Simplify"), part("a", "7x + 4y − 3x − 9y", 2), part("b", "3a × 4b", 1, sp=0), part("c", "2pq × 5p", 1, sp=0)),
 Q("Great", [2,1,1], stem("Simplify"), part("a", "2x² + 5x − x² − 7x", 2), part("b", "6ab + 2ba", 1, sp=0), part("c", "4x²y − x²y", 1, sp=0)),
 Q("Great", [3,1], stem("A rectangle has length (3x + 2) cm and width (x − 1) cm."), part("a", "Write an expression for the perimeter of the rectangle. Simplify your answer.", 3, sp=2),
   part("b", "Work out the perimeter when x = 5", 1, ans="Answer ________ cm", sp=0)),
 Q("Killer", [2,1,2], stem("Simplify"), part("a", "15a²b ÷ 5ab", 2), part("b", "4x × 3x²", 1, sp=0), part("c", "(2y)³", 2)),
 Q("Killer", [4], stem("Write the correct word from the list next to each one.", "<b>expression &nbsp;&nbsp; equation &nbsp;&nbsp; formula &nbsp;&nbsp; identity</b>"),
   T(("3x + 2", ""), ("3x + 2 = 11", ""), ("A = lw", ""), ("2(x + 1) ≡ 2x + 2", ""), w=[200, 220], hr=False), whole("", 4, ans="", sp=0)),
 Q("Killer", [2,2,1], stem("Fill in the missing terms."), part("a", "5a + 3b + ☐ = 9a − b", 2, ans="☐ ="), part("b", "☐ × 3xy = 12x²y", 2, ans="☐ ="), part("c", "a⁵ ÷ ☐ = a³", 1, ans="☐ =", sp=0)),
 Q("Killer", [2,2], stem("A triangle has sides of length (2a + 3b) cm, (a − b) cm and (4a + b) cm."), part("a", "Write an expression for the perimeter. Simplify your answer.", 2),
   part("b", "When a = 4, the perimeter is 31 cm. Work out the value of b.", 2, ans="b =")),
]
MS = [
 (1,"(a)","4a","1",""), (1,"(b)","3b","1",""), (1,"(c)","m²","1",""),
 (2,"(a)","6x","1",""), (2,"(b)","3a + 5b","2","B1 3a or 5b."), (2,"(c)","−5c","1",""),
 (3,"(a)","2pq","1",""), (3,"(b)","4y","1",""), (3,"(c)","a³","1",""),
 (4,"(a)","4x − 5y","2","B1 4x or −5y."), (4,"(b)","12ab","1",""), (4,"(c)","10p²q","1",""),
 (5,"(a)","x² − 2x","2","B1 x² or −2x."), (5,"(b)","8ab","1",""), (5,"(c)","3x²y","1",""),
 (6,"(a)","8x + 2","3","M1 3x + 2 + 3x + 2 + x − 1 + x − 1, or 2(3x + 2) + 2(x − 1). B1 8x. A1 8x + 2."), (6,"(b)","42 cm","1","Ft their (a)."),
 (7,"(a)","3a","2","B1 3 or a seen."), (7,"(b)","12x³","1",""), (7,"(c)","8y³","2","B1 8 or y³."),
 (8,"","expression; equation; formula; identity","4","B1 for each."),
 (9,"(a)","4a − 4b","2","B1 4a. B1 −4b."), (9,"(b)","4x","2","B1 4. B1 x."), (9,"(c)","a²","1",""),
 (10,"(a)","7a + 3b","2","B1 7a or 3b."), (10,"(b)","b = 1","2","M1 28 + 3b = 31. A1 cao."),
]
check(Q, MS)
