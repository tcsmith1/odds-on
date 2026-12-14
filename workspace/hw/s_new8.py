import sys, itertools, math
from fractions import Fraction as Fr
sys.path.append('/home/claude/fw')
from sympy import symbols, expand, factor, simplify, sqrt as S_
from helpers import f, m, R
import fh
n,a,b,x,y=symbols('n a b x y')
S={}
def sp(e): return f"<sup>{e}</sup>"
def vec(p,q): return f'<span style="display: inline-flex; flex-direction: column; align-items: center; vertical-align: middle; line-height: 1.05; font-size: 0.9em; border-left: 1.5px solid currentColor; border-right: 1.5px solid currentColor; border-radius: 6px; padding: 0 5px; margin: 0 2px">{str(p).replace("-","−")}<br>{str(q).replace("-","−")}</span>'
def pt(p): return "(" + ", ".join(str(v).replace("-","−") for v in p) + ")"
def L(lst): return [q for q,_ in lst],[a_ for _,a_ in lst]
# ================= TRANSFORMATIONS =================
def tr(P,v): return [(x0+v[0],y0+v[1]) for x0,y0 in P]
def rx(P,k): return [(2*k-x0,y0) for x0,y0 in P]          # reflect in x = k
def ry(P,k): return [(x0,2*k-y0) for x0,y0 in P]          # reflect in y = k
def ryx(P): return [(y0,x0) for x0,y0 in P]
def rot(P,ang,c=(0,0)):  # ang = +90 anticlockwise, -90 clockwise, 180
    a0,b0=c; out=[]
    for x0,y0 in P:
        dx,dy=x0-a0,y0-b0
        if ang==90: out.append((a0-dy,b0+dx))
        elif ang==-90: out.append((a0+dy,b0-dx))
        else: out.append((a0-dx,b0-dy))
    return out
def enl(P,k,c=(0,0)): return [(c[0]+k*(x0-c[0]),c[1]+k*(y0-c[1])) for x0,y0 in P]
def grid(A,B,r=5,u=13,extra=()):
    return fh.plane(-r,r,-r,r,u=u,polys=[(A,"A","#E8E5DA"),(B,"B","#FFFFFF")]+list(extra),label="Shapes A and B on a grid",fs=9)
T1=[(1,1),(3,1),(1,2)]; T2=[(1,1),(2,1),(2,3),(1,3)]; T3=[(1,1),(3,1),(3,2),(2,2),(2,3),(1,3)]
GD=[(T1,rx(T1,0),"Reflection in the y-axis (x = 0)"),(T2,ry(T2,0),"Reflection in the x-axis (y = 0)"),(T1,rot(T1,-90),"Rotation 90° clockwise about (0, 0)"),
    (T3,tr(T3,(-4,-3)),f"Translation by the vector {vec(-4,-3)}"),(T2,rot(T2,180),"Rotation 180° about (0, 0)"),(tr(T1,(-4,0)),ryx(tr(T1,(-4,0))),"Reflection in the line y = x")]
G=[(grid(A_,B_,u=16),ans) for A_,B_,ans in GD]
G+=[(f"(2, 5) is translated by {vec(-3,4)}. Write the coordinates of the image.","(−1, 9)"),("(3, −1) is reflected in the x-axis. Write the image.","(3, 1)"),
    ("(3, −1) is reflected in the line y = x. Write the image.","(−1, 3)"),("(3, −1) is rotated 90° anticlockwise about (0, 0). Write the image.","(1, 3)"),
    ("(3, −1) is rotated 180° about (1, 1). Write the image.","(−1, 3)"),("Write the vector that translates (4, 1) to (−2, 3).",vec(-6,2))]
assert tr([(2,5)],(-3,4))==[(-1,9)] and ry([(3,-1)],0)==[(3,1)] and ryx([(3,-1)])==[(-1,3)] and rot([(3,-1)],90)==[(1,3)] and rot([(3,-1)],180,(1,1))==[(-1,3)]
E1=[(-3,-2),(-1,-2),(-3,-1)]; E2=[(-2,-2),(-1,-2),(-2,-1)]; E3=[(-4,4),(0,4),(0,2)]
ED=[(E1,enl(E1,2,(-5,-3)),"Enlargement, scale factor 2, centre (−5, −3)"),(E2,enl(E2,3,(-3,-3)),"Enlargement, scale factor 3, centre (−3, −3)"),
    (E3,enl(E3,Fr(1,2),(-2,0)),f"Enlargement, scale factor {f(1,2)}, centre (−2, 0)")]
ED=[(A_,[(int(p),int(q)) for p,q in B_],t) for A_,B_,t in ED]
for A_,B_,_ in ED: assert all(-5<=c<=5 for p in A_+B_ for c in p),B_
Rq=[(grid(A_,B_,u=13),t) for A_,B_,t in ED]
Rq+=[("(3, 2) is enlarged by scale factor 2, centre (1, 0). Write the image.","(5, 4)"),("(−1, 2) is enlarged by scale factor 3, centre (0, 0). Write the image.","(−3, 6)"),
     (f"(6, 4) is enlarged by scale factor {f(1,2)}, centre (2, 2). Write the image.","(4, 3)"),("A triangle of area 5 cm² is enlarged by scale factor 3. Work out its new area.","45 cm²"),
     ("A shape with perimeter 12 cm is enlarged by scale factor 2.5. Work out its new perimeter.","30 cm"),
     ("Which of (2, 2), (3, −3) and (0, 0) are invariant under a reflection in y = x?","(2, 2) and (0, 0)"),
     ("A shape is reflected in the x-axis, then in the y-axis. Describe the single transformation that has the same effect.","Rotation 180° about (0, 0)"),
     (f"A shape is translated by {vec(2,1)}, then by {vec(-5,3)}. Describe the single transformation.",f"Translation by {vec(-3,4)}"),
     ("Describe fully the transformation that maps (1, 2) to (2, 1), (3, 5) to (5, 3) and (−1, 4) to (4, −1).","Reflection in the line y = x")]
assert enl([(3,2)],2,(1,0))==[(5,4)] and enl([(-1,2)],3)==[(-3,6)] and enl([(6,4)],Fr(1,2),(2,2))==[(4,3)] and rx(ry([(2,3)],0),0)==rot([(2,3)],180)
K1=[(1,1),(3,1),(1,2)]; K2=[(2,2),(6,2),(6,6)]
KD=[(K1,enl(K1,-2),"Enlargement, scale factor −2, centre (0, 0)"),(K2,[(int(p),int(q)) for p,q in enl(K2,Fr(-1,2),(0,0))],f"Enlargement, scale factor −{f(1,2)}, centre (0, 0)")]
K=[(grid(A_,B_,u=13),t) for A_,B_,t in KD]
K+=[("(4, 2) is enlarged by scale factor −2, centre (1, 1). Write the image.","(−5, −1)"),
    ("A shape is rotated 90° clockwise about (0, 0), then reflected in the line y = x. Describe the single transformation that has the same effect.","Reflection in the y-axis"),
    ("A shape is reflected in x = 2, then in x = 5. Describe the single transformation that has the same effect.",f"Translation by {vec(6,0)}"),
    ("A shape is rotated 180° about (1, 0), then 180° about (3, 0). Describe the single transformation.",f"Translation by {vec(4,0)}"),
    ("(a, b) is reflected in the line y = −x. Write the image in terms of a and b.","(−b, −a)"),
    ("A shape of area 4 cm² is enlarged by scale factor −3. Work out the area of the image.","36 cm² (the area factor is (−3)² = 9)"),
    ("Explain why an enlargement with scale factor −1, centre (0, 0), has the same effect as a rotation of 180° about (0, 0).","Both send every point (x, y) to (−x, −y)"),
    ("A shape is rotated 90° about (2, 1). Which point is invariant?","(2, 1), the centre of rotation, only")]
assert enl([(4,2)],-2,(1,1))==[(-5,-1)] and ryx(rot([(2,3)],-90))==rx([(2,3)],0) and rx(rx([(1,4)],2),5)==tr([(1,4)],(6,0)) and rot(rot([(1,4)],180,(1,0)),180,(3,0))==tr([(1,4)],(4,0))
g,ga=L(G); r_,ra=L(Rq); k_,ka=L(K)
S["h-transform"]=dict(title="Transformations",cols=(3,3,2),fs=13.5,acols=(2,2,1),afs=12.5,grow=(1,1,1),pages=[("G",),("R","K")],
 codes=("U196 U799 U696","U519 U766","U134 U766"),
 ins=("Q1–6: describe fully the single transformation that maps A onto B (name it and give every detail). Q7–12: work out the image.","Q13–15: describe fully the transformation A → B. Then enlargements, combined transformations and invariant points.","Q25–26: describe fully A → B. Negative scale factors and combined transformations."),
 G=g,GA=ga,R=r_,RA=ra,K=k_,KA=ka)

# ================= ALGEBRAIC PROOF =================
G=[("Write an expression for any even number. Use n for an integer.","2n"),("Write an expression for any odd number.","2n + 1"),("n is an integer. Write the next two integers after n.","n + 1, n + 2"),
   ("Write an expression for any multiple of 5.","5n"),("Show that the sum of two even numbers 2n and 2m is even.","2n + 2m = 2(n + m)"),("Show that 3(2n + 4) is always a multiple of 6.","6n + 12 = 6(n + 2)"),
   ("Show that 4n + 6 is always even.","2(2n + 3)"),("Show that (n + 3)² − n² = 6n + 9","n² + 6n + 9 − n² = 6n + 9"),("Show that the sum of three consecutive integers is a multiple of 3.","n + (n + 1) + (n + 2) = 3(n + 1)"),
   ("Explain why 2n − 1 is always odd.","2n is even, and one less than an even number is odd"),("Show that 5(n + 2) − 5n is always 10.","5n + 10 − 5n = 10"),("Test n² + n for n = 1, 2 and 3. What do you notice?","2, 6, 12: always even")]
assert expand((n+3)**2-n**2)==6*n+9 and expand(5*(n+2)-5*n)==10
Rp=[("Prove that the sum of two consecutive odd numbers is a multiple of 4.","(2n + 1) + (2n + 3) = 4n + 4 = 4(n + 1)"),
    ("Prove that the product of two odd numbers is odd.","(2a + 1)(2b + 1) = 2(2ab + a + b) + 1"),("Prove that (n + 5)² − (n + 1)² is a multiple of 8.","8n + 24 = 8(n + 3)"),
    ("Prove that (2n + 1)² − (2n − 1)² is a multiple of 8.","8n"),("Prove that n² + n is always even.","n(n + 1): one of two consecutive integers is even"),
    ("Prove that the difference between the squares of two consecutive integers is odd.","(n + 1)² − n² = 2n + 1"),("Prove that (3n + 1)² − (3n − 1)² is a multiple of 12.","12n"),
    ("Prove that 2(n + 4) + 3(n − 2) − 5n is always 2.","2n + 8 + 3n − 6 − 5n = 2"),("Prove that the mean of three consecutive integers is the middle one.","(3n + 3) ÷ 3 = n + 1"),
    ("Prove that the sum of four consecutive integers is even.","4n + 6 = 2(2n + 3)"),("Prove that (n − 3)² + (n + 3)² is always even.","2n² + 18 = 2(n² + 9)"),
    ("Prove that the sum of the squares of two consecutive integers is odd.","2n² + 2n + 1 = 2(n² + n) + 1")]
assert expand((2*n+1)+(2*n+3))==4*n+4 and expand((2*a+1)*(2*b+1))==expand(2*(2*a*b+a+b)+1) and expand((n+5)**2-(n+1)**2)==8*n+24 and expand((2*n+1)**2-(2*n-1)**2)==8*n
assert expand((3*n+1)**2-(3*n-1)**2)==12*n and expand(2*(n+4)+3*(n-2)-5*n)==2 and expand((n-3)**2+(n+3)**2)==2*n**2+18 and expand(n**2+(n+1)**2)==2*n**2+2*n+1
K=[("Prove that the difference between the squares of any two odd numbers is a multiple of 4.","(2a + 1)² − (2b + 1)² = 4(a² + a − b² − b)"),
   ("Prove that (2n + 3)² − (2n − 3)² is a multiple of 12.","24n = 12(2n)"),("Prove that n³ − n is a multiple of 6 for every positive integer n.","(n − 1)n(n + 1): three consecutive integers include a multiple of 2 and a multiple of 3"),
   ("Prove that the product of two consecutive even numbers is a multiple of 8.","2n(2n + 2) = 4n(n + 1), and n(n + 1) is even"),("Prove that x² − 6x + 10 > 0 for all values of x.","(x − 3)² + 1 ≥ 1 > 0"),
   ("Prove that the sum of five consecutive integers is a multiple of 5.","5n + 10 = 5(n + 2)"),("Prove that (n + 1)² − (n − 1)² is a multiple of 4.","4n"),
   ("Prove that the square of any odd number is 1 more than a multiple of 8.","(2n + 1)² = 4n(n + 1) + 1, and 4n(n + 1) is a multiple of 8"),
   ("The nth term of a sequence is n² + 3n. Prove that every term is even.","n(n + 3): n and n + 3 have different parity, so one is even"),
   ("Prove that 3x² + 12x + 13 ≥ 1 for all values of x.","3(x + 2)² + 1 ≥ 1")]
assert expand((2*a+1)**2-(2*b+1)**2)==expand(4*(a**2+a-b**2-b)) and expand((2*n+3)**2-(2*n-3)**2)==24*n and expand(x**2-6*x+10)==expand((x-3)**2+1)
assert expand((2*n+1)**2)==expand(4*n*(n+1)+1) and expand(3*x**2+12*x+13)==expand(3*(x+2)**2+1) and expand(2*n*(2*n+2))==expand(4*n*(n+1))
g,ga=L(G); r_,ra=L(Rp); k_,ka=L(K)
S["h-algproof"]=dict(title="Algebraic proof",cols=(2,2,2),fs=13.5,acols=(2,2,2),afs=12.5,codes=("U582","U582","U582"),
 ins=("Use n for any integer: even 2n, odd 2n + 1, consecutive n, n + 1, n + 2.","Expand, simplify, then factorise to show the multiple. Write a conclusion.","Harder proofs. Every step must be shown, with a concluding sentence."),
 G=g,GA=ga,R=r_,RA=ra,K=k_,KA=ka)

# ================= ESTIMATION =================
G=[("Round 4.83 to 1 significant figure.","5"),("Round 0.0368 to 1 significant figure.","0.04"),("Round 7462 to 1 significant figure.","7000"),("Round 359 to 2 significant figures.","360"),
   ("6.8 × 3.1","7 × 3 = 21"),("49.6 × 2.08","50 × 2 = 100"),("812 ÷ 19.7","800 ÷ 20 = 40"),("3.14 × 9.8²","3 × 10² = 300"),
   (f"{f('4.9 + 3.2','0.48')}","8 ÷ 0.5 = 16"),(f"{R('24.6')}",f"{R(25)} = 5"),("61.3 × 0.52","60 × 0.5 = 30"),("297 × 41","300 × 40 = 12 000")]
Re=[(f"{f('19.6 × 3.04','0.211')}","20 × 3 ÷ 0.2 = 300"),(f"{R('63.8 + 35.7')}",f"{R(100)} = 10"),(f"{f('0.587 × 31.4','2.93')}","0.6 × 30 ÷ 3 = 6"),
    ("Estimate the area of a circle of radius 6.2 cm. Use π ≈ 3.","3 × 6² = 108 cm²"),("7.92³","8³ = 512"),("Estimate 4.7 × 8.6. Is your estimate an overestimate or an underestimate? Why?","5 × 9 = 45: overestimate, both numbers were rounded up"),
    ("Estimate 38.2 ÷ 8.3. Is your estimate an overestimate or an underestimate? Why?","40 ÷ 8 = 5: overestimate (bigger number ÷ smaller number)"),("Estimate the cost of 49 books at £5.95 each.","50 × £6 = £300"),
    (f"{f('2.03² × 98.6','5.1')}","4 × 100 ÷ 5 = 80"),(f"{f(1,'0.0213')}","1 ÷ 0.02 = 50"),(f"{R('8.2 × 1.9')}",f"{R(16)} = 4"),("A car travels 238 miles in 3.9 hours. Estimate its average speed.","240 ÷ 4 = 60 mph")]
K=[(f"Estimate (6.12 × 10{sp(3)}) × (2.9 × 10{sp(4)}). Give your answer in standard form.",f"6 × 3 × 10{sp(7)} = 1.8 × 10{sp(8)}"),
   ("Estimate the volume of a cylinder with radius 4.9 cm and height 10.3 cm.","3 × 5² × 10 = 750 cm³"),
   ("Without working it out, explain whether 29.7 × 0.48 is more or less than 15.","Less: 30 × 0.5 = 15 and both numbers were rounded up"),
   (f"Estimate {R(152)} to 1 decimal place.","12² = 144 and 13² = 169, so about 12.3"),
   ("A field measures 198 m by 62 m. One box of seed covers 380 m². Estimate the number of boxes needed.","200 × 60 ÷ 400 = 30 boxes"),
   (f"{f('8.93 × 0.0498','0.512 × 19.6')}","9 × 0.05 ÷ (0.5 × 20) = 0.045"),
   ("Estimate the number of seconds in a year. Give your answer in standard form to 1 significant figure.",f"60 × 60 × 24 × 365 ≈ 3 × 10{sp(7)}"),
   ("Estimate the mean of 48, 51, 62, 39 and 58 by rounding each to 1 significant figure.","(50 + 50 + 60 + 40 + 60) ÷ 5 = 52"),
   ("A right-angled triangle has shorter sides 4.1 cm and 2.9 cm. Estimate the length of its hypotenuse.",f"{R('16 + 9')} = 5 cm"),
   (f"{f(R('99.6') + ' + 2.03','0.397')}","(10 + 2) ÷ 0.4 = 30")]
assert 3*36==108 and 60*60*24*365>2.5e7 and abs(math.sqrt(152)-12.3)<0.05 and (10+2)/0.4==30 and 0.45/10==0.045
g,ga=L(G); r_,ra=L(Re); k_,ka=L(K)
S["h-estim"]=dict(title="Estimation",cols=(4,3,2),fs=14,acols=(4,3,2),codes=("U225","U225","U225"),
 ins=("Q1–4: round. Q5–12: estimate by rounding every number to 1 significant figure. Show the rounded calculation.","Estimate. Show the rounded calculation.","Exam-style estimation. Explain your reasoning where asked."),
 G=g,GA=ga,R=r_,RA=ra,K=k_,KA=ka)

# ================= GRAPH TRANSFORMATIONS =================
G=[("y = f(x) + 4","(3, 2)"),("y = f(x) − 5","(3, −7)"),("y = f(x + 2)","(1, −2)"),("y = f(x − 1)","(4, −2)"),("y = −f(x)","(3, 2)"),("y = f(−x)","(−3, −2)"),
   ("y = f(x) − 3","(2, 2)"),("y = f(x + 4)","(−2, 5)"),("y = −f(x)","(2, −5)"),("y = f(−x)","(−2, 5)"),
   ("Describe the transformation that maps y = f(x) onto y = f(x) + 6.",f"Translation by {vec(0,6)}"),("Describe the transformation that maps y = f(x) onto y = f(x − 3).",f"Translation by {vec(3,0)}")]
Rg=[(f"y = x² is translated by {vec(0,3)}. Write the equation of the new graph.","y = x² + 3"),(f"y = x² is translated by {vec(2,0)}. Write the equation of the new graph.","y = (x − 2)²"),
    (f"y = x² is translated by {vec(-1,4)}. Write the equation of the new graph.","y = (x + 1)² + 4"),("Describe the transformation that maps y = x² onto y = (x + 3)².",f"Translation by {vec(-3,0)}"),
    ("y = x³ is reflected in the x-axis. Write the equation of the new graph.","y = −x³"),("Write x² − 4x + 7 in the form (x − a)² + b. Hence describe the translation that maps y = x² onto y = x² − 4x + 7.",f"(x − 2)² + 3: translation by {vec(2,3)}"),
    ("Describe the transformation that maps y = f(x) onto y = −f(x).","Reflection in the x-axis"),("Describe the transformation that maps y = f(x) onto y = f(−x).","Reflection in the y-axis"),
    ("y = sin x has a maximum at (90°, 1). Write the maximum point of y = sin x + 1.","(90°, 2)"),("Describe the transformation that maps y = cos x onto y = cos(x − 90°).",f"Translation by {vec('90°',0)}"),
    ("y = f(x) has roots x = −1 and x = 4. Write the roots of y = f(x + 2).","x = −3 and x = 2"),("y = f(x) has roots x = −1 and x = 4. Write the roots of y = f(−x).","x = 1 and x = −4")]
assert expand((x-2)**2+3)==x**2-4*x+7
K=[("Find the translation that maps y = x² onto y = x² − 6x + 11.",f"(x − 3)² + 2: translation by {vec(3,2)}"),("y = f(x) has a turning point at (−2, 5). Write the turning point of y = −f(x) + 3.","(−2, −2)"),
   ("y = f(x) passes through (4, −3). Write the image of this point on y = f(x − 1) + 2.","(5, −1)"),("y = f(x) passes through (2, 1). Write the image of this point on y = f(−x) − 4.","(−2, −3)"),
   ("For 0° ≤ x ≤ 360°, write the coordinates of the maximum point of y = sin x + 3.","(90°, 4)"),("y = cos x is reflected in the x-axis. For 0° ≤ x ≤ 360°, write the coordinates of the minimum points.","(0°, −1) and (360°, −1)"),
   ("y = x² is translated onto y = x² − 8x + 20. Write the translation vector.",f"(x − 4)² + 4: {vec(4,4)}"),(f"y = 2{sp('x')} is translated by {vec(0,-3)}. Where does the new graph cross the y-axis, and what is its asymptote?","(0, −2); y = −3"),
   ("f(x) = x² + 2x. Show that f(x − 1) = x² − 1.","(x − 1)² + 2(x − 1) = x² − 2x + 1 + 2x − 2 = x² − 1"),
   ("y = (x + 2)² − 9 is reflected in the x-axis. Write the roots and the turning point of the new graph.","Roots x = 1 and x = −5; turning point (−2, 9)")]
assert expand((x-3)**2+2)==x**2-6*x+11 and expand((x-4)**2+4)==x**2-8*x+20 and expand((x-1)**2+2*(x-1))==x**2-1 and set(__import__('sympy').solve((x+2)**2-9,x))=={1,-5}
g,ga=L(G); r_,ra=L(Rg); k_,ka=L(K)
S["h-graphtrans"]=dict(title="Graph transformations",cols=(4,2,2),fs=14,acols=(4,2,2),codes=("U455","U455","U455"),
 ins=("Q1–6: y = f(x) has a turning point at (3, −2). Write the turning point of each graph. Q7–10: (2, 5) is on y = f(x). Write its image.","Equations of transformed graphs, and describing transformations.","Combined transformations and trig graphs."),
 G=g,GA=ga,R=r_,RA=ra,K=k_,KA=ka)

# ================= COUNTING =================
def cnt(it,cond=lambda t:True): return sum(1 for t in it if cond(t))
D=range(10)
G=[("A café has 3 starters and 4 mains. How many different starter-and-main meals are there?","12"),("A coin is flipped and a dice is rolled. How many outcomes are there?","12"),
   ("Ali has 5 shirts and 3 pairs of trousers. How many outfits can he make?","15"),("A PIN has 4 digits from 0 to 9. How many PINs are possible?","10 000"),
   ("A code is 2 letters from A to Z. How many codes are possible?","676"),("Three dice are rolled. How many outcomes are there?","216"),
   ("In how many ways can the letters C, A, T be arranged?","6"),("In how many ways can 4 people stand in a line?","24"),
   ("How many 3-digit numbers can be made from the digits 1 to 9 if digits can repeat?","729"),("How many 3-digit codes can be made from the digits 1 to 5 if no digit is repeated?","60"),
   ("A menu has 4 starters, 5 mains and 3 desserts. How many three-course meals are there?","60"),("Two coins are flipped. List all the possible outcomes.","HH, HT, TH, TT (4)")]
assert len(list(itertools.permutations(range(1,6),3)))==60 and 9**3==729
Rc=[("How many 3-digit whole numbers are there (100 to 999)?","900"),("How many 3-digit whole numbers are even?","450"),("A code is 2 letters (A to Z) then 3 digits (0 to 9). How many codes are possible?","676 000"),
    ("In how many ways can 5 different books be arranged on a shelf?","120"),("A team of 10 chooses a captain and a vice-captain. In how many ways can this be done?","90"),
    ("A 4-digit PIN uses digits 0 to 9 with no digit repeated. How many PINs are possible?","5040"),("Using the digits 1 to 9 with no repeats, how many 3-digit numbers are greater than 500?","5 × 8 × 7 = 280"),
    ("A number plate is 2 letters (A to Z but not I or O) then 2 digits. How many plates are possible?","24² × 100 = 57 600"),("How many 2-digit numbers are odd?","45"),
    ("In how many ways can 2 friends be chosen from 5 if order does not matter?","10"),("Using 2, 4, 6 and 8 once each, how many 4-digit numbers are greater than 6000?","12"),
    ("6 people each shake hands once with everyone else. How many handshakes are there?","15")]
assert cnt(range(100,1000),lambda t:t%2==0)==450 and cnt(itertools.permutations(range(1,10),3),lambda t:t[0]*100+t[1]*10+t[2]>500)==280 and cnt(range(10,100),lambda t:t%2)==45
assert cnt(itertools.permutations([2,4,6,8]),lambda t:t[0]*1000+t[1]*100+t[2]*10+t[3]>6000)==12 and len(list(itertools.permutations(range(10),4)))==5040
K=[("A code is 3 different letters from A to E, then 2 different digits from 1 to 4. How many codes are possible?","5 × 4 × 3 × 4 × 3 = 720"),
   ("How many 4-digit numbers have every digit even?","4 × 5 × 5 × 5 = 500"),("How many 3-digit numbers are multiples of 5?","180"),
   ("In how many ways can the letters of MATHS be arranged if M must be first?","24"),("A café has n starters and 4 mains. There are 28 possible two-course meals. Find n.","n = 7"),
   ("A password is 2 letters (A to Z, can repeat) then 3 digits (0 to 9, no repeats). How many passwords are possible?","676 × 720 = 486 720"),
   ("How many 3-digit numbers have digits that add up to 3?","6 (102, 111, 120, 201, 210, 300)"),("A 3-digit number is chosen at random. What is the probability that it is a multiple of 5?",f"{f(180,900)} = {f(1,5)}"),
   ("In how many ways can 6 runners finish 1st, 2nd and 3rd?","6 × 5 × 4 = 120"),("How many 2-digit numbers have two different digits?","81")]
assert cnt(range(1000,10000),lambda t:all(int(c)%2==0 for c in str(t)))==500 and cnt(range(100,1000),lambda t:t%5==0)==180 and cnt(range(100,1000),lambda t:sum(map(int,str(t)))==3)==6 and cnt(range(10,100),lambda t:str(t)[0]!=str(t)[1])==81
g,ga=L(G); r_,ra=L(Rc); k_,ka=L(K)
S["h-counting"]=dict(title="Counting outcomes (the product rule)",cols=(2,2,2),fs=13,acols=(3,2,2),codes=("U369","U369","U369"),
 ins=("Multiply the number of choices at each stage.","Think about any restrictions first, then multiply.","Exam-style counting, including a probability."),
 G=g,GA=ga,R=r_,RA=ra,K=k_,KA=ka)

# ================= SIMILAR SHAPES =================
def deabc():
    W,H=230,140; A=(30,125); B=(200,125); C=(95,15); D=(A[0]+0.4*(B[0]-A[0]),A[1]+0.4*(B[1]-A[1])); E=(A[0]+0.4*(C[0]-A[0]),A[1]+0.4*(C[1]-A[1]))
    t=lambda P,s,dx,dy:f'<text x="{P[0]+dx:.1f}" y="{P[1]+dy:.1f}" font-family="Inter, sans-serif" font-size="13" font-weight="700" text-anchor="middle" fill="#16181D">{s}</text>'
    b=f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="none" stroke="#16181D" stroke-width="1.8"/><line x1="{D[0]:.1f}" y1="{D[1]:.1f}" x2="{E[0]:.1f}" y2="{E[1]:.1f}" stroke="#16181D" stroke-width="1.8"/>'
    b+=t(A,"A",-10,4)+t(B,"C",10,4)+t(C,"B",0,-6)+t(D,"E",0,16)+t(E,"D",-10,0)
    return f'<div style="display: flex; flex-direction: column; gap: 3px; align-items: center"><svg viewBox="0 0 {W} {H}" width="100%" style="max-width: {W}px" role="img" aria-label="Triangle ABC with DE parallel to BC">{b}</svg><p style="margin: 0; font-size: 11.5px; color: #4A4E57">Q1–3: DE is parallel to BC. D is on AB and E is on AC.</p></div>'
G=[("AD = 4 cm, AB = 10 cm and DE = 6 cm. Find BC.","15 cm"),("AE = 3 cm, AC = 12 cm and BC = 20 cm. Find DE.","5 cm"),("AD = 5 cm, DB = 3 cm and DE = 10 cm. Find BC.","16 cm"),("Two similar rectangles measure 4 cm by 6 cm and 10 cm by x cm. Find x.","15"),("Two similar triangles have sides 3, 4, 5 and 9, 12, x. Find x.","15"),
   ("A side of 5 cm becomes 20 cm in a similar shape. What is the scale factor?","4"),("Two shapes are similar with scale factor 3. A side of the small shape is 7 cm. Find the matching side.","21 cm"),
   ("The large shape is 1.5 times the size of the small one. A side of the large shape is 18 cm. Find the matching side on the small shape.","12 cm"),
   ("Shape A has perimeter 20 cm. Shape B is similar and 2.5 times larger. Find the perimeter of B.","50 cm"),
   
   ("Are rectangles 3 cm by 5 cm and 6 cm by 8 cm similar? Give a reason.","No: 6 ÷ 3 = 2 but 8 ÷ 5 = 1.6"),("Two triangles are similar. One has angles 40° and 60°. What is the third angle of the other?","80°"),
   ("A model car is built to a scale of 1 : 20. The model is 21 cm long. How long is the real car in metres?","4.2 m")]
Rs=[("Lengths are multiplied by 3. What are areas multiplied by?","9"),("Lengths are multiplied by 2. What are volumes multiplied by?","8"),
    ("Shape A has area 5 cm². Similar shape B has lengths 4 times longer. Find the area of B.","80 cm²"),("A solid has volume 10 cm³. A similar solid has lengths twice as long. Find its volume.","80 cm³"),
    ("Two similar shapes have areas in the ratio 4 : 25. Find the ratio of their lengths.","2 : 5"),("Two similar solids have volumes in the ratio 8 : 27. Find the ratio of their lengths.","2 : 3"),
    ("Similar cylinders have heights 6 cm and 9 cm. The small one has volume 120 cm³. Find the volume of the large one.","120 × 1.5³ = 405 cm³"),
    ("Similar cones have surface areas 20 cm² and 45 cm². The small cone is 8 cm tall. How tall is the large cone?","k² = 2.25, k = 1.5: 12 cm"),
    ("Similar jugs hold 1 litre and 8 litres. The small jug is 12 cm tall. How tall is the large jug?","k = 2: 24 cm"),
    ("A map has scale 1 : 50 000. A lake has area 3 cm² on the map. Find its real area in km².","3 × 50 000² cm² = 0.75 km²"),
    ("Two similar solids have surface areas 50 cm² and 200 cm². The small one has volume 30 cm³. Find the volume of the large one.","k = 2: 240 cm³"),
    ("Two similar solids have volumes 54 cm³ and 250 cm³. The large one has surface area 100 cm². Find the surface area of the small one.",f"k = {f(5,3)}: 100 × {f(9,25)} = 36 cm²")]
assert 120*Fr(3,2)**3==405 and 3*50000**2/1e10==0.75 and 100*Fr(9,25)==36
K=[("Two similar bottles are 15 cm and 25 cm tall. The large bottle holds 1.5 litres. How many millilitres does the small bottle hold?",f"1500 × ({f(3,5)})³ = 324 ml"),
   ("Two similar triangles have areas 18 cm² and 50 cm². The small one has a base of 6 cm. Find the base of the large one.",f"k = {f(5,3)}: 10 cm"),
   ("A cone is cut parallel to its base, halfway up. What fraction of the original volume is the small top cone?",f"({f(1,2)})³ = {f(1,8)}"),
   ("Shape B is similar to shape A. Its area is 44% greater. By what percentage are its lengths greater?","k² = 1.44, k = 1.2: 20%"),
   ("Solid B is similar to solid A and has 27 times the volume. A has surface area 40 cm². Find the surface area of B.","k = 3: 360 cm²"),
   ("A model boat is built to a scale of 1 : 25. The model's sail has area 80 cm². Find the area of the real sail in m².","80 × 625 = 50 000 cm² = 5 m²"),
   ("Two similar solids have volumes in the ratio 64 : 125. The small one has surface area 48 cm². Find the surface area of the large one.",f"k = {f(5,4)}: 75 cm²"),
   ("A 6 cm by 9 cm rectangle is enlarged to a similar rectangle with area 216 cm². Find its dimensions.","Area factor 4, k = 2: 12 cm by 18 cm"),
   ("In triangle ABC, DE is parallel to BC. AD = x cm, DB = 6 cm, DE = 4 cm and BC = 10 cm. Find x.",f"{f('x','x + 6')} = {f(4,10)}, x = 4"),
   ("Two similar cuboids have volumes 40 cm³ and 135 cm³. The small one is 4 cm long. Find the length of the large one.",f"k³ = {f(27,8)}, k = 1.5: 6 cm")]
assert 1500*Fr(27,125)==324 and 48*Fr(25,16)==75 and 80*625/1e4==5
g,ga=L(G); r_,ra=L(Rs); k_,ka=L(K)
S["h-similar"]=dict(title="Similar shapes: length, area & volume",cols=(1,2,2),fs=13.5,acols=(3,2,2),pre={"G":deabc()},prew=250,split={"G":3},cols2={"G":3},pages=[("G","R"),("K",)],grow=(1,1,1),
 codes=("U551 U578","U630 U110","U110"),
 ins=("Find the scale factor first. Length scale factor k.","Area scale factor k², volume scale factor k³.","Exam-style: find k from areas or volumes first."),
 G=g,GA=ga,R=r_,RA=ra,K=k_,KA=ka)

# ================= PROPERTIES OF SHAPES =================
G=[("How many lines of symmetry does a rhombus have?","2"),("What is the order of rotational symmetry of a parallelogram?","2"),("Name a quadrilateral with exactly one pair of parallel sides.","Trapezium"),
   ("Which quadrilaterals have diagonals that cross at right angles?","Square, rhombus, kite"),("How many lines of symmetry does a regular hexagon have?","6"),("What is the order of rotational symmetry of an equilateral triangle?","3"),
   ("How many faces, edges and vertices does a triangular prism have?","5 faces, 9 edges, 6 vertices"),("How many faces, edges and vertices does a square-based pyramid have?","5 faces, 8 edges, 5 vertices"),
   ("Name the 3D shape with 6 square faces.","Cube"),("Describe an isosceles triangle.","Two equal sides and two equal angles"),("How many lines of symmetry does a kite have?","1"),
   ("Name a quadrilateral with all sides equal but no right angles.","Rhombus")]
Rp=[("A rhombus is a square.","Sometimes"),("A square is a rhombus.","Always"),("A parallelogram has a line of symmetry.","Sometimes (a rectangle or rhombus does)"),
    ("The diagonals of a rectangle are equal in length.","Always"),("The diagonals of a parallelogram bisect each other.","Always"),("A triangle has exactly two lines of symmetry.","Never"),
    ("An isosceles triangle is right-angled.","Sometimes"),("A quadrilateral has exactly three right angles.","Never (the fourth angle would also be 90°)"),
    ("How many faces, edges and vertices does a hexagonal prism have?","8 faces, 18 edges, 12 vertices"),("For an octagonal prism, work out faces + vertices − edges.","10 + 16 − 24 = 2"),
    ("A quadrilateral's diagonals are equal and bisect each other at right angles. Name it.","Square"),("Name the quadrilateral with one line of symmetry, perpendicular diagonals and no parallel sides.","Kite")]
K=[("ABCD is a parallelogram. Angle A = 3x and angle B = 2x + 30°. Find x and show that ABCD is a rectangle.","3x + 2x + 30 = 180, x = 30: every angle is 90°"),
   ("Kite ABCD has AB = AD. Angle BAD = 70° and angle BCD = 50°. Find angle ABC.","(360 − 120) ÷ 2 = 120°"),("A rhombus has diagonals of 10 cm and 24 cm. Find its side length.","√(5² + 12²) = 13 cm"),
   ("A rhombus has diagonals of 10 cm and 24 cm. Find its area.","½ × 10 × 24 = 120 cm²"),("Explain why the diagonals of a rhombus meet at right angles.","The four triangles are congruent (SSS), so the four angles at the centre are equal: 360 ÷ 4 = 90°"),
   ("A pyramid has a base with n sides. Write expressions for its number of faces, edges and vertices.","n + 1 faces, 2n edges, n + 1 vertices"),("A prism has 24 edges. How many faces and vertices does it have?","n = 8: 10 faces, 16 vertices"),
   ("A regular polygon has rotational symmetry of order 9. Find its exterior angle.","360 ÷ 9 = 40°"),("A parallelogram has sides 8 cm and 5 cm and an angle of 60°. Find its area to 1 decimal place.","8 × 5 × sin 60° = 34.6 cm²"),
   ("ABCD is an isosceles trapezium with AB parallel to DC and AD = BC. Angle DAB = 65°. Find the other three angles.","B = 65°, C = 115°, D = 115°")]
assert round(40*math.sin(math.radians(60)),1)==34.6 and math.hypot(5,12)==13
g,ga=L(G); r_,ra=L(Rp); k_,ka=L(K)
S["h-shapes"]=dict(title="Properties of shapes",cols=(3,3,2),fs=13,acols=(3,3,2),codes=("U121 U849 U719","U121 U719","U121"),
 ins=("Symmetry, quadrilaterals and 3D shapes.","Q13–20: always, sometimes or never true? Q21–24: answer the question.","Exam-style problems using shape properties."),
 G=g,GA=ga,R=r_,RA=ra,K=k_,KA=ka)

# ================= CONGRUENCE =================
G=[("Two triangles have all three sides equal. Which condition shows they are congruent?","SSS"),("Two sides and the angle between them are equal. Which condition?","SAS"),
   ("Two angles and a corresponding side are equal. Which condition?","ASA (or AAS)"),("Both have a right angle, equal hypotenuses and one other equal side. Which condition?","RHS"),
   ("Are two triangles with the same three angles always congruent? Explain.","No: they are similar but can be different sizes"),("Is 'two sides and a non-included angle' a congruence condition?","No"),
   ("Triangle 1: 5 cm, 7 cm with 40° between them. Triangle 2: 7 cm, 5 cm with 40° between them. Congruent? Which condition?","Yes, SAS"),
   ("Triangle 1 has sides 6, 8, 10. Triangle 2 has sides 10, 6, 8. Congruent? Which condition?","Yes, SSS"),
   ("Triangle 1: angles 50° and 60° with 4 cm between them. Triangle 2: angles 60° and 50° with 4 cm between them. Congruent?","Yes, ASA"),
   ("Both triangles are right-angled with hypotenuse 10 cm and another side 6 cm. Congruent? Which condition?","Yes, RHS"),
   ("Both triangles have angles 40°, 60° and 80°. Must they be congruent?","No (no sides are known)"),("Triangles with sides 4, 5, 6 and 4, 5, 7. Congruent?","No: the third sides differ")]
Rk=[("ABCD is a square. Prove that triangles ABC and ADC are congruent.","AB = AD, BC = DC, AC is common: SSS"),("ABCD is a parallelogram. Prove that triangles ABC and CDA are congruent.","AB = CD, BC = DA, AC is common: SSS"),
    ("AB and CD cross at M, the midpoint of both. Prove that triangles AMC and BMD are congruent.","AM = BM, CM = DM, vertically opposite angles at M are equal: SAS"),
    ("In triangle ABC, AB = AC and M is the midpoint of BC. Prove that triangles ABM and ACM are congruent.","AB = AC, BM = CM, AM is common: SSS"),
    ("Kite ABCD has AB = AD and CB = CD. Prove that triangles ABC and ADC are congruent.","AB = AD, CB = CD, AC is common: SSS"),
    ("AB is parallel to DC and AB = DC. The diagonals AC and BD meet at X. Prove that triangles ABX and CDX are congruent.","Alternate angles are equal twice, and AB = CD: ASA"),
    ("Triangles PQR and XYZ are congruent. PQ = 7 cm, angle Q = 50° and YZ = 9 cm. Find XY and angle Y.","XY = 7 cm, angle Y = 50°"),("ABC is congruent to DEF. AB = 2x + 1 and DE = 11. Find x.","x = 5"),
    ("Two congruent triangles have matching angles 3y − 10 and 2y + 15. Find y.","y = 25"),("Explain why any two equilateral triangles with side 6 cm are congruent.","All three sides are equal: SSS"),
    ("Two triangles each have angles 30° and 70°, with a 5 cm side opposite the 30° angle. Are they congruent?","Yes: AAS"),("Are triangles with sides 5, 5, 8 and 5, 8, 5 congruent?","Yes, SSS")]
K=[("ABCD is a parallelogram with diagonals meeting at X. Prove that the diagonals bisect each other.","Triangles ABX and CDX: AB = CD and two pairs of alternate angles, so ASA; AX = CX and BX = DX"),
   ("Prove that the base angles of an isosceles triangle are equal.","Join A to M, the midpoint of BC: triangles ABM and ACM are congruent (SSS), so angle B = angle C"),
   ("Prove that the diagonals of a rhombus cross at right angles.","The four triangles are congruent (SSS), so the four angles at the centre are equal and add to 360°: each is 90°"),
   ("Kite ABCD has AB = AD and CB = CD. Prove that AC bisects angle BAD.","Triangles ABC and ADC are congruent (SSS), so angle BAC = angle DAC"),
   ("ABC is equilateral. D, E and F are on AB, BC and CA with AD = BE = CF. Prove that DEF is equilateral.","Triangles ADF, BED and CFE are congruent (SAS: 60° between equal sides), so DF = ED = FE"),
   ("ABCD is a square. E is on BC and F is on CD with BE = CF. Prove that AE = BF.","Triangles ABE and BCF: AB = BC, angle B = angle C = 90°, BE = CF: SAS, so AE = BF"),
   ("Circles with centres A and B meet at P and Q. Prove that triangles APB and AQB are congruent.","AP = AQ (radii), BP = BQ (radii), AB is common: SSS"),
   ("P lies on the perpendicular bisector of AB, which meets AB at M. Prove that PA = PB.","Triangles PMA and PMB: AM = BM, 90° angles at M, PM is common: SAS"),
   ("PQRS is a rhombus with sides 2x + 3 and 15 − x. Find the side length.","x = 4: 11"),("Triangles ABC and PQR are congruent. AB = x + 5, PQ = 3x − 1, BC = 2y and QR = y + 4. Find x and y.","x = 3, y = 4")]
g,ga=L(G); r_,ra=L(Rk); k_,ka=L(K)
S["h-congruence"]=dict(title="Congruent triangles",cols=(3,2,2),fs=13.5,acols=(2,2,1),afs=12.5,grow=(1,1,1),pages=[("G","R"),("K",)],codes=("U790 U866","U866 U887","U887"),
 ins=("Learn SSS, SAS, ASA (or AAS) and RHS.","Q13–18: prove. State the three facts and the condition. Q19–24: use congruence.","Geometric proofs using congruent triangles."),
 G=g,GA=ga,R=r_,RA=ra,K=k_,KA=ka)
