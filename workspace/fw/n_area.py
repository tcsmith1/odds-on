from fh import *
from fgen import B
import s_geo as og
from geo import fig
from decimal import Decimal as D
import math
S={}
W0,H0=140,92
def tri(bl,hl,b=8,h=5,off=0.5,right=False):
    if right: P={"A":(0,0),"B":(b,0),"C":(0,h)}; return fig(P,segs=[("A","B"),("B","C"),("C","A")],rights=[("A","B","C")],lengths=[("A","B",bl,"out"),("A","C",hl,"out")],names=[],W=W0,H=H0,label="Right-angled triangle")
    P={"A":(0,0),"B":(b,0),"C":(b*off,h),"F":(b*off,0)}
    return fig(P,segs=[("A","B"),("B","C"),("C","A")],dashed=[("C","F")],rights=[("F","B","C")],lengths=[("A","B",bl,"out"),("C","F",hl,(18,6))],names=[],W=W0,H=H0,label="Triangle")
def par(bl,hl,b=9,h=4,s=2):
    P={"A":(0,0),"B":(b,0),"C":(b+s,h),"E":(s,h),"F":(s,0)}
    return fig(P,segs=[("A","B"),("B","C"),("C","E"),("E","A")],dashed=[("E","F")],rights=[("F","B","E")],lengths=[("A","B",bl,"out"),("E","F",hl,(16,4))],names=[],W=W0,H=H0,label="Parallelogram")
def trap(al,bl,hl,a=5,b=9,h=4):
    s=(b-a)/2; P={"A":(0,0),"B":(b,0),"C":(s+a,h),"E":(s,h),"F":(s,0)}
    return fig(P,segs=[("A","B"),("B","C"),("C","E"),("E","A")],dashed=[("E","F")],rights=[("F","B","E")],lengths=[("A","B",bl,"out"),("E","C",al,"out"),("E","F",hl,(16,4))],names=[],W=W0,H=H0,label="Trapezium")
def poly(P,labs): return shp(P,labs,W=W0,H=H0+10,rights=range(len(P)),label="Compound shape",padx=40)
F="Find the area."
# ---------- Good
L1={(0,0),(0,1),(0,2),(1,0),(1,1),(1,2)}; L2={(0,0),(1,0),(2,0),(2,1),(2,2)}; L3={(0,1),(1,0),(1,1),(1,2),(2,1)}; L4={(0,0),(0,1),(0,2),(0,3),(1,0),(1,1),(1,2),(1,3)}
L5={(0,0),(0,1),(0,2),(0,3),(0,4),(1,2),(2,2)}; L6={(0,1),(0,2),(1,0),(1,1),(1,2),(1,3),(2,1),(2,2)}
G=[gridset(4,5,c,u=17) for c in (L1,L2,L3,L4,L5,L6)]+[shp([(0,0),(w,0),(w,h),(0,h)],[f"{w} cm",(f"{h} cm","in"),None,None],W=104,H=64,pad=14,padx=6) for w,h in [(6,4),(8,3),(5,5),(10,7),(9,4),(12,2),(7,6),(11,3)]]+[
   "A rectangle is 9 m by 2 m. Find its area.","A rectangle is 4 cm by 2.5 cm. Find its area.","A square has area 49 cm². Find its side.","A square has area 81 cm². Find its side."]
GA=["6 cm²","5 cm²","5 cm²","8 cm²","7 cm²","8 cm²","24 cm²","24 cm²","25 cm²","70 cm²","36 cm²","24 cm²","42 cm²","33 cm²","18 m²","10 cm²","7 cm","9 cm"]
# ---------- Great: diagrams
R=[cq(F,tri("8 cm","5 cm")),cq(F,tri("12 cm","7 cm",12,7,0.35)),cq(F,tri("6 cm","9 cm",6,9,right=True)),cq(F,tri("10 cm","4.5 cm",10,4.5,0.7)),
   cq(F,par("9 cm","4 cm")),cq(F,par("12 cm","5 cm",12,5,3)),cq(F,par("7.5 cm","6 cm",7.5,6,2.5)),
   cq(F,trap("5 cm","9 cm","4 cm")),cq(F,trap("6 cm","10 cm","5 cm",6,10,5)),cq(F,trap("3 cm","8 cm","6 cm",3,8,6)),
   cq(F,poly([(0,0),(10,0),(10,4),(4,4),(4,8),(0,8)],["10 cm","4 cm","6 cm","4 cm",None,"8 cm"])),cq(F,poly([(4,0),(8,0),(8,6),(12,6),(12,9),(0,9),(0,6),(4,6)],["4 cm","6 cm",None,"3 cm","12 cm",None,None,None])),cq(F,poly([(0,0),(12,0),(12,7),(8,7),(8,3),(4,3),(4,7),(0,7)],["12 cm","7 cm",None,"4 cm","4 cm",None,None,"7 cm"])),cq(F,poly([(0,0),(9,0),(9,3),(3,3),(3,7),(0,7)],["9 cm","3 cm",None,"3 cm",None,"7 cm"])),cq(F,fig({"A":(0,0),"B":(12,0),"C":(12,6),"T":(6,10),"E":(0,6),"M":(6,6)},segs=[("A","B"),("B","C"),("C","T"),("T","E"),("E","A")],dashed=[("E","C"),("T","M")],lengths=[("A","B","12 cm","out"),("B","C","6 cm","out"),("T","M","4 cm",(14,0))],rights=[("A","B","E"),("B","C","A")],names=[],W=W0,H=H0+10,label="Rectangle with a triangle on top")),
   "A triangle has area 42 cm² and base 12 cm. Find its height.","A parallelogram has area 72 cm² and height 8 cm. Find its base.","A trapezium has parallel sides 7 cm and 11 cm, and area 45 cm². Find its height.","A rectangle is 1.2 m by 80 cm. Find its area in m²."]
RA=["20 cm²","42 cm²","27 cm²","22.5 cm²","36 cm²","60 cm²","45 cm²","28 cm²","40 cm²","33 cm²","64 cm² (40 + 24)","60 cm² (24 + 36)","68 cm² (84 − 16)","39 cm² (27 + 12)","96 cm² (72 + 24)","7 cm","9 cm","5 cm","0.96 m²"]
assert 12*7-16==68 and 9*3+3*4==39 and (3+8)*6/2==33
# ---------- Killer
W0,H0=190,118
Lx=shp([(0,0),(9,0),(9,6),(3,6),(3,3),(0,3)],["x cm","6 cm",None,"3 cm","3 cm",None],W=W0,H=H0+10,rights=range(6),label="Rectangle with a corner cut out")
K=[cq("Area = 32 cm². Find x.",rect(7,4,"(x + 3) cm","4 cm",W=W0,H=100)),cq("Area = 30 cm². Find x.",tri("2x cm","6 cm",10,6)),cq("Area = 40 cm². Find x.",trap("x cm","(x + 4) cm","5 cm",6,10,5)),cq("Area = 45 cm². Find x.",Lx),
   cq("Area = 49 cm². Find x.",shp([(0,0),(7,0),(7,7),(0,7)],["(x + 2) cm",None,None,None],W=W0,H=H0,rights=range(4),label="Square")),cq("Area = 40 cm². Find x.",par("(3x − 1) cm","5 cm",8,5,2)),cq("Area = 72 cm². Find x.",rect(12,6,"2x cm","x cm",W=W0,H=100)),
   cq("The triangle and rectangle have equal areas. Find h.",'<div style="display: flex; gap: 6px">'+rect(8,3,"8 cm","3 cm",W=150,H=90)+fig({"A":(0,0),"B":(6,0),"C":(3,8),"F":(3,0)},segs=[("A","B"),("B","C"),("C","A")],dashed=[("C","F")],lengths=[("A","B","6 cm","out"),("C","F","h",(10,6))],names=[],W=90,H=110)+"</div>"),
   "A lawn is 12 m by 8 m. A path 1 m wide goes all round the outside. Find the area of the path.","A wall is 4.5 m by 2.4 m with a 1.2 m by 1.5 m window. It needs two coats. 1 litre covers 5 m², and 2.5 litre tins cost £12. Find the cost.",
   "A floor is 5 m by 4 m. Square tiles have side 50 cm. Tiles come in boxes of 12. How many boxes are needed?","A lawn is 15 m by 8 m. A box of seed covers 25 m² and costs £7.50. Find the cost of the seed.",
   "Which is bigger: a triangle with base 12 cm and height 9 cm, or a parallelogram with base 8 cm and height 6.5 cm? By how much?","A 10 cm by 6 cm rectangle has a 4 cm by 3 cm rectangle cut out. What fraction of the area is left?","A rectangle’s length is 3 cm more than its width. Its area is 40 cm². Find its length and width.","A triangle has area 36 cm². Its base is twice its height. Find the base.","A trapezium has parallel sides 8 cm and 12 cm and area 60 cm². Find its height.","A square has the same area as a 16 cm by 9 cm rectangle. Find the perimeter of the square."]
assert 4*(5+3)==32 and 2*5*6/2==30 and (6+10)/2*5==40 and 6*9-9==45 and (5+2)**2==49 and (3*3-1)*5==40 and 2*6*6==72 and 8*3*2/6==8
assert (14*10-12*8)==44 and math.ceil(D(18)/5/D("2.5"))==2 and 80//12+1==7 and math.ceil(120/25)*7.5==37.5 and 54-52==2
KA=["x = 5","x = 5","x = 6","x = 9 (6x − 9 = 45)","x = 5","x = 3","x = 6","h = 8 cm","44 m²","£24 (18 m² needs 3.6 litres: 2 tins)","7 boxes (80 tiles)","£37.50 (5 boxes)","The triangle, by 2 cm² (54 against 52)",Fr(4,5),"8 cm by 5 cm","12 cm (height 6 cm)","6 cm","48 cm (side 12 cm)"]
assert 8*5==40 and 12*6/2==36 and (8+12)/2*6==60 and 12*12==144
S["f-area"]=dict(title="Area",fs=12.5,pages=[[B("Good",G,GA,"Find each area. Q1–6: each square is 1 cm². Q7–14: area = length × width.","U993 U945",cols=6),B("Great",R,RA,"Triangles (½ × base × height), parallelograms, trapezia (½(a + b)h) and compound shapes. Then work backwards.","U424 U265 U970",cols=4,grow=1.4)],
  [B("Killer",K,KA,"Q38–45: form an equation from the area, then solve it. Q46–55: exam-style problems.","U970 U599",cols=3,grow=1)]])
