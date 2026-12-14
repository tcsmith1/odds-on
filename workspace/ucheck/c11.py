from qh import *
from fractions import Fraction as F
META = {"tier": "Higher", "num": 11, "name": "Fraction arithmetic", "calc": False}
assert F(3,4)+F(2,7) == F(29,28) and F(5,8)-F(1,6) == F(11,24)
assert F(6,7)*F(14,15) == F(4,5) and F(4,9)/F(2,3) == F(2,3)
assert F(3,8)*96 == 36 and F(18,48) == F(3,8) and F(5,8) > F(7,12)
assert F(17,5)+F(11,4) == F(123,20) and F(13,3)-F(11,6) == F(5,2)
assert F(7,4)*F(16,7) == 4 and F(10,3)/F(10,9) == 3
assert F(5,2)*F(8,5) == 4 and 2*(F(5,2)+F(8,5)) == F(41,5)
assert F(3,5) - F(1,4)*F(3,5) == F(9,20)
assert 1 - F(3,8) - F(1,3) == F(7,24) and 14/F(7,24) == 48
assert F(3,4)-F(2,5) == F(7,20) and 21/F(7,20) == 60
assert 1/(F(1,2)+F(1,3)) == F(6,5) and F(5,6)/(F(2,3)-F(1,2)) == 5
def m(w,a,b): return f"{w}{fr(a,b)}"
Q = [
 Q("Good", [2,2], stem("Work out each answer, giving it in its simplest form."), part("a", f"{fr(3,4)} + {fr(2,7)}", 2), part("b", f"{fr(5,8)} − {fr(1,6)}", 2)),
 Q("Good", [2,2], stem("Work out each answer, giving it in its simplest form."), part("a", f"{fr(6,7)} × {fr(14,15)}", 2), part("b", f"{fr(4,9)} ÷ {fr(2,3)}", 2)),
 Q("Good", [1,1,1], part("a", f"Work out {fr(3,8)} of 96", 1, sp=0), part("b", f"Write {fr(18,48)} in its simplest form.", 1, sp=0), part("c", f"Which is larger, {fr(5,8)} or {fr(7,12)}? Show how you decide.", 1, lines=1)),
 Q("Great", [2,2], stem("Work out"), part("a", f"{m(3,2,5)} + {m(2,3,4)}", 2), part("b", f"{m(4,1,3)} − {m(1,5,6)}", 2)),
 Q("Great", [2,2], stem("Work out"), part("a", f"{m(1,3,4)} × {m(2,2,7)}", 2), part("b", f"{m(3,1,3)} ÷ {m(1,1,9)}", 2)),
 Q("Great", [2,2], stem(f"A rectangle is {m(2,1,2)} m long and {m(1,3,5)} m wide."), part("a", "Work out its area.", 2, ans="Answer ________ m²"), part("b", "Work out its perimeter. Give your answer as a mixed number.", 2, ans="Answer ________ m")),
 Q("Killer", [4], stem(f"Mia spends {fr(2,5)} of her money on rent. She spends {fr(1,4)} of the rest on food."), whole("What fraction of her money does she have left?", 4, sp=3)),
 Q("Killer", [4], stem(f"In a class, {fr(3,8)} of the students walk to school and {fr(1,3)} come by bus.", "The other 14 students come by car."), whole("How many students are in the class?", 4, sp=3)),
 Q("Killer", [4], stem(f"A water tank is {fr(3,4)} full. 21 litres of water are used. The tank is now {fr(2,5)} full."), whole("How many litres does the tank hold when it is full?", 4, ans="Answer ________ litres", sp=3)),
 Q("Killer", [2,3], part("a", f"Show that {fr(1, fr(1,2)+' + '+fr(1,3))} = {fr(6,5)}", 2, ans="", sp=2),
   part("b", f"{fr(2,3)} of a number is {fr(5,6)} more than {fr(1,2)} of the number. Work out the number.", 3, sp=2)),
]
MS = [
 (1,"(a)",f"{fr(29,28)} = {m(1,1,28)}","2",f"M1 {fr(21,28)} + {fr(8,28)}. A1 cao."), (1,"(b)",fr(11,24),"2",f"M1 {fr(15,24)} − {fr(4,24)}. A1 cao."),
 (2,"(a)",fr(4,5),"2",f"M1 {fr(84,105)} or cancelling seen. A1 cao."), (2,"(b)",fr(2,3),"2",f"M1 {fr(4,9)} × {fr(3,2)}. A1 cao."),
 (3,"(a)","36","1",""), (3,"(b)",fr(3,8),"1",""), (3,"(c)",f"{fr(5,8)}: {fr(15,24)} > {fr(14,24)}","1","Must show a comparison."),
 (4,"(a)",m(6,3,20),"2",f"M1 {fr(17,5)} + {fr(11,4)} with common denominator. A1 cao (accept {fr(123,20)})."), (4,"(b)",m(2,1,2),"2",f"M1 {fr(26,6)} − {fr(11,6)}. A1 cao."),
 (5,"(a)","4","2",f"M1 {fr(7,4)} × {fr(16,7)}. A1 cao."), (5,"(b)","3","2",f"M1 {fr(10,3)} × {fr(9,10)}. A1 cao."),
 (6,"(a)","4 m²","2",f"M1 {fr(5,2)} × {fr(8,5)}. A1 cao."), (6,"(b)",m(8,1,5)+" m","2",f"M1 2 × ({fr(5,2)} + {fr(8,5)}). A1 cao."),
 (7,"",fr(9,20),"4",f"M1 rest = {fr(3,5)}. M1 {fr(1,4)} × {fr(3,5)} = {fr(3,20)}. M1 {fr(3,5)} − {fr(3,20)}. A1 {fr(9,20)}."),
 (8,"","48","4",f"M1 {fr(3,8)} + {fr(1,3)} = {fr(17,24)}. M1 {fr(7,24)} = 14. M1 14 ÷ 7 × 24. A1 48."),
 (9,"","60 litres","4",f"M1 {fr(3,4)} − {fr(2,5)}. A1 {fr(7,20)}. M1 21 ÷ 7 × 20. A1 60."),
 (10,"(a)","Shown","2",f"M1 {fr(1,2)} + {fr(1,3)} = {fr(5,6)}. A1 1 ÷ {fr(5,6)} = {fr(6,5)}."),
 (10,"(b)","5","3",f"M1 {fr(2,3)}n − {fr(1,2)}n = {fr(5,6)}. M1 {fr(1,6)}n = {fr(5,6)}. A1 5."),
]
check(Q, MS)
