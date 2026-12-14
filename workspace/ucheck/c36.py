from qh import *
from fractions import Fraction as Fr
import statistics as st
META = {"tier": "Higher", "part": "Part 2", "num": 36, "name": "Averages: lists, tables & grouped data", "calc": True}
L = [4, 9, 6, 12, 9]; assert st.mean(L) == 8 and st.median(L) == 9 and max(L) - min(L) == 8
g = {0: 3, 1: 7, 2: 5, 3: 4, 4: 1}; vals = [k for k, f in g.items() for _ in range(f)]
assert len(vals) == 20 and sum(vals) == 33 and Fr(33, 20) == Fr(165, 100) and st.median(vals) == 1.5 and st.mode(vals) == 1
assert 35 - (3 + 8 + 5 + 10) == 9 and 6*8 - 35 == 13
f = [4, 9, 12, 5]; mids = [5, 15, 25, 35]; assert sum(f) == 30 and sum(a*b for a, b in zip(f, mids)) == 630 and 630/30 == 21
assert (20*64 + 30*70)/50 == 67.6 and 40 - 26 == 14 and 5*11 - 40 == 15
k = 4; assert Fr(6*10 + k*30 + 10*50, 16 + k) == 34
assert st.mean([7, 9, 14]) == 10 and st.median([7, 9, 14]) == 9 and 14 - 7 == 7
assert st.mean([5, 5, 7, 11]) == 7 and st.median([5, 5, 7, 11]) == 6 and st.mode([5, 5, 7, 11]) == 5
Q = [
 Q("Good", [2,1,1], stem("Here are five numbers: &nbsp; 4, &nbsp; 9, &nbsp; 6, &nbsp; 12, &nbsp; 9"),
   part("a", "Work out the mean.", 2), part("b", "Work out the median.", 1, sp=0), part("c", "Work out the range.", 1, sp=0)),
 Q("Good", [1,2,1,1], stem("The table shows the number of goals a team scored in 20 matches."),
   T(["Goals", "0", "1", "2", "3", "4"], ["Frequency", "3", "7", "5", "4", "1"]),
   part("a", "Write down the mode.", 1, sp=0), part("b", "Work out the total number of goals.", 2), part("c", "Work out the mean number of goals per match.", 1, sp=0), part("d", "Work out the median.", 1, sp=0)),
 Q("Good", [2,2], stem("Five numbers have a mean of 7. Four of the numbers are 3, 8, 5 and 10."),
   part("a", "Work out the fifth number.", 2), part("b", "A sixth number is added. The mean goes up by 1. Work out the sixth number.", 2)),
 Q("Great", [1,3,1], stem("The table shows the times, t minutes, 30 students took to get to school."),
   T(["Time (t minutes)", "Frequency"], ["0 < t ≤ 10", "4"], ["10 < t ≤ 20", "9"], ["20 < t ≤ 30", "12"], ["30 < t ≤ 40", "5"], hc=False),
   part("a", "Write down the modal class.", 1, sp=0), part("b", "Work out an estimate of the mean time.", 3, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; minutes"),
   part("c", "Explain why your answer to (b) is only an estimate.", 1, ans="", lines=1)),
 Q("Great", [3], whole("Class A has 20 students. Their mean test score is 64.<br>Class B has 30 students. Their mean test score is 70.<br>Work out the mean score for all 50 students.", 3)),
 Q("Great", [2,2], part("a", "The mean of 6, 9, x and 11 is 10. Work out the value of x.", 2, ans="x ="),
   part("b", "One more number is added to the four numbers in (a). The mean becomes 11. Work out the number added.", 2)),
 Q("Killer", [4], stem("The table shows the masses, m kg, of some parcels."),
   T(["Mass (m kg)", "Frequency"], ["0 < m ≤ 20", "6"], ["20 < m ≤ 40", "k"], ["40 < m ≤ 60", "10"], hc=False),
   stem("An estimate of the mean mass is 34 kg."), whole("Work out the value of k.", 4, ans="k =", sp=3)),
 Q("Killer", [3], whole("Three whole numbers have a mean of 10, a median of 9 and a range of 7.<br>Work out the three numbers.", 3, ans="______ , ______ ,", sp=2)),
 Q("Killer", [3], whole("Four whole numbers have a mode of 5, a median of 6 and a mean of 7.<br>Work out the four numbers.", 3, ans="______ , ______ , ______ ,", sp=2)),
 Q("Killer", [2,1,2], part("a", "5 marks are added to every score in a test. What happens to the mean and the range of the scores?", 2, ans="", lines=2),
   part("b", "Instead, every score is doubled. What happens to the mean and the range?", 1, ans="", lines=1),
   part("c", "Set A has mean 12 and range 8. Set B has mean 14 and range 3. Make two comparisons between the sets.", 2, ans="", lines=2)),
]
MS = [
 (1,"(a)","8","2","M1 40 ÷ 5. A1 cao."), (1,"(b)","9","1",""), (1,"(c)","8","1",""),
 (2,"(a)","1","1",""), (2,"(b)","33","2","M1 0 + 7 + 10 + 12 + 4. A1 cao."), (2,"(c)","1.65","1","Ft their (b) ÷ 20."), (2,"(d)","1.5","1","10th value 1, 11th value 2."),
 (3,"(a)","9","2","M1 5 × 7 = 35. A1 cao."), (3,"(b)","13","2","M1 6 × 8 = 48. A1 cao."),
 (4,"(a)","20 < t ≤ 30","1",""), (4,"(b)","21","3","M1 midpoints 5, 15, 25, 35. M1 Σfx = 630 (or ÷ 30). A1 cao."), (4,"(c)","Midpoints are used; the exact times are not known","1",""),
 (5,"","67.6","3","M1 20 × 64 = 1280 or 30 × 70 = 2100. M1 (1280 + 2100) ÷ 50. A1 cao. (67 is M0.)"),
 (6,"(a)","14","2","M1 4 × 10 = 40. A1 cao."), (6,"(b)","15","2","M1 5 × 11 = 55. A1 cao."),
 (7,"","k = 4","4","M1 midpoints 10, 30, 50. M1 (60 + 30k + 500) ÷ (16 + k) = 34. M1 560 + 30k = 544 + 34k. A1 cao."),
 (8,"","7, 9, 14","3","M1 total 30. M1 a + c = 21 and c − a = 7. A1 cao."),
 (9,"","5, 5, 7, 11","3","M1 total 28. M1 5, 5, 7 (median 6 from 5 and 7). A1 cao."),
 (10,"(a)","Mean goes up by 5; range stays the same","2","B1 B1."), (10,"(b)","Both are doubled","1",""),
 (10,"(c)","e.g. B is higher on average; A is more spread out","2","B1 compares means (B higher). B1 compares ranges (A more varied / less consistent)."),
]
check(Q, MS)
