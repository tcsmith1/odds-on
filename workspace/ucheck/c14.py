from qh import *
META = {"tier": "Higher", "num": 14, "name": "Bounds & error intervals", "calc": True}
assert round(8.35*5.65, 4) == 47.1775 and round(2*(8.25 + 5.55), 2) == 27.6
assert round(395/52.65, 2) == 7.50
assert round(6.25 - 3.845, 3) == 2.405 and round(6.15/3.855, 2) == 1.60
assert int(745/80.5) == 9 and 8*92.5 == 740
assert round(41.65/3.265, 1) == 12.8 and round(41.55/3.275, 1) == 12.7
assert round((7.25**2 + 9.65**2)**0.5, 2) == 12.07
assert round(125.5**(1/3), 3) == 5.007 and round(49.5**0.5, 2) == 7.04
Q = [
 Q("Good", [1,1,1], stem("Write down the error interval for each value."), part("a", "a = 8.4, rounded to 1 decimal place", 1, ans=""), part("b", "b = 720, rounded to the nearest 10", 1, ans=""), part("c", "c = 3.7, truncated to 1 decimal place", 1, ans="")),
 Q("Good", [1,1,1], part("a", "Write down the error interval for d = 5000, rounded to 1 significant figure.", 1, ans=""),
   part("b", "A mass is 64 kg to the nearest kg. Write down its lower bound and upper bound.", 1, ans="Lower ________ &nbsp; Upper"),
   part("c", "A length is 2.40 m to the nearest cm. Write down its error interval.", 1, ans="")),
 Q("Good", [2,1,1], part("a", "n is an integer. n rounded to the nearest 10 is 80.<br>Write down the smallest and largest possible values of n.", 2, ans="Smallest ________ &nbsp; Largest"),
   part("b", "A length is 12 cm to the nearest cm. Could the actual length be 12.5 cm? Explain.", 1, lines=1), part("c", "Write down the error interval for x = 9, rounded to the nearest whole number.", 1, ans="")),
 Q("Great", [2,2], stem("A rectangle measures 8.3 cm by 5.6 cm, both to 1 decimal place."), part("a", "Work out the upper bound of its area.", 2, ans="Answer ________ cm²"), part("b", "Work out the lower bound of its perimeter.", 2, ans="Answer ________ cm")),
 Q("Great", [4], stem("A runner runs 400 m, to the nearest 10 m, in 52.6 seconds, to 1 decimal place."), whole("Work out the lower bound of her average speed. Give your answer to 3 significant figures.", 4, ans="Answer ________ m/s", sp=3)),
 Q("Great", [2,2], stem("x = 6.2 to 1 decimal place. y = 3.85 to 2 decimal places."), part("a", "Work out the upper bound of x − y.", 2), part("b", "Work out the lower bound of x ÷ y. Give your answer to 3 significant figures.", 2)),
 Q("Killer", [4,1], stem("A lift has a maximum load of 750 kg, to the nearest 10 kg.", "Each person is assumed to weigh 80 kg, to the nearest kg."),
   part("a", "Work out the greatest number of people the lift can definitely carry.", 4, sp=3),
   part("b", "8 people with a mean mass of 92 kg, to the nearest kg, get in the lift. Could the lift be overloaded? Show how you decide.", 1, lines=2)),
 Q("Killer", [4], stem("a = 41.6 to 1 decimal place. b = 3.27 to 2 decimal places."), whole("Work out a ÷ b to a suitable degree of accuracy. Give a reason for your answer.", 4, sp=3)),
 Q("Killer", [4], stem("A right-angled triangle has shorter sides of 7.2 cm and 9.6 cm, both to 1 decimal place."), whole("Work out the upper bound of the length of its hypotenuse. Give your answer to 2 decimal places.", 4, ans="Answer ________ cm", sp=3)),
 Q("Killer", [2,3], part("a", "A cube has volume 125 cm³, to the nearest cm³. Work out the upper bound of the length of one side. Give your answer to 3 decimal places.", 2, ans="Answer ________ cm"),
   part("b", "A square has area 50 cm², to the nearest cm². Work out the lower bound of its perimeter. Give your answer to 3 significant figures.", 3, ans="Answer ________ cm", sp=2)),
]
assert round(4*49.5**0.5, 1) == 28.1
MS = [
 (1,"(a)","8.35 ≤ a < 8.45","1",""), (1,"(b)","715 ≤ b < 725","1",""), (1,"(c)","3.7 ≤ c < 3.8","1",""),
 (2,"(a)","4500 ≤ d < 5500","1",""), (2,"(b)","63.5 kg and 64.5 kg","1",""), (2,"(c)","2.395 ≤ L < 2.405","1",""),
 (3,"(a)","75 and 84","2","B1 each."), (3,"(b)","No: 12.5 would round to 13","1",""), (3,"(c)","8.5 ≤ x < 9.5","1",""),
 (4,"(a)","47.1775 cm²","2","M1 8.35 × 5.65. A1 cao (accept 47.2)."), (4,"(b)","27.6 cm","2","M1 2 × (8.25 + 5.55). A1 cao."),
 (5,"","7.50 m/s","4","B1 395. B1 52.65. M1 395 ÷ 52.65. A1 7.50 (7.502…)."),
 (6,"(a)","2.405","2","M1 6.25 − 3.845. A1 cao."), (6,"(b)","1.60","2","M1 6.15 ÷ 3.855. A1 1.60 (1.595…)."),
 (7,"(a)","9","4","B1 745. B1 80.5. M1 745 ÷ 80.5 (= 9.25…). A1 9."), (7,"(b)","No: at most 8 × 92.5 = 740 kg, below 745 kg","1",""),
 (8,"","13","4","M1 41.65 ÷ 3.265 (= 12.76…). M1 41.55 ÷ 3.275 (= 12.69…). A1 both bounds. A1 13: both round to 13 to 2 s.f."),
 (9,"","12.07 cm","4","B1 7.25 and 9.65. M1 7.25² + 9.65². M1 square root. A1 12.07."),
 (10,"(a)","5.007 cm","2","M1 cube root of 125.5. A1 cao."), (10,"(b)","28.1 cm","3","B1 49.5. M1 4 × √49.5. A1 28.1 (28.14…)."),
]
check(Q, MS)
