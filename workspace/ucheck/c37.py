from qh import *
from sympy import symbols, expand
x = symbols("x")
META = {"tier": "Higher", "part": "Part 2", "num": 37, "name": "Graph transformations", "calc": False}
tp = (3, -2); assert (tp[0], tp[1] + 4) == (3, 2) and (tp[0] + 1, tp[1]) == (4, -2) and (tp[0], -tp[1]) == (3, 2) and (-tp[0], tp[1]) == (-3, -2)
p = (2, 5); assert (2, 8) == (p[0], p[1] + 3) and (6, 5) == (p[0] + 4, p[1]) and (2, -5) == (p[0], -p[1])
assert expand((x - 2)**2 - 3 - (x**2 - 4*x + 1)) == 0
assert expand((x - 2)**2 + 3 - (x**2 - 4*x + 7)) == 0
assert expand((x - 3)**2 + 2 - (x**2 - 6*x + 11)) == 0 and expand((x - 4)**2 + 4 - (x**2 - 8*x + 20)) == 0
r = (-1, 4); assert sorted([-r[0], -r[1]]) == [-4, 1] and sorted([r[0] - 2, r[1] - 2]) == [-3, 2]
q = (4, -3); assert (q[0] - 1, q[1] - 2) == (3, -5) and (q[0] + 2, -q[1]) == (6, 3)
f = lambda t: t**2 + 2*t; assert expand(f(x - 1)) == x**2 - 1
Q = [
 Q("Good", [1,1,1,1], stem("The graph of y = f(x) has a turning point at (3, −2).", "Write down the coordinates of the turning point of each graph."),
   part("a", "y = f(x) + 4", 1, ans="( ______ , ______ )", sp=0), part("b", "y = f(x − 1)", 1, ans="( ______ , ______ )", sp=0),
   part("c", "y = −f(x)", 1, ans="( ______ , ______ )", sp=0), part("d", "y = f(−x)", 1, ans="( ______ , ______ )", sp=0)),
 Q("Good", [1,1,1,1], stem("Describe fully the single transformation that maps the graph of y = f(x) onto the graph of"),
   part("a", "y = f(x) − 5", 1, ans="", lines=1), part("b", "y = f(x + 2)", 1, ans="", lines=1), part("c", "y = −f(x)", 1, ans="", lines=1), part("d", "y = f(−x)", 1, ans="", lines=1)),
 Q("Good", [1,1,1], stem("The point (2, 5) lies on the graph of y = f(x). Write down the coordinates of its image on each graph."),
   part("a", "y = f(x) + 3", 1, ans="( ______ , ______ )", sp=0), part("b", "y = f(x − 4)", 1, ans="( ______ , ______ )", sp=0), part("c", "y = −f(x)", 1, ans="( ______ , ______ )", sp=0)),
 Q("Great", [2,1,1], part("a", "The graph of y = x² is translated by the vector " + cv("2", "−3") + ". Write down the equation of the new graph.", 2, ans="y ="),
   part("b", "The graph of y = x² is reflected in the x-axis. Write down the equation of the new graph.", 1, ans="y =", sp=0),
   part("c", "The graph of y = x³ is translated by the vector " + cv("0", "4") + ". Write down the equation of the new graph.", 1, ans="y =", sp=0)),
 Q("Great", [2,2], part("a", "Write x² − 4x + 7 in the form (x − a)² + b.", 2),
   part("b", "Hence describe fully the single transformation that maps the graph of y = x² onto the graph of y = x² − 4x + 7", 2, ans="", lines=2)),
 Q("Great", [1,1,1,1], stem("For 0° ≤ x ≤ 360°, the graph of y = sin x has a maximum point at (90°, 1)."),
   part("a", "Write down the coordinates of the maximum point of y = sin x + 2", 1, ans="( ______ , ______ )", sp=0),
   part("b", "Write down the coordinates of the maximum point of y = sin(x − 30°)", 1, ans="( ______ , ______ )", sp=0),
   part("c", "Write down the coordinates of the maximum point of y = −sin x, for 0° ≤ x ≤ 360°", 1, ans="( ______ , ______ )", sp=0),
   part("d", "Describe fully the single transformation that maps y = cos x onto y = −cos x", 1, ans="", lines=1)),
 Q("Killer", [3,2], part("a", "Find the vector of the translation that maps the graph of y = x² onto the graph of y = x² − 6x + 11", 3, sp=2),
   part("b", "The graph of y = x² is translated onto the graph of y = x² − 8x + 20. Write down the vector of the translation.", 2, sp=1)),
 Q("Killer", [1,1,1], stem("The graph of y = f(x) crosses the x-axis only at x = −1 and x = 4.", "Write down the x-coordinates where each graph crosses the x-axis."),
   part("a", "y = f(−x)", 1, sp=0), part("b", "y = f(x + 2)", 1, sp=0), part("c", "y = −f(x)", 1, sp=0)),
 Q("Killer", [2,2], stem("The point (4, −3) lies on the graph of y = f(x). Write down the coordinates of its image on each graph."),
   part("a", "y = f(x + 1) − 2", 2, ans="( ______ , ______ )", sp=1), part("b", "y = −f(x − 2)", 2, ans="( ______ , ______ )", sp=1)),
 Q("Killer", [3,1,1], stem("f(x) = x² + 2x"), part("a", "Show that f(x − 1) = x² − 1", 3, ans="", sp=2),
   part("b", "Describe fully the transformation that maps y = f(x) onto y = x² − 1", 1, ans="", lines=1), part("c", "Write down the solutions of f(x − 1) = 0", 1, sp=0)),
]
MS = [
 (1,"(a)","(3, 2)","1",""), (1,"(b)","(4, −2)","1",""), (1,"(c)","(3, 2)","1",""), (1,"(d)","(−3, −2)","1",""),
 (2,"(a)","Translation by " + cv("0", "−5"),"1","Accept 5 down."), (2,"(b)","Translation by " + cv("−2", "0"),"1","Accept 2 left."),
 (2,"(c)","Reflection in the x-axis","1",""), (2,"(d)","Reflection in the y-axis","1",""),
 (3,"(a)","(2, 8)","1",""), (3,"(b)","(6, 5)","1",""), (3,"(c)","(2, −5)","1",""),
 (4,"(a)","y = (x − 2)² − 3","2","B1 (x − 2)². B1 − 3. Accept y = x² − 4x + 1."), (4,"(b)","y = −x²","1",""), (4,"(c)","y = x³ + 4","1",""),
 (5,"(a)","(x − 2)² + 3","2","B1 a = 2. B1 b = 3."), (5,"(b)","Translation by " + cv("2", "3"),"2","B1 translation. B1 vector. Ft their (a)."),
 (6,"(a)","(90°, 3)","1",""), (6,"(b)","(120°, 1)","1",""), (6,"(c)","(270°, 1)","1",""), (6,"(d)","Reflection in the x-axis","1",""),
 (7,"(a)",cv("3", "2"),"3","M1 (x − 3)². M1 (x − 3)² + 2. A1 cao."), (7,"(b)",cv("4", "4"),"2","M1 (x − 4)² + 4. A1 cao."),
 (8,"(a)","x = 1 and x = −4","1",""), (8,"(b)","x = −3 and x = 2","1",""), (8,"(c)","x = −1 and x = 4","1",""),
 (9,"(a)","(3, −5)","2","B1 each coordinate."), (9,"(b)","(6, 3)","2","B1 each coordinate."),
 (10,"(a)","Shown","3","M1 (x − 1)² + 2(x − 1). M1 x² − 2x + 1 + 2x − 2. A1 = x² − 1."),
 (10,"(b)","Translation by " + cv("1", "0"),"1",""), (10,"(c)","x = 1 or x = −1","1",""),
]
check(Q, MS)
