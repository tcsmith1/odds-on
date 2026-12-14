from qh import *
from fractions import Fraction as F
META = {"tier": "Higher", "num": 30, "name": "Standard form", "calc": False}
assert 4.5e4 == 45000 and abs(7.2e-4 - 0.00072) < 1e-15 and 3.6e5 == 360000
assert 3e4*2e5 == 6e9 and 8e9/4e3 == 2e6
assert sorted([3.2e-3, 5e-4, 4e-4, 2.9e-3]) == [4e-4, 5e-4, 2.9e-3, 3.2e-3]
assert 6e7*4e-3 == 2.4e5 and abs(8e6/2e-2 - 4e8) < 1 and 4.5e6+3e5 == 4.8e6 and abs((7e-3-5e-4) - 6.5e-3) < 1e-15
assert abs(2e-15*3e6 - 6e-9) < 1e-20 and abs(1/2e-15 - 5e14) < 1
assert F(6*10**24, 75*10**21) == 80 and 6e24+7.5e22 == 6.075e24
assert (1.6e9)**0.5 == 4e4 and abs((2e-3)**3 - 8e-9) < 1e-20
assert 1.5e11/3e8 == 500 and divmod(500, 60) == (8, 20)
n = 3; a, b = 2*10**n, 5*10**(n+1); assert a*b == 10**(2*n+2) and a+b == 52*10**n
Q = [
 Q("Good", [1,1,1], part("a", "Write 45 000 in standard form.", 1, sp=0), part("b", "Write 0.000 72 in standard form.", 1, sp=0), part("c", "Write 3.6 × 10<sup>5</sup> as an ordinary number.", 1, sp=0)),
 Q("Good", [2,2], stem("Work out each of these. Give your answers in standard form."), part("a", "(3 × 10<sup>4</sup>) × (2 × 10<sup>5</sup>)", 2), part("b", "(8 × 10<sup>9</sup>) ÷ (4 × 10<sup>3</sup>)", 2)),
 Q("Good", [2], stem("Write these numbers in order of size. Start with the smallest."), '<p style="margin-left:28px">3.2 × 10<sup>−3</sup> &nbsp;&nbsp;&nbsp; 0.0005 &nbsp;&nbsp;&nbsp; 4 × 10<sup>−4</sup> &nbsp;&nbsp;&nbsp; 2.9 × 10<sup>−3</sup></p>', whole("", 2, ans="Answer", sp=1)),
 Q("Great", [2,2], stem("Work out each of these. Give your answers in standard form."), part("a", "(6 × 10<sup>7</sup>) × (4 × 10<sup>−3</sup>)", 2), part("b", "(8 × 10<sup>6</sup>) ÷ (2 × 10<sup>−2</sup>)", 2)),
 Q("Great", [2,2], stem("Work out each of these. Give your answers in standard form."), part("a", "(4.5 × 10<sup>6</sup>) + (3 × 10<sup>5</sup>)", 2), part("b", "(7 × 10<sup>−3</sup>) − (5 × 10<sup>−4</sup>)", 2)),
 Q("Great", [2,2], stem("A virus has a mass of 2 × 10<sup>−15</sup> grams."), part("a", "Work out the total mass of 3 × 10<sup>6</sup> of these viruses. Give your answer in standard form.", 2, ans="Answer ________ g"),
   part("b", "How many of these viruses would have a total mass of 1 gram? Give your answer in standard form.", 2)),
 Q("Killer", [3,2], stem("The mass of the Earth is 6 × 10<sup>24</sup> kg. The mass of the Moon is 7.5 × 10<sup>22</sup> kg."), part("a", "How many times heavier is the Earth than the Moon?", 3, sp=2), part("b", "Work out the total mass of the Earth and the Moon. Give your answer in standard form.", 2, ans="Answer ________ kg")),
 Q("Killer", [3,2], stem("Work out each of these. Give your answers in standard form."), part("a", rt("1.6 × 10<sup>9</sup>"), 3, sp=2), part("b", "(2 × 10<sup>−3</sup>)³", 2)),
 Q("Killer", [4], stem("Light travels at 3 × 10<sup>8</sup> metres per second. The Sun is 1.5 × 10<sup>11</sup> metres from the Earth."), whole("How long does light take to travel from the Sun to the Earth? Give your answer in minutes and seconds.", 4, ans="Answer ______ min ______ s", sp=3)),
 Q("Killer", [3,2], stem("a = 2 × 10<sup>n</sup> and b = 5 × 10<sup>n+1</sup>, where n is an integer."), part("a", "Write ab in standard form. Give your answer in terms of n.", 3, sp=2), part("b", "Write a + b in standard form. Give your answer in terms of n.", 2)),
]
MS = [
 (1,"(a)","4.5 × 10<sup>4</sup>","1",""), (1,"(b)","7.2 × 10<sup>−4</sup>","1",""), (1,"(c)","360 000","1",""),
 (2,"(a)","6 × 10<sup>9</sup>","2","M1 6 and 10<sup>9</sup> seen, or 6 000 000 000. A1 cao."), (2,"(b)","2 × 10<sup>6</sup>","2","M1 2 000 000. A1 cao."),
 (3,"","4 × 10<sup>−4</sup>, 0.0005, 2.9 × 10<sup>−3</sup>, 3.2 × 10<sup>−3</sup>","2","M1 all converted to the same form. A1 cao."),
 (4,"(a)","2.4 × 10<sup>5</sup>","2","M1 24 × 10<sup>4</sup>. A1 cao."), (4,"(b)","4 × 10<sup>8</sup>","2","M1 4 and 10<sup>8</sup>. A1 cao."),
 (5,"(a)","4.8 × 10<sup>6</sup>","2","M1 4 500 000 + 300 000. A1 cao."), (5,"(b)","6.5 × 10<sup>−3</sup>","2","M1 0.007 − 0.0005. A1 cao."),
 (6,"(a)","6 × 10<sup>−9</sup>","2","M1 2 × 3 and 10<sup>−15 + 6</sup>. A1 cao."), (6,"(b)","5 × 10<sup>14</sup>","2","M1 1 ÷ (2 × 10<sup>−15</sup>). A1 cao."),
 (7,"(a)","80","3","M1 6 × 10<sup>24</sup> ÷ 7.5 × 10<sup>22</sup>. M1 0.8 × 10² or 600 ÷ 7.5. A1 cao."), (7,"(b)","6.075 × 10<sup>24</sup>","2","M1 600 × 10<sup>22</sup> + 7.5 × 10<sup>22</sup>. A1 cao."),
 (8,"(a)","4 × 10<sup>4</sup>","3","M1 16 × 10<sup>8</sup>. M1 √16 × √10<sup>8</sup>. A1 cao."), (8,"(b)","8 × 10<sup>−9</sup>","2","M1 2³ and 10<sup>−9</sup>. A1 cao."),
 (9,"","8 min 20 s","4","M1 1.5 × 10<sup>11</sup> ÷ 3 × 10<sup>8</sup>. A1 500 seconds. M1 500 ÷ 60. A1 8 min 20 s."),
 (10,"(a)","1 × 10<sup>2n+2</sup>","3","M1 2 × 5 = 10. M1 10<sup>2n+1</sup>. A1 cao."), (10,"(b)","5.2 × 10<sup>n+1</sup>","2","M1 2 × 10<sup>n</sup> + 50 × 10<sup>n</sup> = 52 × 10<sup>n</sup>. A1 cao."),
]
check(Q, MS)
