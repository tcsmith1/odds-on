from qh import *
from math import gcd, lcm
from sympy import factorint, isprime
META = {"tier": "Foundation", "num": 24, "name": "Factors, multiples & primes", "calc": False}
L = [2, 9, 12, 15, 17, 21, 24, 27]
assert [n for n in L if 24 % n == 0] == [2, 12, 24] and [n for n in L if n % 3 == 0] == [9, 12, 15, 21, 24, 27] and [n for n in L if isprime(n)] == [2, 17] and [n for n in L if int(n**.5)**2 == n] == [9]
assert [d for d in range(1, 19) if 18 % d == 0] == [1, 2, 3, 6, 9, 18] and [d for d in range(1, 31) if 30 % d == 0] == [1, 2, 3, 5, 6, 10, 15, 30]
assert [p for p in range(20, 31) if isprime(p)] == [23, 29]
assert factorint(60) == {2: 2, 3: 1, 5: 1} and factorint(3600) == {2: 4, 3: 2, 5: 2}
assert gcd(24, 36) == 12 and lcm(6, 8) == 24 and gcd(15, 25) == 5
assert factorint(126) == {2: 1, 3: 2, 7: 1} and 126 % 14 == 0 and int((126*14)**.5)**2 == 126*14
assert lcm(12, 18) == 36 and lcm(12, 18, 15) == 180
assert factorint(72) == {2: 3, 3: 2} and factorint(120) == {2: 3, 3: 1, 5: 1} and gcd(72, 120) == 24 and lcm(72, 120) == 360
assert lcm(8, 6) == 24 and 24//8 == 3 and 24//6 == 4
assert [n for n in range(1, 61) if 60 % n == 0 and n % 4 == 0 and n % 3] == [4, 20] and 2**3*3**2 == 72
Q = [
 Q("Good", [1,1,1,1], stem("Here is a list of numbers."), '<p style="margin-left:28px;font-size:16px">2 &nbsp;&nbsp; 9 &nbsp;&nbsp; 12 &nbsp;&nbsp; 15 &nbsp;&nbsp; 17 &nbsp;&nbsp; 21 &nbsp;&nbsp; 24 &nbsp;&nbsp; 27</p>', stem("From the list, write down"),
   part("a", "all the factors of 24", 1, sp=0), part("b", "all the multiples of 3", 1, sp=0), part("c", "all the prime numbers", 1, sp=0), part("d", "a square number", 1, sp=0)),
 Q("Good", [2,1], part("a", "Write down all the factors of 18", 2), part("b", "Write down all the factors of 30", 1, sp=0)),
 Q("Good", [1,1,1], part("a", "Write down the first four multiples of 7", 1, sp=0), part("b", "Write down a prime number between 20 and 30", 1, sp=0), part("c", "Write down a square number that is also a multiple of 5", 1, sp=0)),
 Q("Great", [3,1], part("a", "Write 60 as a product of its prime factors.", 3, sp=2), part("b", "Write 3600 as a product of its prime factors. Give your answer in index form.", 1, sp=1)),
 Q("Great", [2,2,1], part("a", "Work out the highest common factor (HCF) of 24 and 36", 2), part("b", "Work out the lowest common multiple (LCM) of 6 and 8", 2), part("c", "Write down the HCF of 15 and 25", 1, sp=0)),
 Q("Great", [2,1,1], part("a", "Write 126 as a product of its prime factors.", 2), part("b", "Is 126 a multiple of 14? Give a reason.", 1, ans="", lines=1),
   part("c", "What is the smallest whole number you can multiply 126 by to make a square number?", 1, sp=0)),
 Q("Killer", [3,2], stem("Bus A leaves the station every 12 minutes. Bus B leaves every 18 minutes. Both leave together at 9:00 am."), part("a", "When do they next leave together?", 3, sp=2),
   part("b", "Bus C leaves every 15 minutes, and also leaves at 9:00 am. When do all three buses next leave together?", 2)),
 Q("Killer", [4], stem("72 = 2³ × 3² &nbsp;&nbsp;&nbsp;&nbsp; 120 = 2³ × 3 × 5"), whole("Work out the HCF and the LCM of 72 and 120", 4, ans="HCF ________ &nbsp; LCM", sp=3)),
 Q("Killer", [3,1], part("a", "Bread rolls come in packs of 8. Sausages come in packs of 6. Kim wants exactly the same number of rolls and sausages. What is the smallest number of packs of each she can buy?", 3, ans="Rolls ________ packs &nbsp; Sausages ________ packs", sp=2),
   part("b", "Sam says, 'When you add two prime numbers the answer is always even.' Give an example to show Sam is wrong.", 1, ans="", lines=1)),
 Q("Killer", [2,2], part("a", "Find two numbers that are factors of 60, multiples of 4, but not multiples of 3", 2, ans="Answer ______ and"),
   part("b", "2<sup>a</sup> × 3<sup>b</sup> = 72. Work out the values of a and b.", 2, ans="a = ______ &nbsp; b =")),
]
MS = [
 (1,"(a)","2, 12, 24","1",""), (1,"(b)","9, 12, 15, 21, 24, 27","1",""), (1,"(c)","2, 17","1",""), (1,"(d)","9","1",""),
 (2,"(a)","1, 2, 3, 6, 9, 18","2","B1 four or five correct with no extras."), (2,"(b)","1, 2, 3, 5, 6, 10, 15, 30","1",""),
 (3,"(a)","7, 14, 21, 28","1",""), (3,"(b)","23 or 29","1",""), (3,"(c)","25 (or 100, …)","1",""),
 (4,"(a)","2 × 2 × 3 × 5 (= 2² × 3 × 5)","3","M1 a correct first step of a factor tree or division. M1 all prime factors found. A1 written as a product."), (4,"(b)","2⁴ × 3² × 5²","1",""),
 (5,"(a)","12","2","M1 listing factors or prime factors. A1 cao."), (5,"(b)","24","2","M1 listing multiples. A1 cao."), (5,"(c)","5","1",""),
 (6,"(a)","2 × 3² × 7","2","M1 a correct method. A1 cao."), (6,"(b)","Yes: 126 = 14 × 9 (it has 2 × 7 as a factor)","1",""), (6,"(c)","14","1",""),
 (7,"(a)","9:36 am","3","M1 listing multiples of 12 and 18. A1 36 minutes. A1 9:36."), (7,"(b)","12:00 noon","2","M1 LCM of 12, 18 and 15 = 180 minutes. A1 cao."),
 (8,"","HCF 24, LCM 360","4","M1 2³ × 3. A1 24. M1 2³ × 3² × 5. A1 360."),
 (9,"(a)","3 packs of rolls, 4 packs of sausages","3","M1 multiples of 8 and 6. A1 24. A1 both."), (9,"(b)","eg 2 + 3 = 5, which is odd","1",""),
 (10,"(a)","4 and 20","2","B1 one correct."), (10,"(b)","a = 3, b = 2","2","B1 B1."),
]
check(Q, MS)
