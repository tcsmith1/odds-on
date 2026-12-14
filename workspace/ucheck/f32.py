from qh import *
META = {"tier": "Foundation", "part": "Part 2", "num": 32, "name": "Order of operations", "calc": False}
assert 5 + 3*4 == 17 and 20 - 12//4 == 17 and (6 + 2)*5 == 40 and 18//(2 + 4) == 3 and 7*0 + 3 == 3
assert 3**2 + 4*2 == 17 and 2*5**2 == 50 and (2*5)**2 == 100 and 4 + 6*2 == 16 and 30 - 10 - 5 == 15
assert 7 + 2*(9 - 4)**2 == 57 and (24 - 6)//(5 - 2) == 6 and 3*4**2 - 5*6 == 18
assert (6 + 4)*3 == 30 and (20 - 8)/4 == 3 and 2*(3 + 4)*5 == 70
assert (12 + 8)/(7 - 2) == 4 and (5**2 - 1)/(2*3) == 4
assert (2 + 3)*5 == 25 and 4*(6 + 8) == 56
assert 48/4*2 == 24 and 18 - 6 + 4 == 16 and 48/(4*2) == 6 and 60/5/2 == 6
assert (-3)**2 - 2*(-4) == 17 and 5 - 3**2*2 == -13
assert (3 + 5)**2/(10 - 2) - 3*2 == 2 and 3*3 + 3/3 == 10
F = fr
Q = [
 Q("Good", [1,1,1,1,1], stem("Work out"), part("a", "5 + 3 × 4", 1, sp=0), part("b", "20 − 12 ÷ 4", 1, sp=0), part("c", "(6 + 2) × 5", 1, sp=0), part("d", "18 ÷ (2 + 4)", 1, sp=0), part("e", "7 × 0 + 3", 1, sp=0)),
 Q("Good", [1,1,1], stem("Work out"), part("a", "3² + 4 × 2", 1, sp=0), part("b", "2 × 5²", 1, sp=0), part("c", "(2 × 5)²", 1, sp=0)),
 Q("Good", [2,1], part("a", "Sam says 4 + 6 × 2 = 20. Explain his mistake and give the correct answer.", 2, ans="", lines=2),
   part("b", "Kai says 30 − 10 − 5 = 25. Is he right? Give the correct answer.", 1, ans="", lines=1)),
 Q("Great", [2,1,2], stem("Work out"), part("a", "7 + 2 × (9 − 4)²", 2), part("b", "(24 − 6) ÷ (5 − 2)", 1, sp=0), part("c", "3 × 4² − 5 × 6", 2)),
 Q("Great", [1,1,1], stem("Put brackets in each calculation to make it correct."), part("a", "6 + 4 × 3 = 30", 1, ans="", sp=0), part("b", "20 − 8 ÷ 4 = 3", 1, ans="", sp=0),
   part("c", "2 × 3 + 4 × 5 = 70", 1, ans="", sp=0)),
 Q("Great", [2,2], stem("Work out"), part("a", F("12 + 8", "7 − 2"), 2), part("b", F("5² − 1", "2 × 3"), 2)),
 Q("Killer", [2,2], part("a", "Use the numbers 2, 3 and 5 once each, with + and × and brackets, to make 25.", 2, ans="", sp=1),
   part("b", "Use the numbers 4, 6 and 8 once each, with + and × and brackets, to make 56.", 2, ans="", sp=1)),
 Q("Killer", [1,1,1,1], stem("Work out"), part("a", "48 ÷ 4 × 2", 1, sp=0), part("b", "18 − 6 + 4", 1, sp=0), part("c", "60 ÷ 5 ÷ 2", 1, sp=0),
   part("d", "Explain why 48 ÷ (4 × 2) gives a different answer from (a).", 1, ans="", lines=1)),
 Q("Killer", [2,2], stem("Work out"), part("a", "(−3)² − 2 × (−4)", 2), part("b", "5 − 3² × 2", 2)),
 Q("Killer", [3,2], part("a", "Show that &nbsp; (3 + 5)² ÷ (10 − 2) − 3 × 2 = 2", 3, ans="", sp=2),
   part("b", "Use four 3s, any of + − × ÷ and brackets, to make 10.", 2, ans="", sp=1)),
]
MS = [
 (1,"(a)","17","1",""), (1,"(b)","17","1",""), (1,"(c)","40","1",""), (1,"(d)","3","1",""), (1,"(e)","3","1",""),
 (2,"(a)","17","1",""), (2,"(b)","50","1",""), (2,"(c)","100","1",""),
 (3,"(a)","He added first; × comes before +. Answer 16.","2","B1 explanation. B1 16."), (3,"(b)","No: work left to right. 15.","1",""),
 (4,"(a)","57","2","M1 5² = 25 and 2 × 25. A1 cao."), (4,"(b)","6","1",""), (4,"(c)","18","2","M1 48 or 30 seen. A1 cao."),
 (5,"(a)","(6 + 4) × 3","1",""), (5,"(b)","(20 − 8) ÷ 4","1",""), (5,"(c)","2 × (3 + 4) × 5","1",""),
 (6,"(a)","4","2","M1 20 and 5. A1 cao."), (6,"(b)","4","2","M1 24 and 6. A1 cao."),
 (7,"(a)","(2 + 3) × 5","2","B2 correct. B1 a correct method giving 25 with a slip in notation."), (7,"(b)","4 × (6 + 8)","2","B2 correct. B1 14 seen."),
 (8,"(a)","24","1",""), (8,"(b)","16","1",""), (8,"(c)","6","1",""), (8,"(d)","Brackets first: 48 ÷ 8 = 6","1",""),
 (9,"(a)","17","2","M1 9 and −8 seen. A1 cao."), (9,"(b)","−13","2","M1 9 × 2 = 18. A1 cao."),
 (10,"(a)","Shown","3","M1 8² = 64. M1 64 ÷ 8 = 8 and 3 × 2 = 6. A1 8 − 6 = 2."), (10,"(b)","e.g. 3 × 3 + 3 ÷ 3","2","B2 any correct. B1 correct value with an order-of-operations slip."),
]
check(Q, MS)
