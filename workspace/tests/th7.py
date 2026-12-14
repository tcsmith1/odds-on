import math
from fractions import Fraction as Fr
from testgen import P, Q
from fh import frac, Fr as FD
from geo import tri
from sympy import sqrt, sin, cos, tan, pi, simplify, Rational as Rr, nsimplify
F=lambda p,q:frac(Fr(p,q)); ok=lambda p,q:abs(p-q)<1e-9; d1=lambda v:f"{v:.1f}"; R=math.radians; D=math.degrees
names={"h-similar":("52","Similar shapes"),"h-shapes":("53","Shape properties"),"h-exacttrig":("54","Exact trig values"),"h-congruence":("55","Congruence"),
       "h-sinerule":("56","Sine rule"),"h-cosrule":("57","Cosine rule"),"h-area":("58","½ab sin C")}
full={"h-similar":"Similar shapes: length, area & volume","h-shapes":"Properties of shapes","h-exacttrig":"Exact trig values","h-congruence":"Congruent triangles",
      "h-sinerule":"The sine rule","h-cosrule":"The cosine rule","h-area":"Area of a triangle: ½ab sin C"}
T30=tri([(0,0),(math.sqrt(3),0),(math.sqrt(3),1)],sides={1:"x",2:"8 cm",0:"y"},angles={0:"30°"},right=1,W=200,H=110,label="Right-angled triangle with a 30° angle")
assert 6*10/4==15 and (10/4)**2==6.25 and ok(160*1.5**3,540) and ok(100*1.5**2,225) and ok(1350/1.5**3,400)
assert 180-70==110 and 110/2==55
assert simplify(sin(pi/3)*cos(pi/6)-tan(pi/4)*sin(pi/6)-Rr(1,4))==0 and ok(8*math.sin(R(30)),4) and simplify(8*cos(pi/6)-4*sqrt(3))==0 and simplify(6*sqrt(2)*cos(pi/4)-6)==0
b1=8*math.sin(R(75))/math.sin(R(40)); B2=D(math.asin(12*math.sin(R(38))/9)); pc=15*math.sin(R(50))/math.sin(R(60))
assert d1(b1)=="12.0" and d1(B2)=="55.2" and d1(180-38-B2)=="86.8" and d1(pc)=="13.3"
a1=math.sqrt(49+81-126*math.cos(R(50))); C1=D(math.acos((36+64-121)/96))
A=(12*math.sin(R(60)),12*math.cos(R(60))); Bp=(9*math.sin(R(170)),9*math.cos(R(170))); ab=math.dist(A,Bp); brg=(D(math.atan2(Bp[0]-A[0],Bp[1]-A[1]))+360)%360
assert d1(a1)=="7.0" and d1(C1)=="102.6" and d1(ab)=="17.3" and round(brg)==211
ar=0.5*8*11*math.sin(R(40)); ang=D(math.asin(60/90)); c7=D(math.acos(32/112)); ar2=0.5*7*8*math.sin(R(c7))
assert d1(ar)=="28.3" and d1(ang)=="41.8" and d1(ar2)=="26.8"
qs=[
 Q("h-similar","Good",[P("Two triangles are similar. A side of 4 cm on the small triangle matches a side of 10 cm on the large one. Another side of the small triangle is 6 cm. Work out the matching side on the large triangle.",2,"15 cm","M1 scale factor 2.5",unit="cm"),P("Write down the area scale factor.",1,"6.25")]),
 Q("h-shapes","Good",[P("Which quadrilateral has diagonals that are equal and bisect each other at right angles?",1,"Square"),P("What is the order of rotational symmetry of a regular pentagon?",1,"5"),P("How many planes of symmetry does a cuboid with three different edge lengths have?",1,"3")],calc=False),
 Q("h-exacttrig","Good",[P("Without a calculator, write down the exact values of sin 60°, cos 45° and tan 30°.",3,"√3/2, √2/2 (1/√2), √3/3 (1/√3)","B1 each",ans="")],calc=False),
 Q("h-congruence","Good",[P("Two triangles each have sides of 5 cm and 7 cm with an angle of 40° between them. Which condition shows they are congruent?",1,"SAS"),P("Two right-angled triangles each have a hypotenuse of 10 cm and another side of 6 cm. Which condition shows they are congruent?",1,"RHS"),P("Explain why two triangles with the same three angles are not always congruent.",1,"They are the same shape but can be different sizes (similar)",ans="")],calc=False),
 Q("h-sinerule","Good",[P("In triangle ABC, angle A = 40°, angle B = 75° and a = 8 cm. Use the sine rule to work out b to 1 decimal place.",3,"12.0 cm","M1 b ÷ sin 75° = 8 ÷ sin 40°, M1 rearranges, A1",ans="b =",unit="cm")]),
 Q("h-cosrule","Good",[P("In triangle ABC, b = 7 cm, c = 9 cm and angle A = 50°. Use the cosine rule to work out a to 1 decimal place.",3,"7.0 cm","M1 a² = 7² + 9² − 2 × 7 × 9 × cos 50°, M1 a² = 49.0…, A1",ans="a =",unit="cm")]),
 Q("h-area","Good",[P("A triangle has sides of 8 cm and 11 cm with an angle of 40° between them. Work out its area to 1 decimal place.",3,"28.3 cm²","M1 ½ × 8 × 11 × sin 40°, A1 28.28…, A1",unit="cm²")]),
 Q("h-similar","Great",[P("Two similar solids have heights of 6 cm and 9 cm. The small solid has a volume of 160 cm³. Work out the volume of the large solid.",2,"540 cm³","M1 160 × 1.5³",unit="cm³"),P("The small solid has a surface area of 100 cm². Work out the surface area of the large solid.",2,"225 cm²","M1 100 × 1.5²",unit="cm²")]),
 Q("h-shapes","Great",[P("Is each statement always, sometimes or never true?<br>a) A rhombus is a square. &nbsp; b) A trapezium has a line of symmetry.<br>c) The diagonals of a kite cross at right angles. &nbsp; d) A parallelogram has two lines of symmetry.",4,"a) Sometimes b) Sometimes c) Always d) Sometimes","B1 each",ans="")],calc=False),
 Q("h-exacttrig","Great",[P("Without a calculator, work out x exactly.<br>"+T30,2,"4 cm","M1 8 × sin 30°",ans="x =",unit="cm"),P("Work out y exactly.",2,"4√3 cm","M1 8 × cos 30°",ans="y =",unit="cm")],calc=False),
 Q("h-congruence","Great",[P("ABCD is a parallelogram. Prove that triangles ABC and CDA are congruent.",4,"AB = CD and BC = DA (opposite sides of a parallelogram are equal); AC is common; so congruent (SSS)","B1 AB = CD with reason, B1 BC = DA, B1 AC common, B1 SSS conclusion",line=False)],calc=False),
 Q("h-sinerule","Great",[P("In triangle ABC, a = 9 cm, b = 12 cm and angle A = 38°. Angle B is acute. Work out angle B to 1 decimal place.",3,"55.2°","M1 sin B ÷ 12 = sin 38° ÷ 9, M1 sin⁻¹, A1",ans="B =",unit="°"),P("Work out angle C.",1,"86.8°",unit="°")]),
 Q("h-cosrule","Great",[P("A triangle has sides 6 cm, 8 cm and 11 cm. Work out the size of its largest angle to 1 decimal place.",4,"102.6°","B1 largest angle is opposite 11 cm, M1 cos C = (36 + 64 − 121) ÷ 96, A1 −0.21875, A1 102.6",unit="°")]),
 Q("h-area","Great",[P("A triangle has sides of 9 cm and 10 cm. Its area is 30 cm². The angle between these sides is acute. Work out the angle to 1 decimal place.",4,"41.8°","M1 ½ × 9 × 10 × sin C = 30, M1 sin C = ⅔, M1 sin⁻¹, A1",unit="°")]),
 Q("h-similar","Killer",[P("Two similar bottles have surface areas of 180 cm² and 405 cm². The large bottle holds 1350 cm³. How much does the small bottle hold?",5,"400 cm³","M1 405 ÷ 180 = 2.25, M1 length scale factor 1.5, M1 volume scale factor 3.375, M1 1350 ÷ 3.375, A1",unit="cm³")]),
 Q("h-shapes","Killer",[P("ABCD is a rhombus. Angle ABC = 70°. Work out angle BAC, giving reasons.",2,"55°: AB = BC, so triangle ABC is isosceles; (180 − 70) ÷ 2","B1 55, B1 reason",unit="°"),P("Write down the angle between the diagonals of the rhombus.",1,"90°",unit="°"),P("Work out angle ADB.",1,"35° (BD bisects angle ADC = 70°)",unit="°")],calc=False),
 Q("h-exacttrig","Killer",[P("Show that sin 60° × cos 30° − tan 45° × sin 30° = ¼",2,"√3/2 × √3/2 − 1 × ½ = ¾ − ½ = ¼","M1 correct exact values, A1 shown",line=False),P("A right-angled triangle has an angle of 60°. The side next to this angle (not the hypotenuse) is 5 cm. Work out the hypotenuse exactly.",1,"10 cm",unit="cm"),P("An isosceles right-angled triangle has a hypotenuse of 6√2 cm. Work out the length of each shorter side exactly.",2,"6 cm","M1 6√2 × cos 45° or x² + x² = 72",unit="cm")],calc=False),
 Q("h-congruence","Killer",[P("PQRS is a kite with PQ = PS and QR = SR. Prove that PR bisects angle QPS.",4,"PQ = PS, QR = SR, PR is common: triangles PQR and PSR are congruent (SSS), so angle QPR = angle SPR","B1 two pairs of sides, B1 common side, B1 SSS, B1 conclusion about the angles",line=False)],calc=False),
 Q("h-sinerule","Killer",[P("Ship B is 15 km from port P on a bearing of 040°. Ship C is on a bearing of 110° from P. Angle PCB = 60°. Work out the distance PC to 1 decimal place.",4,"13.3 km","B1 angle BPC = 70°, B1 angle PBC = 50°, M1 PC ÷ sin 50° = 15 ÷ sin 60°, A1",unit="km")]),
 Q("h-cosrule","Killer",[P("Boat A sails 12 km from a harbour on a bearing of 060°. Boat B sails 9 km from the harbour on a bearing of 170°. Work out the distance between the boats to 1 decimal place.",3,"17.3 km","B1 angle 110°, M1 cosine rule, A1",unit="km"),P("Work out the bearing of B from A to the nearest degree.",2,"211°","M1 angle at A ≈ 29.3° (sine rule), A1 240 − 29.3",unit="°")]),
 Q("h-area","Killer",[P("Work out the exact area of an equilateral triangle with sides of 6 cm.",2,"9√3 cm²","M1 ½ × 6 × 6 × sin 60°",unit="cm²"),P("A triangle has sides of 7 cm, 8 cm and 9 cm. Work out its area to 1 decimal place.",2,"26.8 cm²","M1 cosine rule for one angle (e.g. 73.4°), then ½ab sin C",unit="cm²")])]
T=dict(tier="Higher",no=7,grade="Grade 8 and 9 topics",title="Grade 8–9 check: test 2",range="52 to 58",names=names,full=full,qs=qs)
