from qh import *
from fractions import Fraction as F
META = {"tier": "Foundation", "num": 9, "name": "Substitution", "calc": False}
a, b = 3, 5; assert (a+b, 4*a, a*b, a*a-b) == (8, 12, 15, 4)
assert 5*6+2 == 32 and 2*7+2*4 == 22 and 9**2 == 81
x = -2; assert (3*x, x+10, x**2) == (-6, 8, 4)
assert 5+3*4 == 17 and (29-5)/3 == 8
a, b = 4, -3; assert a**2+b**2 == 25 and 2*a-3*b == 17
assert 40+0.5*120 == 100 and (85-40)/0.5 == 90
assert 3*4 + F(1,2)*10*16 == 92 and (20-2*2)/(F(1,2)*4) == 8
x = -3; assert sorted([x**2, 2*x, x**3, -x]) == [-27, -6, 3, 9] and 0.5**2 < 0.5
assert F(9,5)*25+32 == 77 and (50-32)*F(5,9) == 10
p, q = -2, 5; assert p**3-q == -13 and (q-p)**2 == 49 and p*q/2 == -5
Q = [
 Q("Good", [1,1,1,1], stem("a = 3 and b = 5. Work out the value of"), part("a", "a + b", 1, sp=0), part("b", "4a", 1, sp=0), part("c", "ab", 1, sp=0), part("d", "a² − b", 1, sp=0)),
 Q("Good", [1,1,1], part("a", "T = 5n + 2. Work out T when n = 6", 1, ans="T =", sp=0), part("b", "P = 2l + 2w. Work out P when l = 7 and w = 4", 1, ans="P =", sp=0), part("c", "A = l². Work out A when l = 9", 1, ans="A =", sp=0)),
 Q("Good", [1,1,1], stem("x = −2. Work out the value of"), part("a", "3x", 1, sp=0), part("b", "x + 10", 1, sp=0), part("c", "x²", 1, sp=0)),
 Q("Great", [2,2], stem("v = u + at"), part("a", "Work out v when u = 5, a = 3 and t = 4", 2, ans="v ="), part("b", "Work out t when v = 29, u = 5 and a = 3", 2, ans="t =")),
 Q("Great", [2,2], stem("a = 4 and b = −3. Work out the value of"), part("a", "a² + b²", 2), part("b", "2a − 3b", 2)),
 Q("Great", [1,2,1], stem("The cost, £C, of hiring a van for a day and driving m miles is C = 40 + 0.5m"), part("a", "Work out the cost of hiring the van and driving 120 miles.", 1, ans="Answer £", sp=0),
   part("b", "Tom pays £85. How many miles did he drive?", 2, ans="Answer ________ miles"), part("c", "Explain why nobody can pay £35 to hire the van for a day.", 1, ans="", lines=1)),
 Q("Killer", [3,2], stem("s = ut + ½at²"), part("a", "Work out s when u = 3, t = 4 and a = 10", 3, ans="s =", sp=2), part("b", "Work out a when s = 20, u = 2 and t = 2", 2, ans="a =")),
 Q("Killer", [3,1], stem("x = −3"), part("a", "Write these expressions in order of value. Start with the smallest.<br>x² &nbsp;&nbsp;&nbsp; 2x &nbsp;&nbsp;&nbsp; x³ &nbsp;&nbsp;&nbsp; −x", 3, sp=2),
   part("b", "Write down a value of x for which x² is less than x.", 1, ans="x =", sp=0)),
 Q("Killer", [2,2], stem("A formula to change a temperature in °C to °F is F = " + fr(9, 5) + "C + 32"), part("a", "Change 25 °C to °F.", 2, ans="Answer ________ °F"), part("b", "Change 50 °F to °C.", 2, ans="Answer ________ °C")),
 Q("Killer", [2,2,1], stem("p = −2 and q = 5. Work out the value of"), part("a", "p³ − q", 2), part("b", "(q − p)²", 2), part("c", fr("pq", 2), 1, sp=0)),
]
MS = [
 (1,"(a)","8","1",""), (1,"(b)","12","1",""), (1,"(c)","15","1",""), (1,"(d)","4","1",""),
 (2,"(a)","32","1",""), (2,"(b)","22","1",""), (2,"(c)","81","1",""),
 (3,"(a)","−6","1",""), (3,"(b)","8","1",""), (3,"(c)","4","1",""),
 (4,"(a)","17","2","M1 5 + 3 × 4. A1 cao."), (4,"(b)","8","2","M1 29 = 5 + 3t. A1 cao."),
 (5,"(a)","25","2","M1 16 + 9. A1 cao."), (5,"(b)","17","2","M1 8 + 9 or 8 − (−9). A1 cao."),
 (6,"(a)","£100","1",""), (6,"(b)","90","2","M1 (85 − 40) ÷ 0.5. A1 cao."), (6,"(c)","It always costs at least £40 (when m = 0)","1",""),
 (7,"(a)","92","3","M1 3 × 4 = 12. M1 ½ × 10 × 16 = 80. A1 cao."), (7,"(b)","8","2","M1 20 = 4 + 2a. A1 cao."),
 (8,"(a)","x³, 2x, −x, x²","3","B1 −27, −6, 3, 9 seen (at least three correct). B1 two in the correct order. B1 all correct."), (8,"(b)","Any value between 0 and 1, eg 0.5","1",""),
 (9,"(a)","77","2","M1 9 × 25 ÷ 5 (= 45). A1 cao."), (9,"(b)","10","2","M1 50 − 32 = 18 and 18 × 5 ÷ 9. A1 cao."),
 (10,"(a)","−13","2","M1 (−2)³ = −8. A1 cao."), (10,"(b)","49","2","M1 5 − (−2) = 7. A1 cao."), (10,"(c)","−5","1",""),
]
check(Q, MS)
