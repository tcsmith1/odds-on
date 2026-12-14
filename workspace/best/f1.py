import math
from bgen import T
from geo import tri, cuboid, cylinder, triprism, svgwrap, _t, INK
from s_p2diag import circ, sector, semi
TIER="F"; S={}
d1=lambda v:f"{v:.1f}"
def rtri(a,b,labs,W=150,H=100):  # right angle at P1; legs a (horizontal), b (vertical)
    return tri([(0,0),(a,0),(a,b)],sides={i:l for i,l in enumerate(labs) if l},right=1,W=W,H=H,label="Right-angled triangle")
# ---------- Pythagoras
assert math.hypot(6,8)==10 and math.hypot(5,12)==13 and math.sqrt(15**2-9**2)==12
assert d1(math.hypot(7,4))=="8.1" and d1(math.sqrt(25-4.2**2))=="2.7" and 9**2+12**2!=16**2
py=T("Pythagoras' theorem","G20",["pythag"],"U385 U828",
 G=[("Find the length of the hypotenuse.<br>"+rtri(8,6,["8 cm","6 cm","x"]),"10 cm"),
    ("Find the length of the hypotenuse.<br>"+rtri(12,5,["12 cm","5 cm","x"]),"13 cm")],
 R=[("Find the length x.<br>"+rtri(12,9,["x","9 cm","15 cm"]),"√(15² − 9²) = √144 = 12 cm"),
    ("Find x to 1 decimal place.<br>"+rtri(7,4,["7 cm","4 cm","x"]),"√65 = 8.1 cm")],
 K=[("A 5 m ladder leans against a wall. The top of the ladder is 4.2 m up the wall. How far is the foot of the ladder from the wall? Give your answer to 1 d.p.","√(25 − 17.64) = √7.36 = 2.7 m"),
    ("A triangle has sides 9 cm, 12 cm and 16 cm. Is it a right-angled triangle? Show how you decide.","No: 9² + 12² = 225 but 16² = 256")],grow=(1.2,1.2,0.8))
# ---------- Circle area & sectors
A=lambda r:math.pi*r*r
assert d1(A(5))=="78.5" and d1(A(6))=="113.1" and d1(A(5)/2)=="39.3" and d1(A(6)/3)=="37.7" and d1(math.sqrt(50/math.pi))=="4.0"
ca=T("Area of circles & sectors","G17, G18",["circ_area"],"U950 U373",
 G=[("Find the area. Give your answer to 1 d.p.<br>"+circ("r","5 cm"),"π × 5² = 78.5 cm²"),
    ("Find the area. Give your answer to 1 d.p.<br>"+circ("d","12 cm"),"r = 6: π × 6² = 113.1 cm²")],
 R=[("Find the area of the semicircle (1 d.p.).<br>"+semi("10 cm"),"½ × π × 5² = 39.3 cm²"),
    ("Find the area of the sector (1 d.p.).<br>"+sector(120,"6 cm"),"120/360 × π × 6² = 37.7 cm²")],
 K=[("A circle has an area of 50 cm². Find its radius to 1 decimal place.","r = √(50 ÷ π) = 4.0 cm"),
    ("Find the area of a quarter circle with radius 4 cm. Give your answer in terms of π.","¼ × π × 16 = 4π cm²")],grow=(1.2,1.2,0.7))
# ---------- Circumference & arcs
C=lambda d:math.pi*d
assert d1(C(10))=="31.4" and d1(C(14))=="44.0" and d1(C(12)/2+12)=="30.8" and d1(C(16)*90/360)=="12.6" and d1(C(16)*90/360+16)=="28.6" and d1(80/math.pi)=="25.5"
cc=T("Circumference & arc length","G17, G18",["circ"],"U604 U221",
 G=[("Find the circumference (1 d.p.).<br>"+circ("d","10 cm"),"π × 10 = 31.4 cm"),
    ("Find the circumference (1 d.p.).<br>"+circ("r","7 cm"),"π × 14 = 44.0 cm")],
 R=[("Find the perimeter of the semicircle (1 d.p.).<br>"+semi("12 cm"),"½ × π × 12 + 12 = 30.8 cm"),
    ("Find the arc length (1 d.p.).<br>"+sector(90,"8 cm"),"90/360 × π × 16 = 12.6 cm")],
 K=[("Find the perimeter of the sector in Q16 (1 d.p.).","12.6 + 8 + 8 = 28.6 cm"),
    ("A bicycle wheel goes round once and travels 80 cm. Find the diameter of the wheel to 1 d.p.","80 ÷ π = 25.5 cm")],grow=(1.2,1.2,0.7))
# ---------- Surface area
assert 2*(5*3+5*2+3*2)==62 and 6*4*4==96 and 2*(0.5*6*4)+5*10+6*10+5*10==184 and d1(2*math.pi*9+2*math.pi*3*10)=="245.0"
sa=T("Surface area","G16, G17",["surface"],"U929 U259 U464",
 G=[("Find the surface area of the cuboid.<br>"+cuboid(5,2,3,edge_labels=[("A","B","5 cm",(0,13)),("B","C","2 cm",(14,6)),("A","E","3 cm",(-22,0))],W=170,H=110,names=False),"2(15 + 10 + 6) = 62 cm²"),
    ("A cube has edges of 4 cm. Find its surface area.","6 × 16 = 96 cm²")],
 R=[("A triangular prism has a right-angled triangle cross-section with sides 6 cm, 8 cm and 10 cm, and length 10 cm. Find its surface area.","2 × 24 + 60 + 80 + 100 = 288 cm²"),
    ("Find the surface area of a cylinder with radius 3 cm and height 10 cm (1 d.p.).<br>"+cylinder("3 cm","10 cm",W=170,H=118),"2π × 9 + 2π × 3 × 10 = 245.0 cm²")],
 K=[("A cuboid has a square base of side x cm and height 5 cm. Its surface area is 112 cm². Find x.","2x² + 20x = 112, so x² + 10x − 56 = 0, (x + 14)(x − 4) = 0, x = 4"),
    ("A tin of paint covers 12 m². How many tins are needed to paint the four walls of a room 5 m long, 4 m wide and 2.5 m high?","2(12.5 + 10) = 45 m², 45 ÷ 12 = 3.75: 4 tins")],grow=(1.2,1.25,0.7))
assert 2*24+60+80+100==288 and 2*16+20*4==112 and 2*(5*2.5+4*2.5)==45
S["F1"]=dict(title="Pythagoras, circles & surface area",pages=[[py,ca],[cc,sa]])
