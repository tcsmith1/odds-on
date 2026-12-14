from qh import *
import math
import ufigs; ufigs.all18()
META = {"tier": "Higher", "num": 18, "name": "Pythagoras' theorem", "calc": True}
h = math.hypot
assert h(15, 8) == 17 and 15 + 8 + 17 == 40 and round(math.sqrt(144 - 81), 1) == 7.9
assert 9**2 + 12**2 == 15**2 and 7**2 + 10**2 != 12**2
assert math.sqrt(17**2 - 8**2) == 15 and 16*15/2 == 120
assert h(5, 12) == 13 and ((1 + 6)/2, (-4 + 8)/2) == (3.5, 2)
assert math.sqrt(6.5**2 - 2.5**2) == 6 and round(math.sqrt(6.5**2 - 3.3**2), 6) == 5.6
assert math.sqrt(12**2 + 4**2 + 3**2) == 13
x = 8; assert (x - 3)**2 + (x + 4)**2 == (x + 5)**2
assert h(5, 12) == 13 and 4*13 == 52 and 10*24/2 == 120
assert math.sqrt(100 - 64) == 6 and math.sqrt(169 - 25) == 12
Q = [
 Q("Good", [2,1], img("u18_a", 150), part("a", "Work out the length x.", 2, ans="x = ________ cm"), part("b", "Work out the perimeter of the triangle.", 1, ans="Answer ________ cm", sp=0)),
 Q("Good", [3], img("u18_b", 160), whole("Work out the length x. Give your answer to 1 decimal place.", 3, ans="x = ________ cm", sp=2)),
 Q("Good", [2,2], part("a", "A triangle has sides 9 cm, 12 cm and 15 cm. Is it a right-angled triangle? Show how you decide.", 2, lines=2),
   part("b", "A triangle has sides 7 cm, 10 cm and 12 cm. Is it a right-angled triangle? Show how you decide.", 2, lines=2)),
 Q("Great", [4], stem("An isosceles triangle has two sides of 17 cm and a base of 16 cm."), whole("Work out the area of the triangle.", 4, ans="Answer ________ cm²", sp=3)),
 Q("Great", [3,1], stem("A is the point (1, −4). B is the point (6, 8)."), part("a", "Work out the length of AB.", 3, sp=2), part("b", "Work out the coordinates of the midpoint of AB.", 1, sp=0)),
 Q("Great", [2,2], stem("A ladder 6.5 m long leans against a vertical wall. The foot of the ladder is 2.5 m from the wall."),
   part("a", "How far up the wall does the ladder reach?", 2, ans="Answer ________ m"),
   part("b", "The foot of the ladder slides 0.8 m further away from the wall. How far does the top of the ladder slide down the wall?", 2, ans="Answer ________ m")),
 Q("Killer", [4], stem("The diagram shows a cuboid."), img("u18_cub", 160), whole("Work out the length of the diagonal AG.", 4, ans="Answer ________ cm", sp=2)),
 Q("Killer", [4], stem("A right-angled triangle has sides (x − 3) cm, (x + 4) cm and (x + 5) cm."), whole("Work out the value of x.", 4, ans="x =", sp=3)),
 Q("Killer", [4,1], stem("The diagonals of a rhombus are 10 cm and 24 cm long."), part("a", "Work out the perimeter of the rhombus.", 4, ans="Answer ________ cm", sp=3),
   part("b", "Work out the area of the rhombus.", 1, ans="Answer ________ cm²", sp=0)),
 Q("Killer", [3,2], part("a", "A chord of length 16 cm is drawn in a circle of radius 10 cm. Work out the distance from the centre of the circle to the chord.", 3, ans="Answer ________ cm", sp=2),
   part("b", "The point (k, 5) is 13 units from the origin. Work out the possible values of k.", 2)),
]
MS = [
 (1,"(a)","17 cm","2","M1 15² + 8² (= 289). A1 cao."), (1,"(b)","40 cm","1","Ft 23 + their x."),
 (2,"","7.9 cm","3","M1 12² − 9². M1 √63. A1 7.9 (7.937…)."),
 (3,"(a)","Yes: 9² + 12² = 81 + 144 = 225 = 15²","2","M1 81 + 144 and 225. A1 conclusion."), (3,"(b)","No: 7² + 10² = 149, but 12² = 144","2","M1 149 and 144. A1 conclusion."),
 (4,"","120 cm²","4","M1 half the base is 8 cm. M1 17² − 8² (= 225). A1 height 15. A1 120."),
 (5,"(a)","13","3","M1 5 and 12 (differences). M1 √(5² + 12²). A1 13."), (5,"(b)","(3.5, 2)","1",""),
 (6,"(a)","6 m","2","M1 6.5² − 2.5². A1 cao."), (6,"(b)","0.4 m","2","M1 √(6.5² − 3.3²) (= 5.6). A1 0.4."),
 (7,"","13 cm","4","M1 AC² = 12² + 4² (= 160). M1 AG² = AC² + 3². M1 √169. A1 13."),
 (8,"","x = 8","4","M1 (x − 3)² + (x + 4)² = (x + 5)². M1 expanded correctly. M1 x² − 8x = 0. A1 8 (sides 5, 12, 13)."),
 (9,"(a)","52 cm","4","M1 half diagonals 5 and 12 (diagonals bisect at right angles). M1 √(5² + 12²). A1 side 13. A1 52."), (9,"(b)","120 cm²","1","½ × 10 × 24."),
 (10,"(a)","6 cm","3","M1 half chord 8 (the perpendicular from the centre bisects the chord). M1 √(10² − 8²). A1 6."), (10,"(b)","12 and −12","2","M1 k² + 25 = 169. A1 both."),
]
check(Q, MS)
