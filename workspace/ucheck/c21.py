from qh import *
import math
import ufigs; ufigs.all21()
META = {"tier": "Higher", "num": 21, "name": "Trigonometry: SOH CAH TOA", "calc": True}
d = math.radians
assert round(12*math.sin(d(35)), 1) == 6.9 and round(12*math.cos(d(35)), 1) == 9.8
assert round(math.degrees(math.atan(0.7)), 1) == 35.0
assert round(9/math.cos(d(50)), 1) == 14.0 and round(9*math.tan(d(50)), 1) == 10.7
assert round(40*math.tan(d(28)), 1) == 21.3 and round(5*math.sin(d(70)), 2) == 4.70 and round(math.degrees(math.acos(2/5)), 1) == 66.4
BD = 8*math.tan(d(40)); assert round(BD, 2) == 6.71 and round(math.degrees(math.atan(BD/5)), 1) == 53.3
assert round(math.degrees(math.atan(14/9))) == 57 and round(math.hypot(9, 14), 1) == 16.6
assert round(math.degrees(math.atan(3/math.sqrt(160))), 1) == 13.3
assert round(math.degrees(math.acos(6/10)), 1) == 53.1
Q = [
 Q("Good", [3,2], img("u21_a", 150), part("a", "Work out the length x. Give your answer to 1 decimal place.", 3, ans="x = ________ cm", sp=2), part("b", "Work out the length of the third side. Give your answer to 1 decimal place.", 2, ans="Answer ________ cm")),
 Q("Good", [3], img("u21_b", 150), whole("Work out the size of angle θ. Give your answer to 1 decimal place.", 3, ans="θ = ________ °", sp=2)),
 Q("Good", [1,1,1], stem("Write down the exact value of"), part("a", "sin 30°", 1, sp=0), part("b", "tan 45°", 1, sp=0), part("c", "cos 60°", 1, sp=0)),
 Q("Great", [3,2], img("u21_c", 150), part("a", "Work out the length x. Give your answer to 1 decimal place.", 3, ans="x = ________ cm", sp=2), part("b", "Work out the height of the triangle. Give your answer to 1 decimal place.", 2, ans="Answer ________ cm")),
 Q("Great", [3], stem("From a point on level ground 40 m from the foot of a tree, the angle of elevation of the top of the tree is 28°."), img("h21_tree", 130),
   whole("Work out the height of the tree, h. Give your answer to 1 decimal place.", 3, ans="h = ________ m", sp=2)),
 Q("Great", [2,2], stem("A ladder is 5 m long. It leans against a vertical wall on level ground."),
   part("a", "The ladder makes an angle of 70° with the ground. How far up the wall does it reach?", 2, ans="Answer ________ m"),
   part("b", "For safety, the angle between the ladder and the ground must be between 65° and 75°.<br>The foot of the ladder is moved so that it is 2 m from the wall. Is the ladder safe? Show how you decide.", 2, lines=2, ans="")),
 Q("Killer", [4], img("u21_two", 150), whole("Work out the size of angle x. Give your answer to 1 decimal place.", 4, ans="x = ________ °", sp=3)),
 Q("Killer", [2,3], stem("A ship sails 9 km due north from a port, P. It then sails 14 km due east to a point S."),
   part("a", "Work out the distance PS. Give your answer to 1 decimal place.", 2, ans="Answer ________ km"), part("b", "Work out the bearing of S from P.", 3, ans="Answer ________ °", sp=2)),
 Q("Killer", [4], stem("The diagram shows a cuboid ABCDEFGH."), img("u18_cub", 140), whole("Work out the angle between the diagonal AG and the base ABCD. Give your answer to 1 decimal place.", 4, ans="Answer ________ °", sp=2)),
 Q("Killer", [3,1], stem("An isosceles triangle has two sides of 10 cm and a base of 12 cm."), part("a", "Work out the size of one of the base angles. Give your answer to 1 decimal place.", 3, ans="Answer ________ °", sp=2),
   part("b", "Work out the area of the triangle.", 1, ans="Answer ________ cm²", sp=1)),
]
MS = [
 (1,"(a)","6.9 cm","3","M1 sin 35 = x/12. M1 12 × sin 35. A1 6.88… rounded to 6.9."), (1,"(b)","9.8 cm","2","M1 12 × cos 35, or Pythagoras with their x. A1 9.82… rounded."),
 (2,"","35.0°","3","M1 tan θ = 7/10. M1 tan<sup>−1</sup>(0.7). A1 34.99… rounded."),
 (3,"(a)",fr(1, 2),"1",""), (3,"(b)","1","1",""), (3,"(c)",fr(1, 2),"1",""),
 (4,"(a)","14.0 cm","3","M1 cos 50 = 9/x. M1 9 ÷ cos 50. A1 14.0 (14.001…)."), (4,"(b)","10.7 cm","2","M1 9 × tan 50, or Pythagoras. A1 10.72… rounded."),
 (5,"","21.3 m","3","M1 tan 28 = h/40. M1 40 × tan 28. A1 21.26… rounded."),
 (6,"(a)","4.70 m","2","M1 5 × sin 70. A1 4.698… (accept 4.7)."), (6,"(b)","Yes, the angle is 66.4°, which is between 65° and 75°","2","M1 cos<sup>−1</sup>(2/5). A1 66.4 and a correct conclusion."),
 (7,"","53.3°","4","M1 BD = 8 × tan 40. A1 6.71… M1 tan x = BD/5. A1 53.3 (53.31…)."),
 (8,"(a)","16.6 km","2","M1 √(9² + 14²). A1 16.64… rounded."), (8,"(b)","057°","3","M1 tan<sup>−1</sup>(14/9) or a correct right-angled triangle. A1 57.26… B1 written as a 3-figure bearing."),
 (9,"","13.3°","4","M1 AC² = 12² + 4². A1 AC = √160 (12.649…). M1 tan<sup>−1</sup>(3/AC). A1 13.3 (13.34…)."),
 (10,"(a)","53.1°","3","M1 split into two right-angled triangles with 6 cm. M1 cos<sup>−1</sup>(6/10). A1 53.13… rounded."), (10,"(b)","48 cm²","1","Height 8 cm."),
]
check(Q, MS)
