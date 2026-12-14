import math, itertools
from bgen import T
from diag import bearing as _b
from draw import iso, cells, side, capt
TIER="H"; S={}
bearing=lambda t,m:_b(t,m).replace('max-width: 104px','max-width: 140px')
lo=T("Loci & constructions","G2",["loci"],"U820 U979",
 G=[("Describe the locus of points exactly 3 cm from a line segment AB.","Two lines parallel to AB, 3 cm either side, joined by semicircles of radius 3 cm at A and B"),
    ("Describe the locus of points that are the same distance from two points A and B.","The perpendicular bisector of AB")],
 R=[("Use a ruler and compasses to construct the perpendicular from a point P to a line. Why is this the shortest distance from P to the line?","Arcs from P cut the line twice; bisect between them. Any other path is the hypotenuse of a right-angled triangle, so it is longer"),
    ("Describe the locus of points the same distance from two lines that cross.","The two bisectors of the angles between the lines")],
 K=[("A goat is tied to corner A of a shed 3 m by 2 m with a rope 4 m long. It cannot go inside the shed. Describe and sketch the region the goat can reach.","¾ of a circle of radius 4 m about A, plus a quarter circle of radius 1 m round the far end of the 3 m side, and a quarter circle of radius 2 m round the far end of the 2 m side"),
    ("Masts A and B are 8 km apart. Use 1 cm to 1 km. A phone is less than 5 km from A and closer to B than to A. Construct and shade the region.","Inside a 5 cm circle about A, on B's side of the perpendicular bisector of AB")],grow=(0.9,1.1,1.2))
ac=math.hypot(8,6); brgC=70+math.degrees(math.atan(6/8)); ab=math.sqrt(49+100-140*math.cos(math.radians(80)))
assert (300+180)%360==120 and round(12*math.cos(math.radians(40)),1)==9.2 and round(12*math.sin(math.radians(40)),1)==7.7 and ac==10 and round(brgC)==107 and round(ab,1)==11.2
assert (250-160)==90
be=T("Bearings","G15, G20",["bearings"],"U107 U525 U164",
 G=[("The bearing of B from A is 300°. Work out the bearing of A from B.","300 − 180 = 120°"),
    (side("Work out the bearing of B from A.",bearing(215,"S"),w=130),"180 + 35 = 215°")],
 R=[("A ship sails 12 km on a bearing of 040°. How far north and how far east has it travelled? Give your answers to 1 d.p.","North 12 cos 40° = 9.2 km; East 12 sin 40° = 7.7 km"),
    ("L is 5 km due north of P. S is 5 km due east of L. Work out the bearing of S from P.","tan⁻¹(5 ÷ 5) = 45°: 045°")],
 K=[("B is 8 km from A on a bearing of 070°. C is 6 km from B on a bearing of 160°. Find the distance AC and the bearing of C from A.","Angle ABC = 90°: AC = 10 km; 070 + tan⁻¹(6 ÷ 8) = 107°"),
    ("From a lighthouse, ship A is 7 km away on a bearing of 030° and ship B is 10 km away on a bearing of 110°. Find the distance AB to 1 d.p.","Cosine rule, angle 80°: AB = 11.2 km")],grow=(1.1,1,1))
assert 6*25000/100000==1.5 and 9/2==4.5 and 3.6*100000/50000==7.2 and 6*1000**2/100**2==600 and (3*200)*(2*200)/10000==24 and 1200*50**3/100**3==150
sd=T("Scale drawings & maps","R2, G15",["scale_draw"],"U257",
 G=[("A map has a scale of 1 : 25 000. Two towns are 6 cm apart on the map. How far apart are they in real life, in km?","6 × 25 000 = 150 000 cm = 1.5 km"),
    ("A plan uses a scale of 1 cm to 2 m. A room is 9 m long. How long is it on the plan?","4.5 cm")],
 R=[("Two places are 3.6 km apart. How far apart are they on a map with scale 1 : 50 000?","360 000 ÷ 50 000 = 7.2 cm"),
    ("A plan has a scale of 1 : 1000. A garden has an area of 6 cm² on the plan. Work out its real area in m².","6 × 1000² cm² = 600 m²")],
 K=[("A field is a rectangle 3 cm by 2 cm on a map with scale 1 : 20 000. Work out its real area in hectares (1 hectare = 10 000 m²).","600 m × 400 m = 240 000 m² = 24 hectares"),
    ("A model boat is built to a scale of 1 : 50. The model has a volume of 1200 cm³. Work out the volume of the real boat in m³.","1200 × 50³ cm³ = 150 m³")],grow=(1,1,1),weight=0.9)
C=[(0,0,0),(1,0,0),(2,0,0),(0,1,0),(0,0,1),(0,1,1)]
fr=[3,1,2]; sdv=[3,3]
sols=[]
for hs in itertools.product(range(1,4),repeat=6):
    g=[[hs[r*3+c] for c in range(3)] for r in range(2)]
    if all(max(g[r][c] for r in range(2))==fr[c] for c in range(3)) and all(max(g[r])==sdv[r] for r in range(2)): sols.append(sum(hs))
assert max(sols)==12 and min(sols)==11
pe=T("Plans & elevations","G13",["plans"],"U743",
 G=[(side("Draw the plan view of shape C.",capt(iso(C,u=17),"Shape C"),w=130),"Plan:<br>"+cells(2,3,{(0,0),(1,0),(1,1),(1,2)},u=12)),
    ("Draw the front elevation of shape C.","Front elevation:<br>"+cells(2,3,{(0,0),(1,0),(1,1),(1,2)},u=12))],
 R=[("Draw the side elevation of shape C, viewed from the right.","A 2 by 2 square:<br>"+cells(2,2,{(0,0),(0,1),(1,0),(1,1)},u=12)),
    ("A prism's plan is a 6 cm by 2 cm rectangle, its front elevation is a 6 cm by 4 cm rectangle and its side elevation is a right-angled triangle with base 2 cm and height 4 cm. Work out its volume.","½ × 2 × 4 × 6 = 24 cm³")],
 K=[("A solid is made from 1 cm cubes. Its plan is a 3 by 2 rectangle. In the front elevation, the column heights from left to right are 3, 1 and 2. In the side elevation, both columns are 3 high. Find the greatest and least number of cubes.","Greatest 12, least 11"),
    ("Name a 3D shape whose plan, front elevation and side elevation are all circles. Name one whose plan is a circle and whose elevations are both rectangles.","A sphere; a cylinder")],grow=(1.25,1.1,1))
S["H2"]=dict(title="Loci, bearings, scale & elevations",pages=[[lo,be],[sd,pe]])
