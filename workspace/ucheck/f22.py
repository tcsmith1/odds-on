from qh import *
from statistics import mean, median, mode
META = {"tier": "Foundation", "num": 22, "name": "Averages & range", "calc": True}
D = [4, 7, 2, 9, 7, 5, 8]; assert mode(D) == 7 and median(D) == 7 and max(D)-min(D) == 7 and mean(D) == 6
assert mean([12, 15, 18, 15]) == 15 and round(mean([2.5, 3.1, 4.0]), 2) == 3.2
E3 = [3, 8, 6, 10, 4, 9]; assert median(E3) == 7 and max(E3)-min(E3) == 7
assert (0*5+1*8+2*4+3*3)/20 == 1.25 and 3-0 == 3
assert 8*5-(5+9+10+6) == 10 and max(5,9,10,6,10)-min(5,9,10,6,10) == 5
assert (5*4+15*9+25*5+35*2)/20 == 17.5 and 6*12-5*11 == 17
S = [3, 3, 5, 9]; assert mode(S) == 3 and median(S) == 4 and mean(S) == 5
assert (12*152+18*147)/30 == 149
Q = [
 Q("Good", [1,1,1,2], stem("Here are seven numbers."), '<p style="margin-left:28px;font-size:16px">4 &nbsp;&nbsp; 7 &nbsp;&nbsp; 2 &nbsp;&nbsp; 9 &nbsp;&nbsp; 7 &nbsp;&nbsp; 5 &nbsp;&nbsp; 8</p>',
   part("a", "Write down the mode.", 1, sp=0), part("b", "Work out the median.", 1, sp=0), part("c", "Work out the range.", 1, sp=0), part("d", "Work out the mean.", 2)),
 Q("Good", [2,1], part("a", "Work out the mean of 12, 15, 18 and 15", 2), part("b", "Work out the mean of 2.5, 3.1 and 4.0", 1, sp=0)),
 Q("Good", [2,1], stem("Here are six numbers: &nbsp; 3 &nbsp;&nbsp; 8 &nbsp;&nbsp; 6 &nbsp;&nbsp; 10 &nbsp;&nbsp; 4 &nbsp;&nbsp; 9"), part("a", "Work out the median.", 2), part("b", "Work out the range.", 1, sp=0)),
 Q("Great", [3,1,1], stem("The table shows the number of goals scored by a team in 20 matches."), T(("Goals", "0", "1", "2", "3"), ("Frequency", "5", "8", "4", "3"), w=[100, 60, 60, 60, 60]),
   part("a", "Work out the mean number of goals per match.", 3, sp=2), part("b", "Write down the mode.", 1, sp=0), part("c", "Work out the range.", 1, sp=0)),
 Q("Great", [2,1,1], stem("Five numbers have a mean of 8. Four of the numbers are 5, 9, 10 and 6"), part("a", "Work out the fifth number.", 2), part("b", "Work out the range of the five numbers.", 1, sp=0),
   part("c", "Each of the five numbers is increased by 3. Write down the new mean.", 1, sp=0)),
 Q("Great", [3], stem("Two classes took the same test.", "Class A: mean 64, range 30 &nbsp;&nbsp;&nbsp; Class B: mean 58, range 12"), whole("Make two comparisons between the classes, and say which class was more consistent.", 3, ans="", lines=3)),
 Q("Killer", [4,1], stem("The table shows the times taken by 20 students to get to school."), T(("Time, t (minutes)", "Frequency"), ("0 &lt; t ≤ 10", "4"), ("10 &lt; t ≤ 20", "9"), ("20 &lt; t ≤ 30", "5"), ("30 &lt; t ≤ 40", "2"), w=[170, 100], hc=False),
   part("a", "Work out an estimate of the mean time.", 4, ans="Answer ________ minutes", sp=2), part("b", "Write down the modal class.", 1, sp=0)),
 Q("Killer", [4], stem("Six numbers have a mean of 12. One number is removed. The mean of the other five numbers is 11"), whole("Work out the number that was removed.", 4, sp=3)),
 Q("Killer", [4], stem("Four whole numbers have a mode of 3, a median of 4 and a mean of 5"), whole("Work out the four numbers.", 4, sp=3)),
 Q("Killer", [3,1], part("a", "In a class, 12 boys have a mean height of 152 cm and 18 girls have a mean height of 147 cm. Work out the mean height of the whole class.", 3, ans="Answer ________ cm", sp=2),
   part("b", "Here are some salaries: £18 000, £21 000, £19 000, £22 000, £150 000. Which average would best represent them? Give a reason.", 1, ans="", lines=1)),
]
MS = [
 (1,"(a)","7","1",""), (1,"(b)","7","1",""), (1,"(c)","7","1",""), (1,"(d)","6","2","M1 42 ÷ 7. A1 cao."),
 (2,"(a)","15","2","M1 60 ÷ 4. A1 cao."), (2,"(b)","3.2","1",""),
 (3,"(a)","7","2","M1 ordered list, 6 and 8 identified. A1 cao."), (3,"(b)","7","1",""),
 (4,"(a)","1.25","3","M1 0 × 5 + 1 × 8 + 2 × 4 + 3 × 3 (= 25). M1 25 ÷ 20. A1 cao."), (4,"(b)","1","1",""), (4,"(c)","3","1",""),
 (5,"(a)","10","2","M1 total 40. A1 cao."), (5,"(b)","5","1",""), (5,"(c)","11","1",""),
 (6,"","eg Class A had a higher mean, so did better on average. Class B had a smaller range. Class B was more consistent.","3","B1 a correct comparison of the means. B1 a correct comparison of the ranges. B1 Class B more consistent (smaller range)."),
 (7,"(a)","17.5","4","M1 midpoints 5, 15, 25, 35. M1 sum of midpoint × frequency (= 350). M1 ÷ 20. A1 cao."), (7,"(b)","10 &lt; t ≤ 20","1",""),
 (8,"","17","4","M1 6 × 12 = 72. M1 5 × 11 = 55. M1 72 − 55. A1 cao."),
 (9,"","3, 3, 5, 9","4","B1 two 3s. B1 third number 5 (median 4). M1 total 20. A1 9."),
 (10,"(a)","149","3","M1 12 × 152 + 18 × 147 (= 4470). M1 ÷ 30. A1 cao."), (10,"(b)","Median: the £150 000 is an outlier that would distort the mean","1",""),
]
check(Q, MS)
