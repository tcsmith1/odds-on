from qh import *
from math import isclose
META = {"tier": "Foundation", "part": "Part 2", "num": 43, "name": "Standard form", "calc": False}
assert 4e3 == 4000 and 6.1e5 == 610000 and isclose(3e-2, 0.03) and isclose(8.25e-4, 0.000825)
assert 5.2e4 == 52000 and isclose(7.1e-3, 0.0071) and 3.4e6 == 3400000 and isclose(9e-5, 0.00009)
assert sorted([4.8e-2, 3.2e4, 9e3, 1.1e5, 0.05]) == [4.8e-2, 0.05, 9e3, 3.2e4, 1.1e5]
assert 2e3*4e5 == 8e8 and isclose(6e7/3e2, 2e5) and 5e4*3e3 == 1.5e8 and isclose(2e6/8e2, 2.5e3)
assert 3e4 + 5e3 == 3.5e4 and isclose(6e-3 - 2e-4, 5.8e-3)
assert isclose(6e24/3e22, 200) and isclose(6e24 + 3e22, 6.03e24)
assert isclose(2/4e-5, 5e4)
assert isclose(1.5e11/3e8, 500) and 500 == 8*60 + 20
assert 4.5e6 + 2.5e5 == 4.75e6 and isclose((1.6e7)**0.5, 4e3)
P = lambda a, b: f"{a} × 10<sup>{b}</sup>"
Q = [
 Q("Good", [1,1,1,1], stem("Write each number as an ordinary number."), part("a", P("4", "3"), 1, sp=0), part("b", P("6.1", "5"), 1, sp=0), part("c", P("3", "−2"), 1, sp=0), part("d", P("8.25", "−4"), 1, sp=0)),
 Q("Good", [1,1,1,1], stem("Write each number in standard form."), part("a", "52 000", 1, sp=0), part("b", "0.0071", 1, sp=0), part("c", "3 400 000", 1, sp=0), part("d", "0.000 09", 1, sp=0)),
 Q("Good", [3], whole("Write these numbers in order of size. Start with the smallest.<br>" + P("3.2", "4") + " &nbsp;&nbsp; " + P("9", "3") + " &nbsp;&nbsp; " + P("1.1", "5") + " &nbsp;&nbsp; " + P("4.8", "−2") + " &nbsp;&nbsp; 0.05", 3, sp=1)),
 Q("Great", [2,2], stem("Work out each answer. Give it in standard form."), part("a", "(" + P("2", "3") + ") × (" + P("4", "5") + ")", 2), part("b", "(" + P("6", "7") + ") ÷ (" + P("3", "2") + ")", 2)),
 Q("Great", [2,2], stem("Work out each answer. Give it in standard form."), part("a", "(" + P("5", "4") + ") × (" + P("3", "3") + ")", 2), part("b", "(" + P("2", "6") + ") ÷ (" + P("8", "2") + ")", 2)),
 Q("Great", [2,2], stem("Work out each answer. Give it in standard form."), part("a", P("3", "4") + " + " + P("5", "3"), 2), part("b", P("6", "−3") + " − " + P("2", "−4"), 2)),
 Q("Killer", [3,1], stem("Planet A has a mass of " + P("6", "24") + " kg. Moon B has a mass of " + P("3", "22") + " kg."),
   part("a", "How many times heavier is planet A than moon B?", 3), part("b", "Work out their total mass. Give your answer in standard form.", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; kg", sp=0)),
 Q("Killer", [3,1], stem("A cell is " + P("4", "−5") + " m long."), part("a", "How many cells, placed end to end, make a line 2 m long? Give your answer in standard form.", 3),
   part("b", "Write your answer to (a) as an ordinary number.", 1, sp=0)),
 Q("Killer", [3,1], stem("Light travels " + P("3", "8") + " metres every second. The distance from the Sun to a planet is " + P("1.5", "11") + " metres."),
   part("a", "How many seconds does light take to travel from the Sun to the planet?", 3, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; seconds"),
   part("b", "Write your answer in minutes and seconds.", 1, ans="______ min ______ s", sp=0)),
 Q("Killer", [3,2], part("a", "Work out (" + P("4.5", "6") + ") + (" + P("2.5", "5") + "). Give your answer in standard form.", 3),
   part("b", "Work out " + rt(P("1.6", "7")) + ". Give your answer in standard form.", 2)),
]
MS = [
 (1,"(a)","4000","1",""), (1,"(b)","610 000","1",""), (1,"(c)","0.03","1",""), (1,"(d)","0.000 825","1",""),
 (2,"(a)",P("5.2","4"),"1",""), (2,"(b)",P("7.1","−3"),"1",""), (2,"(c)",P("3.4","6"),"1",""), (2,"(d)",P("9","−5"),"1",""),
 (3,"",P("4.8","−2") + ", 0.05, " + P("9","3") + ", " + P("3.2","4") + ", " + P("1.1","5"),"3","B1 converts at least three to ordinary numbers. B1 four in the correct order. B1 all correct."),
 (4,"(a)",P("8","8"),"2","M1 2 × 4 and 10<sup>3+5</sup>. A1 cao."), (4,"(b)",P("2","5"),"2","M1 6 ÷ 3 and 10<sup>7−2</sup>. A1 cao."),
 (5,"(a)",P("1.5","8"),"2","M1 15 × 10<sup>7</sup>. A1 cao."), (5,"(b)",P("2.5","3"),"2","M1 0.25 × 10<sup>4</sup>. A1 cao."),
 (6,"(a)",P("3.5","4"),"2","M1 30 000 + 5000. A1 cao."), (6,"(b)",P("5.8","−3"),"2","M1 0.006 − 0.0002. A1 cao."),
 (7,"(a)","200 times","3","M1 6 ÷ 3. M1 10<sup>24−22</sup> = 100. A1 cao."), (7,"(b)",P("6.03","24") + " kg","1",""),
 (8,"(a)",P("5","4"),"3","M1 2 ÷ (4 × 10<sup>−5</sup>). M1 0.5 × 10<sup>5</sup>. A1 cao."), (8,"(b)","50 000","1",""),
 (9,"(a)","500 seconds","3","M1 1.5 × 10<sup>11</sup> ÷ 3 × 10<sup>8</sup>. M1 0.5 × 10<sup>3</sup>. A1 cao."), (9,"(b)","8 min 20 s","1",""),
 (10,"(a)",P("4.75","6"),"3","M1 4 500 000 + 250 000 (or 45 × 10<sup>5</sup> + 2.5 × 10<sup>5</sup>). A1 4 750 000. A1 cao."),
 (10,"(b)",P("4","3"),"2","M1 √(16 × 10<sup>6</sup>) = 4 × 10<sup>3</sup> or 4000. A1 cao."),
]
check(Q, MS)
