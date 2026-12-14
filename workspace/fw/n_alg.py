from fh import *
from fgen import B
import sympy as sp, re
x,y,a,b,c,n,m,p,t=sp.symbols('x y a b c n m p t')
S={}
sup=lambda B_,e: f"{B_}<sup>{e}</sup>"
def chk(pairs):
    for e,r in pairs: assert sp.simplify(sp.sympify(e)-sp.sympify(r))==0,(e,r)
def solve1(eq):
    l,r=eq.split("="); s=sp.solve(sp.Eq(sp.sympify(l),sp.sympify(r)),x); assert len(s)==1,eq; v=sp.nsimplify(s[0])
    return ("x = "+(str(v) if v.q==1 else (str(float(v)) if v.q in (2,4,5,10,8) else str(v)))).replace("-","−")
def pretty(e):
    return '<span style="white-space: nowrap">'+pretty0(e)+"</span>"
def pretty0(e):
    e=e.replace("*","").replace("-"," − ").replace("+"," + ").replace("="," = ").replace("( − ","(−")
    e=re.sub(r"^ − ","−",e); e=e.replace("=  − ","= −")
    return re.sub(r"x/(\d)",lambda mm:Fr("x",mm.group(1)),e)
# ---------- Notation
G=["a + a + a","b + b + b + b + b","3x + 2x","7y − 4y","5m + m","6p − p","4a + 3b + 2a","5x + 2y − 3x","3 × n","a × b","n × n","m ÷ 2","2 × x × 4","n + 4 + 3","8c − 3c + 2c","2a + 5 + 3a + 1","6t − 2t − t","y × y × y","5 × a × b","9k − 9k",
   "4p + 7p − 2p","3x + 4 + x − 1","x × 7","p ÷ 4","10y − 3y + y","2a + 3b + a + b","k × k × 3","8 + 2m − 3","5x − 6x","a + 2a + 3a"]
GA=["3a","5b","5x","3y","6m","5p","6a + 3b","2x + 2y","3n","ab",sup("n",2),Fr("m","2"),"8x","n + 7","7c","5a + 6","3t",sup("y",3),"5ab","0","9p","4x + 3","7x",Fr("p","4"),"8y","3a + 4b","3"+sup("k",2),"2m + 5","−x","6a"]
R=["3x + 5y − x + 2y","4a − 3b − 6a + 5b","2"+sup("x",2)+" + 3x − "+sup("x",2)+" + x","3a × 4b","2x × 5x","6m × m","12xy ÷ 3x","20"+sup("a",2)+" ÷ 5a","7pq − 3qp","5 + 2n − 8 + n","4ab + 2a − ab + 3a","3x × 2y × x",
   "5"+sup("x",2)+" − 2x + 3"+sup("x",2)+" − 4x","−3a × 4a","Fr",Fr("18ab","6b"),"2x − 3y − 5x + y","4(2a) + 3a","x"+sup("y",2)+" + 2"+sup("x",2)+"y − "+sup("xy",2),"6pq × 2p"]
R[14]=Fr("15"+sup("x",2),"5x")
RA=["2x + 7y","−2a + 2b",sup("x",2)+" + 4x","12ab","10"+sup("x",2),"6"+sup("m",2),"4y","4a","4pq","3n − 3","3ab + 5a","6"+sup("x",2)+"y","8"+sup("x",2)+" − 6x","−12"+sup("a",2),"3x","3a","−3x − 2y","11a","2"+sup("x",2)+"y","12"+sup("p",2)+"q"]
chk([("3*x+5*y-x+2*y","2*x+7*y"),("4*a-3*b-6*a+5*b","-2*a+2*b"),("5*x**2-2*x+3*x**2-4*x","8*x**2-6*x"),("15*x**2/(5*x)","3*x"),("2*x-3*y-5*x+y","-3*x-2*y"),("x*y**2+2*x**2*y-x*y**2","2*x**2*y")])
K=["A rectangle has length 3x + 2 and width x − 1. Write a simplified expression for its perimeter.","A triangle has sides 2a, 3a + 1 and a + 5. Its perimeter is 42. Find a.",
   "In an algebra pyramid each brick is the sum of the two below. The bottom row is 2a, 3b, a + b. Find the top brick.","Ella simplifies 3x + 4y to 7xy. Explain why she is wrong.","Find the missing term: &nbsp;5x + "+BOX+" − 2y = 3x + 4y",
   "Pens cost x pence and rulers cost 3 times as much. Write an expression for the cost of 4 pens and 2 rulers. Simplify.","Sam is n years old. His mum is 4 times his age. His sister is 5 years younger than him. Write their total age in its simplest form.",
   "Write an expression for the area of a rectangle 3x by 2y.","Show that 4(2a) + 3(a + b) − 2b = 11a + b","An L-shape is made from a 4x by 3x rectangle with a 2x by x rectangle removed. Write its area in its simplest form."]
assert sp.solve(6*a+6-42,a)==[6]
chk([("4*(2*a)+3*(a+b)-2*b","11*a+b"),("4*x*3*x-2*x*x","10*x**2"),("n+4*n+n-5","6*n-5"),("4*x+2*3*x","10*x")])
KA=["8x + 2","a = 6 (6a + 6 = 42)","3a + 7b (middle row 2a + 3b and a + 4b)","x and y are unlike terms, so they cannot be collected","−2x + 6y","10x pence","6n − 5","6xy","8a + 3a + 3b − 2b = 11a + b","10"+sup("x",2)]
S["f-notation"]=dict(title="Algebraic notation & simplifying",fs=13,pages=[[B("Good",G,GA,"Simplify. Write each without × or ÷ signs.","U613 U105",cols=6),B("Great",R,RA,"Collect like terms; multiply and divide terms.","U105 U662",cols=5),B("Killer",K,KA,"Exam-style: expressions from shapes and reasoning.","U105 U613",cols=2,grow=1.15)]])
# ---------- Solving
ge=["x+5=12","x-3=8","4*x=20","x/3=5","x+9=15","x-7=2","6*x=42","x/4=3","2*x+1=11","3*x-4=11","5*x+2=17","4*x-3=25","3*x+6=24","7*x-5=30","10*x=5","x/2+1=6","9+2*x=21","20=4*x+8","15=2*x+5","8*x+3=3","x-12=-4","5*x=-15","2*x+7=1","x/5-1=3"]
G=[pretty(e) for e in ge]; GA=[solve1(e) for e in ge]
re_=["5*x+3=2*x+15","7*x-2=3*x+10","4*(x+2)=28","3*(2*x-1)=21","6*x+1=2*x-7","2*x+5=8","5*(x-3)=2*x+6","10-3*x=4","8-x=3*x","4*x-9=2*x-2","x/5-2=3","3*(x+4)=2*(x+9)","2*(3*x-1)=4*(x+2)","7-2*(x-3)=3","9-2*x=3*x-6","5*(2*x+1)=3*(x+4)+7","6-4*x=2*x+3","3*x/4=9"]
R=[pretty(e) for e in re_]; R[-1]='<span style="white-space: nowrap">'+Fr("3x","4")+" = 9</span>"; RA=[solve1(e) for e in re_]
ke=["(x+3)/4=5","(2*x-1)/3=x-4","x/2+x/3=10","(x+1)/2=(x+7)/4","(x-2)/5=(x+4)/7"]
K=[Fr("x + 3","4")+" = 5",Fr("2x − 1","3")+" = x − 4",Fr("x","2")+" + "+Fr("x","3")+" = 10",Fr("x + 1","2")+" = "+Fr("x + 7","4"),Fr("x − 2","5")+" = "+Fr("x + 4","7"),
   "I think of a number. I multiply it by 4 and subtract 7. I get the same answer if I double the number and add 9. Find the number.","The angles in a triangle are x, 2x + 10 and 3x − 40. Find the largest angle.",
   "A rectangle is (2x + 3) cm by x cm. Its perimeter is 36 cm. Find its area.","Jo solves 3(x − 2) = 15 and gets x = 5.67. Find her mistake and the right answer.","Sam is 3 times as old as Ali. In 8 years Sam will be twice as old as Ali. How old is Ali now?"]
KA=[solve1(e) for e in ke]+["8","90° (x = 35)","55 cm² (x = 5)","She did not multiply the 2 by 3: 3x − 6 = 15, so x = 7","8"]
assert sp.solve(4*n-7-(2*n+9),n)==[8] and sp.solve(6*x-30-180,x)==[35] and sp.solve(2*(3*x+3)-36,x)==[5] and sp.solve(3*a+8-2*(a+8),a)==[8]
S["f-solve"]=dict(title="Solving equations",fs=13.5,pages=[[B("Good",G,GA,"Solve each equation.","U755 U325",cols=5),B("Great",R,RA,"Unknowns on both sides, brackets, and negative or decimal answers.","U870 U325",cols=3,grow=1.05),B("Killer",K,KA,"Fractions, and forming equations. Exam-style.","U870 U599",cols=3,grow=1.2)]])
# ---------- Forming
G=["5 more than n","3 less than x","double y","p multiplied by 4","a divided by 2","the total of a and b","Cost in pence of x pens at 20p each","Tom is t. His sister is 3 years older. Her age?","n sweets per bag. Sweets in 5 bags?","Sam has £m and spends £8. How much left?",
   "b boys and g girls. How many children?","8 slices per pizza. Slices in p pizzas?","Formula: cost £C of n tickets at £5 each","Taxi: £3 plus £2 per mile. Formula for £C for m miles","Perimeter of a square of side s","Think of n, double it and add 7","The next whole number after n","Half of y, then subtract 4","x squared, plus 3","The mean of a and b"]
GA=["n + 5","x − 3","2y","4p",Fr("a","2"),"a + b","20x","t + 3","5n","m − 8","b + g","8p","C = 5n","C = 2m + 3","4s","2n + 7","n + 1",Fr("y","2")+" − 4","x² + 3",Fr("a + b","2")]
rf=[("3*x+4-19",5),("2*(x-6)-14",13),("x+2*x+3*x-180",30),("2*(x+5)+2*x-34",6),("x+x+4-30",13),("x+x+1+x+2-63",20),("3*x+2*(x+15)-180",30),("2*x+10+3*x-5-180",35),("x+x+3+2*x-1-30",7),("x+3*x+3*x-5-44",7)]
for e,v in rf: assert sp.solve(sp.sympify(e),x)==[v],e
R=["I think of a number, multiply by 3 and add 4. I get 19. Find the number.","I think of a number, subtract 6, then double it. I get 14. Find the number.","The angles in a triangle are x, 2x and 3x. Find x.","A rectangle is x + 5 by x. Its perimeter is 34. Find x.",
   "Ali is a years old. Ben is 4 years older. Their ages add to 30. Find a.","Three consecutive numbers add up to 63. Find them.","Pens cost x pence. Rulers cost 15p more. 3 pens and 2 rulers cost £1.80. Find x.","Angles on a straight line are 2x + 10 and 3x − 5. Find x.",
   "A triangle has sides x, x + 3 and 2x − 1 cm. Its perimeter is 30 cm. Find x.","Jo has n sweets. Sam has 3 times as many. Kim has 5 fewer than Sam. Total 44. Find n.","Formula for the total cost £T of x adult tickets at £8 and y child tickets at £5.","A plumber charges £35 plus £28 an hour. A bill is £161. How many hours?",
   "Four angles around a point are x, 2x, 3x and 90°. Find x.","A square has side (x + 3) cm and perimeter 48 cm. Find x.","Five times a number, minus 8, equals three times the number plus 6. Find the number.","The mean of 2x, 3x and 7 is 9. Find x."]
RA=["5","13","30°","6","13","20, 21, 22","30p","35","7","7","T = 8x + 5y","4.5 hours","45°","9","7","4"]
assert sp.solve(6*x+90-360,x)==[45] and sp.solve(5*x-8-(3*x+6),x)==[7] and sp.solve(5*x+7-27,x)==[4]
K=["The angles of a quadrilateral are x, x + 20, 2x and 2x − 20. Find the largest angle.","An isosceles triangle has equal sides 3x − 2 and x + 8. The third side is 2x. Find the perimeter.",
   "Jo is twice as old as Ben. In 6 years their ages will add up to 45. How old is Jo now?","A rectangle’s length is 3 times its width. Its perimeter is 56 cm. Find its area.",
   "Phone plan A: £15 a month plus 5p a minute. Plan B: £9 a month plus 8p a minute. For how many minutes do they cost the same?","The mean of x + 2, 2x and 3x − 2 is 8. Find x.",
   "Adult tickets cost £x. Child tickets cost £4 less. 2 adults and 3 children cost £58. Find the price of a child ticket.","A square has side x + 1. A rectangle is x + 6 by 4. Their perimeters are equal. Find x.",
   "Kim has £x. Lee has £20 more than Kim. Max has twice as much as Lee. Together they have £200. How much does Max have?","Angle ABC = 4x + 15 and angle CBD = 2x + 45 lie on a straight line ABD. Is angle ABC acute or obtuse? Show working."]
assert sp.solve(6*x-360,x)==[60] and sp.solve(3*x-2-(x+8),x)==[5] and sp.solve(3*x+12-45,x)==[11] and sp.solve(8*x-56,x)==[7] and sp.solve(1500+5*x-(900+8*x),x)==[200] and sp.solve((6*x)/3-8,x)==[4]
assert sp.solve(2*x+3*(x-4)-58,x)==[14] and sp.solve(4*(x+1)-2*(x+6+4),x)==[8] and sp.solve(x+x+20+2*(x+20)-200,x)==[35] and sp.solve(6*x+60-180,x)==[20]
KA=["120° (x = 60)","36 (x = 5: sides 13, 13, 10)","22 (Ben is 11)","147 cm² (21 by 7)","200 minutes","x = 4","£10","x = 8","£110 (Kim £35, Lee £55)","Obtuse: x = 20, so ABC = 95°"]
S["f-forming"]=dict(title="Forming expressions & equations",fs=12,pages=[[B("Good",G,GA,"Write an expression or formula.","U613 U599",cols=5),B("Great",R,RA,"Form an equation, then solve it.","U599",cols=4,grow=1.15),B("Killer",K,KA,"Exam-style problems.","U599",cols=2,grow=1.15)]])
# ---------- Substitution
sub={a:3,b:5,c:2}
ge=["a + b","2a","4b","a + 7","b − a","3a + 1","ab","2b − a","a²","10 − b","5a + 2b","abc","b + c − a","4c − 1","a + b + c","3(a + c)","6c","a² + c²","2(b − c)","c³","b² − a²",Fr("b + 1","a"),"ac + bc","(a + b)²"]
def ev(e):
    e2=e.replace("−","-").replace("²","**2").replace("³","**3")
    e2=re.sub(r'<span.*?<span[^>]*>(.*?)</span><span[^>]*>(.*?)</span></span>',r'((\1)/(\2))',e2)
    e2=e2.replace("abc","a*b*c").replace("ab","a*b").replace("ac","a*c").replace("bc","b*c"); e2=re.sub(r"(\d)([abc(])",r"\1*\2",e2); e2=re.sub(r"\)\(",")*(",e2)
    return sp.sympify(e2).subs(sub)
G=ge; GA=[str(ev(e)) for e in ge]
sub2={x:-2,y:4}
rg=[("3x","3*x"),("x + y","x+y"),("y − x","y-x"),("x²","x**2"),("2x²","2*x**2"),("5y − 3x","5*y-3*x"),("xy","x*y"),("x³","x**3")]
R=["x = −2, y = 4: find "+d for d,_ in rg]+["v = u + at. Find v when u = 5, a = 2, t = 3.","A = "+Fr(1,2)+"bh. Find A when b = 8, h = 5.","F = "+Fr("9C","5")+" + 32. Find F when C = 20.","P = 2(l + w). Find P when l = 7.5, w = 3.",
   "T = 40w + 20. Find T when w = 3.","s = "+Fr("d","t")+". Find s when d = 150, t = 2.5.","y = 3x − 7. Find y when x = −2.","C = 25 + 12h. Find C when h = 4.5.","E = "+Fr(1,2)+"m"+sup("v",2)+". Find E when m = 4, v = 5.","y = "+sup("x",2)+" − 4x. Find y when x = −3."]
RA=[str(sp.sympify(e).subs(sub2)).replace("-","−") for _,e in rg]+["11","20","68","21","140","60","−13","79","50","21"]
K=["v = u + at. Find a when v = 30, u = 6 and t = 4.","C = 25 + 12h. A bill was £97. Find h.","Find the value of "+sup("(a + b)",2)+" − "+sup("(a − b)",2)+" when a = 5 and b = 2.","Jay says that when n = −4, "+sup("n",2)+" = −16. Is he right? Explain.",
   "F = "+Fr("9C","5")+" + 32. Find C when F = 77.","The cost of hiring a hall is C = 50 + 8p, where p is the number of people. Jo has £250. What is the most people she can invite?","y = 2"+sup("x",2)+" − 3x. Find y when x = −1.5","s = ut + "+Fr(1,2)+"a"+sup("t",2)+". Find s when u = 3, a = −2, t = 4.",
   "A = "+Fr("(a + b)h","2")+". Find h when A = 40, a = 6 and b = 10.","p = 3 and q = −2. Which is bigger: "+sup("p",2)+" − "+sup("q",2)+" or "+sup("(p − q)",2)+"? Show working."]
assert (97-25)/12==6 and (77-32)*5/9==25 and (250-50)//8==25 and 2*2.25+4.5==9.0 and 3*4-16==-4 and 80/16==5 and 9-4==5
KA=["a = 6","h = 6","40","No: (−4)² = 16","C = 25","25 people","9","−4","h = 5",sup("(p − q)",2)+" = 25 is bigger than 5"]
S["f-subst"]=dict(title="Substitution",fs=13,pages=[[B("Good",G,GA,"Use <strong style=\"font-size: 15px; color: #16181D\">a = 3, b = 5 and c = 2</strong>. Work out each one.","U201 U585",cols=8),B("Great",R,RA,"Negative numbers, then formulae.","U585 U144",cols=3,grow=1.05),B("Killer",K,KA,"Work backwards, and reasoning. Exam-style.","U144 U585",cols=2,grow=1.15)]])
# ---------- Sequences
G=["Next two: 3, 7, 11, 15, …","Next two: 20, 17, 14, 11, …","Next two: 2, 4, 8, 16, …","Next two: 1, 4, 9, 16, …","Next two: 5, 10, 15, 20, …","Next two: 40, 35, 30, …","Next two: 1.5, 2, 2.5, 3, …","Next two: −6, −3, 0, 3, …","Next two: 1, 1, 2, 3, 5, …","Next two: 81, 27, 9, …","Next two: 0.2, 0.4, 0.6, …","Next two: 1, 3, 6, 10, …",
   "Rule: 4, 10, 16, 22, …","Rule: 3, 6, 12, 24, …","Rule: 50, 46, 42, …","Rule: 100, 50, 25, …","First 4 terms: start 5, add 3","First 4 terms: start 2, × 3","First 4 terms: start 100, subtract 15","First 4 terms: start −8, add 4",
   "10th term of 4, 7, 10, 13, …","Missing: 3, "+BOX+", 11, 15","Missing: 2, 6, "+BOX+", 54","Is 40 in 5, 10, 15, …?"]
GA=["19, 23","8, 5","32, 64","25, 36","25, 30","25, 20","3.5, 4","6, 9","8, 13","3, 1","0.8, 1","15, 21","Add 6","× 2","Subtract 4","÷ 2","5, 8, 11, 14","2, 6, 18, 54","100, 85, 70, 55","−8, −4, 0, 4","31","7","18","Yes (8th term)"]
R=["nth term: 5, 8, 11, 14, …","nth term: 2, 7, 12, 17, …","nth term: 10, 14, 18, …","nth term: 20, 18, 16, …","nth term: 7, 11, 15, 19, …","nth term: −3, 1, 5, 9, …","First 3 terms of 4n + 1","First 3 terms of 6n − 5","First 3 terms of 20 − 3n","50th term of 3n + 7",
   "10th term of 2n − 8","Is 61 a term of 4n + 1? Explain.","Is 100 a term of 3n + 2? Explain.","Which term of 5n − 3 is 72?","Which term of 8n + 4 is 100?","nth term: 1.5, 2, 2.5, 3, …","First term over 100 in 7n + 2?","nth term: 9, 6, 3, 0, …","Term-to-term rule and nth term of 6, 11, 16, …","Find the 100th term of 3, 8, 13, 18, …"]
RA=["3n + 2","5n − 3","4n + 6","22 − 2n","4n + 3","4n − 7","5, 9, 13","1, 7, 13","17, 14, 11","157","12","Yes: n = 15","No: n = 32.67 is not whole","15th","12th","0.5n + 1","100 is not; 105 (n = 15)? check","12 − 3n","Add 5; 5n + 1","498"]
RA[16]="107 (n = 15)"
assert 7*14+2==100 and 7*15+2==107 and 5*100-2==498
K=["Each term is the sum of the two before. Find the next two terms: 2, 5, 7, 12, 19, …","Find the 8th term of 3, 6, 12, 24, …","Each term is the sum of the two before: "+BOX+", "+BOX+", 8, 13, 21. Find the first two terms.",
   "Matchstick patterns use 4, 7, 10, … sticks. (a) Find the nth term. (b) Which pattern uses 91 sticks?","The sequences 4n + 1 and 50 − 3n have equal terms in the same position. Find the term.","Is 200 a term of 5n + 3? Explain.",
   "The 3rd term of a sequence is 17 and the 7th term is 37. It goes up by the same amount each time. Find the nth term.","Sam says the nth term of 5, 9, 13, … is n + 4. Explain his mistake.",
   "Tiles: pattern n has 3n + 2 white tiles and n black tiles. Which pattern has 50 tiles in total?","A sequence starts 1, 3, … and each term is 2 × previous + 1. Find the 5th term."]
assert 3*2**7==384 and (91-1)/3==30 and 4*7+1==29==50-21 and (37-17)/4==5 and 5*3+2==17 and (50-2)/4==12 and 31==2*(2*(2*3+1)+1)+1
KA=["31, 50","384","3, 5","(a) 3n + 1 (b) pattern 30","29 (both 7th terms)","No: 5n + 3 always ends in 3 or 8","5n + 2","n + 4 adds 1 each time; it should go up by 4: 4n + 1","Pattern 12 (4n + 2 = 50)","31 (1, 3, 7, 15, 31)"]
S["f-sequences"]=dict(title="Sequences",fs=12.5,pages=[[B("Good",G,GA,"Continue sequences, find rules and terms.","U213",cols=6),B("Great",R,RA,"The nth term.","U498 U530",cols=5,grow=1.05),B("Killer",K,KA,"Exam-style: special sequences and problems.","U680 U958",cols=2,grow=1.15)]])
