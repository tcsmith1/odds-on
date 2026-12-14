from qh import *
from math import gcd
from sympy import factorint
META = {"tier": "Higher", "part": "Part 2", "num": 35, "name": "Primes, prime factors, HCF & LCM", "calc": False}
lcm = lambda a, b: a*b // gcd(a, b)
assert factorint(180) == {2: 2, 3: 2, 5: 1} and factorint(180**2) == {2: 4, 3: 4, 5: 2}
assert gcd(24, 36) == 12 and lcm(8, 12) == 24 and [p for p in range(30, 51) if all(p % d for d in range(2, p))] == [31, 37, 41, 43, 47]
assert factorint(84) == {2: 2, 3: 1, 7: 1} and gcd(84, 180) == 12
A, B = 2**3*3*5**2, 2**2*3**3*5; assert gcd(A, B) == 60 and lcm(A, B) == 5400
assert gcd(72, 120) == 24 and lcm(72, 120) == 360
assert (2**2*3*7) % 12 == 0 and factorint(196) == {2: 2, 7: 2}
assert lcm(12, 18) == 36 and len(range(0, 181, 36)) == 6
assert gcd(84, 60) == 12 and (84//12)*(60//12) == 35
assert gcd(18, 24) == 6 and lcm(18, 24) == 72 and gcd(14, 35) == 7 and lcm(14, 35) == 70
m = 2**3*3*5**2; assert int((m*6)**0.5)**2 == m*6
assert factorint(1200) == {2: 4, 3: 1, 5: 2} and round((1200*180)**(1/3))**3 == 1200*180
Q = [
 Q("Good", [2,1], part("a", "Write 180 as a product of its prime factors. Give your answer in index form.", 2),
   part("b", "Hence write 180² as a product of its prime factors in index form.", 1)),
 Q("Good", [1,1,2], part("a", "Find the highest common factor (HCF) of 24 and 36.", 1, sp=0), part("b", "Find the lowest common multiple (LCM) of 8 and 12.", 1, sp=0),
   part("c", "Write down all the prime numbers between 30 and 50.", 2, sp=0)),
 Q("Good", [2,1], part("a", "Write 84 as a product of its prime factors.", 2), part("b", "Use your answers to 1(a) and 3(a) to find the HCF of 84 and 180.", 1)),
 Q("Great", [2,2], stem("A = 2³ × 3 × 5² &nbsp;&nbsp;&nbsp; B = 2² × 3³ × 5"),
   part("a", "Find the HCF of A and B. Give your answer as an ordinary number.", 2), part("b", "Find the LCM of A and B. Give your answer as an ordinary number.", 2)),
 Q("Great", [4], whole("Find the HCF and the LCM of 72 and 120.", 4, ans="HCF ________ &nbsp; LCM", sp=3)),
 Q("Great", [1,2], stem("N = 2² × 3 × 7"), part("a", "Is N a multiple of 12? Give a reason.", 1, ans="", lines=1),
   part("b", "Write 196 as a product of prime factors. Hence explain why 196 is a square number.", 2, ans="", sp=2)),
 Q("Killer", [3,1], stem("A bus on route A leaves the station every 12 minutes.", "A bus on route B leaves the station every 18 minutes.", "Both buses leave the station at 9:00 am."),
   part("a", "When is the next time both buses leave the station together?", 3), part("b", "How many times do they leave together from 9:00 am to 12:00 noon, including both of these times?", 1)),
 Q("Killer", [4], stem("A rectangle measuring 84 cm by 60 cm is cut into identical squares, with no paper left over.", "The squares are as large as possible."),
   whole("How many squares are there?", 4, sp=3)),
 Q("Killer", [3,3], part("a", "The HCF of two numbers is 6 and their LCM is 72. One of the numbers is 18. Work out the other number.", 3),
   part("b", "Two numbers are both greater than 7. Their HCF is 7 and their LCM is 70. Work out the two numbers.", 3)),
 Q("Killer", [2,3], part("a", "m = 2³ × 3 × 5². Find the smallest whole number k so that mk is a square number.", 2, ans="k ="),
   part("b", "Find the smallest whole number n so that 1200n is a cube number.", 3, ans="n =")),
]
MS = [
 (1,"(a)","2² × 3² × 5","2","M1 a correct factor tree or division, or 2 × 2 × 3 × 3 × 5. A1 index form."), (1,"(b)","2<sup>4</sup> × 3<sup>4</sup> × 5²","1","Ft their (a), powers doubled."),
 (2,"(a)","12","1",""), (2,"(b)","24","1",""), (2,"(c)","31, 37, 41, 43, 47","2","B2 all five, no extras. B1 four correct, at most one extra."),
 (3,"(a)","2² × 3 × 7","2","M1 correct method. A1 oe."), (3,"(b)","12","1",""),
 (4,"(a)","60","2","M1 2² × 3 × 5. A1 cao."), (4,"(b)","5400","2","M1 2³ × 3³ × 5². A1 cao."),
 (5,"","HCF 24, LCM 360","4","M1 72 = 2³ × 3². M1 120 = 2³ × 3 × 5 (or a Venn diagram). A1 HCF 24. A1 LCM 360."),
 (6,"(a)","Yes: it contains 2² × 3 = 12","1",""), (6,"(b)","2² × 7²; 196 = (2 × 7)² = 14²","2","B1 2² × 7². B1 all powers even, so 196 = 14²."),
 (7,"(a)","9:36 am","3","M1 lists multiples of 12 and 18, or prime factors. A1 LCM 36. A1 cao."), (7,"(b)","6","1","9:00, 9:36, 10:12, 10:48, 11:24, 12:00. Ft their LCM."),
 (8,"","35","4","M1 looks for the HCF. A1 squares of side 12 cm. M1 (84 ÷ 12) × (60 ÷ 12) or 5040 ÷ 144. A1 cao."),
 (9,"(a)","24","3","M1 HCF × LCM = product of the numbers, or 18 = 2 × 3², 72 = 2³ × 3². M1 432 ÷ 18 or needs 2³. A1 cao."),
 (9,"(b)","14 and 35","3","M1 both are multiples of 7. M1 product 490, or lists 7 × 70, 14 × 35. A1 cao."),
 (10,"(a)","k = 6","2","M1 needs even powers, e.g. 2 × 3. A1 cao."), (10,"(b)","n = 180","3","M1 1200 = 2<sup>4</sup> × 3 × 5². M1 needs 2² × 3² × 5. A1 cao."),
]
check(Q, MS)
