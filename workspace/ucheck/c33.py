from qh import *
import math
META = {"tier": "Higher", "part": "Part 2", "num": 33, "name": "Estimation", "calc": False}
assert 40*6/0.2 == 1200 and round((6**2 + 4)/2) == 20 and 400*20 == 8000
assert math.isclose(0.6*30/3, 6) and math.isclose(6*3, 18) and math.isclose(6e3*3e4, 1.8e8)
assert 3*10**2 == 300
assert 200*60/400 == 30 and math.ceil(198*62/380) == 33
assert 60*60*20*400 == 28_800_000 and math.isclose(4e9*3e7, 1.2e17)
assert math.isclose(math.sqrt(100)/0.4, 25) and 30*0.5 == 15 and 29.7*0.48 < 15
assert 3*5**2*10 == 750 and 3.14159*4.9**2*10.3 < 1000
F = fr
Q = [
 Q("Good", [1,1,1,1], part("a", "Round 0.0472 to 1 significant figure.", 1, sp=0), part("b", "Round 68 350 to 2 significant figures.", 1, sp=0),
   part("c", "Round 3.0496 to 3 significant figures.", 1, sp=0), part("d", "Round 0.000 608 1 to 2 significant figures.", 1, sp=0)),
 Q("Good", [3], whole("By rounding each number to 1 significant figure, estimate the value of &nbsp; " + F("41.3 × 5.87", "0.198") + "<br>Show your rounded values.", 3, sp=2)),
 Q("Good", [3], whole("Estimate the value of &nbsp; " + F("6.1² + 3.9", "2.03") + "<br>Show your rounded values.", 3, sp=2)),
 Q("Great", [2,2], stem("A school buys 397 theatre tickets at £18.95 each."), part("a", "Estimate the total cost.", 2, ans="£"),
   part("b", "Is your estimate bigger or smaller than the exact cost? Give a reason.", 2, ans="", lines=2)),
 Q("Great", [3], whole("Estimate the value of &nbsp; " + F("0.587 × 31.4", "2.93"), 3, sp=2)),
 Q("Great", [4], whole("Estimate the value of &nbsp; (6.12 × 10<sup>3</sup>) × (2.9 × 10<sup>4</sup>)<br>Give your answer in standard form.", 4, sp=2)),
 Q("Killer", [3,2], stem("A rectangular field measures 198 m by 62 m.", "One box of grass seed covers 380 m²."),
   part("a", "Estimate the number of boxes needed to cover the field.", 3), part("b", "Kai buys the number of boxes from your estimate. Will he have enough? Explain your answer.", 2, ans="", lines=2)),
 Q("Killer", [3,1], part("a", "Estimate the number of seconds in a year. Give your answer in standard form to 1 significant figure.", 3),
   part("b", "A computer does 4.2 × 10<sup>9</sup> calculations every second. Use your answer to (a) to estimate how many it does in a year.", 1)),
 Q("Killer", [3,2], part("a", "Estimate the value of &nbsp; " + F(rt("99.6 + 2.03"), "0.397"), 3),
   part("b", "Without working it out exactly, explain whether 29.7 × 0.48 is more or less than 15.", 2, ans="", lines=2)),
 Q("Killer", [3,2], stem("A cylinder has radius 4.9 cm and height 10.3 cm."), part("a", "Using π ≈ 3, estimate the volume of the cylinder.", 3, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm³"),
   part("b", "Jo says, ‘The cylinder holds more than 1 litre of water.’ Use your estimate to decide whether Jo is right.", 2, ans="", lines=2)),
]
MS = [
 (1,"(a)","0.05","1",""), (1,"(b)","68 000","1",""), (1,"(c)","3.05","1",""), (1,"(d)","0.000 61","1",""),
 (2,"","1200","3","M1 two of 40, 6, 0.2. M1 240 ÷ 0.2. A1 cao (from 1 s.f. values)."),
 (3,"","20","3","M1 6² + 4 and 2. M1 40 ÷ 2. A1 cao."),
 (4,"(a)","£8000","2","M1 400 × 20. A1 cao."), (4,"(b)","Bigger, both numbers rounded up","2","B1 bigger. B1 reason: 397 and 18.95 were both rounded up."),
 (5,"","6","3","M1 two of 0.6, 30, 3. M1 18 ÷ 3. A1 cao."),
 (6,"","1.8 × 10<sup>8</sup>","4","M1 6 × 3 = 18. M1 10<sup>3</sup> × 10<sup>4</sup> = 10<sup>7</sup>. A1 18 × 10<sup>7</sup>. A1 cao."),
 (7,"(a)","30","3","M1 200 × 60 = 12 000. M1 ÷ 400. A1 cao."), (7,"(b)","No, with reason","2","B1 no. B1 e.g. 62 was rounded down and 380 was rounded up, so 30 is too few (exact: 33 boxes)."),
 (8,"(a)","3 × 10<sup>7</sup>","3","M1 60 × 60 × 24 (or 20) × 365 (or 400). M1 correct product of rounded values, e.g. 28 800 000. A1 3 × 10<sup>7</sup>. Accept 4 × 10<sup>7</sup> from 60 × 60 × 30 × 400."),
 (8,"(b)","1.2 × 10<sup>17</sup>","1","Ft 4 × 10<sup>9</sup> × their (a)."),
 (9,"(a)","25","3","M1 √100 = 10. M1 10 ÷ 0.4. A1 cao."), (9,"(b)","Less than 15","2","B1 30 × 0.5 = 15. B1 both numbers were rounded up, so the exact answer is less."),
 (10,"(a)","750 cm³","3","M1 3 × 5² × 10. A1 750. B1 units (cm³)."), (10,"(b)","No","2","M1 1 litre = 1000 cm³. A1 no: about 750 cm³, well under 1000 even allowing for rounding."),
]
check(Q, MS)
