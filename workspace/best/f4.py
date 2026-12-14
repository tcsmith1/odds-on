from bgen import T
from fh import tbl
from geo import sketch
from draw import curve, side, row, capt
from sympy import symbols, solve, Eq, factor
x=symbols('x'); TIER="F"; S={}
q=lambda v:v*v-2*v-3
G1=curve(q,-2,4,-5,5,u=13,label="Graph of y = x² − 2x − 3")
assert [v*v-3 for v in range(-3,4)]==[6,1,-2,-3,-2,1,6] and sorted(solve(x**2-2*x-3))==[-1,3] and sorted(solve(x**2-2*x-8))==[-2,4]
assert sorted(solve(x**2+5*x+6))==[-3,-2] and solve(x**2+4*x-21)==[-7,3]
blank=lambda xs:tbl(["x"]+[str(v).replace("-","−") for v in xs],[["y"]+[""]*len(xs)],fs=12)
qg=T("Quadratic graphs","A11, A12, A18",["quadgraph","quad_solve"],"U989 U667 U228",
 G=[("Complete the table of values for y = x² − 3<br>"+blank(range(-3,4)),"6, 1, −2, −3, −2, 1, 6"),
    (side("The graph of y = x² − 2x − 3 is drawn. Write down the roots of x² − 2x − 3 = 0",G1,w=120),"x = −1 and x = 3")],
 R=[("Use the graph in Q2 to write down the coordinates of the turning point.","(1, −4)"),
    ("Solve x² + 5x + 6 = 0 by factorising.","(x + 2)(x + 3) = 0: x = −2 or x = −3")],
 K=[("Use the graph in Q2 to solve x² − 2x − 3 = 5","x = −2 or x = 4"),
    ("A rectangle has length (x + 4) cm and width x cm. Its area is 21 cm². Form and solve an equation to find x.","x² + 4x − 21 = 0, (x + 7)(x − 3) = 0, x = 3")],grow=(1.3,0.8,0.9))
sk=lambda f,lab:capt(sketch(f,W=62,H=54,label="Sketch "+lab),lab)
four=row(sk(lambda v:2*v+1,"A"),sk(lambda v:v*v-2,"B"),sk(lambda v:v**3/3,"C"),sk(lambda v:1/v if abs(v)>0.05 else None,"D"),gap=8)
G11=curve(lambda v:v**3-4*v,-3,3,-6,6,u=11,label="Graph of y = x³ − 4x")
assert sorted(solve(x**3-4*x))==[-2,0,2] and [v**3 for v in range(-2,3)]==[-8,-1,0,1,8] and [12//v for v in (1,2,3,4,6,12)]==[12,6,4,3,2,1]
gs=T("Cubic & reciprocal graphs","A12, A14",["graph_shape"],"U980 U593 U310",
 G=[("Match each equation to its graph: y = x², y = x³, y = 2x + 1, y = 1/x<br>"+four,"A: y = 2x + 1; B: y = x²; C: y = x³; D: y = 1/x"),
    ("Complete the table of values for y = x³<br>"+blank(range(-2,3)),"−8, −1, 0, 1, 8")],
 R=[("Complete the table of values for y = 12/x<br>"+tbl(["x","1","2","3","4","6","12"],[["y"]+[""]*6],fs=12),"12, 6, 4, 3, 2, 1"),
    ("Explain why the graph of y = 1/x has no point where x = 0.","You cannot divide by 0, so y is not defined at x = 0")],
 K=[(side("The graph of y = x³ − 4x is drawn. Use it to solve x³ − 4x = 0",G11,w=110),"x = −2, 0, 2"),
    ("For y = 1/x with x &gt; 0, what happens to y as x gets bigger? Will y ever reach 0?","y gets smaller and closer to 0, but never reaches 0")],grow=(1.15,0.9,1.3),weight=1.08)
skA=capt(sketch(lambda v:v,xr=(0,3),yr=(0,3),W=74,H=60,label="Straight line through the origin"),"A"); skB=capt(sketch(lambda v:1/v if v>0.15 else None,xr=(0,3),yr=(0,3),W=74,H=60,label="Curve y = k over x"),"B"); skC=capt(sketch(lambda v:0.5*v+1,xr=(0,3),yr=(0,3),W=74,H=60,label="Straight line with intercept"),"C")
assert 4*6/3==8 and 2*60/40==3 and 30/5==6 and 36/4==9 and 36/3==12 and (12*15-12*5)/10==12
ip=T("Inverse proportion","R10, R13, R14",["inv_prop"],"U357 U364 U238",
 G=[("4 people take 6 days to paint a house. How many days would 3 people take, working at the same rate?","4 × 6 = 24 person-days: 8 days"),
    ("A journey takes 2 hours at 60 mph. How long would it take at 40 mph?","120 miles ÷ 40 = 3 hours")],
 R=[("y is inversely proportional to x. When x = 2, y = 15. Find y when x = 5.","xy = 30: y = 6"),
    ("Which graph shows y inversely proportional to x?<br>"+row(skA,skB,skC,gap=8),"B")],
 K=[("y = 36/x. Is y directly or inversely proportional to x? Find y when x = 4, and x when y = 3.","Inversely; y = 9; x = 12"),
    ("12 machines can finish an order in 15 hours. After 5 hours, 2 machines break down. How many more hours will the rest take to finish?","180 machine-hours; 60 done; 120 ÷ 10 = 12 hours")],grow=(1,1.2,1))
a,c,y=symbols('a c y')
assert solve([2*a+3*c-36,a+4*c-33],[a,c])=={a:9,c:6} and solve([3*x+2*y-16,x-2*y],[x,y])=={x:4,y:2} and solve([2*x+3*y-12,3*x+2*y-13],[x,y])=={x:3,y:2}
G24=_g=__import__('fh').plane(-1,4,-1,6,u=14,lines=[(-1,0,4,5,""),(1,5,4,-1,"")],label="Lines y = x + 1 and y = 7 − 2x",fs=8.5)
si=T("Simultaneous equations","A19",["simul"],"U760 U137 U836",
 G=[("Solve: x + y = 10 and x − y = 4","x = 7, y = 3"),("Solve: 2x + y = 11 and x + y = 7","x = 4, y = 3")],
 R=[("Solve: 3x + 2y = 16 and x − 2y = 0","x = 4, y = 2"),("Solve: 2x + 3y = 12 and 3x + 2y = 13","x = 3, y = 2")],
 K=[("2 adult tickets and 3 child tickets cost £36. 1 adult ticket and 4 child tickets cost £33. Find the cost of each ticket.","Adult £9, child £6"),
    (side("The lines y = x + 1 and y = 7 − 2x are drawn. Use them to solve the simultaneous equations.",G24,w=110),"x = 2, y = 3")],grow=(0.6,0.7,1.4),weight=0.95)
S["F4"]=dict(title="Graphs & simultaneous equations",pages=[[qg,gs],[ip,si]])
