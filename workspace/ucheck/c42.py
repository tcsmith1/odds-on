from qh import *
from itertools import permutations, product
from math import comb, perm, factorial
META = {"tier": "Higher", "part": "Part 2", "num": 42, "name": "Counting outcomes (the product rule)", "calc": False}
assert 3*5*4 == 60 and 4*5*4 == 80
assert 10**4 == 10000 and perm(10, 4) == 5040
assert len(list(product("HT", "123"))) == 6
assert perm(9, 3) == 504 and sum(1 for p in permutations(range(1, 10), 3) if p[2] % 2 == 0) == 224
assert factorial(5) == 120 and sum(1 for p in permutations("ABCDE") if abs(p.index("A") - p.index("B")) == 1) == 48
assert len(range(100, 1000)) == 900 and sum(1 for k in range(100, 1000) if k % 2 and len(set(str(k))) == 3) == 320
assert 5*4*4**3 == 1280 and 5*5*4**3 == 1600
assert perm(12, 2) == 132 and comb(12, 2) == 66
nums = [p for p in permutations(range(1, 10), 4) if p[0] >= 5]
assert len(nums) == 1680 and sum(1 for p in nums if p[3] % 2) == 924
assert comb(15, 2) == 105 and comb(20, 2) == 190
Q = [
 Q("Good", [2,2], stem("A sandwich bar offers 3 types of bread, 5 fillings and 4 drinks."),
   part("a", "A lunch deal is one bread, one filling and one drink. How many different lunch deals are possible?", 2),
   part("b", "Instead, a deal is a filling and a drink, with a bread roll or with no bread. How many different deals are possible now?", 2)),
 Q("Good", [1,2], stem("A PIN uses four digits from 0 to 9."), part("a", "How many different PINs are possible?", 1, sp=0),
   part("b", "How many different PINs are possible if no digit can be used more than once?", 2)),
 Q("Good", [2], whole("A coin is flipped and a spinner numbered 1, 2 and 3 is spun.<br>List all the possible outcomes.", 2, ans="", lines=2)),
 Q("Great", [2,2], stem("Three-digit numbers are made using the digits 1 to 9. No digit can be used more than once."),
   part("a", "How many different numbers can be made?", 2), part("b", "How many of these numbers are even?", 2)),
 Q("Great", [2,2], stem("Five people, including Ana and Ben, stand in a line."), part("a", "In how many different orders can they stand?", 2),
   part("b", "In how many of these orders are Ana and Ben next to each other?", 2)),
 Q("Great", [2,2], part("a", "How many whole numbers from 100 to 999 are there?", 2), part("b", "How many of these numbers are odd and have no repeated digits?", 2)),
 Q("Killer", [3,1], stem("A code is two different letters from A, B, C, D and E, followed by three digits from 1, 2, 3 and 4.", "Digits can be repeated."),
   part("a", "How many different codes are possible?", 3), part("b", "How many codes are possible if the letters can also be repeated?", 1, sp=0)),
 Q("Killer", [2,2], stem("There are 12 players in a squad."), part("a", "A captain and a vice-captain are chosen. How many different ways can this be done?", 2),
   part("b", "Instead, two players are chosen to go to a meeting. How many different pairs are possible?", 2)),
 Q("Killer", [3,3], stem("Four-digit numbers greater than 5000 are made using the digits 1 to 9. No digit can be used more than once."),
   part("a", "How many different numbers can be made?", 3), part("b", "How many of these numbers are odd?", 3)),
 Q("Killer", [2,3], part("a", "At a meeting, each of 15 people shakes hands once with every other person. How many handshakes are there?", 2),
   part("b", "At another meeting there are 190 handshakes. How many people are there?", 3)),
]
MS = [
 (1,"(a)","60","2","M1 3 × 5 × 4. A1 cao."), (1,"(b)","80","2","M1 4 choices for the bread (including none). A1 cao."),
 (2,"(a)","10 000","1",""), (2,"(b)","5040","2","M1 10 × 9 × 8 × 7. A1 cao."),
 (3,"","H1, H2, H3, T1, T2, T3","2","B2 all six, no repeats. B1 four or five correct."),
 (4,"(a)","504","2","M1 9 × 8 × 7. A1 cao."), (4,"(b)","224","2","M1 last digit from 4 choices: 4 × 8 × 7. A1 cao."),
 (5,"(a)","120","2","M1 5 × 4 × 3 × 2 × 1. A1 cao."), (5,"(b)","48","2","M1 treats Ana and Ben as one unit: 4! × 2. A1 cao."),
 (6,"(a)","900","2","M1 999 − 100 + 1 or 9 × 10 × 10. A1 cao."), (6,"(b)","320","2","M1 last digit 5 choices (1, 3, 5, 7, 9), first digit 8 choices (not 0, not the last), middle 8: 8 × 8 × 5. A1 cao."),
 (7,"(a)","1280","3","M1 5 × 4. M1 × 4³. A1 cao."), (7,"(b)","1600","1",""),
 (8,"(a)","132","2","M1 12 × 11. A1 cao."), (8,"(b)","66","2","M1 132 ÷ 2. A1 cao."),
 (9,"(a)","1680","3","M1 5 choices for the first digit. M1 × 8 × 7 × 6. A1 cao."),
 (9,"(b)","924","3","M1 splits by first digit odd (5, 7, 9) or even (6, 8). M1 3 × 4 × 7 × 6 or 2 × 5 × 7 × 6. A1 504 + 420 = 924."),
 (10,"(a)","105","2","M1 15 × 14 ÷ 2. A1 cao."), (10,"(b)","20","3","M1 n(n − 1) ÷ 2 = 190. M1 n(n − 1) = 380 or trial. A1 cao."),
]
check(Q, MS)
