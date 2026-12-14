from qh import *
from decimal import Decimal as D
META = {"tier": "Foundation", "num": 2, "name": "Calculating with decimals", "calc": False}
assert D("4.7")+D("3.85") == D("8.55") and D(12)-D("4.36") == D("7.64") and D("0.6")*4 == D("2.4")
assert D("6.3")*4 == D("25.2") and D("9.6")/3 == D("3.2") and D("3.7")*100 == 370 and D(52)/100 == D("0.52")
assert sorted([D("0.45"), D("0.405"), D("0.5"), D("0.054")]) == [D("0.054"), D("0.405"), D("0.45"), D("0.5")]
assert D("4.6")*D("2.3") == D("10.58") and D("0.3")*D("0.02") == D("0.006") and D("7.56")/D("0.4") == D("18.9") and D("0.18")/D("0.06") == 3
assert 23*47 == 1081 and D("2.3")*D("4.7") == D("10.81") and D(1081)/D("4.7") == 230 and D("0.23")*470 == D("108.1") and D("108.1")/23 == D("4.7")
assert D(10) - D("2.4")*D("1.85") == D("5.56")
assert int(D("4.5")/D("0.35")) == 12 and D("4.5") - 12*D("0.35") == D("0.3")
assert (D("3.6")-D("1.25"))*D("0.3") == D("0.705") and D("0.8")**2 == D("0.64") and D("0.3")**2 == D("0.09")
assert D("3.4")*D("2.5") == D("8.5") and D("8.5")*D("12.6") == D("107.1")
Q = [
 Q("Good", [1,1,1], stem("Work out"), part("a", "4.7 + 3.85", 1, sp=0), part("b", "12 − 4.36", 1, sp=0), part("c", "0.6 × 4", 1, sp=0)),
 Q("Good", [2,1], stem("Work out"), part("a", "6.3 × 4", 2), part("b", "9.6 ÷ 3", 1, sp=0)),
 Q("Good", [1,1,2], part("a", "Work out 3.7 × 100", 1, sp=0), part("b", "Work out 52 ÷ 100", 1, sp=0), part("c", "Write these numbers in order of size. Start with the smallest.<br>0.45 &nbsp;&nbsp; 0.405 &nbsp;&nbsp; 0.5 &nbsp;&nbsp; 0.054", 2, sp=0)),
 Q("Great", [3,1], part("a", "Work out 4.6 × 2.3", 3, sp=2), part("b", "Work out 0.3 × 0.02", 1, sp=0)),
 Q("Great", [3,1], part("a", "Work out 7.56 ÷ 0.4", 3, sp=2), part("b", "Work out 0.18 ÷ 0.06", 1, sp=0)),
 Q("Great", [1,1,1,1], stem("Use 23 × 47 = 1081 to write down the answer to"), part("a", "2.3 × 4.7", 1, sp=0), part("b", "1081 ÷ 4.7", 1, sp=0), part("c", "0.23 × 470", 1, sp=0), part("d", "108.1 ÷ 23", 1, sp=0)),
 Q("Killer", [4], stem("Jo buys 2.4 kg of apples. Apples cost £1.85 per kg. She pays with a £10 note."), whole("How much change should she get?", 4, ans="Answer £", sp=3)),
 Q("Killer", [4], stem("A plank of wood is 4.5 m long. Ben cuts as many pieces 0.35 m long as he can from the plank."), whole("How many pieces does he cut, and how much wood is left over?", 4, ans="Answer ______ pieces, ______ m left", sp=3)),
 Q("Killer", [3,1,1], stem("Work out"), part("a", "(3.6 − 1.25) × 0.3", 3, sp=2), part("b", "0.8²", 1, sp=0), part("c", rt("0.09"), 1, sp=0)),
 Q("Killer", [5], stem("A rectangular floor measures 3.4 m by 2.5 m. Carpet costs £12.60 per square metre."), whole("Work out the cost of carpet to cover the floor exactly.", 5, ans="Answer £", sp=3)),
]
MS = [
 (1,"(a)","8.55","1",""), (1,"(b)","7.64","1",""), (1,"(c)","2.4","1",""),
 (2,"(a)","25.2","2","M1 a correct method, eg 6 × 4 + 0.3 × 4. A1 cao."), (2,"(b)","3.2","1",""),
 (3,"(a)","370","1",""), (3,"(b)","0.52","1",""), (3,"(c)","0.054, 0.405, 0.45, 0.5","2","B1 three in the correct order."),
 (4,"(a)","10.58","3","M1 46 × 23 or a full grid method. A1 1058. A1 cao."), (4,"(b)","0.006","1",""),
 (5,"(a)","18.9","3","M1 75.6 ÷ 4 (both × 10). M1 a correct division method. A1 cao."), (5,"(b)","3","1",""),
 (6,"(a)","10.81","1",""), (6,"(b)","230","1",""), (6,"(c)","108.1","1",""), (6,"(d)","4.7","1",""),
 (7,"","£5.56","4","M1 2.4 × 1.85. A1 4.44. M1 10 − their 4.44. A1 cao."),
 (8,"","12 pieces, 0.3 m left over","4","M1 4.5 ÷ 0.35 or repeated addition of 0.35. A1 12. M1 4.5 − 12 × 0.35. A1 0.3 m."),
 (9,"(a)","0.705","3","M1 2.35. M1 2.35 × 0.3. A1 cao."), (9,"(b)","0.64","1",""), (9,"(c)","0.3","1",""),
 (10,"","£107.10","5","M1 3.4 × 2.5. A1 8.5 m². M1 8.5 × 12.60. A1 107.1. A1 £107.10 (money to 2 dp)."),
]
check(Q, MS)
