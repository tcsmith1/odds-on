from qh import *
import ufigs; ufigs.all19()
META = {"tier": "Higher", "num": 19, "name": "Circle theorems", "calc": False}
assert (180-94)/2 == 43 and 2*47 == 94 and 180 - 97 == 83 and 180 - 74 == 106 and 90 - 28 == 62 and 90 - 58 == 32 and 360 - 90 - 90 - 124 == 56
assert 180 - 70 - 64 == 46 and 136/2 == 68 and 180 - 68 == 112 and (13**2 - 12**2)**0.5 == 5
L2 = '<div class="lines"><div></div><div></div></div>'; L3 = '<div class="lines"><div></div><div></div><div></div></div>'
Q = [
 Q("Good", [2,2], stem("A, B and C are points on the circle, centre O."), img("u19_centre", 175), part("a", "Work out the size of angle x. Give a reason for your answer.", 2, ans="x =", sp=0), '<div class="lines"><div></div></div>',
   part("b", "Work out the size of angle OAB. Give a reason for your answer.", 2, ans="Angle OAB =", sp=0), '<div class="lines"><div></div></div>'),
 Q("Good", [2], stem("A, B, C and D are points on the circle."), img("u19_seg", 175), whole("Work out the size of angle x. Give a reason for your answer.", 2, ans="x =", sp=0), L2),
 Q("Good", [2,2], stem("ABCD is a cyclic quadrilateral."), img("u19_cyc", 175), part("a", "Work out the size of angle x. Give a reason for your answer.", 2, ans="x =", sp=0), '<div class="lines"><div></div></div>',
   part("b", "Work out the size of angle y. Give a reason for your answer.", 2, ans="y =", sp=0), '<div class="lines"><div></div></div>'),
 Q("Great", [4], stem("AB is a diameter of the circle, centre O."), img("u19_semi", 175), whole("Work out the size of angle x. Give reasons for your answer.", 4, ans="x =", sp=0), L3),
 Q("Great", [4], stem("PT is a tangent to the circle at T. O is the centre of the circle."), img("u19_tan", 160), whole("Work out the size of angle x. Give reasons for your answer.", 4, ans="x =", sp=0), L3),
 Q("Great", [4], stem("PA and PB are tangents to the circle, centre O."), img("u19_2tan", 160), whole("Work out the size of angle x. Give reasons for your answer.", 4, ans="x =", sp=0), L3),
 Q("Killer", [4], stem("TAS is a tangent to the circle at A."), img("u19_alt", 175), whole("Work out the size of angle x. Give reasons for your answer.", 4, ans="x =", sp=0), L3),
 Q("Killer", [3,2], stem("A, B, C and D are points on the circle, centre O."), img("u19_cc", 175), part("a", "Work out the size of angle x. Give a reason for your answer.", 3, ans="x =", sp=0), L2,
   part("b", "Work out the size of angle y. Give a reason for your answer.", 2, ans="y =", sp=0), '<div class="lines"><div></div></div>'),
 Q("Killer", [3,1], stem("A circle has centre O and radius 13 cm. AB is a chord of length 24 cm. M is the midpoint of AB."),
   part("a", "Work out the length OM.", 3, ans="Answer ________ cm", sp=2), part("b", "Give the circle theorem you used.", 1, lines=1)),
 Q("Killer", [5], stem("AB is a diameter of the circle, centre O. C is a point on the circle."), img("u19_proof", 170),
   whole("Prove that angle ACB = 90°.", 5, ans="", sp=0), '<div class="lines"><div></div><div></div><div></div><div></div></div>'),
]
MS = [
 (1,"(a)","x = 94°: the angle at the centre is twice the angle at the circumference","2","B1 94. B1 reason."),
 (1,"(b)","43°: triangle OAB is isosceles because OA = OB (radii)","2","M1 (180 − 94) ÷ 2, ft their x. A1 43 with reason."),
 (2,"","x = 31°: angles in the same segment are equal","2","B1 31. B1 reason."),
 (3,"(a)","x = 83°: opposite angles of a cyclic quadrilateral add up to 180°","2","B1 83. B1 reason."), (3,"(b)","y = 106°: opposite angles of a cyclic quadrilateral","2","B1 106. B1 reason."),
 (4,"","x = 62°","4","B1 angle ACB = 90°. B1 reason: the angle in a semicircle is 90°. M1 180 − 90 − 28. A1 62 with 'angles in a triangle'."),
 (5,"","x = 32°","4","B1 angle OTP = 90°. B1 reason: a tangent meets a radius at 90°. M1 180 − 90 − 58. A1 32 with 'angles in a triangle'."),
 (6,"","x = 56°","4","B1 OAP = OBP = 90°. B1 reason: tangent and radius. M1 360 − 90 − 90 − 124. A1 56 with 'angles in a quadrilateral'."),
 (7,"","x = 46°","4","B1 angle ACB = 64°. B1 reason: alternate segment theorem. M1 180 − 70 − 64. A1 46 with 'angles in a triangle'."),
 (8,"(a)","x = 68°: the angle at the centre is twice the angle at the circumference","3","M1 136 ÷ 2. A1 68. B1 reason."),
 (8,"(b)","y = 112°: opposite angles of a cyclic quadrilateral add up to 180°","2","B1 112 (ft 180 − their x). B1 reason."),
 (9,"(a)","5 cm","3","M1 AM = 12. M1 √(13² − 12²). A1 5."), (9,"(b)","The perpendicular from the centre to a chord bisects the chord","1",""),
 (10,"","OA = OB = OC (radii), so triangles OAC and OBC are isosceles. Angle OCA = a, angle OCB = b. In triangle ABC: a + b + (a + b) = 180, so a + b = 90","5",
  "B1 radii equal. B1 OCA = a and OCB = b (base angles of isosceles triangles). M1 2a + 2b = 180. A1 a + b = 90. A1 so angle ACB = 90°, fully reasoned."),
]
check(Q, MS)
