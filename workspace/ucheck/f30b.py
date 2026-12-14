from qh import *
from fractions import Fraction as Fr
META = {"tier": "Foundation", "num": 30, "name": "Fraction operations", "calc": False}
assert Fr(2, 7) + Fr(3, 7) == Fr(5, 7) and Fr(7, 9) - Fr(4, 9) == Fr(1, 3) and Fr(2, 3)*Fr(4, 5) == Fr(8, 15) and Fr(3, 4)*Fr(2, 9) == Fr(1, 6)
assert Fr(1, 3) + Fr(1, 4) == Fr(7, 12) and Fr(5, 6) - Fr(1, 4) == Fr(7, 12)
assert Fr(3, 5)/2 == Fr(3, 10) and Fr(2, 3)/Fr(4, 9) == Fr(3, 2)
assert Fr(3, 2) + Fr(8, 3) == Fr(25, 6) and Fr(13, 4) - Fr(5, 3) == Fr(19, 12)
assert Fr(5, 2)*Fr(6, 5) == 3 and Fr(15, 4)/Fr(5, 4) == 3
assert 3 + Fr(2, 5) == Fr(17, 5) and Fr(23, 6) == 3 + Fr(5, 6) and sorted([Fr(3, 4), Fr(2, 3), Fr(5, 8)]) == [Fr(5, 8), Fr(2, 3), Fr(3, 4)]
assert Fr(4, 3)*Fr(9, 4) == 3
assert Fr(27, 4)/Fr(3, 4) == 9 and int(Fr(27, 4)/Fr(5, 4)) == 5 and Fr(27, 4) - 5*Fr(5, 4) == Fr(1, 2)
rest = 1 - Fr(1, 4); assert 1 - Fr(1, 4) - Fr(2, 5)*rest == Fr(9, 20)
assert 600/Fr(2, 3) == 900 and Fr(7, 3) - Fr(3, 4) + Fr(7, 6) == Fr(11, 4)
F = fr
M = lambda w, n, d: f"{w}" + F(n, d)
Q = [
 Q("Good", [1,1,1,1], stem("Work out each answer. Give it in its simplest form."), part("a", F("2", "7") + " + " + F("3", "7"), 1, sp=0), part("b", F("7", "9") + " − " + F("4", "9"), 1, sp=0),
   part("c", F("2", "3") + " × " + F("4", "5"), 1, sp=0), part("d", F("3", "4") + " × " + F("2", "9"), 1, sp=0)),
 Q("Good", [2,2], stem("Work out"), part("a", F("1", "3") + " + " + F("1", "4"), 2), part("b", F("5", "6") + " − " + F("1", "4"), 2)),
 Q("Good", [1,2], stem("Work out"), part("a", F("3", "5") + " ÷ 2", 1, sp=0), part("b", F("2", "3") + " ÷ " + F("4", "9") + " &nbsp; Give your answer as a mixed number.", 2)),
 Q("Great", [2,2], stem("Work out. Give each answer as a mixed number."), part("a", M(1, "1", "2") + " + " + M(2, "2", "3"), 2), part("b", M(3, "1", "4") + " − " + M(1, "2", "3"), 2)),
 Q("Great", [2,2], stem("Work out"), part("a", M(2, "1", "2") + " × " + M(1, "1", "5"), 2), part("b", M(3, "3", "4") + " ÷ " + M(1, "1", "4"), 2)),
 Q("Great", [1,1,1], part("a", "Write " + M(3, "2", "5") + " as an improper fraction.", 1, sp=0), part("b", "Write " + F("23", "6") + " as a mixed number.", 1, sp=0),
   part("c", "Write these fractions in order of size, smallest first: &nbsp; " + F("3", "4") + " &nbsp; " + F("2", "3") + " &nbsp; " + F("5", "8"), 1, sp=0)),
 Q("Killer", [4], whole("Show that &nbsp; " + M(1, "1", "3") + " × " + M(2, "1", "4") + " = 3", 4, ans="", sp=3)),
 Q("Killer", [3,2], stem("A rope is " + M(6, "3", "4") + " m long."), part("a", "How many pieces of length " + F("3", "4") + " m can be cut from the rope?", 3),
   part("b", "Instead, pieces of length " + M(1, "1", "4") + " m are cut. How many whole pieces can be cut, and how much rope is left?", 2, ans="______ pieces, ______ m left")),
 Q("Killer", [4], whole("Sam spends " + F("1", "4") + " of his money on Monday.<br>He spends " + F("2", "5") + " of the money he has left on Tuesday.<br>What fraction of his money does he have left now?", 4, sp=3)),
 Q("Killer", [2,3], part("a", "A jug is " + F("2", "3") + " full. It contains 600 ml. How much does it hold when full?", 2, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ml"),
   part("b", "Work out &nbsp; " + M(2, "1", "3") + " − " + F("3", "4") + " + " + M(1, "1", "6") + " &nbsp; Give your answer as a mixed number.", 3)),
]
MS = [
 (1,"(a)",F("5","7"),"1",""), (1,"(b)",F("1","3"),"1",""), (1,"(c)",F("8","15"),"1",""), (1,"(d)",F("1","6"),"1",""),
 (2,"(a)",F("7","12"),"2","M1 common denominator 12. A1 cao."), (2,"(b)",F("7","12"),"2","M1 " + F("10","12") + " − " + F("3","12") + ". A1 cao."),
 (3,"(a)",F("3","10"),"1",""), (3,"(b)","1" + F("1","2"),"2","M1 " + F("2","3") + " × " + F("9","4") + ". A1 cao."),
 (4,"(a)","4" + F("1","6"),"2","M1 " + F("3","2") + " + " + F("8","3") + " or whole numbers and fractions separately. A1 cao."),
 (4,"(b)","1" + F("7","12"),"2","M1 " + F("13","4") + " − " + F("5","3") + " = " + F("39 − 20","12") + ". A1 cao."),
 (5,"(a)","3","2","M1 " + F("5","2") + " × " + F("6","5") + ". A1 cao."), (5,"(b)","3","2","M1 " + F("15","4") + " × " + F("4","5") + ". A1 cao."),
 (6,"(a)",F("17","5"),"1",""), (6,"(b)","3" + F("5","6"),"1",""), (6,"(c)",F("5","8") + ", " + F("2","3") + ", " + F("3","4"),"1",""),
 (7,"","Shown","4","M1 " + F("4","3") + ". M1 " + F("9","4") + ". M1 " + F("36","12") + ". A1 = 3."),
 (8,"(a)","9","3","M1 " + F("27","4") + ". M1 " + F("27","4") + " ÷ " + F("3","4") + ". A1 cao."), (8,"(b)","5 pieces, " + F("1","2") + " m left","2","M1 " + F("27","4") + " ÷ " + F("5","4") + " = 5.4. A1 both."),
 (9,"",F("9","20"),"4","M1 " + F("3","4") + " left. M1 " + F("2","5") + " × " + F("3","4") + " = " + F("3","10") + ". M1 " + F("3","4") + " − " + F("3","10") + ". A1 cao."),
 (10,"(a)","900 ml","2","M1 600 ÷ 2 × 3. A1 cao."), (10,"(b)","2" + F("3","4"),"3","M1 improper fractions or common denominator 12. M1 " + F("28 − 9 + 14","12") + ". A1 cao."),
]
check(Q, MS)
