from fractions import Fraction as Fr
from bgen import T
from fh import tbl, frac
from draw import side, svgwrap
from geo import axes
from sympy import symbols, expand, solve
x,a,b=symbols('x a b'); TIER="F"; S={}
assert expand(3*(x+4)-2*(x-1))==x+14 and solve([2*a-8,6-b],[a,b])=={a:4,b:6} and sorted(solve(x**2-4))==[-2,2]
id_=T("Expressions, equations & identities","A3, A6",["vocab"],"U613",
 G=[("Is each one an expression, an equation or a formula?<br>a) 3x + 2 &nbsp; b) 3x + 2 = 11 &nbsp; c) A = lw","a) Expression b) Equation c) Formula"),
    ("How many terms are in 4x² − 3y + 7? Write them down.","3 terms: 4x², −3y and 7")],
 R=[("Is 2(x + 3) = 2x + 6 an equation or an identity? Explain.","An identity: it is true for every value of x"),
    ("Show that 3(x + 4) − 2(x − 1) ≡ x + 14","3x + 12 − 2x + 2 = x + 14")],
 K=[("2(ax + 3) ≡ 8x + b. Find the values of a and b.","2ax + 6 ≡ 8x + b: a = 4, b = 6"),
    ("Is x² = 4 an identity? Explain your answer.","No: it is only true when x = 2 or x = −2")],grow=(1,1,1))
def nth(f,n): return [f(i) for i in range(1,n+1)]
assert nth(lambda n:n*n+1,6)==[2,5,10,17,26,37] and 3*2**4==48 and 5*2**6==320 and solve([a+b-7,a+2*b-11],[a,b])=={a:3,b:4}
sq=T("Special sequences","A24",["seq_special"],"U680 U958 U206",
 G=[("Write the next two terms of this Fibonacci-type sequence: 1, 1, 2, 3, 5, …","8, 13"),
    ("Write the next term of this geometric sequence: 3, 6, 12, 24, …","48")],
 R=[("Write the next two terms of this quadratic sequence: 2, 5, 10, 17, …","Differences 3, 5, 7, so next differences 9, 11: 26, 37"),
    ("Here is a geometric sequence: 81, 27, 9, … Write the common ratio and the next term.","Ratio "+frac(Fr(1,3))+"; next term 3")],
 K=[("A Fibonacci-type sequence starts a, b, a + b, a + 2b, … The 3rd term is 7 and the 4th term is 11. Find a and b.","a + b = 7, a + 2b = 11: b = 4, a = 3"),
    ("A geometric sequence has first term 5 and common ratio 2. Which term is 320?","5 × 2⁶ = 320: the 7th term")],grow=(1,1,1),weight=0.95)
T1=tbl(["Time, t (minutes)","Frequency"],[["0 &lt; t ≤ 10","4"],["10 &lt; t ≤ 20","7"],["20 &lt; t ≤ 30","6"],["30 &lt; t ≤ 40","3"]],fs=11.5)
bb,X,Y=axes(0,40,10,5,0,8,2,1,W=230,H=150,xlabel="Time (minutes)",ylabel="Frequency"); BG=svgwrap(230,150,"Blank axes for a frequency polygon",bb)
assert (4*5+7*15+6*25+3*35)/20==19 and 6+3==9
gd=T("Grouped data & freq. polygons","S4",["freqpoly"],"U312 U877 U840",
 G=[(side("The table shows how long 20 people waited. Write down the modal class.",T1,w=170),"10 &lt; t ≤ 20"),
    ("Use the table in Q13. How many people waited more than 20 minutes?","9")],
 R=[("Use the table in Q13. Which class contains the median?","10 &lt; t ≤ 20 (the 10th and 11th values)"),
    ("Use the table in Q13 to estimate the mean waiting time.","(20 + 105 + 150 + 105) ÷ 20 = 19 minutes")],
 K=[(side("Draw a frequency polygon for the table in Q13.",BG,w=200),"Points (5, 4), (15, 7), (25, 6), (35, 3) joined with straight lines"),
    ("Explain why your answer to Q16 is only an estimate.","We do not know the exact times, so we use the midpoint of each class")],grow=(1.2,0.8,1.3),weight=1.1)
assert 3*100**2==30000 and 45000/100**2==4.5 and 2.5*100**3==2500000 and 50*40*30/1000==60 and round(4.5*3.2*18,2)==259.2
un=T("Area & volume units","N13, R1",[],"U248 U468 U663",
 G=[("Convert 3 m into cm. Then convert 3 m² into cm².","300 cm; 30 000 cm²"),("How many cm³ are there in 1 litre?","1000 cm³")],
 R=[("Convert 45 000 cm² into m².","4.5 m²"),("Convert 2.5 m³ into cm³.","2 500 000 cm³")],
 K=[("A fish tank measures 50 cm by 40 cm by 30 cm. How many litres of water does it hold when full?","60 000 cm³ = 60 litres"),
    ("Carpet costs £18 per m². A floor is 450 cm by 320 cm. Work out the cost of carpet for the floor.","4.5 × 3.2 = 14.4 m²: £259.20")],grow=(1,1,1),weight=0.9,
 note="spec topic, usually hidden inside other questions")
S["F7"]=dict(title="Identities, sequences & grouped data",pages=[[id_,sq],[gd,un]])
