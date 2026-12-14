from qh import *
from fractions import Fraction as F
META = {"tier": "Foundation", "num": 25, "name": "Equivalent & simplifying fractions", "calc": False}
assert (F(6,8), F(15,20), F(12,36), F(14,21)) == (F(3,4), F(3,4), F(1,3), F(2,3))
assert F(2,3) == F(8,12) and F(5,9) == F(20,36) and F(7,8) == F(35,40)
assert [f for f in (F(6,10), F(9,12), F(12,20), F(15,25)) if f == F(3,5)] == [F(3,5)]*3 and F(2,7) == F(10,35)
assert F(17,4) == 4 + F(1,4) and 3 + F(2,5) == F(17,5) and F(48,64) == F(3,4) and 2 + F(3,4) == F(11,4)
assert sorted([F(2,3), F(3,5), F(7,10)]) == [F(3,5), F(2,3), F(7,10)] and sorted([5/6, 0.8, 7/9], reverse=True) == [5/6, 0.8, 7/9]
assert F(25,60) == F(5,12) and F(35,100) == F(7,20) and F(45,200) == F(9,40)
assert (F(1,3)+F(1,2))/2 == F(5,12)
assert F(21,35) == F("0.6") and F(84,126) == F(2,3) and F("0.45") == F(9,20)
assert F(4,7) > F(5,9) and F(2,3) > F("0.65")
assert [F(n,40) for n in range(11, 15) if F(n,40).denominator == 40] == [F(11,40), F(13,40)]
assert [n for n in range(5, 9) if F(n,12).denominator == 12] == [5, 7]
Q = [
 Q("Good", [1,1,1,1], stem("Write each fraction in its simplest form."), part("a", fr(6, 8), 1, sp=0), part("b", fr(15, 20), 1, sp=0), part("c", fr(12, 36), 1, sp=0), part("d", fr(14, 21), 1, sp=0)),
 Q("Good", [1,1,1], stem("Work out the missing numbers."), part("a", fr(2, 3) + " = " + fr("☐", 12), 1, ans="☐ =", sp=0), part("b", fr(5, "☐") + " = " + fr(20, 36), 1, ans="☐ =", sp=0), part("c", fr(7, 8) + " = " + fr(35, "☐"), 1, ans="☐ =", sp=0)),
 Q("Good", [2,1], part("a", "Which of these fractions are equivalent to " + fr(3, 5) + "?<br>" + fr(6, 10) + " &nbsp;&nbsp; " + fr(9, 12) + " &nbsp;&nbsp; " + fr(12, 20) + " &nbsp;&nbsp; " + fr(15, 25), 2, sp=0),
   part("b", "Write a fraction equivalent to " + fr(2, 7) + " that has a numerator of 10", 1, sp=0)),
 Q("Great", [1,1,1,1], part("a", "Write " + fr(17, 4) + " as a mixed number.", 1, sp=0), part("b", "Write 3" + fr(2, 5) + " as an improper fraction.", 1, sp=0), part("c", "Write " + fr(48, 64) + " in its simplest form.", 1, sp=0),
   part("d", "Write 2" + fr(3, 4) + " as an improper fraction.", 1, sp=0)),
 Q("Great", [3,1], part("a", "Write these fractions in order of size. Start with the smallest.<br>" + fr(2, 3) + " &nbsp;&nbsp;&nbsp; " + fr(3, 5) + " &nbsp;&nbsp;&nbsp; " + fr(7, 10), 3, sp=2),
   part("b", "Write these in order of size. Start with the largest.<br>" + fr(5, 6) + " &nbsp;&nbsp;&nbsp; 0.8 &nbsp;&nbsp;&nbsp; " + fr(7, 9), 1, sp=1)),
 Q("Great", [2,1,1], stem("Give each answer as a fraction in its simplest form."), part("a", "What fraction of an hour is 25 minutes?", 2), part("b", "What fraction of a metre is 35 cm?", 1, sp=0), part("c", "What fraction of £2 is 45p?", 1, sp=0)),
 Q("Killer", [4], whole("Work out the fraction that is exactly halfway between " + fr(1, 3) + " and " + fr(1, 2) + ".", 4, sp=3)),
 Q("Killer", [2,2,1], part("a", "Is " + fr(21, 35) + " equal to 0.6? Show how you decide.", 2, ans=""), part("b", "Write " + fr(84, 126) + " in its simplest form.", 2), part("c", "Write 0.45 as a fraction in its simplest form.", 1, sp=0)),
 Q("Killer", [3,1], part("a", "Ben says " + fr(4, 7) + " is bigger than " + fr(5, 9) + ". Is Ben correct? You must show your working.", 3, ans="", sp=2), part("b", "Which is bigger, " + fr(2, 3) + " or 0.65?", 1, sp=0)),
 Q("Killer", [3,2], part("a", "Write down a fraction with a denominator of 40 that lies between " + fr(1, 4) + " and " + fr(3, 8) + " and is in its simplest form.", 3, sp=2),
   part("b", "How many fractions with a denominator of 12 lie between " + fr(1, 3) + " and " + fr(3, 4) + " and are in their simplest form?", 2)),
]
MS = [
 (1,"(a)",fr(3,4),"1",""), (1,"(b)",fr(3,4),"1",""), (1,"(c)",fr(1,3),"1",""), (1,"(d)",fr(2,3),"1",""),
 (2,"(a)","8","1",""), (2,"(b)","9","1",""), (2,"(c)","40","1",""),
 (3,"(a)",fr(6,10)+", "+fr(12,20)+", "+fr(15,25),"2","B1 two correct with no wrong ones."), (3,"(b)",fr(10,35),"1",""),
 (4,"(a)","4"+fr(1,4),"1",""), (4,"(b)",fr(17,5),"1",""), (4,"(c)",fr(3,4),"1",""), (4,"(d)",fr(11,4),"1",""),
 (5,"(a)",fr(3,5)+", "+fr(2,3)+", "+fr(7,10),"3","M1 a common denominator (30) or decimals. M1 18/30, 20/30, 21/30. A1 cao."), (5,"(b)",fr(5,6)+", 0.8, "+fr(7,9),"1",""),
 (6,"(a)",fr(5,12),"2","M1 25/60. A1 cao."), (6,"(b)",fr(7,20),"1",""), (6,"(c)",fr(9,40),"1",""),
 (7,"",fr(5,12),"4","M1 a common denominator, eg 2/6 and 3/6. M1 4/12 and 6/12. M1 halfway is 5/12, or (1/3 + 1/2) ÷ 2. A1 cao."),
 (8,"(a)","Yes: " + fr(21,35) + " = " + fr(3,5) + " = 0.6","2","M1 simplifying to 3/5. A1 conclusion."), (8,"(b)",fr(2,3),"2","M1 a correct partial simplification. A1 cao."), (8,"(c)",fr(9,20),"1",""),
 (9,"(a)","Yes: " + fr(36,63) + " &gt; " + fr(35,63),"3","M1 a common denominator 63. M1 36/63 and 35/63. A1 conclusion."), (9,"(b)",fr(2,3),"1",""),
 (10,"(a)",fr(11,40)+" or "+fr(13,40),"3","M1 1/4 = 10/40. M1 3/8 = 15/40. A1 11/40 or 13/40 (not 12/40 or 14/40)."), (10,"(b)","2 ("+fr(5,12)+" and "+fr(7,12)+")","2","M1 4/12 and 9/12 identified. A1 cao."),
]
check(Q, MS)
