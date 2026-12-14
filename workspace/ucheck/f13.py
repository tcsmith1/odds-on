from qh import *
from fractions import Fraction as F
from math import gcd
META = {"tier": "Foundation", "num": 13, "name": "Writing & simplifying ratios", "calc": False}
def simp(*v):
    g = 0
    for x in v: g = gcd(g, x)
    return tuple(x // g for x in v)
assert simp(6, 9) == (2, 3) and simp(20, 15) == (4, 3) and simp(12, 18, 24) == (2, 3, 4) and simp(15, 20) == (3, 4)
assert simp(12, 15) == (4, 5) and F(15, 27) == F(5, 9) and 20*3 == 60
assert simp(200, 50) == (4, 1) and simp(45, 120) == (3, 8) and simp(750, 2000) == (3, 8)
assert 5/2 == 2.5 and 10/4 == 2.5 and simp(6, 15) == (2, 5) and 7/2 == 3.5
assert 300/5*2 == 120 and 300+120 == 420 and 105/2*5 == 262.5
assert 12*3 == 36 and 12*4 == 48 and F(3, 7)
assert (2*4, 3*4, 5*3) == (8, 12, 15) and 45/15*8 == 24
k = 8; assert F(2*k+4, 5*k) == F(1, 2) and (2*k, 5*k) == (16, 40)
assert simp(36, 48) == (3, 4) and simp(24, 32) == (3, 4)
Q = [
 Q("Good", [1,1,1,1], stem("Write each ratio in its simplest form."), part("a", "6 : 9", 1, sp=0), part("b", "20 : 15", 1, sp=0), part("c", "12 : 18 : 24", 1, sp=0), part("d", "1.5 : 2", 1, sp=0)),
 Q("Good", [2,1], stem("In a class there are 12 boys and 15 girls."), part("a", "Write down the ratio of boys to girls. Give your answer in its simplest form.", 2), part("b", "What fraction of the class are girls? Give your answer in its simplest form.", 1, sp=0)),
 Q("Good", [1,1,1], part("a", "In a bag, the ratio of red to blue counters is 3 : 5. What fraction of the counters are red?", 1, sp=0),
   part("b", "In a street, for every 3 cats there are 5 dogs. Write down the ratio of dogs to cats.", 1, sp=0), part("c", "In a shop, the ratio of apples to oranges is 1 : 3. There are 20 apples. How many oranges are there?", 1, sp=0)),
 Q("Great", [2,2,1], stem("Write each ratio in its simplest form."), part("a", "2 m : 50 cm", 2), part("b", "45 minutes : 2 hours", 2), part("c", "750 g : 2 kg", 1, sp=0)),
 Q("Great", [1,1,1,1], part("a", "Write 5 : 2 in the form n : 1", 1, sp=0), part("b", "Write 4 : 10 in the form 1 : n", 1, sp=0), part("c", "Write 0.6 : 1.5 in its simplest form.", 1, sp=0), part("d", "Write 7 : 2 in the form n : 1", 1, sp=0)),
 Q("Great", [2,1,1], stem("In a recipe, the ratio of flour to sugar is 5 : 2"), part("a", "Lily uses 300 g of flour. How much sugar does she use?", 2, ans="Answer ________ g"),
   part("b", "What is the total mass of flour and sugar?", 1, ans="Answer ________ g", sp=0), part("c", "How much flour is needed with 105 g of sugar?", 1, ans="Answer ________ g", sp=0)),
 Q("Killer", [4,1], stem("In a box, the ratio of red pens to blue pens is 3 : 4. There are 12 more blue pens than red pens."), part("a", "How many pens are in the box?", 4, sp=3),
   part("b", "What fraction of the pens are red?", 1, sp=0)),
 Q("Killer", [3,1], stem("a : b = 2 : 3 and b : c = 4 : 5"), part("a", "Write a : b : c in its simplest form.", 3, sp=2), part("b", "c = 45. Work out the value of a.", 1, ans="a =", sp=0)),
 Q("Killer", [4], stem("In a bag, the ratio of red counters to green counters is 2 : 5. 4 more red counters are put in the bag. The ratio is now 1 : 2"),
   whole("How many red counters and how many green counters were in the bag at the start?", 4, ans="Red ________ &nbsp; Green", sp=3)),
 Q("Killer", [3,1], stem("A square has sides of 6 cm. A rectangle measures 4 cm by 12 cm."), part("a", "Write the ratio area of square : area of rectangle in its simplest form.", 3, sp=2),
   part("b", "Write the ratio perimeter of square : perimeter of rectangle in its simplest form.", 1, sp=0)),
]
MS = [
 (1,"(a)","2 : 3","1",""), (1,"(b)","4 : 3","1",""), (1,"(c)","2 : 3 : 4","1",""), (1,"(d)","3 : 4","1",""),
 (2,"(a)","4 : 5","2","M1 12 : 15. A1 cao."), (2,"(b)",fr(15,27)+" = "+fr(5,9),"1",""),
 (3,"(a)",fr(3,8),"1",""), (3,"(b)","5 : 3","1",""), (3,"(c)","60","1",""),
 (4,"(a)","4 : 1","2","M1 200 : 50. A1 cao."), (4,"(b)","3 : 8","2","M1 45 : 120. A1 cao."), (4,"(c)","3 : 8","1",""),
 (5,"(a)","2.5 : 1","1",""), (5,"(b)","1 : 2.5","1",""), (5,"(c)","2 : 5","1",""), (5,"(d)","3.5 : 1","1",""),
 (6,"(a)","120","2","M1 300 ÷ 5 = 60. A1 cao."), (6,"(b)","420","1",""), (6,"(c)","262.5","1",""),
 (7,"(a)","84","4","M1 1 part = 12. M1 red = 36, blue = 48. M1 adding. A1 cao."), (7,"(b)",fr(3,7),"1",""),
 (8,"(a)","8 : 12 : 15","3","M1 a : b = 8 : 12 or b : c = 12 : 15. M1 both with b = 12. A1 cao."), (8,"(b)","24","1",""),
 (9,"","Red 16, green 40","4","M1 red 2k, green 5k. M1 (2k + 4) : 5k = 1 : 2, or trial of a pair. A1 k = 8. A1 both."),
 (10,"(a)","3 : 4","3","M1 36. M1 48. A1 cao."), (10,"(b)","3 : 4","1","24 : 32."),
]
check(Q, MS)
