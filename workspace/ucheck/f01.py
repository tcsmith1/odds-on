from qh import *
META = {"tier": "Foundation", "num": 1, "name": "Money & best buys", "calc": True}
r2 = lambda v: round(v + 1e-9, 2)
assert r2(3*1.25 + 0.85) == 4.60 and r2(10 - 4.60) == 5.40 and r2(2*8.5 + 3*5.75) == 34.25 and int(30/5.75) == 5
assert r2(4.50 + 0.85) == 5.35 and r2(1.38/6) == 0.23 and r2(2.20/10) == 0.22
assert r2(11.40*37.5) == 427.50 and r2(4*11.40*1.5) == 68.40 and r2(15 + 120*0.04) == 19.80 and 300 + (22 - 15)/0.04 == 475
assert (r2(1.20/2.5), r2(1.80/4), r2(4.25/10)) == (0.48, 0.45, 0.43)
assert r2(2*2.40) == 4.80 and r2(3*2.40*0.7) == 5.04
assert r2(7*7.49 + 12*1.15) == 66.23 and r2(60 - 6*7.49 - 12*1.15) == 1.26
assert r2(90*0.53) == 47.70 and r2(1240*0.245) == 303.80 and r2((47.70 + 303.80)*1.05) == 369.08
Q = [
 Q("Good", [2,1], stem("Sam buys 3 pens at £1.25 each and a ruler for 85p."), part("a", "Work out the total cost.", 2, ans="Answer £"), part("b", "He pays with a £10 note. How much change should he get?", 1, ans="Answer £", sp=0)),
 Q("Good", [2,2], stem("Cinema tickets cost £8.50 for an adult and £5.75 for a child."), part("a", "Work out the cost of tickets for 2 adults and 3 children.", 2, ans="Answer £"),
   part("b", "Jo has £30. What is the greatest number of child tickets she can buy?", 2, ans="Answer")),
 Q("Good", [1,1,1], part("a", "Write 345p in pounds.", 1, ans="Answer £", sp=0), part("b", "Write £0.07 in pence.", 1, ans="Answer ________ p", sp=0), part("c", "Work out £4.50 + 85p. Give your answer in pounds.", 1, ans="Answer £", sp=0)),
 Q("Great", [3], stem("A pack of 6 eggs costs £1.38. A pack of 10 eggs costs £2.20."), whole("Which pack is the better value? You must show your working.", 3, sp=2)),
 Q("Great", [2,2], stem("Amy is paid £11.40 per hour."), part("a", "One week she works 37.5 hours. How much is she paid?", 2, ans="Answer £"),
   part("b", "Overtime is paid at time and a half. How much is she paid for 4 hours of overtime?", 2, ans="Answer £")),
 Q("Great", [3,2], stem("A phone contract costs £15 per month. This includes 300 minutes of calls.", "Every extra minute costs 4p."), part("a", "In March, Raj uses 420 minutes. Work out his bill for March.", 3, ans="Answer £", sp=2),
   part("b", "In April his bill is £22. How many minutes did he use in April?", 2, ans="Answer ________ minutes")),
 Q("Killer", [3,1], stem("Orange juice is sold in three sizes."), T(("Size", "250 ml", "400 ml", "1 litre"), ("Price", "£1.20", "£1.80", "£4.25"), w=[80, 90, 90, 90]),
   part("a", "Which size is the best value? You must show your working.", 3, ans="Answer", sp=2), part("b", "Give a reason why someone might not buy the best value size.", 1, ans="", lines=1)),
 Q("Killer", [4], stem("Notebooks cost £2.40 each in two shops.", "Shop A: buy 3, pay for 2. &nbsp;&nbsp;&nbsp; Shop B: 30% off every notebook."), whole("Lucy wants 3 notebooks. Which shop is cheaper, and by how much?", 4, sp=3)),
 Q("Killer", [4,1], stem("Mo has £60 to spend on a party. He wants 7 pizzas at £7.49 each and 12 drinks at £1.15 each."), part("a", "Does he have enough money? You must show your working.", 4, ans="", sp=3),
   part("b", "He decides to buy only 6 pizzas and the 12 drinks. How much money does he have left?", 1, ans="Answer £", sp=1)),
 Q("Killer", [5], stem("An electricity bill has a standing charge of 53p per day. Each unit used costs 24.5p. VAT of 5% is then added to the total.", "Over 90 days, a family uses 1240 units."), whole("Work out the total bill.", 5, ans="Answer £", sp=3)),
]
MS = [
 (1,"(a)","£4.60","2","M1 3 × 1.25 + 0.85. A1 cao."), (1,"(b)","£5.40","1","Ft 10 − their (a)."),
 (2,"(a)","£34.25","2","M1 2 × 8.50 + 3 × 5.75. A1 cao."), (2,"(b)","5","2","M1 30 ÷ 5.75 (5.2…) or repeated addition. A1 cao."),
 (3,"(a)","£3.45","1",""), (3,"(b)","7p","1",""), (3,"(c)","£5.35","1",""),
 (4,"","10 eggs: 22p each against 23p each","3","M1 1.38 ÷ 6 or 2.20 ÷ 10. M1 both. A1 correct conclusion from correct values. Other methods, eg the cost of 30 eggs, are fine."),
 (5,"(a)","£427.50","2","M1 11.40 × 37.5. A1 cao."), (5,"(b)","£68.40","2","M1 11.40 × 1.5 (= 17.10). A1 cao."),
 (6,"(a)","£19.80","3","M1 120 extra minutes. M1 120 × 0.04 (= 4.80). A1 cao."), (6,"(b)","475","2","M1 (22 − 15) ÷ 0.04 (= 175). A1 cao."),
 (7,"(a)","1 litre: 42.5p per 100 ml (against 48p and 45p)","3","M1 a comparable price for one size. M1 for all three. A1 conclusion from correct values."), (7,"(b)","eg they cannot use it all before it goes off, or cannot afford the bigger bottle","1",""),
 (8,"","Shop A, by 24p","4","M1 shop A 2 × 2.40 = £4.80. M1 shop B 3 × 2.40 × 0.7. A1 £5.04. A1 A, 24p."),
 (9,"(a)","No: the total is £66.23, which is more than £60","4","M1 7 × 7.49 (= 52.43). M1 12 × 1.15 (= 13.80). A1 66.23. A1 conclusion."), (9,"(b)","£1.26","1",""),
 (10,"","£369.08","5","M1 90 × 0.53 (= 47.70). M1 1240 × 0.245 (= 303.80). M1 adding (351.50). M1 × 1.05. A1 369.08 (accept 369.07)."),
]
check(Q, MS)
