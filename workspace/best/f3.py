import re, math
from fractions import Fraction as Fr
from bgen import T
import fh
from geo import tri
from draw import netlab, row, capt, side
import s_new8 as H8
from s_new8 import tr, rx, ry, ryx, rot, enl, vec
TIER="F"; S={}
def grid(A,B,u=10): return fh.plane(-5,5,-5,5,u=u,polys=[(A,"A","#E8E5DA"),(B,"B","#FFFFFF")],label="Shapes A and B on a grid",fs=8)
def ints(P): return [(int(p),int(q)) for p,q in P]
T1=[(1,1),(3,1),(1,2)]; T2=[(1,1),(2,1),(2,3),(1,3)]; T3=[(1,1),(3,1),(3,2),(2,2),(2,3),(1,3)]
K5=rot(T1,90,(1,0)); assert K5==[(0,0),(0,2),(-1,0)]
assert rot([(4,2)],-90)==[(2,-4)] and rx(ry([(2,3)],0),0)==rot([(2,3)],180)
for P in (rx(T1,0),rot(T2,180),rx(T1,-1),rot(T3,-90),K5): assert all(-5<=c<=5 for p in P for c in p)
rr=T("Reflections & rotations","G7",["reflect","rotate"],"U799 U696",
 G=[(side("Describe fully the single transformation that maps A onto B.",grid(T1,rx(T1,0))),"Reflection in the y-axis (x = 0)"),
    (side("Describe fully the single transformation that maps A onto B.",grid(T2,rot(T2,180))),"Rotation 180° about (0, 0)")],
 R=[(side("Describe fully the single transformation that maps A onto B.",grid(T1,rx(T1,-1))),"Reflection in the line x = −1"),
    ("The point (4, 2) is rotated 90° clockwise about (0, 0). Write the coordinates of its image.","(2, −4)")],
 K=[(side("Describe fully the single transformation that maps A onto B.",grid(T1,K5)),"Rotation 90° anticlockwise about (1, 0)"),
    ("A shape is reflected in the x-axis, then in the y-axis. Describe the single transformation that has the same effect.","Rotation 180° about (0, 0)")],grow=(1.25,1,1),weight=1.05)
E1=[(-3,-2),(-1,-2),(-3,-1)]; E3=[(-4,4),(0,4),(0,2)]
B9=ints(enl(E1,2,(-5,-3))); B11=ints(enl(E3,Fr(1,2),(-2,0)))
assert B9==[(-1,-1),(3,-1),(-1,1)] and B11==[(-3,2),(-1,2),(-1,1)] and tr([(2,5)],(3,-4))==[(5,1)] and enl([(3,2)],3)==[(9,6)]
te=T("Translations & enlargements","G7, G24",["translate","enlarge"],"U196 U519",
 G=[(side("Describe fully the single transformation that maps A onto B.",grid(T2,tr(T2,(-4,-3)))),"Translation by the vector "+vec(-4,-3)),
    ("The point (2, 5) is translated by the vector "+vec(3,-4)+". Write the coordinates of its image.","(5, 1)")],
 R=[(side("Describe fully the single transformation that maps A onto B.",grid(E1,B9)),"Enlargement, scale factor 2, centre (−5, −3)"),
    ("The point (3, 2) is enlarged by scale factor 3, centre (0, 0). Write the coordinates of its image.","(9, 6)")],
 K=[(side("Describe fully the single transformation that maps A onto B.",grid(E3,B11)),"Enlargement, scale factor ½, centre (−2, 0)"),
    ("A rectangle 3 cm by 5 cm is enlarged by scale factor 4. Work out the perimeter and the area of the new rectangle.","12 cm by 20 cm: perimeter 64 cm, area 240 cm²")],grow=(1,1,1))
# ---------- similar shapes
deabc=re.sub(r'<p style.*?</p>','',H8.deabc()).replace('max-width: 230px','max-width: 175px')
small=tri([(0,0),(4,0),(0,3)],sides={0:"4 cm",2:"3 cm"},right=0,W=100,H=74,label="Small triangle")
big=tri([(0,0),(4,0),(0,3)],sides={0:"x",2:"9 cm"},right=0,W=150,H=110,label="Large triangle")
assert Fr(10,4)*6==15 and 4*3==12 and Fr(6,3)!=Fr(8,5) and 21*20/100==4.2
si=T("Similar shapes","G19, R12",["similar"],"U551 U578",
 G=[("Two similar rectangles measure 4 cm by 6 cm and 10 cm by x cm. Find x.","Scale factor 2.5: x = 15"),
    ("A side of 5 cm becomes 20 cm in a similar shape. What is the scale factor?","4")],
 R=[("The triangles are similar. Find x.<br>"+row(small,big),"Scale factor 3: x = 12 cm"),
    ("Are rectangles 3 cm by 5 cm and 6 cm by 8 cm similar? Give a reason.","No: 6 ÷ 3 = 2 but 8 ÷ 5 = 1.6")],
 K=[("DE is parallel to BC. AD = 4 cm, AB = 10 cm and DE = 6 cm. Find BC.<br>"+deabc,"Scale factor 10 ÷ 4 = 2.5: BC = 15 cm"),
    ("A model car is built to a scale of 1 : 20. The model is 21 cm long. How long is the real car, in metres?","21 × 20 = 420 cm = 4.2 m")],grow=(0.55,1.4,1.5),weight=1.15)
# ---------- congruence
shapes=row(*[capt(netlab({c:"" for c in cs},r,c,u=14,label="Shape "+n),n) for n,cs,r,c in [("A",[(0,0),(1,0),(1,1)],2,2),("B",[(0,0),(0,1)],1,2),("C",[(0,0),(0,1),(1,1)],2,2),("D",[(0,0),(0,1),(0,2)],1,3)]],gap=18)
co=T("Congruence","G5, G7",["congruent"],"U790 U866",
 G=[("Which two shapes are congruent?<br>"+shapes,"A and C (C is A rotated)"),
    ("Triangle P has sides 3, 4 and 5 cm. Triangle Q has sides 6, 8 and 10 cm. Are they congruent? Explain.","No: same shape but a different size (they are similar)")],
 R=[("Two triangles each have sides of 5 cm and 7 cm with an angle of 40° between them. Are they congruent? Give the condition.","Yes: SAS"),
    ("Two right-angled triangles each have a hypotenuse of 10 cm and another side of 6 cm. Are they congruent? Give the condition.","Yes: RHS")],
 K=[("ABCD is a parallelogram. Prove that triangles ABD and CDB are congruent.","AB = CD and AD = CB (opposite sides of a parallelogram), BD is shared: SSS"),
    ("Two triangles both have angles of 50° and 60° and a side of 8 cm. Explain why they might not be congruent.","The 8 cm sides may not match: one could be opposite the 50° angle and the other opposite the 60° angle")],grow=(1.1,1,1),weight=0.9)
S["F3"]=dict(title="Transformations & similar shapes",pages=[[rr,te],[si,co]])
