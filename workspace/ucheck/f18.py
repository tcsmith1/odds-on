from qh import *
import ufigs; ufigs.all18f()
META = {"tier": "Foundation", "num": 18, "name": "Angles", "calc": False}
assert 180-47 == 133 and 360-120-100 == 140 and 180-65-48 == 67 and (180-40)/2 == 70
assert 62 == 62 and 180-62 == 118 and 360-85-110-95 == 70 and 360/6 == 60 and 180-60 == 120
assert 58+64 == 122 and 2*40+40+40+20 == 180 and 180-2*52 == 76
assert 360/20 == 18 and 360/24 == 15 and (8-2)*180 == 1080
Q = [
 Q("Good", [1,1], stem("The diagrams are not drawn accurately."), img("f18_line", 105), part("a", "Work out the size of angle x.", 1, ans="x =", sp=0), img("f18_point", 120), part("b", "Work out the size of angle x.", 1, ans="x =", sp=0)),
 Q("Good", [2,1], stem("The diagram is not drawn accurately."), img("f18_tri", 140), part("a", "Work out the size of angle x. Give a reason for your answer.", 2, ans="x =", sp=0), '<div class="lines"><div></div></div>',
   part("b", "Explain why a triangle cannot have two obtuse angles.", 1, ans="", lines=1)),
 Q("Good", [1,1,1,1], stem("Write down the name of each type of angle: acute, right, obtuse or reflex."), part("a", "125°", 1, sp=0), part("b", "35°", 1, sp=0), part("c", "250°", 1, sp=0), part("d", "90°", 1, sp=0)),
 Q("Great", [4], stem("The triangle is isosceles. It is not drawn accurately."), img("f18_iso", 150), whole("Work out the size of angle x. Give reasons for your answer.", 4, ans="x =", sp=0), '<div class="lines"><div></div><div></div></div>'),
 Q("Great", [2,2], stem("The diagram shows two parallel lines crossed by a straight line. It is not drawn accurately."), img("f18_par", 140),
   part("a", "Write down the size of angle x. Give a reason for your answer.", 2, ans="x =", sp=0), '<div class="lines"><div></div></div>',
   part("b", "Work out the size of angle y. Give a reason for your answer.", 2, ans="y =", sp=0), '<div class="lines"><div></div></div>'),
 Q("Great", [2,1], stem("The quadrilateral is not drawn accurately."), img("f18_quad", 135), part("a", "Work out the size of angle x.", 2, ans="x ="), part("b", "What type of angle is x?", 1, sp=0)),
 Q("Killer", [1,2,2,2], part("a", "Work out the size of the exterior angle of a regular hexagon.", 1, sp=0), part("b", "Work out the size of the interior angle of a regular hexagon.", 2),
   part("c", "The exterior angle of a regular polygon is 24°. How many sides does the polygon have?", 2), part("d", "Work out the sum of the interior angles of an octagon.", 2, ans="Answer ________ °")),
 Q("Killer", [4], stem("The diagram is not drawn accurately."), img("f18_ext", 140), whole("Work out the size of angle x. Give reasons for your answer.", 4, ans="x =", sp=0), '<div class="lines"><div></div><div></div></div>'),
 Q("Killer", [3,1,1], stem("The angles of a triangle are 2x°, x° and (x + 20)°."), part("a", "Work out the value of x.", 3, ans="x =", sp=1), part("b", "Work out the size of the largest angle.", 1, ans="Answer ________ °", sp=0), part("c", "Is the triangle isosceles? Give a reason.", 1, ans="", lines=1)),
 Q("Killer", [4], stem("The triangle is isosceles. The top line is parallel to the base. Not drawn accurately."), img("f18_isopar", 140),
   whole("Work out the size of angle x. Give reasons for your answer.", 4, ans="x =", sp=0), '<div class="lines"><div></div><div></div></div>',
),
]
MS = [
 (1,"(a)","133°","1",""), (1,"(b)","140°","1",""),
 (2,"(a)","67°: angles in a triangle add up to 180°","2","B1 67. B1 reason."), (2,"(b)","Two obtuse angles would add up to more than 180°","1",""),
 (3,"(a)","obtuse","1",""), (3,"(b)","acute","1",""), (3,"(c)","reflex","1",""), (3,"(d)","right","1",""),
 (4,"","70°","4","M1 180 − 40 = 140. M1 140 ÷ 2. A1 70. B1 both reasons: base angles of an isosceles triangle are equal; angles in a triangle add up to 180°."),
 (5,"(a)","62°: alternate angles are equal","2","B1 62. B1 reason."), (5,"(b)","118°: angles on a straight line add up to 180° (or co-interior angles add up to 180°)","2","B1 118. B1 reason."),
 (6,"(a)","70°","2","M1 360 − (85 + 110 + 95). A1 cao."), (6,"(b)","acute","1",""),
 (7,"(a)","60°","1",""), (7,"(b)","120°","2","M1 180 − 60. A1 cao."), (7,"(c)","15","2","M1 360 ÷ 24. A1 cao."), (7,"(d)","1080°","2","M1 (8 − 2) × 180. A1 cao."),
 (8,"","122°","4","M1 the third angle is 180 − 58 − 64 = 58, then 180 − 58; or M1 58 + 64. A1 122. B1 reason (exterior angle of a triangle, or angles in a triangle and on a straight line). B1 reasons complete."),
 (9,"(a)","40","3","M1 2x + x + x + 20 = 180. M1 4x = 160. A1 cao."), (9,"(b)","80°","1","2 × 40 (x + 20 = 60)."), (9,"(c)","No: the angles are 80°, 40° and 60°, which are all different","1",""),
 (10,"","76°","4","B1 base angle = 52°: alternate angles. B1 both base angles 52°: isosceles triangle. M1 180 − 2 × 52. A1 76 with 'angles in a triangle'."),
]
check(Q, MS)
