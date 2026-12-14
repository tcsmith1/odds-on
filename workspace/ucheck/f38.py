from qh import *
from math import isclose
META = {"tier": "Foundation", "part": "Part 2", "num": 38, "name": "Real-life graphs", "calc": True}
k = 1.6; assert 20*k == 32 and isclose(56/k, 35) and 45*k == 72 and isclose(150*k, 240) and 60*k == 96 and isclose(1/k, 0.625)
assert 9 == 18/2 and 18*2 == 36
assert 12 + 3*10 == 42 and (30 - 12)/3 == 6
assert 18/1 == 18 and isclose(18/1.25, 14.4)
assert 10 + 0.05*80 == 14 and isclose(0.15*80, 12) and isclose(10/0.10, 100)
assert 400/25 == 16 and (400 - 150)/25 == 10
assert (35 - 20)/0.10 == 150 and 20 + 0.10*200 == 40
assert round(36/2.75, 1) == 13.1 and 36/2.25 == 16
U = lambda u: f"Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; {u}"
Q = [
 Q("Good", [1,1,1,1], stem("The conversion graph changes between miles and kilometres."), img("nf38_conv", 230),
   part("a", "Change 20 miles into kilometres.", 1, ans=U("km"), sp=0), part("b", "Change 56 km into miles.", 1, ans=U("miles"), sp=0),
   part("c", "Change 45 miles into kilometres.", 1, ans=U("km"), sp=0), part("d", "Complete: 1 mile is about ________ km.", 1, ans="", sp=0)),
 Q("Good", [1,1,1,1], stem("The graph shows Kim's bike ride from home to a café and back."), img("nf38_ride", 220),
   part("a", "How far from home was Kim at 10:30?", 1, ans=U("km"), sp=0), part("b", "How long did Kim stay at the café?", 1, ans=U("minutes"), sp=0),
   part("c", "At what time did Kim get home?", 1, sp=0), part("d", "How far did Kim cycle altogether?", 1, ans=U("km"), sp=0)),
 Q("Good", [1,2,1], stem("A water company charges a fixed £12 plus £3 for every cubic metre (m³) of water used."), part("a", "Work out the cost for 10 m³.", 1, ans="£", sp=0),
   part("b", "A bill is £30. How many cubic metres were used?", 2, ans=U("m³")), part("c", "What does the £12 represent on a graph of cost against water used?", 1, ans="", lines=1)),
 Q("Great", [2,2], stem("Use Kim's graph in question 2."), part("a", "Work out Kim's speed going to the café.", 2, ans=U("km/h")),
   part("b", "Work out Kim's speed coming home.", 2, ans=U("km/h"))),
 Q("Great", [2,1], stem("Use the conversion graph in question 1."), part("a", "Change 150 miles into kilometres.", 2, ans=U("km")),
   part("b", "Which is further, 100 km or 60 miles? Show how you decide.", 1, ans="", lines=1)),
 Q("Great", [2,2], stem("Phone plan A costs £10 a month plus 5p a minute. Plan B costs 15p a minute with no monthly fee."),
   part("a", "Work out the cost of 80 minutes in a month on each plan.", 2, ans="A £________ &nbsp; B £"), part("b", "For how many minutes do the plans cost the same?", 2, ans=U("minutes"))),
 Q("Killer", [1,2,1], stem("A tank holds 400 litres of water. It empties at a steady 25 litres per minute."),
   part("a", "How long does it take to empty?", 1, ans=U("minutes"), sp=0), part("b", "After how many minutes are there 150 litres left?", 2, ans=U("minutes")),
   part("c", "Write a formula for the volume V litres left after t minutes.", 1, ans="V =", sp=0)),
 Q("Killer", [2,1,1], stem("Use the conversion graph in question 1."), part("a", "Work out the gradient of the line. What does it represent?", 2, ans="", lines=1),
   part("b", "How does the graph show that miles and kilometres are in direct proportion?", 1, ans="", lines=1),
   part("c", "1 km is about how many miles?", 1, sp=0)),
 Q("Killer", [3,1], stem("Contract X costs £20 a month plus 10p a minute. Contract Y costs £35 a month for unlimited minutes."),
   part("a", "For how many minutes a month is contract Y cheaper?", 3, ans="More than ________ minutes"), part("b", "Work out the cost of 200 minutes on each contract.", 1, ans="X £________ &nbsp; Y £", sp=0)),
 Q("Killer", [3,2], stem("Use Kim's graph in question 2."), part("a", "Work out Kim's average speed for the whole trip, including the stop. Give your answer to 1 decimal place.", 3, ans=U("km/h")),
   part("b", "Work out Kim's average speed for the time she was moving.", 2, ans=U("km/h"))),
]
MS = [
 (1,"(a)","32 km","1",""), (1,"(b)","35 miles","1",""), (1,"(c)","72 km","1",""), (1,"(d)","1.6","1",""),
 (2,"(a)","9 km","1",""), (2,"(b)","30 minutes","1",""), (2,"(c)","12:45","1",""), (2,"(d)","36 km","1",""),
 (3,"(a)","£42","1",""), (3,"(b)","6 m³","2","M1 (30 − 12) ÷ 3. A1 cao."), (3,"(c)","The fixed charge: the y-intercept","1",""),
 (4,"(a)","18 km/h","2","M1 18 ÷ 1. A1 cao."), (4,"(b)","14.4 km/h","2","M1 18 ÷ 1.25 (75 minutes). A1 cao."),
 (5,"(a)","240 km","2","M1 reads a value and scales, e.g. 30 miles = 48 km, × 5. A1 cao."), (5,"(b)","100 km: 60 miles is 96 km","1",""),
 (6,"(a)","A £14, B £12","2","B1 B1."), (6,"(b)","100 minutes","2","M1 10 + 0.05m = 0.15m. A1 cao."),
 (7,"(a)","16 minutes","1",""), (7,"(b)","10 minutes","2","M1 250 ÷ 25. A1 cao."), (7,"(c)","V = 400 − 25t","1",""),
 (8,"(a)","1.6: kilometres per mile","2","B1 1.6. B1 meaning."), (8,"(b)","Straight line through the origin","1",""), (8,"(c)","0.625 (accept 0.6)","1",""),
 (9,"(a)","More than 150 minutes","3","M1 20 + 0.1m = 35. M1 m = 150. A1 more than 150."), (9,"(b)","X £40, Y £35","1",""),
 (10,"(a)","13.1 km/h","3","M1 36 km. M1 2 h 45 min = 2.75 h. A1 13.1."), (10,"(b)","16 km/h","2","M1 36 ÷ 2.25. A1 cao."),
]
check(Q, MS)
