from qh import *
from fractions import Fraction as Fr
META = {"tier": "Higher", "part": "Part 2", "num": 40, "name": "Tree diagrams", "calc": False}
assert Fr(3, 10)**2 == Fr(9, 100)
assert round(0.3*0.4, 6) == 0.12 and round(0.7*0.6, 6) == 0.42 and round(0.8*0.6, 6) == 0.48 and round(0.8*0.4 + 0.2*0.6, 6) == 0.44
assert Fr(5, 8)*Fr(4, 7) + Fr(3, 8)*Fr(2, 7) == Fr(13, 28)
assert 1 - Fr(5, 6)**2 == Fr(11, 36)
assert round(2*0.1*0.9, 6) == 0.18 and round(1 - 0.9**2, 6) == 0.19
assert 1 - Fr(6, 10)*Fr(5, 9) == Fr(2, 3)
n = 10; assert Fr(6, n)*Fr(5, n - 1) == Fr(1, 3) and n*n - n - 90 == 0
assert round(0.3*0.4 + 0.7*0.1, 6) == 0.19 and Fr(12, 19) == Fr(12, 100)/Fr(19, 100)
assert round(3*0.7**2*0.3, 6) == 0.441
F = fr
Q = [
 Q("Good", [2,2], stem("A bag contains 3 red counters and 7 blue counters.", "Ali takes a counter at random, records its colour and puts it back. He then takes a second counter at random."),
   img("n40_t1", 200), part("a", "Complete the tree diagram.", 2, ans="", sp=0), part("b", "Work out the probability that both counters are red.", 2)),
 Q("Good", [1,2], stem("The probability that it rains on Monday is 0.3", "The probability that it rains on Tuesday is 0.4", "The two events are independent."),
   part("a", "Work out the probability that it rains on both days.", 1, sp=0), part("b", "Work out the probability that it rains on neither day.", 2)),
 Q("Good", [2,2], stem("The probability that Mia passes her theory test is 0.8", "The probability that she passes her practical test is 0.6", "The events are independent."),
   part("a", "Work out the probability that she passes both tests.", 2), part("b", "Work out the probability that she passes exactly one test.", 2)),
 Q("Great", [2,3], stem("A bag contains 5 red sweets and 3 green sweets.", "Bea takes a sweet at random and eats it. She then takes a second sweet at random."),
   img("n40_t4", 200), part("a", "Complete the tree diagram.", 2, ans="", sp=0), part("b", "Work out the probability that both sweets are the same colour.", 3)),
 Q("Great", [3], whole("A fair six-sided dice is rolled twice.<br>Work out the probability of getting at least one six.", 3, sp=2)),
 Q("Great", [2,1], stem("The probability that Sam is late for school on any day is 0.1", "Each day is independent."),
   part("a", "Work out the probability that Sam is late on exactly one of two days.", 2), part("b", "Work out the probability that Sam is late on at least one of two days.", 1, sp=0)),
 Q("Killer", [4], stem("A box contains 4 white balls and 6 black balls.", "Two balls are taken at random, without replacement."),
   whole("Work out the probability that at least one of the balls is white.", 4, sp=3)),
 Q("Killer", [3,2], stem("There are n sweets in a bag. 6 of the sweets are orange.", "Hannah takes a sweet at random and eats it. She then takes another sweet at random and eats it.",
   "The probability that Hannah eats two orange sweets is " + F("1", "3")),
   part("a", "Show that n² − n − 90 = 0", 3, ans="", sp=2), part("b", "Work out the value of n.", 2, ans="n =")),
 Q("Killer", [3,2], stem("The probability that it rains on a school day is 0.3", "If it rains, the probability that the bus is late is 0.4", "If it does not rain, the probability that the bus is late is 0.1"),
   part("a", "Work out the probability that the bus is late.", 3), part("b", "The bus is late. Work out the probability that it is raining.", 2)),
 Q("Killer", [4], whole("The probability that a spinner lands on red is 0.7<br>The spinner is spun three times.<br>Work out the probability that it lands on red exactly twice.", 4, sp=3)),
]
MS = [
 (1,"(a)","1st: " + F("7","10") + "; 2nd: " + F("3","10") + ", " + F("7","10") + " on both pairs","2","B1 first stage. B1 second stage."),
 (1,"(b)",F("9","100"),"2","M1 " + F("3","10") + " × " + F("3","10") + ". A1 oe."),
 (2,"(a)","0.12","1",""), (2,"(b)","0.42","2","M1 0.7 × 0.6. A1 cao."),
 (3,"(a)","0.48","2","M1 0.8 × 0.6. A1 cao."), (3,"(b)","0.44","2","M1 0.8 × 0.4 + 0.2 × 0.6. A1 cao."),
 (4,"(a)","1st: " + F("3","8") + "; after red: " + F("3","7") + "; after green: " + F("5","7") + ", " + F("2","7"),"2","B1 two correct. B1 all correct."),
 (4,"(b)",F("13","28"),"3","M1 " + F("5","8") + " × " + F("4","7") + " or " + F("3","8") + " × " + F("2","7") + ". M1 adds both. A1 oe (" + F("26","56") + ")."),
 (5,"",F("11","36"),"3","M1 P(no six) = " + F("5","6") + " × " + F("5","6") + ". M1 1 − " + F("25","36") + " (or 3 correct products added). A1 oe."),
 (6,"(a)","0.18","2","M1 0.1 × 0.9 × 2. A1 cao."), (6,"(b)","0.19","1","1 − 0.9²."),
 (7,"",F("2","3"),"4","M1 P(both black) = " + F("6","10") + " × " + F("5","9") + ". A1 " + F("30","90") + ". M1 1 − their P. A1 oe. (Or adds three correct products.)"),
 (8,"(a)","Shown","3","M1 " + F("6","n") + " × " + F("5","n − 1") + ". M1 " + F("30","n(n − 1)") + " = " + F("1","3") + ". A1 90 = n² − n, rearranged."),
 (8,"(b)","n = 10","2","M1 (n − 10)(n + 9) = 0. A1 n = 10 (rejects −9)."),
 (9,"(a)","0.19","3","M1 0.3 × 0.4. M1 0.7 × 0.1. A1 cao."), (9,"(b)",F("12","19"),"2","M1 0.12 ÷ 0.19. A1 oe."),
 (10,"","0.441","4","M1 0.7 × 0.7 × 0.3. M1 three orders (RRN, RNR, NRR). M1 3 × 0.147. A1 cao."),
]
check(Q, MS)
