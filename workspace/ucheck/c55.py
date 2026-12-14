from qh import *
META = {"tier": "Higher", "part": "Part 2", "num": 55, "name": "Congruent triangles", "calc": False}
assert sorted([5, 7, 9]) == sorted([9, 5, 7]) and (13**2 - 5**2) == 12**2 and 180 - 50 - 65 == 65
Q = [
 Q("Good", [2,1], part("a", "Write down the four conditions that prove two triangles are congruent.", 2, ans="", lines=2),
   part("b", "Explain why two triangles with the same three angles are not always congruent.", 1, ans="", lines=1)),
 Q("Good", [2,2], part("a", "Triangle P has sides 5 cm, 7 cm and 9 cm. Triangle Q has sides 9 cm, 5 cm and 7 cm. Are they congruent? Give the condition.", 2, ans="", lines=1),
   part("b", "Triangle R has angles 40°, 60° and 80°. Triangle S also has angles 40°, 60° and 80°. Must they be congruent? Explain.", 2, ans="", lines=1)),
 Q("Good", [2,1], part("a", "Two right-angled triangles each have a hypotenuse of 13 cm. One has a side of 5 cm; the other has a side of 12 cm. Are they congruent? Explain.", 2, ans="", lines=2),
   part("b", "Two triangles each have sides 5 cm and 7 cm and a 30° angle that is <b>not</b> between these sides. Must they be congruent?", 1, ans="", lines=1)),
 Q("Great", [3], whole("ABCD is a square with diagonal BD.<br>Prove that triangles ABD and CBD are congruent.", 3, ans="", lines=6)),
 Q("Great", [3,2], stem("ABC is an isosceles triangle with AB = AC. M is the midpoint of BC."),
   part("a", "Prove that triangles ABM and ACM are congruent.", 3, ans="", lines=3), part("b", "Hence explain why AM is perpendicular to BC.", 2, ans="", lines=2)),
 Q("Great", [2,1], stem("In triangles ABC and DEF: &nbsp; AB = DE = 6 cm, &nbsp; angle B = angle E = 50° &nbsp; and &nbsp; BC = EF = 8 cm."),
   part("a", "Are the triangles congruent? Give the condition.", 2, ans="", lines=1), part("b", "Angle F = 65°. Write down the size of angle C.", 1, sp=0)),
 Q("Killer", [4,1], stem("PQRS is a parallelogram. Its diagonals PR and QS cross at X."), part("a", "Prove that triangles PXQ and RXS are congruent.", 4, ans="", lines=6),
   part("b", "Hence explain why the diagonals of a parallelogram cut each other in half.", 1, ans="", lines=1)),
 Q("Killer", [4,1], stem("AB and CD are straight lines that cross at M. M is the midpoint of AB and of CD."), img("n55_cross", 150),
   part("a", "Prove that AC = BD.", 4, ans="", lines=6), part("b", "Hence explain why AC is parallel to BD.", 1, ans="", lines=1)),
 Q("Killer", [4], stem("ABCD is a kite with AB = AD and CB = CD."), whole("Prove that the diagonal AC bisects angle BAD.", 4, ans="", lines=6)),
 Q("Killer", [5], stem("ABC is an equilateral triangle. D, E and F are points on AB, BC and CA such that AD = BE = CF."), img("n55_equi", 170),
   whole("Prove that triangle DEF is equilateral.", 5, ans="", lines=7)),
]
MS = [
 (1,"(a)","SSS, SAS, ASA (or AAS), RHS","2","B2 all four. B1 two or three."), (1,"(b)","They can be the same shape but different sizes (similar, not congruent)","1",""),
 (2,"(a)","Yes, SSS","2","B1 yes. B1 SSS."), (2,"(b)","No: same angles only shows they are similar","2","B1 no. B1 reason."),
 (3,"(a)","Yes, RHS: the other side of the first is 12 cm","2","M1 √(13² − 5²) = 12. A1 yes with RHS."), (3,"(b)","No (two triangles are possible)","1",""),
 (4,"","SSS","3","B1 AB = CB and AD = CD (sides of a square). B1 BD is common. B1 congruent by SSS."),
 (5,"(a)","SSS","3","B1 AB = AC (given). B1 BM = CM (midpoint) and AM common. B1 SSS."),
 (5,"(b)","Angles AMB and AMC are equal and add to 180°, so each is 90°","2","M1 corresponding angles equal. A1 sum 180° so 90°."),
 (6,"(a)","Yes, SAS","2","B1 yes. B1 SAS (angle between the two sides)."), (6,"(b)","65°","1",""),
 (7,"(a)","ASA","4","B1 PQ = RS (opposite sides of a parallelogram). B1 angle QPX = angle SRX (alternate angles, PQ ∥ SR). B1 angle PQX = angle RSX (alternate angles). B1 congruent by ASA."), (7,"(b)","PX = RX and QX = SX (corresponding sides), so X is the midpoint of both","1",""),
 (8,"(a)","Proof","4","B1 AM = MB. B1 CM = MD. B1 angle AMC = angle BMD (vertically opposite). B1 SAS, so AC = BD (corresponding sides)."),
 (8,"(b)","Angle CAM = angle DBM (from congruence): equal alternate angles","1",""),
 (9,"","Proof","4","B1 AB = AD and CB = CD (given). B1 AC common. B1 congruent by SSS. B1 so angle BAC = angle DAC: AC bisects angle BAD."),
 (10,"","Proof","5","B1 AF = BD = CE (side − equal part). B1 angles A, B, C are 60°. M1 triangles ADF, BED, CFE congruent by SAS. A1 DF = ED = FE (corresponding sides). A1 so DEF is equilateral."),
]
check(Q, MS)
