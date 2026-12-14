from fh import *
from geo import fig, _t, svgwrap
from decimal import Decimal as D
S={}
sq="²"
# ---------- Area
L1={(0,0),(0,1),(0,2),(1,0),(1,1),(1,2)}; L2={(0,0),(1,0),(2,0),(2,1),(2,2)}; L3={(0,1),(1,0),(1,1),(1,2),(2,1)}; L4={(0,0),(0,1),(0,2),(0,3),(1,0),(1,1),(1,2),(1,3)}
L5={(0,0),(0,1),(0,2),(0,3),(0,4),(1,2),(2,2)}; L6={(0,1),(0,2),(1,0),(1,1),(1,2),(1,3),(2,1),(2,2)}
G=[cq("Each square is 1 cm². Find the area.",gridset(4,5,c)) for c in (L1,L2,L3,L4,L5,L6)]+[cq("Find the area.",rect(w,h,f"{w} cm",f"{h} cm")) for w,h in [(6,4),(8,3),(5,5),(10,7),(9,4),(12,2)]]+[
   "A rectangle is 9 m by 2 m. Find its area.","A rectangle is 12 cm by 5 cm. Find its area.","A square has sides of 6 cm. Find its area.","A rectangle is 20 cm by 3 cm. Find its area.",
   "A square has sides of 10 m. Find its area.","A rectangle is 4 cm by 2.5 cm. Find its area.","A rectangle has area 24 cm² and length 6 cm. Find its width.","Which is bigger: a 7 by 7 square or a 10 by 5 rectangle?","A rectangle is 15 cm by 4 cm. Find its area.","A square has sides of 9 cm. Find its area.","A rectangle is 8 m by 6 m. Find its area.","A rectangle has area 30 cm² and width 5 cm. Find its length."]
GA=["6 cm²","5 cm²","5 cm²","8 cm²","7 cm²","8 cm²","24 cm²","24 cm²","25 cm²","70 cm²","36 cm²","24 cm²","18 m²","60 cm²","36 cm²","60 cm²","100 m²","10 cm²","4 cm","The square (49 against 50)? No: rectangle, 50 &gt; 49"]
GA[15+4]="The rectangle (50 cm² against 49 cm²)"; GA+=["60 cm²","81 cm²","48 m²","6 cm"]
def tri_h(b,h,off=0.35):
    P={"A":(0,0),"B":(b,0),"C":(b*off,h),"F":(b*off,0)}
    return fig(P,segs=[("A","B"),("B","C"),("C","A")],dashed=[("C","F")],rights=[("F","B","C")],lengths=[("A","B",f"{b} cm","out"),("C","F",f"{h} cm",(18,6))],names=[],W=170,H=110,label=f"Triangle base {b} height {h}")
def para(b,h,s=2):
    P={"A":(0,0),"B":(b,0),"C":(b+s,h),"E":(s,h),"F":(s,0)}
    return fig(P,segs=[("A","B"),("B","C"),("C","E"),("E","A")],dashed=[("E","F")],rights=[("F","B","E")],lengths=[("A","B",f"{b} cm","out"),("E","F",f"{h} cm",(14,0))],names=[],W=170,H=105,label="Parallelogram")
def trap(a,b,h):
    s=(b-a)/2; P={"A":(0,0),"B":(b,0),"C":(s+a,h),"E":(s,h),"F":(s,0)}
    return fig(P,segs=[("A","B"),("B","C"),("C","E"),("E","A")],dashed=[("E","F")],rights=[("F","B","E")],lengths=[("A","B",f"{b} cm","out"),("E","C",f"{a} cm","out"),("E","F",f"{h} cm",(14,0))],names=[],W=170,H=110,label="Trapezium")
Lsh=shp([(0,0),(10,0),(10,4),(4,4),(4,8),(0,8)],["10 cm","4 cm","6 cm","4 cm",None,"8 cm"],rights=range(6),W=170,H=125,label="L-shape")
Tsh=shp([(0,6),(12,6),(12,9),(8,9),(8,0),(4,0)],[None,None,None,None,None,None],W=130,H=100,label="T-shape")
Tsh=shp([(4,0),(8,0),(8,6),(12,6),(12,9),(0,9),(0,6),(4,6)],["4 cm","6 cm",None,"3 cm","12 cm",None,None,None],rights=range(8),W=170,H=125,label="T-shape")
R=[cq("Find the area.",tri_h(8,5,0.5)),cq("Find the area.",tri_h(12,7,0.5)),cq("Find the area.",para(9,4)),cq("Find the area.",trap(5,9,4)),cq("Find the area.",Lsh),cq("Find the area.",Tsh),
   "A triangle has base 14 cm and height 9 cm. Find its area.","A parallelogram has base 7.5 cm and height 6 cm. Find its area.","A trapezium has parallel sides 6 cm and 10 cm, 5 cm apart. Find its area.",
   "A rectangle has area 48 cm² and width 6 cm. Find its length.","A square has a perimeter of 20 cm. Find its area.","A rectangle is 2.5 m by 4 m. Find its area."]
RA=["20 cm²","42 cm²","36 cm²","28 cm²","64 cm² (40 + 24)","60 cm² (24 + 36)","63 cm²","45 cm²","40 cm²","8 cm","25 cm²","10 m²"]
assert 10*4+4*6==64 and 4*6+12*3==60 and D("7.5")*6==45 and (6+10)*5/2==40
House=shp([(0,0),(12,0),(12,6),(6,10),(0,6)],["12 cm","6 cm",None,None,None],rights=(0,1),extra=(),W=120,H=100,label="Rectangle with triangle on top")
House=fig({"A":(0,0),"B":(12,0),"C":(12,6),"T":(6,10),"E":(0,6),"M":(6,6)},segs=[("A","B"),("B","C"),("C","T"),("T","E"),("E","A")],dashed=[("E","C"),("T","M")],lengths=[("A","B","12 cm","out"),("B","C","6 cm","out"),("T","M","4 cm",(14,0))],rights=[("A","B","E"),("B","C","A")],names=[],W=160,H=125,label="Rectangle with a triangle on top")
K=["A floor is 5 m by 4 m. It is covered with square tiles of side 50 cm. How many tiles are needed?","A rectangle has area 60 cm² and length 12 cm. Find its perimeter.","A square has the same area as a 9 cm by 4 cm rectangle. Find the side of the square.",
   cq("Find the area of the shape.",House),"A lawn is 15 m by 8 m. A box of seed covers 25 m² and costs £7.50. How much will enough seed cost?","A triangle has area 24 cm² and base 8 cm. Find its height."]
assert 5*4/(D("0.5")**2)==80 and 2*(12+5)==34 and 12*6+12*4/2==96 and -(-120//25)*D("7.50")==D("37.50")
KA=["80 tiles","34 cm (width 5 cm)","6 cm","96 cm² (72 + 24)","£37.50 (5 boxes)","6 cm"]
S["f-area"]=dict(title="Area",pages=[("G",),("R","K")],cols=(4,3,2),fs=14,acols=(4,3,2),codes=("U993 U945","U424 U265 U970","U970 U265"),grow=(1,1.25,1.1),
 ins=("Count squares, then use length × width.","Triangles (½ × base × height), parallelograms, trapezia and compound shapes.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Perimeter
G=[cq("Each square is 1 cm. Find the perimeter.",gridset(4,5,c)) for c in ({(1,1),(1,2),(1,3),(2,1),(2,2),(2,3)},{(0,0),(1,0),(2,0),(2,1),(2,2)},{(0,1),(1,0),(1,1),(1,2),(2,1)},{(0,0),(0,1),(0,2),(0,3),(1,0),(1,1),(1,2),(1,3)})]+[cq("Find the perimeter.",rect(w,h,f"{w} cm",f"{h} cm")) for w,h in [(6,4),(8,3)]]+[cq("Find the perimeter.",shp([(0,0),(9,0),(3,5)],["9 cm","7 cm","5 cm"],W=120,H=75,label="Triangle"))]+[
   "A square has sides of 5 cm. Find its perimeter.","A rectangle is 10 cm by 2 cm. Find its perimeter.","A square has sides of 12 cm. Find its perimeter.","A regular hexagon has sides of 4 cm. Find its perimeter.",
   "An equilateral triangle has sides of 9 cm. Find its perimeter.","A rectangle is 4.5 cm by 3 cm. Find its perimeter.","A pentagon has sides 3, 4, 5, 6 and 7 cm. Find its perimeter.","A rectangle is 15 m by 10 m. Find its perimeter.",
   "A square has sides of 2.5 cm. Find its perimeter.","A rectangle is 20 cm by 1 cm. Find its perimeter.","A triangle has sides 8, 8 and 5 cm. Find its perimeter.","A kite has sides 6, 6, 4 and 4 cm. Find its perimeter.","A rectangle is 7 m by 9 m. Find its perimeter.","A regular octagon has sides of 3 cm. Find its perimeter.","A rectangle is 11 cm by 6 cm. Find its perimeter."]
GA=["10 cm","12 cm","12 cm","12 cm","20 cm","22 cm","21 cm","20 cm","24 cm","48 cm","24 cm","27 cm","15 cm","25 cm","50 m","10 cm","42 cm","21 cm","20 cm","32 m","24 cm","34 cm"]
P1=shp([(0,0),(10,0),(10,4),(4,4),(4,8),(0,8)],["10 cm","4 cm",None,None,None,"8 cm"],rights=range(6),W=170,H=125,label="L-shape with two sides missing")
P2=shp([(0,0),(12,0),(12,7),(8,7),(8,3),(4,3),(4,7),(0,7)],["12 cm","7 cm","4 cm",None,"4 cm",None,"4 cm",None],rights=range(8),W=180,H=120,label="U-shape")
R=[cq("Find the perimeter.",P1),cq("Find the perimeter.",P2),"A square has a perimeter of 36 cm. Find the length of one side.","A rectangle has perimeter 30 cm and length 9 cm. Find its width.",
   "A regular octagon has a perimeter of 56 cm. Find the length of one side.","An equilateral triangle has a perimeter of 39 cm. Find one side.","A rectangle is 2 m by 85 cm. Find its perimeter in cm.",
   "A regular pentagon and a square both have sides of 6 cm. Which has the bigger perimeter, and by how much?","A rectangle is 3.2 cm by 1.8 cm. Find its perimeter.","Six squares of side 2 cm are joined in a row. Find the perimeter of the shape."]
RA=["36 cm","46 cm","9 cm","6 cm","7 cm","13 cm","570 cm","The pentagon, by 6 cm","10 cm","28 cm"]
assert 2*(10+8)==36 and 12+7+4+4+4+4+4+7==46 and 2*(200+85)==570 and 2*(12+2)==28
K=["A garden is 12 m by 7 m. Fencing costs £15 per metre. A 1 m gap is left for a gate. How much does the fencing cost?","A square and an equilateral triangle have the same perimeter. The triangle has sides of 12 cm. Find the side of the square.",
   "A rectangle's length is twice its width. Its perimeter is 42 cm. Find its area.","A rectangle is x + 3 by 2x. Its perimeter is 36 cm. Find x.",
   "A square of side 10 cm is cut in half to make two rectangles. Find the perimeter of one rectangle.","Jo says a shape with a bigger area always has a bigger perimeter. Give an example to show she is wrong."]
assert (2*(12+7)-1)*15==555 and 36/4==9 and 14*7==98
KA=["£555 (37 m)","9 cm","98 cm² (14 by 7)","x = 5","30 cm","e.g. 6 by 1 (area 6, perimeter 14) and 3 by 3 (area 9, perimeter 12)"]
S["f-perim"]=dict(title="Perimeter",pages=[("G",),("R","K")],cols=(4,3,2),fs=14,acols=(4,3,2),codes=("U993","U993 U351","U351"),grow=(1,1.15,1.15),
 ins=("Add up all the sides.","Missing sides, and working backwards.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Angles
def line2(a): # straight line with angle a at left and x at right
    import math; r=math.radians(180-a)
    P={"A":(-4,0),"B":(4,0),"O":(0,0),"C":(3*math.cos(math.radians(a)),3*math.sin(math.radians(a)))}
    return fig(P,segs=[("A","B"),("O","C")],angles=[("O","B","C",f"{a}°"),("O","C","A","x")],names=[],W=160,H=80,label="Angles on a straight line")
import math
def point3(a,b):
    P={"O":(0,0),"A":(3,0),"B":(3*math.cos(math.radians(a)),3*math.sin(math.radians(a))),"C":(3*math.cos(math.radians(a+b)),3*math.sin(math.radians(a+b)))}
    return fig(P,segs=[("O","A"),("O","B"),("O","C")],angles=[("O","A","B",f"{a}°"),("O","B","C",f"{b}°"),("O","C","A","x")],names=[],W=140,H=115,label="Angles around a point")
def tri3(A,B):
    import math; c=6; C=180-A-B
    Ax,Bx=0,c; t=math.tan; xC=c*t(math.radians(B))/(t(math.radians(A))+t(math.radians(B))); yC=xC*t(math.radians(A))
    P={"A":(0,0),"B":(c,0),"C":(xC,yC)}
    return fig(P,segs=[("A","B"),("B","C"),("C","A")],angles=[("A","B","C",f"{A}°"),("B","C","A",f"{B}°"),("C","A","B","x")],names=[],W=160,H=110,label="Triangle")
def right2(a):
    P={"O":(0,0),"A":(4,0),"B":(0,4),"C":(4*math.cos(math.radians(a)),4*math.sin(math.radians(a)))}
    return fig(P,segs=[("O","A"),("O","B"),("O","C")],rights=[("O","A","B")],angles=[("O","A","C",f"{a}°",22),("O","C","B","x",22)],names=[],W=130,H=110,label="Right angle split in two")
G=[cq("Find x.",line2(130)),cq("Find x.",line2(65)),cq("Find x.",point3(120,150)),cq("Find x.",point3(90,110)),cq("Find x.",tri3(60,70)),cq("Find x.",tri3(45,80)),cq("Find x.",right2(35)),cq("Find x.",right2(62)),
   "Two angles on a straight line. One is 75°. Find the other.","Two angles in a triangle are 90° and 40°. Find the third.","Three angles at a point are 100°, 140° and x. Find x.","What type of angle is 125°?",
   "What type of angle is 40°?","What type of angle is 200°?","A triangle has angles 45°, 45° and x. Find x.","Three angles on a straight line are 50°, 60° and x. Find x.",
   "What size is each angle in an equilateral triangle?","What do the angles in a quadrilateral add up to?","A quadrilateral has angles 90°, 90°, 100° and x. Find x.","What do the angles around a point add up to?"]
GA=["50°","115°","90°","160°","50°","55°","55°","28°","105°","50°","120°","Obtuse","Acute","Reflex","90°","70°","60°","360°","80°","360°"]
def cross(a):
    P={"A":(-4,-2),"B":(4,2),"C":(-4,2),"E":(4,-2),"O":(0,0)}
    return fig(P,segs=[("A","B"),("C","E")],angles=[("O","B","C","y"),("O","C","A",f"{a}°"),("O","A","E","x")],names=[],W=160,H=100,label="Two crossing lines")
def par(a):
    import math; d=math.radians(a)
    P={"L1":(-5,2),"R1":(5,2),"L2":(-5,-2),"R2":(5,-2),"T":(2/math.tan(d)+1.5,4),"U":(-2/math.tan(d)-1.5,-4),"P":(2/math.tan(d),2),"Q":(-2/math.tan(d),-2)}
    return fig(P,segs=[("L1","R1"),("L2","R2"),("T","U")],marks=[("L1","R1"),("L2","R2")],angles=[("P","R1","T",f"{a}°"),("Q","L2","T","p"),("Q","R2","T","q"),("Q","U","R2","r")],names=[],W=230,H=140,label="Parallel lines crossed by a line")
PARF=par(65)
R=["Use the diagram. Find angle p. Give a reason.","Use the diagram. Find angle q. Give a reason.","Use the diagram. Find angle r. Give a reason.",cq("Find x and y.",cross(70)),"An isosceles triangle has a top angle of 40°. Find each base angle.","An isosceles triangle has base angles of 65°. Find the top angle.",
   "Two angles of a triangle are 50° and 60°. Find the exterior angle at the third corner.","A quadrilateral has angles 85°, 95° and 110°. Find the fourth.","Can a triangle have angles 50°, 60° and 80°? Explain.",
   "Two angles on a straight line are 2x and 3x. Find x.","An isosceles triangle has one angle of 100°. Find the other two.","Angles at a point are x, x, 2x and 160°. Find x."]
RA=["p","q","r","x = 70°, y = 110°","70° each","50°","110°","70°","No: they add to 190°, not 180°","36°","40° and 40°","50°"]
# compute p,q,r for the parallel diagram: angle a at top line between P→R1 and P→T (above-right). At Q on lower line: p between Q→L2 and Q→T, q between Q→R2 and Q→T, r between Q→U and Q→R2
RA[0]="p = 115° (co-interior angles add to 180°)"; RA[1]="q = 65° (corresponding angles)"; RA[2]="r = 115° (angles on a straight line with q)"
K=["ABC is isosceles with AB = AC. Angle BAC = 36°. BC is extended to D. Find angle ACD.","The angles of a quadrilateral are x, 2x, 3x and 4x. Find the largest angle.",
   "A line crosses two parallel lines. Two alternate angles are 3x + 10 and 2x + 40. Find x.","The angles in a triangle are in the ratio 1 : 2 : 3. Find the largest angle.",
   "Explain why a triangle cannot have two obtuse angles.","Find the size of each interior angle of a regular hexagon."]
KA=["108° (base angles are 72°)","144° (x = 36)","x = 30","90°","Two obtuse angles add to more than 180°, but the three angles must total 180°","120°"]
S["f-angles"]=dict(title="Angles",pages=[("G",),("R","K")],cols=(4,3,2),fs=14,acols=(4,3,2),codes=("U390 U628","U655 U826","U826 U427"),grow=(1,1.2,1.1),pre={"R":PARF},prew=250,split={"R":3},cols2={"R":3},
 ins=("Straight lines, points, triangles and types of angle.","Isosceles triangles, vertically opposite angles and parallel lines (Q21–23 use the diagram).","Problems and reasoning."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
