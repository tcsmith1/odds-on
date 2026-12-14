from qh import *
from sympy import symbols, expand, solve, Rational
n = symbols("n")
META = {"tier": "Higher", "part": "Part 2", "num": 31, "name": "Sequences", "calc": False}
lin = lambda k: 4*k + 3
assert [lin(k) for k in (1, 2, 3, 4)] == [7, 11, 15, 19] and lin(50) == 203 and Rational(130 - 3, 4) == Rational(127, 4)
assert [31 - 6*k for k in (1, 2, 3, 4)] == [25, 19, 13, 7] and 31 - 6*14 == -53
t = 4
for _ in range(3): t = 2*t + 3
assert t == 53 and ((39 - 3)/2 - 3)/2 == 7.5
assert [2*3**(k-1) for k in (1, 2, 3, 4)] == [2, 6, 18, 54] and 5*27 == 135
a, b = 5, 7; seq = [a, b]
for _ in range(5): seq.append(seq[-1] + seq[-2])
assert seq[3] == 19 and seq[6] == 81
assert 14**2 + 4 == 200 and [2*k*k - 1 for k in (1, 2, 3)] == [1, 7, 17]
assert [3*k*k + k - 1 for k in (1, 2, 3, 4, 5)] == [3, 13, 29, 51, 79]
assert 8*8 + 24 == 88 and 9*9 + 27 == 108 and solve(n**2 + 3*n - 100) and all(not s.is_integer for s in solve(n**2 + 3*n - 100))
u2 = 2*3 + 5; u3 = 2*u2 + 5; assert u3 == 27 and 2*u3 + 5 == 59
assert 4*3**1 == 12 and 4*3**4 == 324 and 4*3**7 < 10000 < 4*3**8 and 4*3**8 == 26244
Q = [
 Q("Good", [2,2,1], stem("Here are the first four terms of a sequence: &nbsp; 7, &nbsp; 11, &nbsp; 15, &nbsp; 19, …"),
   part("a", "Find an expression for the nth term.", 2), part("b", "Is 130 a term of the sequence? Show how you decide.", 2, ans=""), part("c", "Work out the 50th term.", 1, sp=0)),
 Q("Good", [2,1], stem("Here are the first four terms of a sequence: &nbsp; 25, &nbsp; 19, &nbsp; 13, &nbsp; 7, …"),
   part("a", "Find an expression for the nth term.", 2), part("b", "Which term of the sequence is −53?", 1)),
 Q("Good", [2,2], stem("The rule for a sequence is: <b>multiply by 2, then add 3</b>."),
   part("a", "The first term is 4. Work out the 4th term.", 2), part("b", "A different sequence uses the same rule. Its 3rd term is 39. Work out its first term.", 2)),
 Q("Great", [1,2], part("a", "Write down the next term of the geometric sequence &nbsp; 5, &nbsp; 15, &nbsp; 45, …", 1, sp=0),
   part("b", "Find an expression for the nth term of &nbsp; 2, &nbsp; 6, &nbsp; 18, &nbsp; 54, …", 2)),
 Q("Great", [4], stem("In a Fibonacci-type sequence, each term is the sum of the two terms before it.",
   "The 4th term is 19 and the 7th term is 81."), whole("Work out the first two terms.", 4, ans="1st term ________ &nbsp;&nbsp; 2nd term", sp=3)),
 Q("Great", [2,2], part("a", "Is 200 a term of the sequence with nth term n² + 4? Show how you decide.", 2, ans=""),
   part("b", "Write down the first three terms of the sequence with nth term 2n² − 1", 2)),
 Q("Killer", [4], stem("Here are the first five terms of a quadratic sequence: &nbsp; 3, &nbsp; 13, &nbsp; 29, &nbsp; 51, &nbsp; 79, …"),
   whole("Find an expression for the nth term.", 4, sp=3)),
 Q("Killer", [2,2], stem("The nth term of a sequence is n² + 3n."),
   part("a", "Show that 100 is not a term of the sequence.", 2, ans=""), part("b", "Which term of the sequence is 108?", 2)),
 Q("Killer", [3,1], stem("A sequence is defined by &nbsp; u<sub>n+1</sub> = 2u<sub>n</sub> + k, &nbsp; where k is a constant.",
   "u<sub>1</sub> = 3 &nbsp; and &nbsp; u<sub>3</sub> = 27"), part("a", "Work out the value of k.", 3, ans="k ="), part("b", "Work out u<sub>4</sub>", 1, sp=0)),
 Q("Killer", [3,2], stem("A geometric sequence has 2nd term 12 and 5th term 324."),
   part("a", "Find an expression for the nth term.", 3), part("b", "Which is the first term of the sequence greater than 10 000? Give its position and its value.", 2, ans="Term ________ &nbsp; value")),
]
MS = [
 (1,"(a)","4n + 3","2","B1 4n. B1 + 3 (B1 for 4n + k, k ≠ 3)."), (1,"(b)","No, with reason","2","M1 4n + 3 = 130 or n = 31.75 or terms 127 and 131. A1 not a whole number, so no."), (1,"(c)","203","1",""),
 (2,"(a)","31 − 6n","2","B1 −6n. B1 31 (B1 for −6n + k)."), (2,"(b)","14th","1",""),
 (3,"(a)","53","2","M1 11, 25 seen. A1 cao."), (3,"(b)","7.5","2","M1 reverses one step: (39 − 3) ÷ 2 = 18. A1 cao."),
 (4,"(a)","135","1",""), (4,"(b)","2 × 3<sup>n−1</sup>","2","B1 3<sup>n−1</sup> or ratio 3. A1 oe, e.g. (2/3) × 3<sup>n</sup>."),
 (5,"","1st = 5, 2nd = 7","4","M1 terms a, b, a + b, a + 2b, 2a + 3b, 3a + 5b, 5a + 8b. M1 a + 2b = 19 and 5a + 8b = 81. M1 correct method to solve. A1 both."),
 (6,"(a)","Yes, the 14th term","2","M1 n² = 196. A1 n = 14, so yes."), (6,"(b)","1, 7, 17","2","B2 all three. B1 two correct."),
 (7,"","3n² + n − 1","4","M1 second difference 6. A1 3n². M1 subtracts 3n² to get 0, 1, 2, … A1 cao."),
 (8,"(a)","Shown","2","M1 n² + 3n = 100 tried, or 8th term = 88 and 9th term = 108. A1 100 lies between, so not a term."), (8,"(b)","9th","2","M1 n² + 3n − 108 = 0 or (n + 12)(n − 9). A1 9."),
 (9,"(a)","k = 5","3","M1 u<sub>2</sub> = 6 + k. M1 2(6 + k) + k = 27. A1 cao."), (9,"(b)","59","1","Ft 2 × 27 + their k."),
 (10,"(a)","4 × 3<sup>n−1</sup>","3","M1 r³ = 324 ÷ 12 = 27. A1 r = 3 and first term 4. A1 oe."), (10,"(b)","9th term, 26 244","2","M1 8th term 8748 or 3<sup>n−1</sup> > 2500. A1 both."),
]
check(Q, MS)
