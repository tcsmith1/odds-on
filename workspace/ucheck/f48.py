from qh import *
from fractions import Fraction as Fr
META = {"tier": "Foundation", "part": "Part 2", "num": 48, "name": "Function machines", "calc": False}
assert 6*4 == 24 and 13 - 8 == 5 and 3*5 + 2 == 17 and 20/4 - 3 == 2 and (7*2)**2 == 196
assert 27/3 == 9 and 30/2 - 6 == 9 and [2*n + 1 for n in (1, 2, 5)] == [3, 5, 11] and (21 - 1)/2 == 10
assert (37 - 2)/5 == 7 and 6*3 + 4 == 22 and (16 + 5)/3 == 7
x = 9; assert 3*x - 5 == 2*x + 4 == 22
assert (42 + 3)/5 == 9 and Fr(50 + 3, 5) == Fr(53, 5)
assert 7**2 + 1 == 50 and (-7)**2 + 1 == 50 and (-3)**2 + 1 == 10
k = 17 - 2*5; assert k == 7 and Fr(-7, 2) == -3.5
Q = [
 Q("Good", [1,1,1,1,1], stem("Work out the output of each function machine."), part("a", fm("6", "|× 4", "?"), 1, sp=0), part("b", fm("13", "|− 8", "?"), 1, sp=0),
   part("c", fm("3", "|× 5", "|+ 2", "?"), 1, sp=0), part("d", fm("20", "|÷ 4", "|− 3", "?"), 1, sp=0), part("e", fm("7", "|× 2", "|square", "?"), 1, sp=0)),
 Q("Good", [1,2], stem("Work out the input of each function machine."), part("a", fm("?", "|× 3", "27"), 1, sp=0), part("b", fm("?", "|+ 6", "|× 2", "30"), 2)),
 Q("Good", [2,1], stem("Here is a function machine: &nbsp; " + fm("input", "|× 2", "|+ 1", "output")),
   part("a", "Complete the table.", 2, ans="", sp=0), T(["Input", "1", "2", "5"], ["Output", "", "", ""]), part("b", "Which input gives an output of 21?", 1, sp=0)),
 Q("Great", [1,1,1,1], stem("Write an expression for the output of each function machine."), part("a", fm("n", "|× 4", "|− 1", "?"), 1, sp=0), part("b", fm("x", "|+ 3", "|× 2", "?"), 1, sp=0),
   part("c", fm("x", "|÷ 2", "|+ 7", "?"), 1, sp=0), part("d", fm("x", "|− 1", "|square", "?"), 1, sp=0)),
 Q("Great", [2,2], stem("Find the input x."), part("a", fm("x", "|× 5", "|+ 2", "37"), 2, ans="x ="), part("b", fm("x", "|− 4", "|÷ 3", "6"), 2, ans="x =")),
 Q("Great", [2,1,1], stem("Here is a function machine: &nbsp; " + fm("x", "|× 3", "|− 5", "y")),
   part("a", "Draw the inverse function machine.", 2, ans="", sp=1), part("b", "Use your inverse machine to find x when y = 16", 1, ans="x =", sp=0),
   part("c", "Write down the inverse of &nbsp; " + fm("x", "|÷ 2", "|+ 7", "y"), 1, ans="", sp=1)),
 Q("Killer", [3,1], stem("Machine A: &nbsp; " + fm("x", "|× 3", "|− 5", "?"), "Machine B: &nbsp; " + fm("x", "|× 2", "|+ 4", "?"), "The same input gives the same output from both machines."),
   part("a", "Work out the input.", 3, ans="x ="), part("b", "Work out the output.", 1, sp=0)),
 Q("Killer", [1,2,1], stem("Here is a function machine: &nbsp; " + fm("x", "|× 5", "|− 3", "y")), part("a", "Write a formula for y in terms of x.", 1, ans="y =", sp=0),
   part("b", "Find x when y = 42", 2, ans="x ="), part("c", "Can a whole number input give an output of 50? Explain.", 1, ans="", lines=1)),
 Q("Killer", [2,1,1], stem("Here is a function machine: &nbsp; " + fm("x", "|square", "|+ 1", "y")), part("a", "The output is 50. Find the two possible inputs.", 2, ans="x = ________ or x ="),
   part("b", "Find the output when the input is −3", 1, sp=0), part("c", "Can the output be 0? Explain.", 1, ans="", lines=1)),
 Q("Killer", [2,2,1], stem("Here is a function machine: &nbsp; " + fm("x", "|× 2", "|+ k", "y"), "An input of 5 gives an output of 17."),
   part("a", "Work out the value of k.", 2, ans="k ="), part("b", "Which input gives an output of 0?", 2), part("c", "Write a formula for y in terms of x.", 1, ans="y =", sp=0)),
]
MS = [
 (1,"(a)","24","1",""), (1,"(b)","5","1",""), (1,"(c)","17","1",""), (1,"(d)","2","1",""), (1,"(e)","196","1",""),
 (2,"(a)","9","1",""), (2,"(b)","9","2","M1 30 ÷ 2 − 6. A1 cao."),
 (3,"(a)","3, 5, 11","2","B2 all three. B1 two."), (3,"(b)","10","1",""),
 (4,"(a)","4n − 1","1",""), (4,"(b)","2(x + 3)","1","Accept 2x + 6."), (4,"(c)",fr("x","2") + " + 7","1",""), (4,"(d)","(x − 1)²","1",""),
 (5,"(a)","x = 7","2","M1 (37 − 2) ÷ 5. A1 cao."), (5,"(b)","x = 22","2","M1 6 × 3 + 4. A1 cao."),
 (6,"(a)",fm("y", "|+ 5", "|÷ 3", "x"),"2","B1 + 5 then ÷ 3. B1 correct order."), (6,"(b)","x = 7","1",""), (6,"(c)",fm("y", "|− 7", "|× 2", "x"),"1",""),
 (7,"(a)","x = 9","3","M1 3x − 5 = 2x + 4. M1 x = 9. A1 cao."), (7,"(b)","22","1",""),
 (8,"(a)","y = 5x − 3","1",""), (8,"(b)","x = 9","2","M1 (42 + 3) ÷ 5. A1 cao."), (8,"(c)","No: 53 ÷ 5 = 10.6 is not whole","1",""),
 (9,"(a)","7 or −7","2","B1 B1."), (9,"(b)","10","1",""), (9,"(c)","No: x² is never negative, so the smallest output is 1","1",""),
 (10,"(a)","k = 7","2","M1 10 + k = 17. A1 cao."), (10,"(b)","−3.5","2","M1 2x + 7 = 0. A1 cao."), (10,"(c)","y = 2x + 7","1",""),
]
check(Q, MS)
