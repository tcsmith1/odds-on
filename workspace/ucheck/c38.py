from qh import *
from fractions import Fraction as Fr
META = {"tier": "Higher", "part": "Part 2", "num": 38, "name": "FDP & recurring decimals", "calc": False}
assert Fr("0.35") == Fr(7, 20) and Fr(3, 8) == Fr("0.375") and Fr(45, 100) == Fr(9, 20) and Fr(1, 8)*100 == Fr("12.5")
assert Fr("0.035")*100 == Fr("3.5") and Fr(3, 40) == Fr("0.075")
assert sorted([0.6, 0.62, 0.625, 0.65, 2/3]) == [0.6, 0.62, 0.625, 0.65, 2/3]
assert str(7/11)[:8] == "0.636363" and str(5/6)[:6] == "0.8333" and str(4/15)[:6] == "0.2666" and str(1/7)[:8] == "0.142857"
assert Fr(4, 9) and Fr(72, 99) == Fr(8, 11) and Fr(14, 90) == Fr(7, 45) and Fr(7, 45)/10 == Fr(7, 450)
assert 2 + Fr(36, 99) == Fr(26, 11)
assert Fr(45, 99) + Fr(5, 9) == Fr(100, 99)
assert Fr(29, 90) == Fr(32 - 3, 90) and Fr(29, 900) == Fr(29, 90)/10
def term(f):
    d = Fr(f).denominator
    for p in (2, 5):
        while d % p == 0: d //= p
    return d == 1
assert [term(f) for f in (Fr(7, 20), Fr(3, 14), Fr(11, 40), Fr(5, 12))] == [True, False, True, False] and term(Fr(3, 12))
assert Fr(18, 99) == Fr(2, 11) and Fr(2, 11)*Fr(1, 3) == Fr(2, 33)
F = fr
Q = [
 Q("Good", [1,1,1,1,1,1], part("a", "Write 0.35 as a fraction in its simplest form.", 1, sp=0), part("b", "Write " + F("3", "8") + " as a decimal.", 1, sp=0),
   part("c", "Write 45% as a fraction in its simplest form.", 1, sp=0), part("d", "Write " + F("1", "8") + " as a percentage.", 1, sp=0),
   part("e", "Write 0.035 as a percentage.", 1, sp=0), part("f", "Write " + F("3", "40") + " as a decimal.", 1, sp=0)),
 Q("Good", [2], whole("Write these numbers in order of size. Start with the smallest.<br>" + F("2", "3") + " &nbsp;&nbsp;&nbsp; 0.65 &nbsp;&nbsp;&nbsp; 62% &nbsp;&nbsp;&nbsp; " + F("5", "8") + " &nbsp;&nbsp;&nbsp; 0.6", 2, sp=1)),
 Q("Good", [1,1,1,1], stem("Write each fraction as a recurring decimal. Use dot notation."),
   part("a", F("7", "11"), 1, sp=0), part("b", F("5", "6"), 1, sp=0), part("c", F("4", "15"), 1, sp=0), part("d", F("1", "7"), 1, sp=0)),
 Q("Great", [2,2], stem("Write each recurring decimal as a fraction in its simplest form."), part("a", rec("0.", "4"), 2), part("b", rec("0.", "72"), 2)),
 Q("Great", [3,1], part("a", "Write " + rec("0.1", "5") + " as a fraction in its simplest form.", 3), part("b", "Hence write " + rec("0.01", "5") + " as a fraction.", 1, sp=0)),
 Q("Great", [3], whole("Write " + rec("2.", "36") + " as a mixed number in its simplest form.", 3, sp=2)),
 Q("Killer", [4], whole("Work out &nbsp; " + rec("0.", "45") + " + " + rec("0.", "5") + "<br>Give your answer as a mixed number.", 4, sp=3)),
 Q("Killer", [3,1], part("a", "Prove algebraically that " + rec("0.3", "2") + " = " + F("29", "90"), 3, ans="", sp=3),
   part("b", "Hence write " + rec("0.03", "2") + " as a fraction.", 1, sp=0)),
 Q("Killer", [3,1], part("a", "Which of these fractions can be written as terminating decimals? Give a reason.<br>" + F("7", "20") + " &nbsp;&nbsp;&nbsp; " + F("3", "14") + " &nbsp;&nbsp;&nbsp; " + F("11", "40") + " &nbsp;&nbsp;&nbsp; " + F("5", "12"), 3, ans="", lines=2),
   part("b", "Write down a fraction with denominator 12 that can be written as a terminating decimal.", 1, sp=0)),
 Q("Killer", [2,3], part("a", "Write " + rec("0.", "18") + " as a fraction in its simplest form.", 2),
   part("b", "Hence show that &nbsp; " + rec("0.", "18") + " × " + rec("0.", "3") + " = " + F("2", "33"), 3, ans="", sp=2)),
]
MS = [
 (1,"(a)",F("7","20"),"1",""), (1,"(b)","0.375","1",""), (1,"(c)",F("9","20"),"1",""), (1,"(d)","12.5%","1",""), (1,"(e)","3.5%","1",""), (1,"(f)","0.075","1",""),
 (2,"","0.6, 62%, " + F("5","8") + ", 0.65, " + F("2","3"),"2","M1 converts at least three to decimals (0.625, 0.62, 0.666…). A1 cao."),
 (3,"(a)",rec("0.","63"),"1",""), (3,"(b)",rec("0.8","3"),"1",""), (3,"(c)",rec("0.2","6"),"1",""), (3,"(d)",rec("0.","142857"),"1","Dots on 1 and 7."),
 (4,"(a)",F("4","9"),"2","M1 10x − x = 4. A1 cao."), (4,"(b)",F("8","11"),"2","M1 100x − x = 72, or " + F("72","99") + ". A1 cao."),
 (5,"(a)",F("7","45"),"3","M1 10x = 1.555… and 100x = 15.555… M1 90x = 14. A1 cao."), (5,"(b)",F("7","450"),"1","Ft their (a) ÷ 10."),
 (6,"","2 " + F("4","11"),"3","M1 100x − x = 234 or " + F("36","99") + ". A1 " + F("234","99") + " or " + F("26","11") + ". A1 cao."),
 (7,"","1 " + F("1","99"),"4","B1 " + F("45","99") + " (= " + F("5","11") + "). B1 " + F("5","9") + ". M1 adds with a common denominator. A1 cao."),
 (8,"(a)","Proof","3","M1 x = 0.3222… and 10x = 3.222… or 100x = 32.222… M1 subtracts: 90x = 29. A1 x = " + F("29","90") + " with full working."),
 (8,"(b)",F("29","900"),"1",""),
 (9,"(a)",F("7","20") + " and " + F("11","40"),"3","B1 one correct, no wrong. B1 both. B1 reason: their denominators have only 2 and 5 as prime factors."),
 (9,"(b)","e.g. " + F("3","12") + ", " + F("6","12") + " or " + F("9","12"),"1","Numerator a multiple of 3."),
 (10,"(a)",F("2","11"),"2","M1 " + F("18","99") + ". A1 cao."), (10,"(b)","Shown","3","B1 " + rec("0.","3") + " = " + F("1","3") + ". M1 " + F("2","11") + " × " + F("1","3") + ". A1 = " + F("2","33") + "."),
]
check(Q, MS)
