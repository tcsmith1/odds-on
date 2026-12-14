import math
from helpers import f as Fr, R
from geo import tri, tri_aas, tri_sa, tri_sss, orient
sd=lambda d:math.sin(math.radians(d)); cd=lambda d:math.cos(math.radians(d)); td=lambda d:math.tan(math.radians(d))
asd=lambda v:math.degrees(math.asin(v)); acd=lambda v:math.degrees(math.acos(v)); atd=lambda v:math.degrees(math.atan(v))
def r1(x): return f"{x:.1f}"
def rot(P,deg,flip=False):
    c,s=cd(deg),sd(deg); return [((-x if flip else x)*c-y*s,(-x if flip else x)*s+y*c) for x,y in P]
CHECK=[]
S={}
# ---------- Pythagoras
def rt(a,b): return [(0,0),(a,0),(0,b)]   # right angle at 0; side0 = a (base), side1 = hyp, side2 = b
PG=[ (8,6,{0:"8 cm",1:"x",2:"6 cm"},10,0), (12,5,{0:"12 cm",1:"x",2:"5 cm"},13,90), (15,8,{0:"x",1:"17 cm",2:"8 cm"},15,200),
     (7,9,{0:"7 cm",1:"x",2:"9 cm"},math.hypot(7,9),300), (12,9,{0:"x",1:"15 cm",2:"9 cm"},12,30), (6,4.5,{0:"6 m",1:"x",2:"4.5 m"},7.5,160),
     (11,math.sqrt(279),{0:"11 cm",1:"20 cm",2:"x"},math.sqrt(279),250), (7,2.4,{0:"7 m",1:"x",2:"2.4 m"},7.4,110)]
GD=[]; GDA=[]
for a,b,lab,ans,ang in PG:
    GD.append(tri(rot(rt(a,b),ang),sides=lab,right=0,W=150,H=98,pad=22,label="Right-angled triangle")); GDA.append((r1(ans) if abs(ans-round(ans))>1e-9 else str(round(ans)))+(" m" if "m" in lab.get(0,"")+lab.get(2,"") and "cm" not in lab.get(0,"")+lab.get(2,"")+lab.get(1,"") else " cm"))
S["h-pythag"]=dict(title="Pythagoras' theorem",cols=(4,3,3),fs=13,acols=(4,3,3),grow=(1.5,1.2,1.3),codes=("U385","U828","U541 U828"),
 ins=("Q1–8: find x. Give answers to 1 decimal place where needed.","Problems in 2D. Draw a diagram.","3D, algebra and proof."),
 G=GD+["Is a triangle with sides 9, 12 and 15 cm right-angled?","Is a triangle with sides 6, 7 and 9 cm right-angled?","A 5 m ladder reaches 4.8 m up a wall. How far is its foot from the wall?","Find the diagonal of an 8 cm by 15 cm rectangle."],
 GA=GDA+["Yes: 81 + 144 = 225","No: 36 + 49 = 85 ≠ 81","1.4 m","17 cm"],
 R=["Find the distance between (1, 2) and (7, 10).","Find the distance between (−2, 5) and (4, −3).","An isosceles triangle has sides 13, 13 and 10 cm. Find its area.",
    "A square has a diagonal of 10 cm. Find its side length.","A boat sails 9 km north, then 12 km west. How far is it from the start?","A rectangle has a diagonal of 26 cm and one side of 10 cm. Find its perimeter.",
    "Find the height of an equilateral triangle with sides of 8 cm.","A ramp rises 1.2 m over a horizontal distance of 5 m. Find the length of the ramp.","Angle ABC = angle ACD = 90°, AB = 12, BC = 5 and CD = 9.6 cm. Find AD.",
    "An isosceles trapezium has parallel sides of 10 cm and 16 cm and slanted sides of 5 cm. Find its height.","AB is a diameter of 10 cm. C is on the circle and AC = 6 cm. Find BC.","A 13 m rope runs from the top of a 5 m pole to the ground. How far from the pole is its end?"],
 RA=["10","10","60 cm² (height 12 cm)","7.1 cm","15 km","68 cm (other side 24 cm)","6.9 cm","5.1 m","16.2 cm (AC = 13 cm)","4 cm","8 cm (angle in a semicircle is 90°)","12 m"],
 K=["Find the space diagonal of a 3 cm × 4 cm × 12 cm cuboid.","Find the space diagonal of a cube with edges of 5 cm.","A square-based pyramid has base edges of 8 cm and slant edges of 9 cm. Find its vertical height.",
    "What is the longest pencil that fits in a 10 cm × 6 cm × 4 cm box?","Prove that a triangle with sides n² − 1, 2n and n² + 1 is right-angled.","A right-angled triangle has sides x, x + 7 and x + 8. Find x.",
    "The distance between (a, 1) and (5, 4) is 5. Find the two possible values of a.","A rectangle has sides 2x and x + 1 cm. Its diagonal is 13 cm. Find x.","A cone has radius 5 cm and slant height 13 cm. Find its vertical height.",
    "A 2.5 m ladder has its foot 0.7 m from a wall. The top slides down 0.4 m. How far does the foot move?","Show that the triangle A(1, 1), B(4, 5), C(8, 2) is right-angled and isosceles.","A cuboid is 6 cm × 8 cm × h cm. Its space diagonal is 15 cm. Find h."],
 KA=["13 cm","8.7 cm (√75)","7 cm (half-diagonal √32)","12.3 cm (√152)","(n² − 1)² + (2n)² = n⁴ + 2n² + 1 = (n² + 1)²","x = 5 (x² − 2x − 15 = 0)","a = 1 or a = 9","x = 5.6 (5x² + 2x − 168 = 0)","12 cm","0.8 m (from 0.7 m to 1.5 m)","AB = BC = 5 and AB² + BC² = 50 = AC²","h = 11.2 cm (√125)"])
CHECK+=[("pyth R9",math.hypot(13,9.6),16.2),("pyth R8",math.hypot(1.2,5),5.1),("pyth K12",math.sqrt(225-100),11.2),("pyth K4",math.sqrt(152),12.3),("pyth R7",math.sqrt(48),6.9),("pyth G7",math.sqrt(279),16.7)]
# ---------- SOHCAHTOA: right angle at index 0; angle marked at index 1 (end of base)
def rtA(base,ang,labs,rot_=0,mark="{}°"):
    P=[(0,0),(base,0),(0,base*td(ang))]
    return tri(rot(P,rot_),sides=labs,angles={1:mark.format(ang)},right=0,W=150,H=98,pad=22,label="Right-angled triangle with an angle marked")
# side0 = adjacent (base), side1 = hypotenuse, side2 = opposite
SG=[(10*cd(30),30,{1:"10 cm",2:"x"},5),(8,40,{0:"8 cm",2:"x"},8*td(40)),(12*cd(55),55,{1:"12 cm",0:"x"},12*cd(55)),(6/td(35),35,{2:"6 cm",1:"x"},6/sd(35)),
    (9,62,{0:"9 cm",1:"x"},9/cd(62)),(15/td(48),48,{2:"15 cm",0:"x"},15/td(48))]
D=[]; DA=[]
for i,(b,ang,lab,ans) in enumerate(SG):
    D.append(rtA(b,ang,lab,[0,180,90,270,20,200][i])); DA.append(r1(ans)+" cm")
# angle finding diagrams
D.append(tri(rot([(0,0),(7,0),(0,5)],340),sides={0:"7 cm",2:"5 cm"},angles={1:"θ"},right=0,W=150,H=98,pad=22,label="Find the angle")); DA.append(r1(atd(5/7))+"°")
P=[(0,0),(math.sqrt(14**2-81),0),(0,9)]
D.append(tri(rot(P,150),sides={1:"14 cm",2:"9 cm"},angles={1:"θ"},right=0,W=150,H=98,pad=22,label="Find the angle")); DA.append(r1(asd(9/14))+"°")
S["h-trig"]=dict(title="Trigonometry: SOH CAH TOA",cols=(4,3,2),fs=12.5,acols=(4,3,2),grow=(1.5,1.2,1.4),codes=("U605 U283 U545","U967 U283 U545","U170 U967"),
 ins=("Q1–6: find x. Q7–8: find θ. Give answers to 1 decimal place.","Elevation, depression and problems. Draw a diagram.","Two triangles, 3D and problem solving."),
 G=D+["Adjacent 11 cm, hypotenuse 15 cm. Find the angle.","sin θ = 0.6. Find θ.","tan θ = 1.5. Find θ.","Work out 20 × cos 35°."],
 GA=DA+["42.8°","36.9°","56.3°","16.4"],
 R=["A 6 m ladder makes 70° with the ground. How high up the wall does it reach?","From 50 m away, the angle of elevation of a tower's top is 32°. Find its height.",
    "From an 80 m cliff, the angle of depression of a boat is 25°. How far out is the boat?","A 4 m ramp rises 0.5 m. Find its angle with the ground.",
    "Isosceles triangle: equal sides 10 cm, base 12 cm. Find a base angle.","A kite flies on a 30 m string at 52° to the ground. How high is it?",
    "A 9 cm by 5 cm rectangle: find the angle between a diagonal and the longer side.","A plane climbs at 12° for 2.5 km. How much height does it gain?",
    "In triangle ABC, angle B = 90°, AB = 7 cm and angle A = 38°. Find BC.","Find the angle between the x-axis and the line from (0, 0) to (6, 4).",
    "Isosceles triangle: equal sides 15 cm, top angle 40°. Find its base.","A boat is 200 m from a 45 m lighthouse. Find the angle of elevation of the top."],
 RA=["5.6 m","31.2 m","171.6 m","7.2°","53.1°","23.6 m","29.1°","520 m (519.8 m)","5.5 cm","33.7°","10.3 cm","12.7°"],
 K=["The angle of elevation of a building's top is 20°; 30 m closer it is 35°. Find its height.","A cuboid is 8 cm × 6 cm × 5 cm. Find the angle between a space diagonal and the base.",
    "A square-based pyramid has base edges of 10 cm and vertical height 12 cm. Find the angle between a slant edge and the base.","Trapezium ABCD: AB ∥ DC, angle D = 90°, AD = 6 cm, DC = 10 cm, AB = 14 cm. Find angle ABC.",
    "Show that an equilateral triangle with 2 cm sides has area √3 cm².","Angle ABC = 90°, AB = 10 cm, angle BAC = 30°. Angle ACD = 90° and angle CAD = 40°. Find AD.",
    "Find the distance between opposite sides of a regular hexagon with sides of 6 cm.","From a 120 m cliff, the angles of depression of two boats in line are 30° and 20°. How far apart are the boats?",
    "A 3 m ladder must make 70° to 75° with the ground. Find the range of distances for its foot.","A ramp must rise 0.8 m at no more than 5°. Find its shortest horizontal length."],
 KA=["22.7 m","26.6°","59.5°","56.3°","Height √3 cm, so area ½ × 2 × √3 = √3","15.1 cm (AC = 11.5 cm)","10.4 cm (6√3)","121.8 m","0.78 m to 1.03 m","9.1 m"])
d=30*td(20)/(td(35)-td(20)); CHECK+=[("trig K1",d*td(35),22.7),("trig K6",10/cd(30)/cd(40),15.1),("trig K8",120/td(20)-120/td(30),121.8),("trig K3",atd(12/math.sqrt(50)),59.5),
 ("trig R1",6*sd(70),5.6),("trig R2",50*td(32),31.2),("trig R3",80/td(25),171.6),("trig R4",asd(0.5/4),7.2),("trig R5",acd(0.6),53.1),("trig R6",30*sd(52),23.6),("trig R7",atd(5/9),29.1),("trig R9",7*td(38),5.5),("trig R10",atd(4/6),33.7),("trig R11",30*sd(20),10.3),("trig R12",atd(45/200),12.7),("trig K9a",3*cd(75),0.78),("trig K9b",3*cd(70),1.03),("trig K10",0.8/td(5),9.1),("trig G9",acd(11/15),42.8),("trig G10",asd(0.6),36.9),("trig G11",atd(1.5),56.3),("trig G12",20*cd(35),16.4)]
# ---------- Sine rule: tri_aas(A,B,c) -> [A,B,C]; side0=AB(c) side1=BC(a) side2=CA(b)
SR=[(40,65,9),(72,38,15),(55,80,11),(33,58,6.5),(48,50,20),(100,35,14),(35,105,5),(62,44,12.4)]
D=[];DA=[]
for i,(A,B,a) in enumerate(SR):
    C=180-A-B; c=a*sd(C)/sd(A); b=a*sd(B)/sd(A)
    P=tri_aas(A,B,c); D.append(tri(orient(P,i%2==1,i in (4,7)),sides={1:f"{a} cm",2:"x"},angles={0:f"{A}°",1:f"{B}°"},W=170,H=100,pad=22,label="Triangle for the sine rule")); DA.append(r1(b)+" cm")
ANG=[(12,9,70),(15,11,58),(8.5,7,95),(20,13,47)]
D2=[];D2A=[]
for i,(a,b,A) in enumerate(ANG):
    B=asd(b*sd(A)/a); C=180-A-B; c=a*sd(C)/sd(A); P=tri_aas(A,B,c)
    D2.append(tri(orient(P,i%2==1),sides={1:f"{a} cm",2:f"{b} cm"},angles={0:f"{A}°",1:"θ"},W=170,H=100,pad=22,label="Find the angle with the sine rule")); D2A.append(r1(B)+"°")
S["h-sinerule"]=dict(title="The sine rule",cols=(4,4,2),fs=13,acols=(4,4,2),grow=(1.5,1.6,1.3),codes=("U952","U952","U952 U164"),
 split={"R":4},cols2={"R":2},prew=0,
 ins=("Q1–8: find x. Give answers to 1 decimal place.","Q13–16: find θ. Then find the side or angle asked for.","Problem solving. Q25, Q33 need bearings; Q34 needs the area rule ½ab sin C."),
 G=D+["Angle P = 50°, angle Q = 60°, QR = 8 cm. Find PR.","Angle A = 35°, angle B = 75°, BC = 10 cm. Find AC.","Write down the sine rule for triangle ABC.","Angle X = 42°, angle Y = 71°, YZ = 6 cm. Find XZ."],
 GA=DA+["9.0 cm","16.8 cm",Fr("a","sin A")+" = "+Fr("b","sin B")+" = "+Fr("c","sin C"),"8.5 cm"],
 R=D2+["Angle A = 40°, angle C = 75°, AB = 9 cm. Find BC.","Angle P = 28°, angle R = 100°, PR = 15 cm. Find QR.","A triangle has angles of 45° and 65°. Its longest side is 18 cm. Find its shortest side.",
       "AB = 8 cm, BC = 10 cm, angle BAC = 40°. Find angle ACB.","Angle B = 120°, AC = 21 cm, AB = 12 cm. Find angle C.","a = 7 cm, b = 5 cm and A = 80°. Find angles B and C.",
       "A triangle has angles 30°, 30° and 120°. Its longest side is 10 cm. Find the other two sides.","Show that no triangle has A = 40°, a = 5 cm and b = 9 cm."],
 RA=D2A+["6.0 cm","8.9 cm (angle Q = 52°)","13.5 cm","30.9°","29.7°","B = 44.7°, C = 55.3°","5.8 cm each","sin B = 1.16 > 1, which is impossible"],
 K=["B is 12 km due east of A. Ship S is on a bearing of 040° from A and 310° from B. Find AS.","From two points 20 m apart in line with a tree, the angles of elevation of its top are 30° and 45°. Find its height.",
    "AB = 10 cm, BC = 7 cm and angle A = 35°. Find the two possible sizes of angle C.","In triangle ABC, angle A = 2x, angle B = x and BC = 1.6 × AC. Find x.",
    "A parallelogram's diagonal is 15 cm. It makes angles of 35° and 25° with the sides. Find the side lengths.","Angle A = 50°, angle B = 60° and AB = 10 cm. Find the perimeter.",
    "Two people 30 m apart hold a kite's strings, on either side. The strings make 55° and 70° with the ground. Find the longer string.","A triangle's angles are in the ratio 2 : 3 : 4. Its shortest side is 6 cm. Find its longest side.",
    "A plane flies 200 km from P on 070° to Q, then on 160° to R, due east of P. Find QR.","AB = 9 cm, angle B = 105°, angle C = 40°. Find the area of the triangle."],
 KA=["7.7 km (angle S = 90°)","27.3 m","55.0° or 125.0°","x = 36.9° (cos x = 0.8)","7.3 cm and 9.9 cm","27.4 cm","34.4 m","9.2 cm (angles 40°, 60°, 80°)","72.8 km","34.9 cm²"])
CHECK+=[("sine G9",8*sd(60)/sd(50),9.0),("sine G10",10*sd(75)/sd(35),16.8),("sine G12",6*sd(71)/sd(42),8.5),("sine R5",9*sd(40)/sd(75),6.0),("sine R6",15*sd(28)/sd(52),8.9),("sine R7",18*sd(45)/sd(70),13.5),
 ("sine R8",asd(8*sd(40)/10),30.9),("sine R9",asd(12*sd(120)/21),29.7),("sine R10",asd(5*sd(80)/7),44.7),("sine R11",10*sd(30)/sd(120),5.8),("sine K1",12*sd(40),7.7),("sine K2",20/(1/td(30)-1),27.3),
 ("sine K3",asd(10*sd(35)/7),55.0),("sine K4",acd(0.8),36.9),("sine K5a",15*sd(25)/sd(120),7.3),("sine K5b",15*sd(35)/sd(120),9.9),("sine K6",10+10*sd(50)/sd(70)+10*sd(60)/sd(70),27.4),("sine K7",30*sd(70)/sd(55),34.4),("sine K8",6*sd(80)/sd(40),9.2),
 ("sine K9",200*cd(70)/cd(20),72.8),("sine K10",0.5*9*(9*sd(35)/sd(40))*sd(105),34.9)]
# ---------- Cosine rule: tri_sa(a,b,C) -> [A,B,C]: side1 = BC? points [A=(b,0),B,C=(0,0)] side0=AB(c) side1=BC(a) side2=CA(b)
CR=[(7,9,50),(12,8,35),(5.5,10,72),(15,11,110),(6,6,40),(20,13,64),(9,4.5,125),(14,17,28)]
D=[];DA=[]
for i,(a,b,C) in enumerate(CR):
    c=math.sqrt(a*a+b*b-2*a*b*cd(C)); P=tri_sa(a,b,C)
    D.append(tri(orient(P,i%2==1,i in (2,6)),sides={1:f"{a} cm",2:f"{b} cm",0:"x"},angles={2:f"{C}°"},W=170,H=100,pad=22,label="Triangle for the cosine rule")); DA.append(r1(c)+" cm")
SSS=[(7,8,9),(5,6,10),(12,13,15),(4,7.5,9)]   # find angle opposite first? we mark angle opposite the 'target'
D2=[];D2A=[]
for i,(p,q,r) in enumerate(SSS):
    tgt={0:9,1:10,2:12,3:7.5}[i]
    a,b,c=[(9,7,8),(10,5,6),(12,13,15),(7.5,4,9)][i]  # a opposite A
    P=tri_sss(a,b,c); A=acd((b*b+c*c-a*a)/(2*b*c))
    D2.append(tri(orient(P,i%2==0),sides={0:f"{c} cm",1:f"{a} cm",2:f"{b} cm"},angles={0:"θ"},W=170,H=100,pad=22,label="Find the angle with the cosine rule")); D2A.append(r1(A)+"°")
S["h-cosrule"]=dict(title="The cosine rule",cols=(4,4,2),fs=13,acols=(4,4,2),grow=(1.5,1.6,1.3),codes=("U591","U591","U591 U952"),
 split={"R":4},cols2={"R":2},prew=0,
 ins=("Q1–8: find x. Give answers to 1 decimal place.","Q13–16: find θ. Then find each side or angle asked for.","Problem solving. Q25, Q30 need bearings; Q28, Q31 need solving quadratics."),
 G=D+["PQ = 8 cm, PR = 11 cm, angle P = 60°. Find QR.","AB = 5 cm, AC = 12 cm, angle A = 90°. Use the cosine rule to find BC. What do you notice?","Write the cosine rule for finding side a.","XY = 3.2 cm, XZ = 4.5 cm, angle X = 115°. Find YZ."],
 GA=DA+["9.8 cm","13 cm: cos 90° = 0, so it becomes Pythagoras","a² = b² + c² − 2bc cos A","6.5 cm"],
 R=D2+["A triangle has sides of 6, 8 and 11 cm. Find its largest angle.","A triangle has sides of 9, 9 and 14 cm. Find the angle between the equal sides.","Use the cosine rule to show a 7, 24, 25 triangle is right-angled.",
       "AB = 10 cm, BC = 7 cm, CA = 6 cm. Find angle ABC.","PQ = 12 cm, QR = 9 cm, angle Q = 48°. Find PR, then angle P.","Two sides of 5 cm and 8 cm meet at 60°. Find the perimeter.",
       "A triangle has sides 2x, 3x and 4x. Find its smallest angle.","Use the cosine rule to show every angle of an equilateral triangle is 60°."],
 RA=D2A+["102.6°","102.1°","cos θ = (49 + 576 − 625) ÷ 336 = 0, so θ = 90°","36.2°","PR = 9.0 cm, angle P = 48.2°","20 cm (third side 7 cm)","29.0°","cos θ = (s² + s² − s²) ÷ 2s² = ½"],
 K=["A ship sails 8 km on 050°, then 12 km on 170°. How far is it from the start?","A parallelogram has sides of 7 cm and 10 cm and an angle of 65°. Find both diagonals.",
    "ABCD: AB = 6 cm, BC = 8 cm, angle ABC = 90°, CD = 7 cm, DA = 5 cm. Find angle ADC.","A triangle has sides x, x + 1 and x + 2. Its largest angle is 120°. Find x.",
    "A clock's hands are 6 cm and 9 cm long. How far apart are their tips at 4 o'clock?","Planes leave an airport on 030° at 400 km/h and on 110° at 500 km/h. How far apart are they after 1.5 hours?",
    "A triangle has sides 5 cm, x cm and 7 cm. The angle opposite the 7 cm side is 60°. Find x.","Find the acute angle between the diagonals of a 6 cm by 8 cm rectangle.",
    "Rearrange a² = b² + c² − 2bc cos A to make cos A the subject.","A triangle has sides of 15, 9 and 11 km. Find its largest angle."],
 KA=["10.6 km (angle 60° at the turn)","9.5 cm and 14.4 cm","111.8° (AC = 10 cm)","x = 1.5 (2x² − x − 3 = 0)","13.1 cm","875 km","x = 8 (x² − 5x − 24 = 0)","73.7°","cos A = "+Fr("b² + c² − a²","2bc"),"96.7°"])
CHECK+=[("cos G9",math.sqrt(64+121-176*cd(60)),9.8),("cos G12",math.sqrt(3.2**2+4.5**2-2*3.2*4.5*cd(115)),6.5),("cos R5",acd((36+64-121)/96),102.6),("cos R6",acd((81+81-196)/162),102.1),("cos R8",acd((100+49-36)/140),36.2),
 ("cos R9",math.sqrt(144+81-216*cd(48)),9.0),("cos R9b",asd(9*sd(48)/math.sqrt(144+81-216*cd(48))),48.2),("cos R11",acd(21/24),29.0),("cos K1",math.sqrt(64+144-192*cd(60)),10.6),("cos K2a",math.sqrt(149-140*cd(65)),9.5),("cos K2b",math.sqrt(149+140*cd(65)),14.4),
 ("cos K3",acd((49+25-100)/70),111.8),("cos K5",math.sqrt(36+81-108*cd(120)),13.1),("cos K6",math.sqrt(600**2+750**2-2*600*750*cd(80)),875),("cos K8",acd((25+25-36)/50),73.7),("cos K10",acd((81+121-225)/198),96.7)]
# ---------- Area 1/2 ab sin C
AR=[(8,11,40),(6,9,75),(12,12,30),(5.5,7,120),(15,9,58),(4,13,100),(10,6.5,22),(9.2,14,135)]
D=[];DA=[]
for i,(a,b,C) in enumerate(AR):
    P=tri_sa(a,b,C); D.append(tri(orient(P,i%2==0,i in (3,5)),sides={1:f"{a} cm",2:f"{b} cm"},angles={2:f"{C}°"},W=170,H=100,pad=22,label="Triangle for the area rule")); DA.append(r1(0.5*a*b*sd(C))+" cm²")
S["h-area"]=dict(title="Area of a triangle: ½ab sin C",cols=(4,3,2),fs=13,acols=(4,3,2),grow=(1.5,1.2,1.3),codes=("U592","U592","U592 U591 U952"),
 ins=("Q1–8: find the area. Give answers to 1 decimal place.","Working backwards, and shapes made of triangles.","Combine with the sine and cosine rules (prerequisites). Q25 needs sector area."),
 G=D+["Two sides of 5 cm and 8 cm meet at 30°. Find the area.","Find the area of an equilateral triangle with sides of 6 cm.","Show that ½ab sin C gives ½ × base × height when C = 90°.","Two sides of 20 cm and 15 cm meet at 150°. Find the area."],
 GA=DA+["10 cm²","15.6 cm² (9√3)","sin 90° = 1, so it becomes ½ab","75 cm²"],
 R=["Sides of 8 cm and 10 cm, area 30 cm². Find the acute angle between them.","Area 50 cm², angle 40°, one side 12 cm. Find the other side.","Area 24 cm², angle 30°, sides x and 2x. Find x.",
    "A parallelogram has sides of 9 cm and 14 cm and an angle of 70°. Find its area.","Find the area of a regular hexagon with sides of 8 cm.","A rhombus has sides of 10 cm and an angle of 55°. Find its area.",
    "Sides of 6 cm and 12 cm, area 18 cm². Find both possible angles between them.","An isosceles triangle has equal sides of 9 cm and a top angle of 48°. Find its area.","Find the area of a triangle with sides of 7, 8 and 9 cm.",
    "Find the area of a regular pentagon with sides of 6 cm.","A diagonal splits a quadrilateral into triangles (6 cm, 8 cm, 50°) and (7 cm, 9 cm, 110°). Find the total area.","Two sides of 6 cm and 10 cm meet at 60°. Give the area in the form a√3."],
 RA=["48.6°","13.0 cm","6.9 cm (√48)","118.4 cm²","166.3 cm²","81.9 cm²","30° or 150°","30.1 cm²","26.8 cm²","61.9 cm²","48.0 cm²","15√3 cm²"],
 K=["A sector has radius 10 cm and angle 70°. Find the area of the segment.","Angles A = 50° and B = 60°, AB = 10 cm. Find the area of the triangle.","Find the area of a triangle with sides of 5, 6 and 9 cm.",
    "Triangle ABC has area 20√3 cm², AB = 8 cm and angle A = 60°. Find AC and BC.","Show that triangles with sides 6 cm and 8 cm at 40°, and at 140°, have equal areas.","Find the area of a regular octagon drawn inside a circle of radius 5 cm.",
    "Two sides are 7 cm and 10 cm. Find the largest possible area, and the angle that gives it.","A triangle has area 40 cm² and two sides with product ab = 100. Find both possible angles C.",
    "Two sides are x and x + 4 cm, meeting at 30°. The area is 15 cm². Find x.","A field has sides of 120 m and 85 m meeting at 72°. 1 kg of seed covers 40 m², and seed comes in 5 kg bags. How many bags are needed?"],
 KA=["14.1 cm²","35.3 cm²","14.1 cm²","AC = 10 cm, BC = 9.2 cm","sin 40° = sin 140°, so both are ½ × 6 × 8 × 0.643 = 15.4 cm²","70.7 cm²","35 cm², at 90°","53.1° or 126.9°","x = 6 (x² + 4x − 60 = 0)","25 bags (4850 m², 121.3 kg)"])
cB=acd((25+36-81)/60)
CHECK+=[("area R1",asd(0.75),48.6),("area R2",100/(12*sd(40)),13.0),("area R5",6*0.5*64*sd(60),166.3),("area R6",100*sd(55),81.9),("area R8",0.5*81*sd(48),30.1),("area R9",0.5*7*8*sd(acd((49+64-81)/112)),26.8),
 ("area R10",5*0.5*(6/(2*sd(36)))**2*sd(72),61.9),("area R11",0.5*48*sd(50)+0.5*63*sd(110),48.0),("area K1",math.pi*100*70/360-0.5*100*sd(70),14.1),("area K2",0.5*10*(10*sd(50)/sd(70))*sd(60),35.3),
 ("area K3",0.5*5*6*sd(cB),14.1),("area K4",math.sqrt(64+100-160*cd(60)),9.2),("area K6",8*0.5*25*sd(45),70.7),("area K8",asd(0.8),53.1),("area K10",0.5*120*85*sd(72),4850.5),("area G10",0.5*36*sd(60),15.6),("area R4",126*sd(70),118.4)]
