from qh import *
META = {"tier": "Foundation", "num": 29, "name": "Index laws", "calc": False}
assert 3+4 == 7 and 9-2 == 7 and 2*4 == 8 and 2**5 == 32 and 10**0 == 1 and 3**4 == 81
assert 5+3-4 == 4 and 2**4 == 16 and 2**8 == 4**4
assert 4*3 == 12 and 20/5 == 4 and 2**2 == 4
assert (10-4, 8-3, 12/2, 6) == (6, 5, 6, 6) and 2**6 == 64
assert 4**-1 == 0.25 and 10**-3 == 0.001 and 5+1-8 == -2
assert (8**2)*(4**3) == 2**12 and 9*27 == 3**5
assert 6/2 == 3 and 3**3 == 27
Q = [
 Q("Good", [1,1,1], stem("Write each answer as a single power."), part("a", "5³ × 5⁴", 1, sp=0), part("b", "7⁹ ÷ 7²", 1, sp=0), part("c", "(3²)⁴", 1, sp=0)),
 Q("Good", [1,1,1], stem("Simplify"), part("a", "a⁴ × a³", 1, sp=0), part("b", "x¹⁰ ÷ x⁶", 1, sp=0), part("c", "b × b⁵", 1, sp=0)),
 Q("Good", [1,1,1,1], stem("Work out the value of"), part("a", "2⁵", 1, sp=0), part("b", "10⁰", 1, sp=0), part("c", "3⁴", 1, sp=0), part("d", "1⁹", 1, sp=0)),
 Q("Great", [2,2], stem("Simplify"), part("a", "4x³ × 3x⁵", 2), part("b", "20y⁸ ÷ 5y³", 2)),
 Q("Great", [2,1,1], part("a", "Write " + fr("2⁵ × 2³", "2⁴") + " as a single power of 2", 2), part("b", "Work out the value of your answer to part (a).", 1, sp=0),
   part("c", "Is 2⁴ × 2⁴ equal to 4⁴? Show how you decide.", 1, ans="", lines=1)),
 Q("Great", [2,1,1], stem("Simplify"), part("a", "(2a³)²", 2), part("b", "(x²)³ × x", 1, sp=0), part("c", "(5x⁴)⁰", 1, sp=0)),
 Q("Killer", [1,1,1,1], stem("Work out the value of n."), part("a", "3ⁿ × 3⁴ = 3¹⁰", 1, ans="n =", sp=0), part("b", "5⁸ ÷ 5ⁿ = 5³", 1, ans="n =", sp=0), part("c", "(7ⁿ)² = 7¹²", 1, ans="n =", sp=0), part("d", "2ⁿ = 64", 1, ans="n =", sp=0)),
 Q("Killer", [1,1,1,1], part("a", "Write 4<sup>−1</sup> as a fraction.", 1, sp=0), part("b", "Write 10<sup>−3</sup> as a decimal.", 1, sp=0), part("c", "Simplify " + fr("a⁵ × a", "a⁸"), 1, sp=0), part("d", "Write 0.01 as a power of 10", 1, sp=0)),
 Q("Killer", [3,2], part("a", "Write 8² × 4³ as a single power of 2", 3, sp=2), part("b", "Write 9 × 27 as a single power of 3", 2)),
 Q("Killer", [3,2], stem("Simplify"), part("a", fr("6x⁵y²", "2x²y"), 3, sp=2), part("b", "(3x²y)³", 2)),
]
MS = [
 (1,"(a)","5⁷","1",""), (1,"(b)","7⁷","1",""), (1,"(c)","3⁸","1",""),
 (2,"(a)","a⁷","1",""), (2,"(b)","x⁴","1",""), (2,"(c)","b⁶","1",""),
 (3,"(a)","32","1",""), (3,"(b)","1","1",""), (3,"(c)","81","1",""), (3,"(d)","1","1",""),
 (4,"(a)","12x⁸","2","B1 12. B1 x⁸."), (4,"(b)","4y⁵","2","B1 4. B1 y⁵."),
 (5,"(a)","2⁴","2","M1 2⁸. A1 cao."), (5,"(b)","16","1",""), (5,"(c)","Yes: both equal 256 (2⁸ = (2²)⁴)","1",""),
 (6,"(a)","4a⁶","2","B1 4. B1 a⁶."), (6,"(b)","x⁷","1",""), (6,"(c)","1","1",""),
 (7,"(a)","6","1",""), (7,"(b)","5","1",""), (7,"(c)","6","1",""), (7,"(d)","6","1",""),
 (8,"(a)",fr(1,4),"1",""), (8,"(b)","0.001","1",""), (8,"(c)","a<sup>−2</sup> (or 1/a²)","1",""), (8,"(d)","10<sup>−2</sup>","1",""),
 (9,"(a)","2¹²","3","M1 8 = 2³ and 4 = 2². M1 2⁶ × 2⁶. A1 cao."), (9,"(b)","3⁵","2","M1 3² × 3³. A1 cao."),
 (10,"(a)","3x³y","3","B1 3. B1 x³. B1 y."), (10,"(b)","27x⁶y³","2","B1 27. B1 x⁶y³."),
]
check(Q, MS)
