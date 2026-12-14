from qh import *
from fractions import Fraction as F
META = {"tier": "Foundation", "num": 15, "name": "Place value & ordering", "calc": False}
assert sorted([0.6, 0.06, 0.66, 0.606]) == [0.06, 0.6, 0.606, 0.66] and sorted([5.1, 5.01, 5.11, 5.101], reverse=True) == [5.11, 5.101, 5.1, 5.01]
assert 345*10 == 3450 and round(7.2/100, 3) == 0.072 and 0.45*1000 == 450 and 68/1000 == 0.068
assert -7 < -3 and 0.35 > 0.305 and F(2,5) < 0.45 and 1200 > 1150
assert round((2.4+3.1)/2, 2) == 2.75 and 95400+10000 == 105400
from itertools import permutations
nums = [int("".join(p)) for p in permutations("3816")]
assert max(n for n in nums if n % 2 == 0) == 8316 and min(n for n in nums if n % 2) == 1683
dec = [float(s[:2]+"."+s[2:]) for s in ("".join(p) for p in permutations("3816"))]; assert max(dec) == 86.31
assert 36*24 == 864 and round(3.6*2.4, 2) == 8.64 and round(0.36*240, 1) == 86.4 and round(864/2.4) == 360 and 8640/36 == 240
assert sorted([0.42, 0.4, 0.41, 3/7]) == [0.4, 0.41, 0.42, 3/7]
assert round(2.6 + (3.5-2.6)/3, 2) == 2.9 and 3.2e6/1000 == 3200
cands = set()
for p in permutations("0257"):
    s = "".join(p)
    for i in range(1, 4):
        a, b = s[:i], s[i:]
        if len(a) > 1 and a[0] == "0": continue
        cands.add(float(a + "." + b))
assert min(cands, key=lambda v: abs(v-1)) == 0.752 and min(v for v in cands if v > 50) == 50.27
Q = [
 Q("Good", [1,1,1,1], part("a", "Write down the value of the 7 in 3742", 1, sp=0), part("b", "Write 40 603 in words.", 1, ans="", lines=1), part("c", "Write two million, five hundred thousand in figures.", 1, sp=0), part("d", "Write down the value of the 3 in 0.0306", 1, sp=0)),
 Q("Good", [2,2], part("a", "Write these numbers in order of size. Start with the smallest.<br>0.6 &nbsp;&nbsp; 0.06 &nbsp;&nbsp; 0.66 &nbsp;&nbsp; 0.606", 2, sp=1),
   part("b", "Write these numbers in order of size. Start with the largest.<br>5.1 &nbsp;&nbsp; 5.01 &nbsp;&nbsp; 5.11 &nbsp;&nbsp; 5.101", 2, sp=1)),
 Q("Good", [1,1,1,1], stem("Work out"), part("a", "345 × 10", 1, sp=0), part("b", "7.2 ÷ 100", 1, sp=0), part("c", "0.45 × 1000", 1, sp=0), part("d", "68 ÷ 1000", 1, sp=0)),
 Q("Great", [1,1,1,1], stem("Write &lt; or &gt; between each pair."), part("a", "−7 &nbsp; ☐ &nbsp; −3", 1, ans="", sp=0), part("b", "0.35 &nbsp; ☐ &nbsp; 0.305", 1, ans="", sp=0),
   part("c", fr(2, 5) + " &nbsp; ☐ &nbsp; 0.45", 1, ans="", sp=0), part("d", "1.2 kg &nbsp; ☐ &nbsp; 1150 g", 1, ans="", sp=0)),
 Q("Great", [1,2,1], part("a", "Write down the value of the 4 in 12.645", 1, sp=0), part("b", "Work out the number exactly halfway between 2.4 and 3.1", 2), part("c", "Write down the number that is 10 000 more than 95 400", 1, sp=0)),
 Q("Great", [1,2,1], stem("Here are four digit cards: &nbsp; <b>3 &nbsp; 8 &nbsp; 1 &nbsp; 6</b>", "Use each card once in each part."),
   part("a", "Make the largest possible even 4-digit number.", 1, sp=0), part("b", "Make the smallest possible odd 4-digit number.", 2),
   part("c", "Use the cards and a decimal point to make the largest possible number less than 100", 1, sp=0)),
 Q("Killer", [1,1,1,1], stem("Use 36 × 24 = 864 to write down the answer to"), part("a", "3.6 × 2.4", 1, sp=0), part("b", "0.36 × 240", 1, sp=0), part("c", "864 ÷ 2.4", 1, sp=0), part("d", "8640 ÷ 36", 1, sp=0)),
 Q("Killer", [4], stem("Write these in order of size. Start with the smallest."), '<p style="margin-left:28px;font-size:16px">0.42 &nbsp;&nbsp;&nbsp; ' + fr(2, 5) + ' &nbsp;&nbsp;&nbsp; 41% &nbsp;&nbsp;&nbsp; ' + fr(3, 7) + '</p>', whole("", 4, sp=2)),
 Q("Killer", [3,1], part("a", "Work out the number that is exactly one third of the way from 2.6 to 3.5", 3, sp=2), part("b", "How many thousands are there in 3.2 million?", 1, sp=0)),
 Q("Killer", [3,1], stem("Here are four digit cards and a decimal point card: &nbsp; <b>0 &nbsp; 2 &nbsp; 5 &nbsp; 7 &nbsp; .</b>", "Use all five cards in each part."),
   part("a", "Make the number that is closest to 1", 3, sp=2), part("b", "Make the smallest number that is greater than 50", 1, sp=0)),
]
MS = [
 (1,"(a)","700 (7 hundreds)","1",""), (1,"(b)","Forty thousand, six hundred and three","1",""), (1,"(c)","2 500 000","1",""), (1,"(d)","3 hundredths (0.03)","1",""),
 (2,"(a)","0.06, 0.6, 0.606, 0.66","2","B1 three in the correct order."), (2,"(b)","5.11, 5.101, 5.1, 5.01","2","B1 three in the correct order."),
 (3,"(a)","3450","1",""), (3,"(b)","0.072","1",""), (3,"(c)","450","1",""), (3,"(d)","0.068","1",""),
 (4,"(a)","&lt;","1",""), (4,"(b)","&gt;","1",""), (4,"(c)","&lt;","1",""), (4,"(d)","&gt;","1",""),
 (5,"(a)","4 hundredths (0.04)","1",""), (5,"(b)","2.75","2","M1 (2.4 + 3.1) ÷ 2, or 0.7 ÷ 2 = 0.35. A1 cao."), (5,"(c)","105 400","1",""),
 (6,"(a)","8316","1",""), (6,"(b)","1683","2","B1 an odd 4-digit number starting with 1."), (6,"(c)","86.31","1",""),
 (7,"(a)","8.64","1",""), (7,"(b)","86.4","1",""), (7,"(c)","360","1",""), (7,"(d)","240","1",""),
 (8,"",fr(2,5)+", 41%, 0.42, "+fr(3,7),"4","M1 2/5 = 0.4. M1 41% = 0.41. M1 3/7 = 0.428… A1 cao in original form."),
 (9,"(a)","2.9","3","M1 difference 0.9. M1 0.9 ÷ 3 = 0.3. A1 cao."), (9,"(b)","3200","1",""),
 (10,"(a)","0.752","3","B1 a number below 1 starting 0. B1 0.752 or comparison with 2.057. B1 0.752 with a reason."), (10,"(b)","50.27","1",""),
]
check(Q, MS)
