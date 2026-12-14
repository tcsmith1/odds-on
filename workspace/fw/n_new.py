import math
from sympy import symbols, expand, simplify
from fh import *
from fgen import B
from geo import tri, numline, svgwrap, _t, INK
from fractions import Fraction as FF
x,n,a,b=symbols('x n a b')
S={}
def L2(lst): return [q for q,_ in lst],[a_ for _,a_ in lst]
# ================= ALGEBRAIC REASONING =================
G=[("Is odd + odd always odd or always even? Give an example.","Always even, e.g. 3 + 5 = 8"),("Is even + even odd or even?","Even"),("Is odd + even odd or even?","Odd"),("Is odd × odd odd or even?","Odd"),
   ("Is even × odd odd or even?","Even"),("Give an example to show that 'all prime numbers are odd' is wrong.","2 is prime and even"),("Show that 'adding two square numbers always gives an even number' is wrong.","1 + 4 = 5 is odd"),
   ("Show that 'multiplying always makes a number bigger' is wrong.","e.g. 5 × 0.5 = 2.5 (or × 1, × 0)"),("Show that 'a number squared is always bigger than the number' is wrong.","e.g. 1² = 1, or 0.5² = 0.25"),
   ("n is a whole number. Is 2n even or odd?","Even"),("n is a whole number. Is 2n + 1 even or odd?","Odd"),("Show that 4 × 6 is a multiple of 8.","24 = 3 × 8"),
   ("Write an expression for 3 more than n.","n + 3"),("True or false for every n: 3(n + 2) = 3n + 6","True: expanding gives 3n + 6"),("True or false for every n: 2n + 3 = 5n","False: only when n = 1"),("Is 5n + 5 always a multiple of 5? Explain.","Yes: 5n + 5 = 5(n + 1)")]
Rr=[("Show that 2(x + 4) + 3(x − 1) simplifies to 5x + 5","2x + 8 + 3x − 3 = 5x + 5"),("Show that 4(n + 3) − 2(n + 1) = 2n + 10","4n + 12 − 2n − 2 = 2n + 10"),
    ("Show that 2(3n + 5) is always even.","It is 2 × (a whole number)"),("Show that the sum of three consecutive integers n, n + 1, n + 2 is a multiple of 3.","3n + 3 = 3(n + 1)"),
    ("Show that 6n + 9 is always a multiple of 3.","6n + 9 = 3(2n + 3)"),("n is odd. Is n² odd or even? Explain.","Odd: odd × odd = odd"),
    ("Kim says (a + b)² = a² + b². Use a = 1 and b = 2 to show she is wrong.","(1 + 2)² = 9 but 1 + 4 = 5"),("Is 3n + 1 always, sometimes or never even?","Sometimes: even when n is odd, e.g. n = 1 gives 4"),
    ("Is n² + n always, sometimes or never even? Test some values.","Always: 2, 6, 12, 20, …"),("Show that 5(x + 2) − 2(x − 1) = 3x + 12","5x + 10 − 2x + 2 = 3x + 12"),
    ("A rectangle measures (x + 3) cm by 2 cm. Show that its perimeter is (2x + 10) cm.","2(x + 3) + 2 × 2 = 2x + 6 + 4 = 2x + 10"),("Ali says: add 1 to an even number, then multiply by 3, and you always get an odd number. Is he right?","Yes: even + 1 is odd, and odd × 3 is odd")]
assert expand(2*(x+4)+3*(x-1))==5*x+5 and expand(4*(n+3)-2*(n+1))==2*n+10 and expand(5*(x+2)-2*(x-1))==3*x+12 and expand(2*(x+3)+4)==2*x+10
K=[("The angles in a triangle are x, 2x and 3x. Show that the largest angle is 90°.","6x = 180, x = 30, so 3x = 90°"),
   ("A square has perimeter 4(x + 2). An equilateral triangle has perimeter 3(x + 4). Show that they are equal when x = 4.","4 × 6 = 24 and 3 × 8 = 24"),
   ("Show that (n + 3)² − n² is always a multiple of 3.","n² + 6n + 9 − n² = 6n + 9 = 3(2n + 3)"),("Show that the sum of two consecutive odd numbers 2n + 1 and 2n + 3 is a multiple of 4.","4n + 4 = 4(n + 1)"),
   ("n is a positive whole number. Explain why n(n + 1) is always even.","n and n + 1 are next to each other, so one of them is even"),("Show that 3(2x + 1) − 2(x − 4) = 4x + 11","6x + 3 − 2x + 8 = 4x + 11"),
   ("The nth term of a sequence is 4n + 2. Show that every term is even.","4n + 2 = 2(2n + 1)"),("Sam says 2n + 1 is always a prime number. Find a value of n that shows he is wrong.","n = 4 gives 9 = 3 × 3")]
assert expand((n+3)**2-n**2)==6*n+9 and expand(3*(2*x+1)-2*(x-4))==4*x+11
g,ga=L2(G); r_,ra=L2(Rr); k_,ka=L2(K)
S["f-algreason"]=dict(title="Algebraic reasoning: show that",fs=13,pages=[[B("Good",g,ga,"Odd and even rules, and counter-examples (one example that shows a statement is wrong).","U582",cols=2),
  B("Great",r_,ra,"Show that: expand and simplify. Always, sometimes or never true?","U582",cols=2),B("Killer",k_,ka,"Exam-style: show every step.","U582",cols=2,grow=1.15)]])

# ================= FREQUENCY TREES =================
def ftree(total,l1,l2,title,W=300,H=170):
    def box(xc,yc,t,w=46,h=22):
        return f'<rect x="{xc-w/2}" y="{yc-h/2}" width="{w}" height="{h}" rx="3" fill="{"#FFFFFF" if t else "#F2F0EA"}" stroke="{INK}" stroke-width="1.4"/>'+_t(xc,yc+5,t or "",13,w=600)
    x0,x1,x2=34,140,252; y0=H/2+8; ys1=(y0-42,y0+42); ys2=((y0-62,y0-22),(y0+22,y0+62))
    b=_t(4,14,title,12,"start",w=700)
    for i,(lab,v) in enumerate(l1):
        b+=f'<line x1="{x0+23}" y1="{y0}" x2="{x1-23}" y2="{ys1[i]}" stroke="{INK}" stroke-width="1.3"/>'
        b+=_t((x0+x1)/2,(y0+ys1[i])/2+(-8 if i==0 else 16),lab,11)
        for j,(lab2,v2) in enumerate(l2[i]):
            b+=f'<line x1="{x1+23}" y1="{ys1[i]}" x2="{x2-23}" y2="{ys2[i][j]}" stroke="{INK}" stroke-width="1.3"/>'
            b+=_t((x1+x2)/2,(ys1[i]+ys2[i][j])/2+(-6 if j==0 else 13),lab2,10.5)
            b+=box(x2,ys2[i][j],v2)
        b+=box(x1,ys1[i],v)
    b+=box(x0,y0,total)
    return svgwrap(W,H+14,title,b)
T1=ftree("100",[("men","45"),("women","55")],[[("tea","30"),("coffee","15")],[("tea","25"),("coffee","30")]],"Tree 1: drinks")
T2=ftree("80",[("boys","35"),("girls","")],[[("glasses","8"),("none","")],[("glasses",""),("none","30")]],"Tree 2: glasses")
PRE='<div style="display: flex; flex-direction: column; gap: 6px">'+T1+T2+'</div>'
G=[("Tree 1: how many men?","45"),("Tree 1: how many women chose coffee?","30"),("Tree 1: how many people chose tea?","55"),("Tree 1: how many men chose coffee?","15"),
   ("Tree 1: what fraction of the people are women?",frac(FF(11,20))),("Tree 1: how many more women than men?","10"),
   ("Tree 2: how many girls?","45"),("Tree 2: how many boys have no glasses?","27"),("Tree 2: how many girls wear glasses?","15"),("Tree 2: how many wear glasses altogether?","23"),
   ("Tree 2: how many do not wear glasses?","57"),("Tree 2: what fraction of the girls wear glasses?",frac(FF(1,3)))]
assert 80-35==45 and 35-8==27 and 45-30==15 and 8+15==23 and 27+30==57
Rf=[("60 cars: 25 are red, the rest are blue. 10 red cars and 20 blue cars are electric. Draw a frequency tree. How many blue cars are not electric?","15"),
    ("For the cars in Q13, how many are electric altogether?","30"),
    ("200 people took a test and 120 passed. 75 of those who passed were girls. 50 of those who failed were boys. How many girls failed?","30"),
    ("For Q15, how many girls took the test?","105"),("For Q15, a person is picked at random. Find P(boy who passed).",frac(FF(45,200))+" = "+frac(FF(9,40))),
    (f"90 students: {frac(FF(2,3))} study French. Half of those also study music. {frac(FF(1,5))} of the others study music. How many study music?","30 + 6 = 36"),
    ("For Q18, find P(a student studies music).",frac(FF(36,90))+" = "+frac(FF(2,5))),
    ("150 dogs: 40% are puppies. 15 puppies are trained and 70 adult dogs are trained. How many dogs are not trained?","45 + 20 = 65")]
assert 150*0.4==60 and (60-15)+(90-70)==65 and 200-120-50==30 and 75+30==105 and 120-75==45
K=[(f"240 students: {frac(FF(3,8))} go to college. Of the rest, 60% go to sixth form and the others start work. How many start work?","90 college, 150 others, 90 sixth form: 60 start work"),
   (f"120 people ate at a café. 70 had a starter, and {frac(FF(5,7))} of those also had a dessert. 20 people had neither. How many had a dessert but no starter?","50 had both; 50 had no starter; 50 − 20 = 30"),
   ("80 patients: three times as many had the flu jab as did not. 6 with the jab got flu, and half of those without the jab got flu. Find P(a patient got flu).","60 jab, 20 no jab; 6 + 10 = 16; "+frac(FF(16,80))+" = "+frac(FF(1,5))),
   ("160 people: men : women = 3 : 5. 40% of the men and 25% of the women cycle to work. How many cycle to work?","24 + 25 = 49"),
   ("A team played 50 games and won 32. 20 of the wins and 7 of the other games were at home. Find the fraction of home games that were won.",frac(FF(20,27))),
   ("300 people: P(adult) = 0.6. A quarter of the adults are vegetarian, and 30 children are vegetarian. What fraction of the vegetarians are adults?","45 out of 75 = "+frac(FF(3,5)))]
assert 240*3//8==90 and 150*0.6==90 and 160*3//8==60 and 60*0.4+100*0.25==49 and FF(45,75)==FF(3,5)
g,ga=L2(G); r_,ra=L2(Rf); k_,ka=L2(K)
S["f-freqtree"]=dict(title="Frequency trees",fs=12.5,pages=[[B("Good",g,ga,"Q1–6 use Tree 1. Q7–12: fill in the blank boxes of Tree 2 first.","U280",cols=2,pre=PRE,prew=300),
  B("Great",r_,ra,"Draw a frequency tree for each question.","U280 U510",cols=2),B("Killer",k_,ka,"Exam-style: fractions, percentages and probability.","U280 U510",cols=2,grow=1.0)]])

# ================= FUNCTION MACHINES =================
def bx(t): return f'<span style="display: inline-block; border: 1.5px solid #16181D; border-radius: 3px; padding: 0 6px; margin: 0 1px; white-space: nowrap">{t}</span>'
def M(inp,ops,out): return '<span style="white-space: nowrap">'+f"{inp} → "+" → ".join(bx(o) for o in ops)+f" → {out}</span>"
q="<b>?</b>"
G=[(M(5,["× 3"],q),"15"),(M(7,["+ 9"],q),"16"),(M(20,["÷ 4"],q),"5"),(M(12,["− 5"],q),"7"),(M(4,["× 2","+ 3"],q),"11"),(M(10,["− 4","× 5"],q),"30"),(M(6,["× 3","− 2"],q),"16"),(M(9,["+ 1","÷ 2"],q),"5"),
   (M(q,["× 4"],28),"7"),(M(q,["+ 6"],15),"9"),(M(q,["× 2","+ 1"],13),"6"),(M(q,["− 3","× 4"],20),"8"),(M("−2",["× 3","+ 10"],q),"4"),(M(0.5,["× 6","− 1"],q),"2"),(M(2,["square","+ 5"],q),"9"),(M(q,["÷ 3","+ 4"],10),"18")]
Rm=[(f"Input n: {M('n',['× 4','− 1'],q)} Write the output.","4n − 1"),(f"Input x: {M('x',['+ 3','× 2'],q)} Write the output.","2(x + 3) = 2x + 6"),
    (f"{M('x',['× 5','+ 2'],37)} Find x.","7"),(f"{M('x',['− 4','÷ 3'],6)} Find x.","22"),(f"Write the inverse machine for {M('',['× 3','+ 7'],'')}","− 7 then ÷ 3"),(f"{M('y',['÷ 2','+ 5'],11)} Find y.","12"),
    (f"For {M('',['× 2','+ 3'],'')} which input gives an output equal to the input?","−3"),(f"{M(3,['× ?','+ 2'],11)} Find the missing number.","3"),
    (f"{M('',['× 4','− 6'],'')} Find the outputs for inputs 1, 2 and 3.","−2, 2, 6"),(f"Input n: {M('n',['+ 5','× 2'],q)} Write the output without brackets.","2n + 10"),
    ("A machine doubles a number, then adds 7. The output is 21. Find the input.","7"),(f"Input 4 into A: {M('',['× 3','+ 1'],'')} and B: {M('',['+ 1','× 3'],'')}. Find both outputs.","A gives 13, B gives 15")]
K=[(f"A: {M('x',['× 3','− 5'],'')} B: {M('x',['× 2','+ 4'],'')} Which input gives the same output from both?","3x − 5 = 2x + 4, x = 9"),
   (f"{M('x',['× 5','− 3'],'y')} Write a formula for y. Find x when y = 47.","y = 5x − 3; x = 10"),(f"{M('n',['+ 4','× 3'],33)} Find n.","n = 7"),
   (f"{M('',['× a','+ b'],'')} Input 2 gives 11 and input 5 gives 20. Find a and b.","a = 3, b = 5"),
   (f"Ella puts a whole number into {M('',['× 2','− 7'],'')} and gets a negative answer. What is the largest number she could have used?","3"),
   (f"{M('',['− 3','× 4','+ 2'],'')} Find the output for input 10, and the input for output 50.","30; 15"),
   (f"Kai says {M('',['× 2','+ 6'],'')} and {M('',['+ 3','× 2'],'')} always give the same output. Is he right? Explain.","Yes: 2x + 6 = 2(x + 3)"),
   ("A plumber charges £4 call-out plus £15 an hour. The bill is £79. Use a function machine to find the number of hours.","79 − 4 = 75, 75 ÷ 15 = 5 hours")]
assert 3*9-5==2*9+4 and (47+3)/5==10 and 33/3-4==7 and (50-2)/4+3==15 and (10-3)*4+2==30
g,ga=L2(G); r_,ra=L2(Rm); k_,ka=L2(K)
S["f-functions"]=dict(title="Function machines",fs=13,pages=[[B("Good",g,ga,"Q1–8 and Q13–15: find the output. Q9–12 and Q16: work backwards to find the input.","U637",cols=3),
  B("Great",r_,ra,"Expressions, inverses and finding unknowns.","U637",cols=2),B("Killer",k_,ka,"Exam-style: form and solve equations.","U637 U599",cols=2,grow=1.1)]])

# ================= VENN DIAGRAMS =================
def venn(title,a_,ab,b_,out,la="A",lb="B"):
    body=(f'<rect x="2" y="16" width="196" height="124" fill="none" stroke="{INK}" stroke-width="1.6"/>'+_t(4,12,title,12,"start",w=700)+_t(188,32,"ξ",14)
          +f'<circle cx="78" cy="80" r="44" fill="none" stroke="{INK}" stroke-width="1.6"/><circle cx="122" cy="80" r="44" fill="none" stroke="{INK}" stroke-width="1.6"/>'
          +_t(40,40,la,13,w=700)+_t(160,40,lb,13,w=700)+_t(60,85,a_,15)+_t(100,85,ab,15)+_t(140,85,b_,15)+_t(178,132,out,15))
    return svgwrap(200,142,f"{title}: {la} only {a_}, both {ab}, {lb} only {b_}, neither {out}",body)
V1=venn("Venn diagram 1","12","5","9","4","Cat","Dog"); V2=venn("Venn diagram 2","7","3","10","5")
G=[("How many have a cat?","17"),("How many have only a dog?","9"),("How many have both?","5"),("How many have neither?","4"),("How many people are there altogether?","30"),
   ("How many have a cat or a dog (or both)?","26"),("P(both)",frac(FF(5,30))+" = "+frac(FF(1,6))),("P(only a cat)",frac(FF(12,30))+" = "+frac(FF(2,5))),
   ("List the numbers in both A and B.","6, 12"),("List the numbers in A only.","2, 4, 8, 10"),("List the numbers in neither set.","1, 5, 7, 11"),("How many numbers are in B?","4")]
Rv=[("Diagram 2: P(A)",frac(FF(10,25))+" = "+frac(FF(2,5))),("Diagram 2: P(not B)",frac(FF(12,25))),("Diagram 2: P(A or B or both)",frac(FF(20,25))+" = "+frac(FF(4,5))),("Diagram 2: P(neither)",frac(FF(5,25))+" = "+frac(FF(1,5))),
    ("30 students: 18 play football, 15 play tennis and 6 play both. How many play neither?","3"),("50 people: 28 like tea, 30 like coffee and 12 like both. How many like neither?","4"),
    ("40 pupils: 22 have a dog, 15 have a cat and 8 have neither. How many have both?","5"),("For Q19, find P(a dog but no cat).",frac(FF(17,40))),
    ("ξ = {1, 2, …, 15}, A = odd numbers, B = prime numbers. List A ∩ B.","3, 5, 7, 11, 13"),("Using Q21, how many numbers are in A ∪ B?","9"),("Using Q21, how many numbers are in A′?","7"),("Using Q21, find P(A ∩ B).",frac(FF(5,15))+" = "+frac(FF(1,3)))]
odd={i for i in range(1,16) if i%2}; pr={2,3,5,7,11,13}
assert sorted(odd&pr)==[3,5,7,11,13] and len(odd|pr)==9 and 15-len(odd)==7 and 30-(18+15-6)==3 and 50-(28+30-12)==4 and 22+15-(40-8)==5
K=[("60 people: 35 have a car, 20 have a bike, x have both and 2x have neither. Find x.","35 + 20 − x + 2x = 60, x = 5"),
   ("100 students: 45 study art, 38 study music and 30 study neither. Find P(a student studies both).",frac(FF(13,100))),
   ("A class of 32: twice as many study French only as Spanish only. 6 study both and 5 study neither. How many study French only?","3y + 11 = 32, y = 7: 14"),
   ("80 customers: 50 bought coffee, 36 bought cake and 18 bought both. Find P(a customer bought exactly one of them).","32 + 18 = 50: "+frac(FF(50,80))+" = "+frac(FF(5,8))),
   ("Sam says n(A ∪ B) = n(A) + n(B). Explain why he is usually wrong.","The numbers in A ∩ B get counted twice"),("ξ = {1, 2, …, 20}, A = multiples of 4, B = factors of 20. Find n(A ∩ B).","2 (4 and 20)")]
assert 45+38-(100-30)==13 and len({4,8,12,16,20}&{1,2,4,5,10,20})==2
g,ga=L2(G); r_,ra=L2(Rv); k_,ka=L2(K)
S["f-venn"]=dict(title="Venn diagrams",fs=13,pages=[[B("Good",g,ga,"Q1–8 use Venn diagram 1. Q9–12: ξ = {1, 2, …, 12}, A = even numbers, B = multiples of 3. Draw the Venn diagram.","U476",cols=2,pre=V1,prew=210,split=8,cols2=4),
  B("Great",r_,ra,"Q13–16 use Venn diagram 2. Draw a Venn diagram for Q17–24. ∩ means 'and', ∪ means 'or', A′ means 'not A'.","U476 U748",cols=2,pre=V2,prew=210,split=4,cols2=2),
  B("Killer",k_,ka,"Exam-style: missing values and probability.","U748 U296",cols=2,grow=1.1)]])

# ================= TRIGONOMETRY =================
def rt(ang,known,kl,unk,ul="x",W=210,H=130,angle_lab=None):
    a_=math.radians(ang); P=[(0,0),(1,0),(1,math.tan(a_))]; idx={"adj":0,"opp":1,"hyp":2}; sides={idx[known]:kl}
    if unk: sides[idx[unk]]=ul
    return tri(P,sides=sides,angles={0:angle_lab or f"{ang}°"},right=1,W=W,H=H,label="Right-angled triangle")
d=lambda v:f"{v:.1f}"
S1=[(35,"hyp","","opp","x"),(35,"hyp","","adj","x"),(50,"hyp","","hyp","x"),(30,"adj","","opp","x")]
GS=[("Name side x.<br>"+rt(a_,k,kl,u,ul,angle_lab="θ"),{"opp":"Opposite","adj":"Adjacent","hyp":"Hypotenuse"}[u]) for a_,k,kl,u,ul in S1]
GS+=[("sin 30°","0.5"),("cos 60°","0.5"),("tan 45°","1"),("sin 50° (2 d.p.)",f"{math.sin(math.radians(50)):.2f}")]
F1=[(30,"hyp","10 cm","opp",10*math.sin(math.radians(30))),(40,"hyp","8 cm","adj",8*math.cos(math.radians(40))),(35,"adj","5 cm","opp",5*math.tan(math.radians(35))),(25,"hyp","12 cm","opp",12*math.sin(math.radians(25)))]
GS+=[("Find x.<br>"+rt(a_,k,kl,u),f"{d(v)} cm") for a_,k,kl,u,v in F1]
R1=[(30,"opp","6 cm","hyp",6/math.sin(math.radians(30))),(50,"adj","9 cm","hyp",9/math.cos(math.radians(50))),(62,"hyp","15 cm","adj",15*math.cos(math.radians(62))),
    (40,"opp","8 cm","adj",8/math.tan(math.radians(40))),(55,"adj","7 cm","opp",7*math.tan(math.radians(55))),(20,"opp","4 cm","hyp",4/math.sin(math.radians(20)))]
RS=[("Find x.<br>"+rt(a_,k,kl,u),f"{d(v)} cm") for a_,k,kl,u,v in R1]
def rtang(o=None,a2=None,h=None):
    if o is not None and h is not None: A=math.asin(o/h)
    elif a2 is not None and h is not None: A=math.acos(a2/h)
    else: A=math.atan(o/a2)
    P=[(0,0),(1,0),(1,math.tan(A))]; sides={}
    if a2 is not None: sides[0]=f"{a2} cm"
    if o is not None: sides[1]=f"{o} cm"
    if h is not None: sides[2]=f"{h} cm"
    return tri(P,sides=sides,angles={0:"θ"},right=1,W=210,H=130,label="Right-angled triangle"),math.degrees(A)
for kw in [dict(o=5,h=10),dict(a2=4,h=9),dict(o=7,a2=7),dict(o=3,a2=8),dict(o=9,h=11),dict(a2=12,h=13)]:
    svg_,ang=rtang(**kw); RS.append(("Find θ.<br>"+svg_,f"{d(ang)}°"))
K=[("A 6 m ladder leans against a wall. It makes an angle of 70° with the ground. How high up the wall does it reach?",f"6 sin 70° = {d(6*math.sin(math.radians(70)))} m"),
   ("A ramp rises 1.2 m over a horizontal distance of 5 m. Find the angle it makes with the ground.",f"tan⁻¹(1.2 ÷ 5) = {d(math.degrees(math.atan(0.24)))}°"),
   ("A kite flies on a 40 m string at 52° to the ground. How high is the kite?",f"40 sin 52° = {d(40*math.sin(math.radians(52)))} m"),
   ("Without a calculator, write the values of sin 30°, cos 60° and tan 45°.",f"{frac(FF(1,2))}, {frac(FF(1,2))}, 1"),
   ("Without a calculator, write the values of sin 0°, cos 0° and sin 90°.","0, 1, 1"),
   ("A cliff is 25 m high. From the top, a boat is seen at an angle of depression of 32°. How far is the boat from the foot of the cliff?",f"25 ÷ tan 32° = {d(25/math.tan(math.radians(32)))} m"),
   ("A right-angled triangle has hypotenuse 20 cm and an angle of 41°. Find the two shorter sides.",f"{d(20*math.sin(math.radians(41)))} cm and {d(20*math.cos(math.radians(41)))} cm"),
   ("A right-angled triangle has opposite side 5 cm and adjacent side 12 cm. Show that the angle is less than 25°.",f"tan⁻¹(5 ÷ 12) = {d(math.degrees(math.atan(5/12)))}°, which is less than 25°")]
k_,ka=L2(K); g,ga=L2(GS); r_,ra=L2(RS)
S["f-trig"]=dict(title="Trigonometry: SOH CAH TOA",fs=13,pages=[[B("Good",g,ga,"Q1–4: is side x opposite, adjacent or the hypotenuse? θ is the angle. Q5–8: use your calculator. Q9–12: find x to 1 d.p.","U605 U283",cols=4,grow=1.5),
  B("Great",r_,ra,"Q13–18: find x. Q19–24: find θ. Answers to 1 decimal place.","U283 U545",cols=3,grow=1.0)],[B("Killer",k_,ka,"Exam-style. Draw a diagram first. Q28–29 without a calculator.","U545 U627",cols=2,grow=1.2)]])

# ================= INEQUALITIES =================
NL=[(numline(-3,5,marks=[(2,False)],ray=(2,1)),"x > 2"),(numline(-4,4,marks=[(-1,True)],ray=(-1,-1)),"x ≤ −1"),(numline(-4,4,marks=[(-2,False),(3,True)],seg=(-2,3)),"−2 < x ≤ 3"),(numline(-2,6,marks=[(0,True),(4,False)],seg=(0,4)),"0 ≤ x < 4")]
G=[("Write the inequality shown.<br>"+s_,a_) for s_,a_ in NL]
G+=[("True or false: 7 > 4","True"),("True or false: −3 > −1","False"),("True or false: 0.5 < 0.45","False"),("Write x ≥ 6 in words.","x is greater than or equal to 6"),
    ("List the integers: 2 < x < 6","3, 4, 5"),("List the integers: −1 ≤ x < 3","−1, 0, 1, 2"),("List the integers: −4 < x ≤ −1","−3, −2, −1"),("List the integers: 0 < x ≤ 5","1, 2, 3, 4, 5"),
    ("Solve x + 4 > 9","x > 5"),("Solve x − 3 ≤ 2","x ≤ 5"),("Solve 2x < 10","x < 5"),(f"Solve {Fr('x','3')} ≥ 4","x ≥ 12")]
Ri=[("Solve 3x + 1 > 13","x > 4"),("Solve 5x − 2 ≤ 18","x ≤ 4"),("Solve 2(x + 3) < 14","x < 4"),("Solve 4x + 5 ≥ 2x + 11","x ≥ 3"),("Solve 7 − x > 3","x < 4"),("Solve x ÷ 2 + 1 ≤ 6","x ≤ 10"),
    ("Find the smallest integer with 3x > 10","4"),("Find the largest integer with 2x + 1 < 12","5"),("Solve −3 < 2x + 1 ≤ 9","−2 < x ≤ 4"),("List the integers with 1 ≤ 3x < 12","1, 2, 3"),
    ("Show x < 2 on a number line.","Open circle at 2, arrow pointing left"),("n is an integer and 5 < 2n < 11. List the values of n.","3, 4, 5")]
K=[("A rectangle is (x + 2) cm by 4 cm. Its perimeter is more than 30 cm. Find the possible values of x.","2(x + 2) + 8 > 30, so x > 9"),
   ("Sam has £15. He buys a £3.50 magazine and some 80p drinks. What is the greatest number of drinks he can buy?","11.50 ÷ 0.80 = 14.375: 14 drinks"),
   ("x is an integer, 3x − 1 > 8 and x + 4 ≤ 10. List the possible values of x.","x > 3 and x ≤ 6: 4, 5, 6"),("Explain why −2x > 6 gives x < −3, not x > −3.","Dividing by a negative number reverses the inequality sign"),
   ("A taxi costs £2.50 plus £1.60 per mile. What is the most whole miles you can travel for £20?","17.50 ÷ 1.60 = 10.9…: 10 miles"),("Solve 3(2x − 1) ≥ 4x + 7","6x − 3 ≥ 4x + 7, x ≥ 5"),
   ("n is an integer and −5 < 2n < 7. List the values of n.","−2, −1, 0, 1, 2, 3"),("Ella says x² > 4 means x > 2. Give a value of x that shows she has missed something.","e.g. x = −3 (9 > 4)")]
assert [i for i in range(-10,10) if -5<2*i<7]==[-2,-1,0,1,2,3] and [i for i in range(-10,10) if 1<=3*i<12]==[1,2,3] and [i for i in range(10) if 5<2*i<11]==[3,4,5] and int(11.5/0.8)==14 and int(17.5/1.6)==10
g,ga=L2(G); r_,ra=L2(Ri); k_,ka=L2(K)
S["f-ineq"]=dict(title="Inequalities",fs=13,pages=[[B("Good",g,ga,"Q1–4: write the inequality. ○ = not included, ● = included. Then symbols, integers and one-step solving.","U509 U759",cols=4),
  B("Great",r_,ra,"Solve. Two steps, brackets, unknowns on both sides and double inequalities.","U738 U145",cols=3),B("Killer",k_,ka,"Exam-style: form and solve.","U145",cols=2,grow=1.1)]])

from n_ft import S as _FT; S.update(_FT)
