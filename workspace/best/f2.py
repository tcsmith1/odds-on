import math
from bgen import T
from diag import bearing as _b
bearing=lambda t,m:_b(t,m).replace('max-width: 104px','max-width: 150px')
from draw import iso, cells, netlab, row, capt
from fh import gridset
TIER="F"; S={}
# ---------- Bearings
dist=math.hypot(8,6); brg=90+math.degrees(math.atan(6/8))
assert dist==10 and round(brg)==127 and (70+180)%360==250 and 215-125==90
be=T("Bearings","G15",["bearings"],"U525 U107",
 G=[("Write each direction as a three-figure bearing.<br>a) East &nbsp; b) South-West","a) 090° &nbsp; b) 225°"),
    ("Write the bearing of B from A.<br>"+bearing(65,"N"),"065°")],
 R=[("The bearing of B from A is 070°. Work out the bearing of A from B.","070 + 180 = 250°"),
    ("Work out the bearing of B from A.<br>"+bearing(320,"W"),"360 − 40 = 320°")],
 K=[("A ship sails 8 km due East, then 6 km due South. How far is it from its start, and on what bearing (to the nearest degree)?","√(64 + 36) = 10 km; 090 + tan⁻¹(6 ÷ 8) = 127°"),
    ("The bearing of B from A is 125°. The bearing of C from A is 215°. Work out the size of angle BAC.","215 − 125 = 90°")],grow=(1.15,1.15,0.8))
# ---------- Constructions & loci
lo=T("Constructions & loci","G2",["construct"],"U245 U787 U820",
 G=[("Describe the locus of all points that are exactly 2 cm from a point P.","A circle, centre P, radius 2 cm"),
    ("Draw a line 8 cm long. Use a ruler and compasses to construct its perpendicular bisector.","Arcs from both ends; the bisector crosses the line at 4 cm, at 90°")],
 R=[("Draw an angle of 70°. Use a ruler and compasses to construct its bisector.","Two angles of 35°; construction arcs shown"),
    ("Use a ruler and compasses to construct a triangle with sides 7 cm, 6 cm and 5 cm.","Base 7 cm; arcs of 6 cm and 5 cm from each end meet at the third vertex")],
 K=[("A garden is a rectangle ABCD, 8 m by 5 m. A tree must be less than 3 m from corner A and closer to AB than to AD. Use a scale of 1 cm to 1 m. Shade where the tree can go.","Region inside a 3 cm arc centre A, on the AB side of the bisector of angle A"),
    ("Use a ruler and compasses to construct an angle of 60°. Explain why your method works.","Draw an equilateral triangle with arcs of the same radius: all its angles are 60°")],grow=(1,1,1))
# ---------- Plans & elevations
A=[(0,0,0),(1,0,0),(2,0,0),(0,0,1)]; B=[(0,0,0),(1,0,0),(0,1,0),(1,1,0),(0,1,1)]
pl=T("Plans & elevations","G13",["plans"],"U743",
 G=[("How many cubes make shape A?<br>"+capt(iso(A,u=18),"Shape A"),"4"),
    ("Draw the front elevation of shape A on the grid.<br>"+gridset(4,6,set(),u=15),"An L shape:<br>"+cells(2,3,{(0,0),(1,0),(1,1),(1,2)},u=13))],
 R=[("Draw the plan view of shape B.<br>"+capt(iso(B,u=18),"Shape B"),"A 2 by 2 square:<br>"+cells(2,2,{(0,0),(0,1),(1,0),(1,1)},u=13)),
    ("Draw the front elevation of shape B on the grid.<br>"+gridset(4,6,set(),u=15),"Left column 2 high, right column 1 high:<br>"+cells(2,2,{(0,0),(1,0),(1,1)},u=13))],
 K=[("A solid made of cubes has a 2 by 2 square plan and this front elevation. Find the greatest and least number of cubes.<br>"+cells(2,2,{(0,0),(1,0),(1,1)},u=16),"Greatest 6, least 5"),
    ("A 3D shape has a circle for its plan and a triangle for its front elevation. Name it. What is a cylinder's front elevation?","A cone; a rectangle")],grow=(1.35,1.35,0.8),weight=1.12)
# ---------- 3D shapes & nets
net_ok=netlab({c:"" for c in [(0,1),(1,0),(1,1),(1,2),(2,1),(3,1)]},4,3,u=16,label="Net A"); net_no=netlab({c:"" for c in [(0,0),(0,1),(0,2),(1,0),(1,1),(1,2)]},2,3,u=16,label="Net B")
cube_net=netlab({(0,1):"A",(1,0):"E",(1,1):"B",(1,2):"F",(2,1):"C",(3,1):"D"},4,3,u=18)
assert 6-12+8==2 and 5-9+6==2 and 8-18+12==2
sh=T("3D shapes & nets","G12",["shapes3d"],"U719 U761",
 G=[("How many faces, edges and vertices does a cuboid have?","6 faces, 12 edges, 8 vertices"),
    ("Name two different 3D shapes that each have 5 faces.","Triangular prism and square-based pyramid")],
 R=[("How many faces, edges and vertices does a triangular prism have?","5 faces, 9 edges, 6 vertices"),
    ("Which of these is the net of a cube?<br>"+row(capt(net_ok,"A"),capt(net_no,"B")),"A (B has no squares to fold into the top and bottom)")],
 K=[("A prism has 12 vertices. How many faces and edges does it have? Name the prism.","Hexagonal prism: 8 faces, 18 edges"),
    ("The net is folded to make a cube. Which face is opposite face A? Which face is opposite face E?<br>"+cube_net,"C is opposite A; F is opposite E")],grow=(0.7,1.2,1.4),weight=0.88)
S["F2"]=dict(title="Bearings, constructions & 3D shapes",pages=[[be,lo],[pl,sh]])
