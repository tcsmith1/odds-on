from qh import *
from fractions import Fraction as F
META = {"tier": "Foundation", "num": 19, "name": "Fractions, decimals & percentages", "calc": False}
assert F("0.7") == F(7,10) and float(F(1,4)) == 0.25 and 0.45 == 45/100 and F(3,100) == F(3,100)
assert float(F(3,5)) == 0.6 and F("0.15") == F(3,20) and F(8,100) == F(2,25)
assert sorted([0.3, 0.25, 0.28]) == [0.25, 0.28, 0.3] and sorted([0.7, 0.75, 0.72], reverse=True) == [0.75, 0.72, 0.7]
assert float(F(3,8)) == 0.375 and F("0.36") == F(9,25) and F(7,20) == F(35,100)
assert F(2,3) > F(65,100) and float(F(1,8)) == 0.125 and 0.05*100 == 5
assert 1 - F(3,5) - F(1,4) == F(15,100) and F(1,4)*200 == 50
assert sorted([0.83, 5/6, 0.82, 0.8]) == [0.8, 0.82, 0.83, 5/6]
assert F(17,20) == F(85,100) and max(85, 84, 86) == 86
assert F("0.125") == F(1,8) and 2.25 == 2+1/4 and 1.4 == 140/100
assert round(1 - 0.4 - 0.3 - 0.18, 2) == 0.12 and round(6/0.12) == 50 and 0.4*50 == 20
Q = [
 Q("Good", [1,1,1,1], part("a", "Write 0.7 as a fraction.", 1, sp=0), part("b", "Write " + fr(1, 4) + " as a decimal.", 1, sp=0), part("c", "Write 45% as a decimal.", 1, sp=0), part("d", "Write " + fr(3, 100) + " as a percentage.", 1, ans="Answer ________ %", sp=0)),
 Q("Good", [3], stem("Complete the table. Write each fraction in its simplest form."),
   T(("Fraction", "Decimal", "Percentage"), (fr(1, 2), "0.5", "50%"), (fr(3, 5), "", ""), ("", "0.15", ""), ("", "", "8%"), w=[140, 140, 140], hc=False), whole("", 3, ans="", sp=0)),
 Q("Good", [2,2], part("a", "Write these in order of size. Start with the smallest.<br>0.3 &nbsp;&nbsp;&nbsp; " + fr(1, 4) + " &nbsp;&nbsp;&nbsp; 28%", 2, sp=1),
   part("b", "Write these in order of size. Start with the largest.<br>0.7 &nbsp;&nbsp;&nbsp; " + fr(3, 4) + " &nbsp;&nbsp;&nbsp; 72%", 2, sp=1)),
 Q("Great", [2,1,1], part("a", "Write " + fr(3, 8) + " as a decimal.", 2), part("b", "Write 0.36 as a fraction in its simplest form.", 1, sp=0), part("c", "Write " + fr(7, 20) + " as a percentage.", 1, ans="Answer ________ %", sp=0)),
 Q("Great", [2,1,1], part("a", "Which is larger, " + fr(2, 3) + " or 65%? Show how you decide.", 2, ans="Answer"), part("b", "Write " + fr(1, 8) + " as a percentage.", 1, ans="Answer ________ %", sp=0),
   part("c", "Write 0.05 as a percentage.", 1, ans="Answer ________ %", sp=0)),
 Q("Great", [3,1], stem("In a survey, " + fr(3, 5) + " of people chose apples, 0.25 chose bananas and the rest chose pears."), part("a", "What percentage chose pears?", 3, ans="Answer ________ %", sp=2),
   part("b", "200 people took part. How many chose bananas?", 1, sp=0)),
 Q("Killer", [4], stem("Write these in order of size. Start with the smallest."), '<p style="margin-left:28px;font-size:16px">0.83 &nbsp;&nbsp;&nbsp; ' + fr(5, 6) + ' &nbsp;&nbsp;&nbsp; 82% &nbsp;&nbsp;&nbsp; ' + fr(4, 5) + '</p>', whole("", 4, sp=2)),
 Q("Killer", [3,1], stem("Three students sat the same test.", "Ali scored " + fr(17, 20) + " of the marks. Ben scored 84%. Cara scored 0.86 of the marks."),
   part("a", "Who did best? You must show your working.", 3, ans="Answer", sp=2), part("b", "Write Ben's score as a fraction in its simplest form.", 1, sp=0)),
 Q("Killer", [1,1,1,1], part("a", "Write " + fr(1, 3) + " as a decimal.", 1, sp=0), part("b", "Write 0.125 as a fraction in its simplest form.", 1, sp=0), part("c", "Write 2" + fr(1, 4) + " as a decimal.", 1, sp=0), part("d", "Write 140% as a decimal.", 1, sp=0)),
 Q("Killer", [4,1], stem("In a class, 0.4 of the students walk to school, " + fr(3, 10) + " come by bus, 18% come by car and the rest cycle.", "6 students cycle."),
   part("a", "How many students are in the class?", 4, sp=3), part("b", "How many students walk?", 1, sp=0)),
]
MS = [
 (1,"(a)",fr(7,10),"1",""), (1,"(b)","0.25","1",""), (1,"(c)","0.45","1",""), (1,"(d)","3%","1",""),
 (2,"","3/5 = 0.6 = 60%; 3/20 = 0.15 = 15%; 2/25 = 0.08 = 8%","3","B3 all six correct. B2 four or five. B1 two or three."),
 (3,"(a)",fr(1,4)+", 28%, 0.3","2","M1 converted to a common form. A1 cao."), (3,"(b)",fr(3,4)+", 72%, 0.7","2","M1 converted to a common form. A1 cao."),
 (4,"(a)","0.375","2","M1 a division method, or 3 × 0.125. A1 cao."), (4,"(b)",fr(9,25),"1",""), (4,"(c)","35%","1",""),
 (5,"(a)",fr(2,3)+" (66.7% &gt; 65%)","2","M1 2/3 = 66.6…% or 0.666… A1 conclusion."), (5,"(b)","12.5%","1",""), (5,"(c)","5%","1",""),
 (6,"(a)","15%","3","M1 3/5 = 60%. M1 0.25 = 25%. A1 cao."), (6,"(b)","50","1",""),
 (7,"",fr(4,5)+", 82%, 0.83, "+fr(5,6),"4","M1 4/5 = 0.8. M1 82% = 0.82. M1 5/6 = 0.833… A1 cao in original form."),
 (8,"(a)","Cara (86% against 85% and 84%)","3","M1 17/20 = 85%. M1 all in the same form. A1 conclusion."), (8,"(b)",fr(21,25),"1",""),
 (9,"(a)","0.333… (0.3 recurring)","1",""), (9,"(b)",fr(1,8),"1",""), (9,"(c)","2.25","1",""), (9,"(d)","1.4","1",""),
 (10,"(a)","50","4","M1 all as percentages: 40%, 30%, 18%. M1 cycle = 12%. M1 6 ÷ 0.12, or 12% = 6 so 1% = 0.5. A1 cao."), (10,"(b)","20","1",""),
]
check(Q, MS)
