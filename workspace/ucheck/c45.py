from qh import *
from fractions import Fraction as Fr
META = {"tier": "Higher", "part": "Part 2", "num": 45, "name": "Histograms", "calc": True}
T1 = [(0, 10, 8), (10, 15, 12), (15, 20, 15), (20, 30, 10), (30, 50, 6)]
assert [Fr(f, b - a) for a, b, f in T1] == [Fr(4, 5), Fr(12, 5), 3, 1, Fr(3, 10)]
A = [(140, 150, 1.2), (150, 155, 4.0), (155, 160, 5.6), (160, 170, 2.2), (170, 190, 0.4)]
fa = [round((b - a)*d) for a, b, d in A]; assert fa == [12, 20, 28, 22, 8] and sum(fa) == 90 and Fr(22 + 8, 90) == Fr(1, 3)
assert 1.5*20 == 30 and 18/5 == 3.6 and 2.4*15 == 36
assert 5*1.0 + 6 == 11
assert round(5*2.2 + 8) == 19 and round(5*1.2) == 6
assert 12 + 20 == 32 and round(155 + 13/28*5, 1) == 157.3
B = [(0, 10, 3), (10, 15, 8), (15, 25, 5), (25, 40, 2)]; k = Fr(15, 30)
assert [k*(b - a)*h for a, b, h in B] == [15, 20, 25, 15] and sum(k*(b - a)*h for a, b, h in B) == 75
mids = [145, 152.5, 157.5, 165, 180]; assert round(sum(m*f for m, f in zip(mids, fa))/90, 1) == 158.6
assert round(3*1.2 + 48 + 2*2.2, 1) == 56.0
assert Fr(30, 20) == 1.5 and Fr(15, 5) == 3 and 5*1.5 + 2*3 == 13.5
Q = [
 Q("Good", [2,1], stem("The table shows the times, t minutes, some people took to finish a puzzle."),
   T(["Time (t minutes)", "Frequency", "Frequency density"], ["0 < t ≤ 10", "8", ""], ["10 < t ≤ 15", "12", ""], ["15 < t ≤ 20", "15", ""], ["20 < t ≤ 30", "10", ""], ["30 < t ≤ 50", "6", ""], w=[150, 100, 150], hc=False),
   part("a", "Complete the frequency density column.", 2, ans="", sp=0), part("b", "Which class has the greatest frequency density?", 1, sp=0)),
 Q("Good", [1,1,1,1], stem("The histogram shows the heights, h cm, of 90 people."), img("n45_A", 230),
   part("a", "How many people had a height between 150 cm and 155 cm?", 1, sp=0), part("b", "How many people had a height between 160 cm and 170 cm?", 1, sp=0),
   part("c", "Show that there are 90 people altogether.", 1, ans="", sp=1), part("d", "What fraction of the people were taller than 160 cm? Give your answer in its simplest form.", 1, sp=0)),
 Q("Good", [1,1,1], part("a", "The class 20 < x ≤ 40 has frequency density 1.5. Work out its frequency.", 1, sp=0),
   part("b", "The class 10 < x ≤ 15 has frequency 18. Work out its frequency density.", 1, sp=0), part("c", "The class 10 < x ≤ 25 has frequency density 2.4. Work out its frequency.", 1, sp=0)),
 Q("Great", [3,2], part("a", "Draw a histogram for the data in question 1.", 3, ans="", sp=0), img("n45_grid", 230),
   part("b", "Use your histogram to estimate how many of the people took longer than 25 minutes.", 2)),
 Q("Great", [2,1], stem("Use the histogram in question 2."), part("a", "Estimate the number of people taller than 165 cm.", 2), part("b", "Estimate the number of people shorter than 145 cm.", 1, sp=0)),
 Q("Great", [4], whole("Use the histogram in question 2 to estimate the median height.", 4, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm", sp=3)),
 Q("Killer", [2,2], stem("The histogram shows the masses of some parcels. It has no scale on the vertical axis.", "The bar for 0 < m ≤ 10 represents 15 parcels."), img("n45_B", 210),
   part("a", "How many parcels have a mass between 10 kg and 15 kg?", 2), part("b", "How many parcels are there altogether?", 2)),
 Q("Killer", [4,1], stem("Use the histogram in question 2."), part("a", "Work out an estimate of the mean height. Give your answer to 1 decimal place.", 4, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm", sp=3),
   part("b", "Why is your answer only an estimate?", 1, ans="", lines=1)),
 Q("Killer", [4], whole("Use the histogram in question 2 to estimate the number of people with a height between 147 cm and 162 cm.", 4, sp=3)),
 Q("Killer", [2,1,2], stem("In a data set, the class 0 < x ≤ 20 has 30 values and the class 20 < x ≤ 25 has 15 values.", "Jo says, ‘The first bar on the histogram will be taller, because it has more values.’"),
   part("a", "Work out the frequency density of each class.", 2, ans="______ and"), part("b", "Explain why Jo is wrong.", 1, ans="", lines=1),
   part("c", "Estimate the number of values in the range 15 < x ≤ 22", 2)),
]
MS = [
 (1,"(a)","0.8, 2.4, 3, 1, 0.3","2","B2 all five. B1 three or four correct."), (1,"(b)","15 < t ≤ 20","1","Ft their densities."),
 (2,"(a)","20","1","4.0 × 5"), (2,"(b)","22","1","2.2 × 10"), (2,"(c)","12 + 20 + 28 + 22 + 8 = 90","1",""), (2,"(d)",fr("1","3"),"1","30 out of 90."),
 (3,"(a)","30","1",""), (3,"(b)","3.6","1",""), (3,"(c)","36","1",""),
 (4,"(a)","Correct histogram","3","B3 five correct bars (heights 0.8, 2.4, 3, 1, 0.3), no gaps. B2 three or four correct. B1 two correct, or fd plotted correctly but equal widths."),
 (4,"(b)","11","2","M1 5 × 1 (half of 20–30) + 6. A1 cao."),
 (5,"(a)","19","2","M1 5 × 2.2 (= 11) + 8. A1 cao."), (5,"(b)","6","1",""),
 (6,"","157.3 cm","4","M1 median is the 45th value. M1 32 people up to 155 cm. M1 155 + " + fr("13","28") + " × 5. A1 157.2–157.4."),
 (7,"(a)","20","2","M1 scale: 0–10 bar is 30 squares of height-units for 15 parcels (0.5 per unit), or compares areas. A1 cao."),
 (7,"(b)","75","2","M1 finds two more classes (25 and 15). A1 cao."),
 (8,"(a)","158.6 cm","4","M1 midpoints 145, 152.5, 157.5, 165, 180. M1 Σfx (14 270). M1 ÷ 90. A1 158.5–158.6."), (8,"(b)","Midpoints used; exact values unknown","1",""),
 (9,"","56","4","M1 3 × 1.2 (= 3.6). M1 20 + 28 (= 48). M1 2 × 2.2 (= 4.4). A1 56 (accept 55–57)."),
 (10,"(a)","1.5 and 3","2","B1 B1."), (10,"(b)","Height shows frequency density, not frequency: the 20–25 bar is taller","1",""),
 (10,"(c)","13.5 (accept 13 or 14)","2","M1 5 × 1.5 + 2 × 3. A1 cao."),
]
check(Q, MS)
