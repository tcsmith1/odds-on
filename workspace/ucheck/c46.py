from qh import *
from fractions import Fraction as Fr
META = {"tier": "Higher", "part": "Part 2", "num": 46, "name": "Cumulative frequency & box plots", "calc": True}
f1 = [9, 21, 36, 30, 15, 9]; cf = [sum(f1[:i + 1]) for i in range(6)]; assert cf == [9, 30, 66, 96, 111, 120] and 120 - 96 == 24
bp = (12, 20, 26, 35, 48); assert bp[2] == 26 and bp[3] - bp[1] == 15 and bp[4] - bp[0] == 36
L = [3, 5, 7, 8, 9, 12, 13, 15, 18, 20, 21]; assert L[5] == 12 and L[2] == 7 and L[8] == 18 and 18 - 7 == 11
def cfv(t):
    xs = [0, 10, 20, 30, 40, 50, 60]; ys = [0] + cf
    for i in range(6):
        if xs[i] <= t <= xs[i + 1]: return ys[i] + (ys[i + 1] - ys[i])*(t - xs[i])/10
def inv(c):
    xs = [0, 10, 20, 30, 40, 50, 60]; ys = [0] + cf
    for i in range(6):
        if ys[i] <= c <= ys[i + 1]: return xs[i] + 10*(c - ys[i])/(ys[i + 1] - ys[i])
assert round(inv(60), 1) == 28.3 and inv(30) == 20 and inv(90) == 38 and cfv(45) == 103.5 and 120 - 103.5 == 16.5
assert cfv(25) == 48 and round((103.5 - 48)/120*100) == 46
m2 = [5, 12, 24, 14, 5]; c2 = [sum(m2[:i + 1]) for i in range(5)]; assert c2 == [5, 17, 41, 55, 60]
# median of mass data: 30th value, between 40 (17) and 60 (41): 40 + 20*13/24
assert round(40 + 20*13/24) == 51
assert 60 - (41 + 14*(10/20)) == 12
assert 25 + 18 == 43 and 12 + 50 == 62 and 60//4 == 15
Q = [
 Q("Good", [2,1], stem("The table shows the times, t minutes, that 120 students spent on homework."),
   T(["Time (t minutes)", "Frequency", "Cumulative frequency"], ["0 < t ≤ 10", "9", ""], ["10 < t ≤ 20", "21", ""], ["20 < t ≤ 30", "36", ""], ["30 < t ≤ 40", "30", ""], ["40 < t ≤ 50", "15", ""], ["50 < t ≤ 60", "9", ""], w=[150, 100, 170], hc=False),
   part("a", "Complete the cumulative frequency column.", 2, ans="", sp=0), part("b", "How many students spent more than 40 minutes?", 1, sp=0)),
 Q("Good", [1,1,1,1], stem("The box plot shows some test scores."), img("n46_bp", 110),
   part("a", "Write down the median.", 1, sp=0), part("b", "Work out the interquartile range.", 1, sp=0), part("c", "Work out the range.", 1, sp=0), part("d", "What fraction of the scores are greater than 35?", 1, sp=0)),
 Q("Good", [1,1,1,1], stem("Here are 11 numbers in order: &nbsp; 3, 5, 7, 8, 9, 12, 13, 15, 18, 20, 21"),
   part("a", "Find the median.", 1, sp=0), part("b", "Find the lower quartile.", 1, sp=0), part("c", "Find the upper quartile.", 1, sp=0), part("d", "Find the interquartile range.", 1, sp=0)),
 Q("Great", [1,2,2], stem("The cumulative frequency graph shows the data from question 1."), img("n46_cf", 280),
   part("a", "Use the graph to estimate the median.", 1, sp=0), part("b", "Use the graph to estimate the interquartile range.", 2),
   part("c", "Use the graph to estimate how many students spent more than 45 minutes.", 2)),
 Q("Great", [2], stem("For a set of data: smallest 4, lower quartile 10, median 15, upper quartile 22, largest 30."),
   whole("Draw a box plot for this data.", 2, ans="", sp=0), img("n46_blank", 100)),
 Q("Great", [4], stem("The box plots show the test marks of some boys and some girls."), img("n46_cmp", 150),
   whole("Compare the marks of the boys and the girls. Make two comparisons.", 4, ans="", lines=4)),
 Q("Killer", [1,2,1,1], stem("The table shows the masses of 60 dogs."),
   T(["Mass (m kg)", "Frequency"], ["0 < m ≤ 20", "5"], ["20 < m ≤ 40", "12"], ["40 < m ≤ 60", "24"], ["60 < m ≤ 80", "14"], ["80 < m ≤ 100", "5"], hc=False),
   part("a", "Work out the cumulative frequencies.", 1, ans="", sp=1), part("b", "Draw a cumulative frequency graph.", 2, ans="", sp=0), img("n46_cfgrid", 250),
   part("c", "Use your graph to estimate the median mass.", 1, sp=0), part("d", "Use your graph to estimate how many dogs have a mass over 70 kg.", 1, sp=0)),
 Q("Killer", [3,1], stem("Use the graph in question 4."), part("a", "Estimate the percentage of students who spent between 25 and 45 minutes.", 3, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; %"),
   part("b", "Why is your answer to (a) only an estimate?", 1, ans="", lines=1)),
 Q("Killer", [1,1,1,1], stem("A set of 60 values has median 34, lower quartile 25, interquartile range 18 and range 50.", "The smallest value is 12."),
   part("a", "Work out the upper quartile.", 1, sp=0), part("b", "Work out the largest value.", 1, sp=0),
   part("c", "About how many values are greater than the upper quartile?", 1, sp=0), part("d", "About how many values are between the lower quartile and the median?", 1, sp=0)),
 Q("Killer", [3,2], stem("Use the graph in question 4. The shortest time was 2 minutes and the longest was 58 minutes."),
   part("a", "Draw a box plot for the times.", 3, ans="", sp=0), img("n46_blank", 100),
   part("b", "Another group has median 32 minutes and interquartile range 12 minutes. Compare the two groups.", 2, ans="", lines=2)),
]
MS = [
 (1,"(a)","9, 30, 66, 96, 111, 120","2","B2 all correct. B1 four correct."), (1,"(b)","24","1",""),
 (2,"(a)","26","1",""), (2,"(b)","15","1",""), (2,"(c)","36","1",""), (2,"(d)",fr("1","4"),"1",""),
 (3,"(a)","12","1",""), (3,"(b)","7","1",""), (3,"(c)","18","1",""), (3,"(d)","11","1","Ft (c) − (b)."),
 (4,"(a)","28 (accept 27–29)","1","Reads at 60."), (4,"(b)","18 (accept 16–20)","2","M1 reads at 30 and 90 (LQ 20, UQ 38). A1 in range."),
 (4,"(c)","about 17 (accept 14–19)","2","M1 reads about 103 at 45 minutes. A1 120 − their reading."),
 (5,"","Correct box plot","2","B2 all five values correct. B1 three or four correct."),
 (6,"","e.g. Girls did better on average (median 36 > 30); boys' marks were more spread out (IQR 16 > 11)","4","B1 compares medians. B1 in context. B1 compares IQRs (or ranges). B1 in context."),
 (7,"(a)","5, 17, 41, 55, 60","1",""), (7,"(b)","Graph","2","B1 points plotted at upper class boundaries. B1 joined with a curve or lines, starting (0, 0)."),
 (7,"(c)","about 51 kg (accept 49–53)","1","Reads at 30."), (7,"(d)","about 12 (accept 10–14)","1","60 − reading at 70 kg (about 48)."),
 (8,"(a)","46% (accept 43–49%)","3","M1 reads about 103 at 45 and 48 at 25. M1 " + fr("55","120") + " × 100. A1 in range."), (8,"(b)","Reading from a graph of grouped data","1",""),
 (9,"(a)","43","1",""), (9,"(b)","62","1",""), (9,"(c)","15","1",""), (9,"(d)","15","1",""),
 (10,"(a)","Box plot: 2, 20, 28, 38, 58","3","B1 2 and 58. B1 LQ 20 and UQ 38 (±2). B1 median 28 (±1). Ft their 4(a) and 4(b)."),
 (10,"(b)","Comparison","2","B1 compares medians (similar: about 28 vs 32, so other group slightly longer on average). B1 compares IQRs (other group more consistent: 12 < 18)."),
]
check(Q, MS)
