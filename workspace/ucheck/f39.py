from qh import *
from fractions import Fraction as Fr
META = {"tier": "Foundation", "part": "Part 2", "num": 39, "name": "Charts, tables & pie charts", "calc": False,
        "route": "Charts and tables: Q1–2 → <b>Good</b>, Q4 → <b>Great</b>. &nbsp; Pie charts: Q3 → <b>Good</b>, Q5–6 → <b>Great</b>. &nbsp; Q7–10 → <b>Killer</b>"}
v = [12, 18, 9, 15, 21]; assert v[4] == 21 and sum(v) == 75 and 21 - 9 == 12 and sum(v)/5 == 15
tab = {"Y10": (23, 25, 12), "Y11": (18, 20, 22)}; assert sum(tab["Y10"]) == 60 and sum(tab["Y11"]) == 60 and 23 + 18 == 41 and 12 + 22 == 34 and 25 + 20 == 45
assert Fr(23, 60) and round(34/120*100, 1) == 28.3 and Fr(60, 120) == Fr(1, 2)
assert Fr(90, 360) == Fr(1, 4) and 120/360*72 == 24 and 45/360*72 == 9 and Fr(105, 360) == Fr(7, 24)
assert [x*9 for x in (14, 11, 6, 9)] == [126, 99, 54, 81] and sum((14, 11, 6, 9)) == 40
assert 132/360*60 == 22 and 15/60*360 == 90
assert 120/360*300 == 100 and 144/360*200 == 80 and 100 + 80 == 180
assert 360 - 90 - 60 == 210 and 210/4 == 52.5 and 3*52.5 == 157.5 and 157.5/360*48 == 21
girls = 120*3//5; assert girls == 72 and girls*25//100 == 18 and 18 + 30 == 48 and Fr(30, 48) == Fr(5, 8) and 48/120*100 == 40
Q = [
 Q("Good", [1,1,1,1], stem("The bar chart shows the number of books borrowed from a library each day."), img("nf39_bar", 210),
   part("a", "How many books were borrowed on Friday?", 1, sp=0), part("b", "How many books were borrowed altogether?", 1, sp=0),
   part("c", "How many more books were borrowed on Friday than on Wednesday?", 1, sp=0), part("d", "Work out the mean number of books borrowed per day.", 1, sp=0)),
 Q("Good", [3,1], stem("120 students in Years 10 and 11 were asked how they travel to school."), part("a", "Complete the two-way table.", 3, ans="", sp=0),
   T(["", "Walk", "Bus", "Car", "Total"], ["Year 10", "23", "", "12", "60"], ["Year 11", "", "20", "", ""], ["Total", "41", "", "34", "120"]),
   part("b", "How many Year 11 students travel by car?", 1, sp=0)),
 Q("Good", [1,1,1,1], stem("The pie chart shows how 72 people travel to work."), img("nf39_pie", 190),
   part("a", "What fraction of the people walk?", 1, sp=0), part("b", "How many people travel by bus?", 1, sp=0), part("c", "How many people cycle?", 1, sp=0),
   part("d", "What fraction of the people travel by car? Give your answer in its simplest form.", 1, sp=0)),
 Q("Great", [1,2,1], stem("Use your completed table from question 2."), part("a", "What fraction of the Year 10 students walk?", 1, sp=0),
   part("b", "What percentage of all the students travel by car? Give your answer to 1 decimal place.", 2, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; %"),
   part("c", "A student is chosen at random. What is the probability that they are in Year 11?", 1, sp=0)),
 Q("Great", [3,2], stem("40 people were asked about their pets."), T(["Pet", "Dog", "Cat", "Fish", "None"], ["Frequency", "14", "11", "6", "9"], ["Angle", "", "", "", ""]),
   part("a", "Work out the angle for each sector.", 3, ans="", sp=0), part("b", "Draw the pie chart.", 2, ans="", sp=0), img("nf39_blank", 170)),
 Q("Great", [2,1], stem("A pie chart shows the favourite subjects of 60 students."), part("a", "The angle for French is 132°. How many students chose French?", 2),
   part("b", "15 students chose history. What angle would history have?", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; °", sp=0)),
 Q("Killer", [3,1], stem("School A has 300 students. On its pie chart of favourite sports, tennis has an angle of 120°.", "School B has 200 students. On its pie chart, tennis has an angle of 144°.",
   "Sam says, ‘More students at School B chose tennis, because the angle is bigger.’"), part("a", "Is Sam right? Show your working.", 3, ans="", sp=2),
   part("b", "How many students chose tennis at the two schools altogether?", 1, sp=0)),
 Q("Killer", [3,1], stem("In a pie chart, the angle for car is 90° and the angle for other is 60°.", "The rest of the chart is walk and bus. The walk sector is 3 times as big as the bus sector."),
   part("a", "Work out the angle for walk.", 3, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; °"), part("b", "48 people are in the pie chart. How many walk?", 1, sp=0)),
 Q("Killer", [2,1], stem("Lee designs this table to record how long people wait at a bus stop."),
   T(["Wait (minutes)", "0–10", "10–20", "20–30"], ["Tally", "", "", ""]),
   part("a", "Write down two problems with Lee's table.", 2, ans="", lines=2), part("b", "Suggest a better first class.", 1, sp=0)),
 Q("Killer", [3,1,1], stem("There are 120 students in a year group. " + fr("3", "5") + " of them are girls.", "25% of the girls cycle to school. 30 boys cycle to school."),
   part("a", "How many students cycle to school?", 3), part("b", "A cyclist is chosen at random. What is the probability that it is a boy?", 1, sp=0),
   part("c", "What percentage of the year group cycles?", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; %", sp=0)),
]
MS = [
 (1,"(a)","21","1",""), (1,"(b)","75","1",""), (1,"(c)","12","1",""), (1,"(d)","15","1",""),
 (2,"(a)","Y10 bus 25; Y11 walk 18, car 22, total 60; bus total 45","3","B3 all five correct. B2 three or four. B1 one or two."), (2,"(b)","22","1",""),
 (3,"(a)",fr("1","4"),"1",""), (3,"(b)","24","1",""), (3,"(c)","9","1",""), (3,"(d)",fr("7","24"),"1",""),
 (4,"(a)",fr("23","60"),"1",""), (4,"(b)","28.3%","2","M1 " + fr("34","120") + " × 100. A1 cao."), (4,"(c)",fr("1","2"),"1",""),
 (5,"(a)","126°, 99°, 54°, 81°","3","M1 360 ÷ 40 = 9° each. A1 two correct. A1 all four."), (5,"(b)","Pie chart","2","B2 all sectors within ±2°, labelled. B1 two correct sectors."),
 (6,"(a)","22","2","M1 " + fr("132","360") + " × 60. A1 cao."), (6,"(b)","90°","1",""),
 (7,"(a)","No: School A 100, School B 80","3","M1 " + fr("120","360") + " × 300 or " + fr("144","360") + " × 200. A1 both. A1 no, with values."), (7,"(b)","180","1",""),
 (8,"(a)","157.5°","3","M1 360 − 90 − 60 = 210. M1 210 ÷ 4. A1 cao."), (8,"(b)","21","1",""),
 (9,"(a)","e.g. classes overlap (10 and 20 are in two classes); no class for waits over 30 minutes","2","B1 B1."), (9,"(b)","e.g. 0 ≤ t < 10","1",""),
 (10,"(a)","48","3","M1 72 girls. M1 25% of 72 = 18. A1 18 + 30 = 48."), (10,"(b)",fr("30","48") + " = " + fr("5","8"),"1",""), (10,"(c)","40%","1",""),
]
check(Q, MS)
