from qh import *
import ufigs; ufigs.all08()
META = {"tier": "Higher", "num": 8, "name": "Angle facts with reasons", "calc": False}
assert 180 - 118 == 62 and 180 - 74 == 106 and 180 - 64*2 == 52
assert 180 - 125 == 55 and 180 - 2*55 == 70
assert (180 - 10)/5 == 34 and (3*34 + 15, 2*34 - 5) == (117, 63)
assert 180 - 48 - 67 == 65
assert 35 + 58 == 93 and 360 - 93 == 267
x = (360 - 10)/7; assert x == 50 and (x, x + 30, 2*x, 3*x - 20) == (50, 80, 100, 130) and x + 3*x - 20 == 180
assert 180 - 2*38 == 104
H = 210
Q = [
 Q("Good", [2,1], stem("Two straight lines cross."), img("u08_cross", 170),
   part("a", "Work out the size of angle x. Give a reason for your answer.", 2, ans="x =", sp=0), '<div class="lines"><div></div></div>',
   part("b", "Write down the size of angle y. Give a reason for your answer.", 1, ans="y =", sp=0), '<div class="lines"><div></div></div>'),
 Q("Good", [2,1,1], stem("The two lines with arrows are parallel."), img("u08_par", 185),
   part("a", "Write down the size of angle a. Give a reason for your answer.", 2, ans="a =", sp=0), '<div class="lines"><div></div></div>',
   part("b", "Work out the size of angle b.", 1, ans="b =", sp=0), part("c", "Write down the size of angle c.", 1, ans="c =", sp=0)),
 Q("Good", [3], stem("AB = AC."), img("u08_iso", 190), whole("Work out the size of angle x. Give reasons for your answer.", 3, ans="x =", sp=0, lines=0), '<div class="lines"><div></div><div></div></div>'),
 Q("Great", [4], stem("AB = AC. BCD is a straight line."), img("u08_isoext", 185),
   whole("Work out the size of angle x. Give a reason for each step of your working.", 4, ans="x =", sp=0), '<div class="lines"><div></div><div></div><div></div></div>'),
 Q("Great", [3,1], stem("ABC is a straight line. D is a point not on the line.", "Angle ABD = (3x + 15)° and angle DBC = (2x − 5)°."),
   part("a", "Work out the value of x.", 3, ans="x =", sp=2), part("b", "Work out the size of angle ABD.", 1, sp=0)),
 Q("Great", [3,1], stem("DAE is parallel to BC."), img("u08_partri", 185),
   part("a", "Work out the size of angle x. Give reasons for your answer.", 3, ans="x =", sp=0), '<div class="lines"><div></div><div></div></div>',
   part("b", "Is triangle ABC isosceles? Give a reason for your answer.", 1, lines=1)),
 Q("Killer", [4,1], stem("The two lines with arrows are parallel."), img("u08_zz", 190),
   part("a", "Work out the size of angle x. Give reasons for your answer.", 4, ans="x =", sp=0), '<div class="lines"><div></div><div></div></div>',
   part("b", "Work out the size of the reflex angle at P.", 1, sp=0)),
 Q("Killer", [3,2], stem("ABCD is a quadrilateral."), img("u08_quad", 185),
   part("a", "Work out the value of x.", 3, ans="x =", sp=1), part("b", "Show that AB is parallel to DC.", 2, lines=2)),
 Q("Killer", [4], stem("CA = CB. The line through C is parallel to AB."), img("u08_isotop", 180),
   whole("Work out the size of angle x. Give a reason for each step of your working.", 4, ans="x =", sp=0), '<div class="lines"><div></div><div></div><div></div></div>'),
 Q("Killer", [4], stem("ABC is a triangle. PCQ is a straight line parallel to AB."), img("u08_proof", 180),
   whole("Use the diagram to prove that the angles in a triangle add up to 180°.", 4, ans="", sp=0), '<div class="lines"><div></div><div></div><div></div><div></div></div>'),
]
MS = [
 (1,"(a)","x = 62°: angles on a straight line add up to 180°","2","B1 62. B1 reason."), (1,"(b)","y = 118°: vertically opposite angles are equal","1","Both needed."),
 (2,"(a)","a = 74°: corresponding angles are equal","2","B1 74. B1 reason."), (2,"(b)","b = 106°","1","Ft 180 − their a."), (2,"(c)","c = 74°","1",""),
 (3,"","x = 52°","3","B1 angle C = 64° (base angles of an isosceles triangle are equal). M1 180 − 64 − 64. A1 52 with 'angles in a triangle add up to 180°'."),
 (4,"","x = 70°","4","B1 angle ACB = 55° (angles on a straight line). B1 angle ABC = 55° (base angles of an isosceles triangle). M1 180 − 55 − 55. A1 70 with reasons."),
 (5,"(a)","x = 34","3","M1 3x + 15 + 2x − 5 = 180. M1 5x = 170. A1 34."), (5,"(b)","117°","1","Ft their x."),
 (6,"(a)","x = 65°","3","B1 angle ABC = 48° or angle ACB = 67° (alternate angles). M1 180 − 48 − 67 or 180 − 48 − 67 on line DE. A1 65."),
 (6,"(b)","No: the angles are 48°, 67° and 65°, all different","1",""),
 (7,"(a)","x = 93°","4","M1 extra parallel line through P. B1 35° alternate. B1 58° alternate. A1 93 with reasons."), (7,"(b)","267°","1","Ft 360 − their x."),
 (8,"(a)","x = 50","3","M1 x + x + 30 + 2x + 3x − 20 = 360. M1 7x + 10 = 360. A1 50."),
 (8,"(b)","A + D = 50 + 130 = 180, so co-interior angles add to 180° and AB is parallel to DC","2","M1 angles A and D found (50° and 130°). A1 conclusion with reason."),
 (9,"","x = 104°","4","B1 angle CBA = 38° (alternate angles). B1 angle CAB = 38° (base angles of an isosceles triangle). M1 180 − 38 − 38. A1 104 with reasons."),
 (10,"","Angle PCA = a (alternate), angle QCB = b (alternate), a + c + b = 180 (angles on a straight line)","4","B1 PCA = a with reason. B1 QCB = b with reason. M1 a + c + b on line PCQ. A1 = 180 with reason, so angles in the triangle add to 180°."),
]
check(Q, MS)
