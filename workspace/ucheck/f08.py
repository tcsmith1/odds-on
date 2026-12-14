from qh import *
META = {"tier": "Foundation", "num": 8, "name": "Time & timetables", "calc": True}
mins = lambda h, m: 60*h + m
hm = lambda t: (t // 60 % 24, t % 60)
assert 3.5*60 == 210 and 24*60 == 1440 and hm(mins(18,45) + 145) == (21,10) and hm(mins(21,10) + 30) == (21,40)
assert 1 + 45/60 == 1.75 and 0.2*60 == 12
ST = [(7,15),(7,45),(8,20),(9,5)]; MK = [(7,28),(7,58),(8,33),(9,18)]; PK = [(7,41),(8,11),(8,46),(9,31)]; SC = [(7,53),(8,23),(8,58),(9,43)]
assert mins(*SC[0]) - mins(*ST[0]) == 38 and mins(*PK[3]) - mins(*ST[3]) == 26 and sum(1 for t in ST if mins(7,0) <= mins(*t) <= mins(9,0)) == 3
assert mins(13,12) - mins(10,48) == 144 and 144/60 == 2.4 and hm(mins(13,12) + 17) == (13,29)
assert 20*2.5 + 20 == 70 and hm(mins(18,30) - 70) == (17,20) and 20*3.2 + 20 == 84
assert mins(9,31) - mins(8,40) == 51
day = mins(17,15) - mins(8,45) - 45; assert day/60 == 7.75 and 5*7.75 == 38.75 and round(38.75*11.20, 2) == 434.0
assert hm(mins(11,25) + 7*60 + 50 - 5*60) == (14,15) and hm(mins(18,30) + 5*60 + 7*60) == (6,30)
assert 7*3 == 21 and 60/3 == 20
Q = [
 Q("Good", [1,1,1,1], part("a", "Write 14:35 as a 12-hour clock time.", 1, sp=0), part("b", "Write 9:15 pm as a 24-hour clock time.", 1, sp=0),
   part("c", "How many minutes are there in 3½ hours?", 1, sp=0), part("d", "How many minutes are there in one day?", 1, sp=0)),
 Q("Good", [2,1], stem("A film starts at 18:45. It lasts 2 hours 25 minutes."), part("a", "At what time does the film end?", 2), part("b", "The next showing starts 30 minutes after the first one ends. At what time does it start?", 1, sp=0)),
 Q("Good", [1,1,1], part("a", "Write 2.5 hours in hours and minutes.", 1, ans="Answer ______ h ______ min", sp=0), part("b", "Write 1 hour 45 minutes as a decimal number of hours.", 1, ans="Answer ________ hours", sp=0),
   part("c", "Write 0.2 hours in minutes.", 1, ans="Answer ________ minutes", sp=0)),
 Q("Great", [1,2,1], stem("Here is part of a bus timetable."),
   T(("Station", "07:15", "07:45", "08:20", "09:05"), ("Market", "07:28", "07:58", "08:33", "09:18"), ("Park", "07:41", "08:11", "08:46", "09:31"), ("School", "07:53", "08:23", "08:58", "09:43"), w=[90, 70, 70, 70, 70], hr=False),
   part("a", "How long does the 07:15 bus from Station take to reach School?", 1, ans="Answer ________ minutes", sp=0),
   part("b", "Kim gets on at Market. She must be at School by 08:30. What is the time of the latest bus she can catch from Market?", 2),
   part("c", "How long does the 09:05 bus from Station take to reach Park?", 1, ans="Answer ________ minutes", sp=0)),
 Q("Great", [2,1,1], stem("A train leaves at 10:48 and arrives at 13:12."), part("a", "How long is the journey? Give your answer in hours and minutes.", 2, ans="Answer ______ h ______ min"),
   part("b", "Write the journey time in hours as a decimal.", 1, ans="Answer ________ hours", sp=0), part("c", "The next day the train arrives 17 minutes late. At what time does it arrive?", 1, sp=0)),
 Q("Great", [3,1], stem("A chicken takes 20 minutes per kg to cook, plus an extra 20 minutes."), part("a", "A 2.5 kg chicken must be ready at 18:30. At what time should it go in the oven?", 3, sp=2),
   part("b", "How long would a 3.2 kg chicken take to cook? Give your answer in hours and minutes.", 1, ans="Answer ______ h ______ min", sp=0)),
 Q("Killer", [2,1], stem("Here is the bus timetable from question 4 again."), T(("Station", "07:15", "07:45", "08:20", "09:05"), ("Market", "07:28", "07:58", "08:33", "09:18"), ("Park", "07:41", "08:11", "08:46", "09:31"), ("School", "07:53", "08:23", "08:58", "09:43"), w=[90, 70, 70, 70, 70], hr=False), part("a", "Josh arrives at Market at 08:40. He catches the next bus. At what time does he arrive at Park?", 2),
   part("b", "How long is it from when Josh arrives at Market to when he arrives at Park?", 1, ans="Answer ________ minutes", sp=0)),
 Q("Killer", [5], stem("Sara works from 08:45 to 17:15, five days a week. She has a 45-minute unpaid lunch break each day. She is paid £11.20 per hour."),
   whole("How much is Sara paid each week?", 5, ans="Answer £", sp=3)),
 Q("Killer", [3,2], stem("New York time is 5 hours behind London time."), part("a", "A plane leaves London at 11:25 London time. The flight takes 7 hours 50 minutes. What is the time in New York when the plane lands?", 3, sp=2),
   part("b", "A plane leaves New York at 18:30 New York time. The flight takes 7 hours. What is the time in London when the plane lands?", 2)),
 Q("Killer", [2,3], stem("A clock gains 3 minutes every day. It is set to the correct time at 12:00 noon on a Monday."), part("a", "What time does the clock show at 12:00 noon on the next Monday?", 2),
   part("b", "After how many days will the clock be exactly one hour fast?", 3, ans="Answer ________ days", sp=2)),
]
MS = [
 (1,"(a)","2:35 pm","1",""), (1,"(b)","21:15","1",""), (1,"(c)","210","1",""), (1,"(d)","1440","1",""),
 (2,"(a)","21:10","2","M1 a correct method, eg 18:45 + 2 h = 20:45, + 25 min. A1 cao (accept 9:10 pm)."), (2,"(b)","21:40","1",""),
 (3,"(a)","2 h 30 min","1",""), (3,"(b)","1.75","1",""), (3,"(c)","12","1",""),
 (4,"(a)","38","1",""), (4,"(b)","07:58","2","M1 identifies the bus reaching School at 08:23. A1 cao."), (4,"(c)","26","1",""),
 (5,"(a)","2 h 24 min","2","M1 a correct method, eg counting on. A1 cao."), (5,"(b)","2.4","1",""), (5,"(c)","13:29","1",""),
 (6,"(a)","17:20","3","M1 20 × 2.5 + 20. A1 70 minutes. A1 17:20."), (6,"(b)","1 h 24 min","1",""),
 (7,"(a)","09:31","2","M1 next bus from Market is 09:18. A1 cao."), (7,"(b)","51","1",""),
 (8,"","£434","5","M1 8 h 30 min per day. M1 subtract 45 min (7 h 45 min = 7.75 h). M1 × 5 (38.75 h). M1 × 11.20. A1 434 (£434.00)."),
 (9,"(a)","14:15","3","M1 adding 7 h 50 min (19:15 London time). M1 subtracting 5 hours. A1 cao."), (9,"(b)","06:30 (the next day)","2","M1 18:30 + 5 h = 23:30, or 18:30 + 7 h = 01:30 New York time. A1 cao."),
 (10,"(a)","12:21","2","M1 7 × 3. A1 cao."), (10,"(b)","20","3","M1 1 hour = 60 minutes. M1 60 ÷ 3. A1 cao."),
]
check(Q, MS)
