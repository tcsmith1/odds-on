from qh import *
from itertools import permutations, product
from fractions import Fraction as Fr
META = {"tier": "Foundation", "part": "Part 2", "num": 34, "name": "Listing outcomes", "calc": False}
assert len(list(product("HT", repeat=2))) == 4 and Fr(1, 4) == Fr(1, 4)
assert len(list(product("CHE", "WJ"))) == 6 and Fr(3, 6) == Fr(1, 2)
pr = [a*b for a in (2, 4, 6) for b in (1, 3, 5, 7)]; assert sorted(pr) == sorted([2, 6, 10, 14, 4, 12, 20, 28, 6, 18, 30, 42]) and Fr(sum(p > 10 for p in pr), 12) == Fr(7, 12) and all(p % 2 == 0 for p in pr)
assert 4*6 == 24 and 10**3 == 1000 and len(list(permutations(range(1, 6), 3))) == 60
assert len(list(permutations("ABC"))) == 6 and len(list(permutations("ABCD"))) == 24 and sum(1 for p in permutations("ABC") if p[0] == "A") == 2
assert 26*26*10 == 6760 and 26*25*10 == 6500
evens = [p for p in permutations([2, 3, 5, 8], 3) if p[2] % 2 == 0]; assert len(evens) == 12
assert sum(1 for p in permutations([2, 3, 5, 8], 3) if p[0] >= 5) == 12
prods = [a*b for a in range(1, 5) for b in range(1, 5)]
assert Fr(prods.count(12), 16) == Fr(1, 8) and Fr(sum(1 for p in prods if p % 2 == 0), 16) == Fr(3, 4) and Fr(sum(1 for p in prods if p > 10), 16) == Fr(3, 16)
assert 35 // 5 == 7 and 35*3 == 105 and 7*7*3 == 147
assert 9*10*10*5 == 4500 and 4500 < 10000/2
Q = [
 Q("Good", [2,1], part("a", "A coin is flipped twice. List all the possible outcomes.", 2, ans="", lines=1), part("b", "What is the probability of getting two heads?", 1, sp=0)),
 Q("Good", [2,1,1], stem("A café sells cheese (C), ham (H) or egg (E) sandwiches, and water (W) or juice (J)."), part("a", "List all the possible combinations of one sandwich and one drink.", 2, ans="", lines=2),
   part("b", "How many combinations are there?", 1, sp=0), part("c", "A combination is chosen at random. What is the probability it includes juice?", 1, sp=0)),
 Q("Good", [2,1,1], stem("Ria picks a card at random from the cards 2, 4 and 6. Tom picks a card at random from the cards 1, 3, 5 and 7. Their two numbers are multiplied."),
   part("a", "Complete the table to show all the possible products.", 2, ans="", sp=0),
   T(["×", "1", "3", "5", "7"], ["2", "", "", "", ""], ["4", "", "", "", ""], ["6", "", "", "", ""]),
   part("b", "Work out the probability that the product is greater than 10.", 1, sp=0), part("c", "What is the probability that the product is odd? Explain.", 1, ans="", sp=0)),
 Q("Great", [1,1,2], part("a", "A menu has 4 starters and 6 main courses. How many different starter-and-main combinations are there?", 1, sp=0),
   part("b", "How many different 3-digit codes can be made using the digits 0 to 9?", 1, sp=0),
   part("c", "How many 3-digit codes can be made using the digits 1 to 5 if no digit is repeated?", 2)),
 Q("Great", [1,1,1,1], part("a", "In how many different orders can the letters A, B and C be written?", 1, sp=0), part("b", "List them.", 1, ans="", lines=1),
   part("c", "In how many different orders can 4 people stand in a line?", 1, sp=0), part("d", "How many of the orders in (b) start with A?", 1, sp=0)),
 Q("Great", [2,1], stem("A password is two letters (A to Z) followed by one digit (0 to 9)."), part("a", "How many different passwords are possible?", 2),
   part("b", "How many are possible if the two letters must be different?", 1, sp=0)),
 Q("Killer", [3,1], stem("Three-digit numbers are made using the cards 2, 3, 5 and 8. Each card is used at most once."),
   part("a", "How many even numbers can be made?", 3), part("b", "How many of the numbers are greater than 500?", 1, sp=0)),
 Q("Killer", [3,1,1], stem("Two spinners, each numbered 1 to 4, are spun. The scores are multiplied."),
   part("a", "Work out the probability that the score is 12.", 3), part("b", "Work out the probability that the score is even.", 1, sp=0), part("c", "Work out the probability that the score is greater than 10.", 1, sp=0)),
 Q("Killer", [2,1,1], stem("Ali has 5 T-shirts and some pairs of shorts. He can make 35 different outfits of one T-shirt and one pair of shorts."),
   part("a", "How many pairs of shorts does he have?", 2), part("b", "He also chooses one of 3 pairs of trainers. How many outfits are possible now?", 1, sp=0),
   part("c", "He then buys 2 more T-shirts. How many outfits (T-shirt, shorts and trainers) are possible?", 1, sp=0)),
 Q("Killer", [3,2], stem("A 4-digit PIN uses the digits 0 to 9. The first digit cannot be 0 and the last digit must be even."),
   part("a", "How many PINs are possible?", 3), part("b", "Sam says, ‘Fewer than half of all possible 4-digit codes from 0000 to 9999 follow these rules.’ Is Sam right? Show how you decide.", 2, ans="", lines=2)),
]
MS = [
 (1,"(a)","HH, HT, TH, TT","2","B2 all four, no repeats. B1 three correct."), (1,"(b)",fr("1","4"),"1",""),
 (2,"(a)","CW, CJ, HW, HJ, EW, EJ","2","B2 all six. B1 four or five."), (2,"(b)","6","1",""), (2,"(c)",fr("3","6") + " = " + fr("1","2"),"1",""),
 (3,"(a)","Row 2: 2, 6, 10, 14. Row 4: 4, 12, 20, 28. Row 6: 6, 18, 30, 42","2","B2 all correct. B1 eight or more correct."), (3,"(b)",fr("7","12"),"1",""),
 (3,"(c)","0: every product is even, because Ria's card is always even","1",""),
 (4,"(a)","24","1",""), (4,"(b)","1000","1",""), (4,"(c)","60","2","M1 5 × 4 × 3. A1 cao."),
 (5,"(a)","6","1",""), (5,"(b)","ABC, ACB, BAC, BCA, CAB, CBA","1",""), (5,"(c)","24","1",""), (5,"(d)","2","1",""),
 (6,"(a)","6760","2","M1 26 × 26 × 10. A1 cao."), (6,"(b)","6500","1",""),
 (7,"(a)","12","3","M1 last digit 2 or 8. M1 2 × 3 × 2 or a full systematic list. A1 cao."), (7,"(b)","12","1","First digit 5 or 8."),
 (8,"(a)",fr("2","16") + " = " + fr("1","8"),"3","M1 a full table or list of 16 outcomes. M1 (3, 4) and (4, 3). A1 oe."),
 (8,"(b)",fr("12","16") + " = " + fr("3","4"),"1",""), (8,"(c)",fr("3","16"),"1","12, 12, 16."),
 (9,"(a)","7","2","M1 35 ÷ 5. A1 cao."), (9,"(b)","105","1",""), (9,"(c)","147","1","7 × 7 × 3."),
 (10,"(a)","4500","3","M1 9 choices for the first digit. M1 9 × 10 × 10 × 5. A1 cao."), (10,"(b)","Yes: 4500 is less than 5000","2","M1 10 000 codes, half is 5000. A1 yes, with comparison."),
]
check(Q, MS)
