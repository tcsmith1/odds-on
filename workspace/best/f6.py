import math
from fractions import Fraction as Fr
from bgen import T
from fh import tbl, frac
from geo import vgrid, tri
from draw import scale, angle_fig, side
from s_new8 import vec
TIER="F"; S={}
h=frac(Fr(1,2))
me=T("Reading scales & measuring","G15, N13",["measure"],"U102 U447",
 G=[("Read the scale.<br>"+scale(0,50,10,2,36,"ml"),"36 ml"),
    ("Estimate the height of a classroom door, in metres.","About 2 m (accept 1.8 m to 2.5 m)")],
 R=[("Read the scale.<br>"+scale(2,3,0.5,0.1,2.7,"kg"),"2.7 kg"),
    ("Read the thermometer.<br>"+scale(-10,10,5,1,-3,"°C"),"−3 °C")],
 K=[("Read the scale. How many more millilitres are needed to make 2 litres?<br>"+scale(0,2,1,0.25,1.75,"litres"),"1.75 litres; 250 ml more"),
    ("Use a protractor to measure the angle.<br>"+angle_fig(128),"128° (accept 126° to 130°)")],grow=(1,1,1.2))
assert (6-2)*180==720 and 360/5==72 and 360/(180-150)==12 and (540-330)/3==70
po=T("Angles in polygons & angle words","G1, G3, G4",["polygons"],"U427 U447",
 G=[("What is the name for an angle greater than 180° but less than 360°?","Reflex"),
    ("Two lines meet at a right angle. What word describes the two lines?","Perpendicular")],
 R=[("Work out the sum of the interior angles of a hexagon.","4 × 180 = 720°"),
    ("Work out the size of each exterior angle of a regular pentagon.","360 ÷ 5 = 72°")],
 K=[("Each interior angle of a regular polygon is 150°. How many sides does it have?","Exterior angle 30°: 360 ÷ 30 = 12 sides"),
    ("A pentagon has angles x, 2x, 100°, 110° and 120°. Work out x.","3x + 330 = 540, x = 70°")],grow=(0.9,0.9,1))
V=vgrid([(1,1,4,3,"a",-8,-10)],nx=6,ny=4,u=22,id_="va")
assert (2+1,5-3)==(3,2) and (6,-3)==(3*2,3*-1) and (2*4-3,2*1+2)==(5,4) and (1+4-2,2-3+5)==(3,4) and (2*-1-2,2*3-1)==(-4,5)
ve=T("Column vectors","G24, G25",["vectors"],"U632 U903 U564",
 G=[(side("Write vector a as a column vector.",V,w=150),vec(3,2)),
    ("a = "+vec(2,5)+" and b = "+vec(1,-3)+". Work out a + b.",vec(3,2))],
 R=[("a = "+vec(2,-1)+". Work out 3a.",vec(6,-3)),
    ("a = "+vec(4,1)+" and b = "+vec(3,-2)+". Work out 2a − b.",vec(5,4))],
 K=[("P is the point (1, 2). P is translated by "+vec(4,-3)+", then by "+vec(-2,5)+". Write the final coordinates, and the single vector for the whole move.","(3, 4); "+vec(2,2)),
    ("a = "+vec(2,1)+" and b = "+vec(-1,3)+". Find the vector c so that a + c = 2b.",vec(-4,5))],grow=(1.1,1,1.1))
r3=frac(Fr(1,2)).replace("1","√3",1)
tb=tbl(["","0°","30°","45°","60°","90°"],[["sin","","","","",""],["cos","","","","",""],["tan","","","","","—"]],fs=11.5)
tr30=tri([(0,0),(math.sqrt(3),0),(math.sqrt(3),1)],sides={1:"x",2:"10 cm"},angles={0:"30°"},right=1,W=170,H=100,label="Right-angled triangle")
assert abs(10*math.sin(math.radians(30))-5)<1e-9
et=T("Exact trig values","G21",["exact_trig"],"U627",
 G=[("Write down the value of sin 30°.",h),("Write down the values of tan 45° and cos 0°.","1 and 1")],
 R=[("Complete the table of exact values.<br>"+tb,"sin: 0, ½, √2/2, √3/2, 1 · cos: 1, √3/2, √2/2, ½, 0 · tan: 0, √3/3, 1, √3"),
    ("Which is bigger, sin 60° or cos 60°? Explain.","sin 60° = √3/2 ≈ 0.87, cos 60° = ½, so sin 60° is bigger")],
 K=[("Without a calculator, work out x.<br>"+tr30,"x = 10 × sin 30° = 5 cm"),
    ("Without a calculator, work out sin 30° + cos 60° + tan 45°.","½ + ½ + 1 = 2")],grow=(0.6,1.2,1.3))
S["F6"]=dict(title="Measures, angles, vectors & exact trig",pages=[[me,po],[ve,et]])
