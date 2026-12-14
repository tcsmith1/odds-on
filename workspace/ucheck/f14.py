from qh import *
META = {"tier": "Foundation", "num": 14, "name": "Negative numbers", "calc": False}
assert (-3+7, 2-9, -4-5, -10+4-6) == (4, -7, -9, -12)
T_ = [-5, 3, -12, 0, -1]; assert sorted(T_) == [-12, -5, -1, 0, 3] and max(T_)-min(T_) == 15 and -1-4 == -5
assert (-6*3, -20/-4, -3-(-8)) == (-18, 5, 5)
assert -4+11 == 7 and 7-15 == -8 and (7-(-5))/2 == 6 and 12+6 == 18
assert ((-2)**2, (-3)**3, -5*-2*-3, (-2)**4) == (4, -27, -30, 16)
assert 4*-3 == -12 and 4+-3 == 1 and -3-(-8) == 5 and -15/-5 == 3
assert -45+120-95 == -20 and 50-(-20) == 70 and -20-(-100) == 80
a, b = -3, 4; assert a**2-2*b == 1 and (a-b)**2 == 49 and 2*a**3 == -54
assert 4*2 - (-4+7-1) == 6 and max(-4, 7, -1, 6) - min(-4, 7, -1, 6) == 11
assert 9*3-7*2 == 13 and (6+4)/2 == 5 and 20-2-5 == 13
Q = [
 Q("Good", [1,1,1,1], stem("Work out"), part("a", "−3 + 7", 1, sp=0), part("b", "2 − 9", 1, sp=0), part("c", "−4 − 5", 1, sp=0), part("d", "−10 + 4 − 6", 1, sp=0)),
 Q("Good", [1,1,1], stem("Here are the temperatures at midnight in five cities, in °C."), '<p style="margin-left:28px;font-size:16px">−5 &nbsp;&nbsp;&nbsp; 3 &nbsp;&nbsp;&nbsp; −12 &nbsp;&nbsp;&nbsp; 0 &nbsp;&nbsp;&nbsp; −1</p>',
   part("a", "Write the temperatures in order. Start with the lowest.", 1, sp=0), part("b", "Work out the difference between the highest and the lowest temperature.", 1, ans="Answer ________ °C", sp=0),
   part("c", "Which temperature is 4 degrees colder than −1 °C?", 1, ans="Answer ________ °C", sp=0)),
 Q("Good", [1,1,1], stem("Work out"), part("a", "−6 × 3", 1, sp=0), part("b", "−20 ÷ −4", 1, sp=0), part("c", "−3 − (−8)", 1, sp=0)),
 Q("Great", [1,1,2], stem("At 6 am the temperature was −4 °C."), part("a", "By noon it had risen by 11 degrees. What was the temperature at noon?", 1, ans="Answer ________ °C", sp=0),
   part("b", "By midnight it had fallen by 15 degrees from noon. What was the temperature at midnight?", 1, ans="Answer ________ °C", sp=0),
   part("c", "The next day, it is 7 °C at noon. The temperature falls by 2 degrees every hour. At what time does it reach −5 °C?", 2)),
 Q("Great", [1,1,1,1], stem("Work out"), part("a", "(−2)²", 1, sp=0), part("b", "(−3)³", 1, sp=0), part("c", "−5 × −2 × −3", 1, sp=0), part("d", "−2 × −2 × −2 × −2", 1, sp=0)),
 Q("Great", [2,1,1], part("a", "Find two whole numbers that multiply to give −12 and add to give 1", 2, ans="Answer ______ and"), part("b", "Work out the missing number: −8 + ☐ = −3", 1, ans="☐ =", sp=0),
   part("c", "Work out the missing number: −15 ÷ ☐ = 3", 1, ans="☐ =", sp=0)),
 Q("Killer", [2,1,1], stem("Mia's bank balance is −£45. She pays in £120 and then takes out £95."), part("a", "What is her balance now?", 2, ans="Answer £"),
   part("b", "How much must she then pay in to have a balance of £50?", 1, ans="Answer £", sp=0), part("c", "Her bank lets her go down to −£100. Starting from her balance in part (a), how much more could she take out?", 1, ans="Answer £", sp=0)),
 Q("Killer", [2,2,1], stem("a = −3 and b = 4. Work out the value of"), part("a", "a² − 2b", 2), part("b", "(a − b)²", 2), part("c", "2a³", 1, sp=0)),
 Q("Killer", [3,1], stem("Here are four numbers: &nbsp; −4 &nbsp;&nbsp; 7 &nbsp;&nbsp; −1 &nbsp;&nbsp; x", "The mean of the four numbers is 2"), part("a", "Work out the value of x.", 3, ans="x =", sp=2), part("b", "Work out the range of the four numbers.", 1, sp=0)),
 Q("Killer", [2,3], stem("In a quiz of 20 questions, a correct answer scores 3 points, a wrong answer scores −2 points and a question left blank scores 0"),
   part("a", "Tom gets 9 correct, 7 wrong and leaves 4 blank. Work out his score.", 2), part("b", "Amy gets 2 correct and scores −4 points. How many questions did she leave blank?", 3, sp=2)),
]
MS = [
 (1,"(a)","4","1",""), (1,"(b)","−7","1",""), (1,"(c)","−9","1",""), (1,"(d)","−12","1",""),
 (2,"(a)","−12, −5, −1, 0, 3","1",""), (2,"(b)","15","1",""), (2,"(c)","−5","1",""),
 (3,"(a)","−18","1",""), (3,"(b)","5","1",""), (3,"(c)","5","1",""),
 (4,"(a)","7","1",""), (4,"(b)","−8","1",""), (4,"(c)","6 pm (18:00)","2","M1 a fall of 12 degrees, 12 ÷ 2 = 6 hours. A1 cao."),
 (5,"(a)","4","1",""), (5,"(b)","−27","1",""), (5,"(c)","−30","1",""), (5,"(d)","16","1",""),
 (6,"(a)","4 and −3","2","B1 a pair with product −12 or a pair with sum 1."), (6,"(b)","5","1",""), (6,"(c)","−5","1",""),
 (7,"(a)","−£20","2","M1 −45 + 120 (= 75). A1 cao."), (7,"(b)","£70","1",""), (7,"(c)","£80","1",""),
 (8,"(a)","1","2","M1 9 − 8. A1 cao."), (8,"(b)","49","2","M1 (−7)². A1 cao."), (8,"(c)","−54","1",""),
 (9,"(a)","6","3","M1 total = 8. M1 −4 + 7 − 1 = 2. A1 cao."), (9,"(b)","11","1","Ft their x."),
 (10,"(a)","13","2","M1 27 − 14. A1 cao."), (10,"(b)","13","3","M1 6 − 2w = −4. A1 w = 5 wrong. A1 13 blank."),
]
check(Q, MS)
