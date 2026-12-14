from fh import *
import sympy as sp
x,y,a,b,c,n,m,p,t=sp.symbols('x y a b c n m p t')
S={}
sup=lambda B,e: f"{B}<sup>{e}</sup>"
def chk_simp(pairs):
    for e,r in pairs: assert sp.simplify(sp.sympify(e)-sp.sympify(r))==0,(e,r)
def solve1(eq):
    l,r=eq.split("="); s=sp.solve(sp.Eq(sp.sympify(l),sp.sympify(r)),x); assert len(s)==1; return s[0]
def num(v):
    v=sp.nsimplify(v); return str(v).replace("-","−") if v.q==1 else (str(float(v)) if v.q in (2,4,5,10) else str(v))
# ---------- Notation & simplifying
G=["a + a + a","b + b + b + b + b","3x + 2x","7y − 4y","5m + m","6p − p","4a + 3b + 2a","5x + 2y − 3x","3 × n","a × b","n × n","m ÷ 2","2 × x × 4","n + 4 + 3","8c − 3c + 2c","2a + 5 + 3a + 1","6t − 2t − t","y × y × y","5 × a × b","9k − 9k"]
GA=["3a","5b","5x","3y","6m","5p","6a + 3b","2x + 2y","3n","ab",sup("n",2),Fr("m","2"),"8x","n + 7","7c","5a + 6","3t",sup("y",3),"5ab","0"]
R=["3x + 5y − x + 2y","4a − 3b − 6a + 5b","2"+sup("x",2)+" + 3x − "+sup("x",2)+" + x","3a × 4b","2x × 5x","6m × m","12xy ÷ 3x","20"+sup("a",2)+" ÷ 5a","7pq − 3qp","5 + 2n − 8 + n","4ab + 2a − ab + 3a","3x × 2y × x"]
RA=["2x + 7y","−2a + 2b",sup("x",2)+" + 4x","12ab","10"+sup("x",2),"6"+sup("m",2),"4y","4a","4pq","3n − 3","3ab + 5a","6"+sup("x",2)+"y"]
chk_simp([("3*x+5*y-x+2*y","2*x+7*y"),("4*a-3*b-6*a+5*b","-2*a+2*b"),("2*x**2+3*x-x**2+x","x**2+4*x"),("12*x*y/(3*x)","4*y"),("20*a**2/(5*a)","4*a"),("5+2*n-8+n","3*n-3"),("4*a*b+2*a-a*b+3*a","3*a*b+5*a")])
K=["A rectangle has length 3x + 2 and width x − 1. Write an expression for its perimeter. Simplify.","A triangle has sides 2a, 3a + 1 and a + 5. Write its perimeter in its simplest form.",
   "In an algebra pyramid each brick is the sum of the two below it. The bottom row is 2a, 3b, a + b. Find the top brick.","Ella simplifies 3x + 4y to 7xy. Explain why she is wrong.",
   "Pens cost 25p and rulers cost 40p. Write an expression for the cost, in pence, of x pens and y rulers.","Find the missing term: &nbsp;5x + "+BOX+" − 2y = 3x + 4y"]
chk_simp([("2*(3*x+2)+2*(x-1)","8*x+2"),("2*a+3*a+1+a+5","6*a+6"),("(2*a+3*b)+(3*b+a+b)","3*a+7*b"),("3*x+4*y-(5*x-2*y)","-2*x+6*y")])
KA=["8x + 2","6a + 6","3a + 7b (middle row 2a + 3b and a + 4b)","x and y are unlike terms, so they cannot be collected","25x + 40y","−2x + 6y"]
S["f-notation"]=dict(title="Algebraic notation & simplifying",cols=(5,4,2),fs=14,acols=(5,4,2),codes=("U613 U105","U105 U662","U105 U613"),grow=(1,1,1.1),
 ins=("Simplify. Write each without × or ÷ signs.","Collect like terms; multiply and divide terms.","Expressions from shapes and reasoning."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Solving equations
ge=["x+5=12","x-3=8","4*x=20","x/3=5","x+9=15","x-7=2","6*x=42","x/4=3","2*x+1=11","3*x-4=11","5*x+2=17","4*x-3=25","3*x+6=24","7*x-5=30","10*x=5","x/2+1=6","9+2*x=21","20=4*x+8","15=2*x+5","8*x+3=3"]
def pretty(e):
    e=e.replace("*","").replace("-"," − ").replace("+"," + ").replace("="," = ")
    import re
    return re.sub(r"x/(\d)",lambda mm:Fr("x",mm.group(1)),e)
G=[pretty(e) for e in ge]; GA=["x = "+num(solve1(e)) for e in ge]
re_=["5*x+3=2*x+15","7*x-2=3*x+10","4*(x+2)=28","3*(2*x-1)=21","6*x+1=2*x-7","2*x+5=8","5*(x-3)=2*x+6","10-3*x=4","8-x=3*x","4*x-9=2*x-2","x/5-2=3","3*(x+4)=2*(x+9)"]
R=[pretty(e) for e in re_]; RA=["x = "+num(solve1(e)) for e in re_]
ke=["(x+3)/4=5","(2*x-1)/3=x-4","2*(3*x-1)=4*(x+2)","x/2+x/3=10","7-2*(x-3)=3"]
K=[Fr("x + 3","4")+" = 5",Fr("2x − 1","3")+" = x − 4","2(3x − 1) = 4(x + 2)",Fr("x","2")+" + "+Fr("x","3")+" = 10","7 − 2(x − 3) = 3",
   "I think of a number. I multiply it by 4 and subtract 7. I get the same answer if I double the number and add 9. What is my number?"]
KA=["x = "+num(solve1(e)) for e in ke]+["8 (4n − 7 = 2n + 9)"]
assert sp.solve(4*n-7-(2*n+9),n)==[8]
S["f-solve"]=dict(title="Solving equations",cols=(4,3,2),fs=14,acols=(5,4,3),codes=("U755 U325","U870 U325","U870"),grow=(1,1.05,1.05),
 ins=("Solve each equation.","Unknowns on both sides, brackets, and negative or decimal answers.","Fractions and harder equations."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Forming
G=["5 more than n","3 less than x","double y","p multiplied by 4","a divided by 2","the total of a and b","The cost in pence of x pens at 20p each.","Tom is t years old. His sister is 3 years older. How old is she?",
   "A bag holds n sweets. How many sweets are in 5 bags?","Sam has £m. He spends £8. How much is left?","There are b boys and g girls. How many children?","A pizza has 8 slices. How many slices in p pizzas?",
   "Write a formula for the cost, £C, of n tickets at £5 each.","A taxi charges £3 plus £2 per mile. Write a formula for the cost, £C, of m miles.","Write an expression for the perimeter of a square with side s.","I think of a number n, double it and add 7. Write an expression."]
GA=["n + 5","x − 3","2y","4p",Fr("a","2"),"a + b","20x","t + 3","5n","m − 8","b + g","8p","C = 5n","C = 2m + 3","4s","2n + 7"]
rf=[("3*x+4-19",5),("2*(x-6)-14",13),("x+2*x+3*x-180",30),("2*(x+5)+2*x-34",6),("x+x+4-30",13),("x+x+1+x+2-63",20),("3*x+2*(x+15)-180",30),("2*x+10+3*x-5-180",35),("x+x+3+2*x-1-30",7),("x+3*x+3*x-5-44",7)]
for e,v in rf: assert sp.solve(sp.sympify(e),x)==[v],e
R=["I think of a number, multiply it by 3 and add 4. The answer is 19. Find the number.","I think of a number, subtract 6, then double it. The answer is 14. Find the number.","The angles in a triangle are x, 2x and 3x. Find x.",
   "A rectangle has length x + 5 and width x. Its perimeter is 34. Find x.","Ali is a years old. Ben is 4 years older. Their ages add up to 30. Find a.","Three consecutive numbers add up to 63. Find them.",
   "Pens cost x pence. Rulers cost 15p more than pens. 3 pens and 2 rulers cost £1.80. Find x.","Two angles on a straight line are 2x + 10 and 3x − 5. Find x.","A triangle has sides x, x + 3 and 2x − 1 cm. The perimeter is 30 cm. Find x.",
   "Jo has n sweets. Sam has 3 times as many. Kim has 5 fewer than Sam. They have 44 in total. Find n.","Write a formula for the total cost, £T, of x adult tickets at £8 and y child tickets at £5.","A plumber charges £35 plus £28 an hour. A bill is £161. How many hours did she work?"]
RA=["5","13","30°","6","13","20, 21, 22","30p","35","7","7","T = 8x + 5y","4.5 hours"]
assert sp.solve(35+28*x-161,x)==[sp.Rational(9,2)]
K=["The angles of a quadrilateral are x, x + 20, 2x and 2x − 20. Find the largest angle.","An isosceles triangle has equal sides 3x − 2 and x + 8. The third side is 2x. Find the perimeter.",
   "Jo is twice as old as Ben. In 6 years their ages will add up to 45. How old is Jo now?","A rectangle's length is 3 times its width. The perimeter is 56 cm. Find its area.",
   "Phone plan A costs £15 a month plus 5p a minute. Plan B costs £9 a month plus 8p a minute. For how many minutes do they cost the same?","The mean of x + 2, 2x and 3x − 2 is 8. Find x."]
assert sp.solve(6*x-360,x)==[60] and sp.solve(3*x-2-(x+8),x)==[5] and sp.solve(3*x+12-45,x)==[11] and sp.solve(8*x-56,x)==[7] and sp.solve(1500+5*x-(900+8*x),x)==[200] and sp.solve((x+2+2*x+3*x-2)/3-8,x)==[4]
KA=["120° (x = 60)","36 (x = 5: sides 13, 13, 10)","22 (Ben is 11)","147 cm² (21 by 7)","200 minutes","x = 4"]
S["f-forming"]=dict(title="Forming expressions & equations",cols=(4,3,2),fs=13.5,acols=(4,4,2),codes=("U613 U599","U599","U599"),grow=(1,1.3,1.15),
 ins=("Write an expression or formula.","Form an equation, then solve it.","Harder problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Substitution
V='<div style="display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; height: 100%; border: 1.5px solid #16181D; border-radius: 8px; padding: 10px"><p style="margin: 0; font-size: 18px; font-weight: 700">a = 3</p><p style="margin: 0; font-size: 18px; font-weight: 700">b = 5</p><p style="margin: 0; font-size: 18px; font-weight: 700">c = 2</p></div>'
ge=["a + b","2a","4b","a + 7","b − a","3a + 1","ab","2b − a",sup("a",2),"10 − b","5a + 2b","abc","b + c − a","4c − 1","a + b + c","3(a + c)"]
sub={a:3,b:5,c:2}
def ev(e):
    e2=e.replace("−","-").replace(sup("a",2),"a**2").replace("abc","a*b*c").replace("ab","a*b")
    import re; e2=re.sub(r"(\d)([abc(])",r"\1*\2",e2); return sp.sympify(e2).subs(sub)
G=ge+["6c",sup("a",2)+" + "+sup("c",2),"2(b − c)",sup("c",3)]; GA=[str(ev(e)) for e in ge]+["12","13","6","8"]
sub2={x:-2,y:4}
rg=[("3x","3*x"),("x + y","x+y"),("y − x","y-x"),(sup("x",2),"x**2"),("2"+sup("x",2),"2*x**2"),("5y − 3x","5*y-3*x")]
R=["x = −2 and y = 4. Find "+d for d,_ in rg]+["v = u + at. Find v when u = 5, a = 2, t = 3.","A = "+Fr(1,2)+"bh. Find A when b = 8, h = 5.","F = "+Fr("9C","5")+" + 32. Find F when C = 20.",
   "P = 2(l + w). Find P when l = 7.5, w = 3.","T = 40w + 20. Find T when w = 3.","s = "+Fr("d","t")+". Find s when d = 150, t = 2.5."]
RA=[str(sp.sympify(e).subs(sub2)) .replace("-","−") for _,e in rg]+["11","20","68","21","140","60"]
R[0]="x = −2 and y = 4. Find 3x"
K=["v = u + at. Find a when v = 30, u = 6 and t = 4.","E = "+Fr(1,2)+"m"+sup("v",2)+". Find E when m = 4 and v = 5.","Find the value of 3"+sup("x",2)+" − 2x when x = −3.","C = 25 + 12h. A bill was £97. Find h.",
   "Find the value of "+sup("(a + b)",2)+" − "+sup("(a − b)",2)+" when a = 5 and b = 2.","Jay says that when n = −4, "+sup("n",2)+" = −16. Is he right? Explain."]
assert (3*9+6)==33 and (97-25)/12==6 and 49-9==40
KA=["a = 6","50","33","h = 6","40","No: (−4)² = 16, because a negative times a negative is positive"]
S["f-subst"]=dict(title="Substitution",cols=(4,3,2),fs=14,acols=(4,4,2),codes=("U201 U585","U585 U144","U144 U585"),grow=(1,1.1,1.1),
 ins=("Use <strong style=\"font-size: 15px; color: #16181D\">a = 3, b = 5 and c = 2</strong>. Work out each one.","Negative numbers, then formulae.","Work backwards, and reasoning."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Sequences
G=["Next two terms: 3, 7, 11, 15, …","Next two terms: 20, 17, 14, 11, …","Next two terms: 2, 4, 8, 16, …","Next two terms: 1, 4, 9, 16, …","Next two terms: 5, 10, 15, 20, …","Next two terms: 40, 35, 30, …",
   "Next two terms: 1.5, 2, 2.5, 3, …","Next two terms: −6, −3, 0, 3, …","Term-to-term rule: 4, 10, 16, 22, …","Term-to-term rule: 3, 6, 12, 24, …","Term-to-term rule: 50, 46, 42, …",
   "First term 5, rule ‘add 3’. Write the first 4 terms.","First term 2, rule ‘multiply by 3’. Write the first 4 terms.","First term 100, rule ‘subtract 15’. Write the first 4 terms.","Next two terms: 1, 1, 2, 3, 5, …","Find the 10th term of 4, 7, 10, 13, …"]
GA=["19, 23","8, 5","32, 64","25, 36","25, 30","25, 20","3.5, 4","6, 9","Add 6","Multiply by 2","Subtract 4","5, 8, 11, 14","2, 6, 18, 54","100, 85, 70, 55","8, 13","31"]
R=["nth term of 5, 8, 11, 14, …","nth term of 2, 7, 12, 17, …","nth term of 10, 14, 18, …","nth term of 20, 18, 16, …","First 3 terms of 4n + 1","First 3 terms of 6n − 5",
   "50th term of 3n + 7","10th term of 2n − 8","Is 61 a term of 4n + 1? Explain.","Is 100 a term of 3n + 2? Explain.","Which term of 5n − 3 is 72?","nth term of 7, 11, 15, 19, …"]
RA=["3n + 2","5n − 3","4n + 6","22 − 2n","5, 9, 13","1, 7, 13","157","12","Yes: n = 15","No: n would be 32.67, not whole","15th","4n + 3"]
assert 3*50+7==157 and 4*15+1==61 and (100-2)%3!=0 and (72+3)/5==15
K=["Each term is the sum of the two before. Find the next two terms: 2, 5, 7, 12, 19, …","Find the 8th term of 3, 6, 12, 24, …","Find the first two terms: &nbsp;"+BOX+", "+BOX+", 8, 13, 21 (each term is the sum of the two before).",
   "Patterns of squares made from matchsticks use 4, 7, 10, … sticks. (a) Find the nth term. (b) How many sticks in pattern 20?","The sequences 4n + 1 and 50 − 3n have a term in the same position that is equal. Find it.","Is 200 a term of 5n + 3? Explain."]
assert 3*2**7==384 and 4*7+1==29==50-21
KA=["31, 50","384","3, 5","(a) 3n + 1 (b) 61","29 (both 7th terms)","No: 5n + 3 always ends in 3 or 8"]
S["f-sequences"]=dict(title="Sequences",cols=(4,3,2),fs=14,acols=(4,4,2),codes=("U213","U498 U530","U680 U958"),grow=(1,1.1,1.15),
 ins=("Continue sequences and find rules.","The nth term.","Special sequences and problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
