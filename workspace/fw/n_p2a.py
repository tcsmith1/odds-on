from fh import *
from fgen import B
import s_p2a as o
import sympy as sp, itertools, math, re
from fractions import Fraction as Q
from decimal import Decimal as D
S={}
sup=lambda b,e: f"{b}<sup>{e}</sup>"
x,y,a,b,p,q=sp.symbols('x y a b p q')
def pf(n): f=sp.factorint(n); return " × ".join(sup(k,v) if v>1 else str(k) for k,v in sorted(f.items()))
# ---------- Factors
G=["Factors of 12","Factors of 20","Factors of 18","Factors of 36","First five multiples of 6","First five multiples of 7","Is 15 prime? Why?","Primes between 10 and 30","Which of 4, 9, 11, 15 is prime?","Factor pairs of 24","Common factors of 12 and 18","HCF of 8 and 12",
   "LCM of 4 and 6","Is 36 a multiple of 8?","A multiple of both 3 and 5","Smallest prime number","A prime factor of 35","HCF of 10 and 15","LCM of 3 and 7","Factors of 17","Is 51 prime?","Multiples of 9 between 40 and 70","Square numbers that are factors of 36","Two primes that add to 18"]
GA=["1, 2, 3, 4, 6, 12","1, 2, 4, 5, 10, 20","1, 2, 3, 6, 9, 18","1, 2, 3, 4, 6, 9, 12, 18, 36","6, 12, 18, 24, 30","7, 14, 21, 28, 35","No: 15 = 3 × 5","11, 13, 17, 19, 23, 29","11","1 × 24, 2 × 12, 3 × 8, 4 × 6","1, 2, 3, 6","4","12","No","e.g. 15","2","5 or 7","5","21","1 and 17","No: 3 × 17","45, 54, 63","1, 4, 9, 36","5 + 13 or 7 + 11"]
R=["36 as a product of primes","60 as a product of primes","84 as a product of primes","150 as a product of primes","360 as a product of primes","HCF of 24 and 36","LCM of 12 and 18","HCF of 60 and 84","LCM of 8 and 10","HCF and LCM of 15 and 25","Is 91 prime? Explain.","HCF of 42 and 70","LCM of 9 and 12","HCF of 48 and 120","Write 2 × 3² × 5 as an ordinary number","LCM of 6, 8 and 10"]
RA=[pf(36),pf(60),pf(84),pf(150),pf(360),"12","36","12","40","HCF 5, LCM 75","No: 7 × 13","14","36","24","90","120"]
K=["Bus A leaves every 12 minutes and bus B every 15 minutes. Both leave at 9:00. When do they next leave together?","Rolls come in packs of 6 and burgers in packs of 8. What is the least of each pack to buy to have the same number of rolls and burgers?",
   "A = 2³ × 3 × 5 and B = 2 × 3² × 7. Find the HCF and LCM of A and B.","The HCF of two numbers is 6 and the LCM is 72. One number is 18. Find the other.","Find the smallest number divisible by 2, 3, 4, 5 and 6.","Jo says all prime numbers are odd. Is she right?",
   "Two lighthouses flash every 20 s and 45 s. They flash together at 21:00. When do they next flash together?","Find the smallest whole number that 84 must be multiplied by to make a square number.","Write 1764 as a product of primes. Hence find √1764.","Tiles 12 cm by 18 cm are laid the same way round to make a square. What is the smallest square possible?"]
assert sp.gcd(120,126)==6 and sp.ilcm(120,126)==2520 and sp.ilcm(20,45)==180 and sp.ilcm(12,18)==36
KA=["10:00 (LCM 60)","4 packs of rolls and 3 packs of burgers (24 each)","HCF 6, LCM 2520","24","60","No: 2 is prime and even","21:03 (LCM 180 s)","21 (84 = 2² × 3 × 7)",pf(1764)+"; √1764 = 42","36 cm by 36 cm"]
S["f-factors"]=dict(title="Factors, multiples & primes",fs=12.5,pages=[[B("Good",G,GA,"Factors, multiples, primes, HCF and LCM.","U211 U236",cols=4),B("Great",R,RA,"Prime factors, HCF and LCM.","U739 U250",cols=4),B("Killer",K,KA,"Exam-style problems.","U751 U529",cols=2,grow=1.1)]])
# ---------- Order of operations
gb=["3+4*2","10-6/2","(3+4)*2","20/(2+3)","5*2+3*4","18-3*4","2+3**2","(2+3)**2","12/3+1","8-2*3+1","4*(6-1)","30/5*2","7+8/4","6**2/4","100-10*5","3*(2+4)-5","9-4+2","24/(8-2)","2*5**2","(10-4)/2+7"]
sh=lambda e: e.replace("**2","²").replace("*"," × ").replace("/"," ÷ ").replace("-"," − ").replace("+"," + ")
ev=lambda e: (lambda v: str(v) if v.q==1 else str(float(v)))(sp.nsimplify(eval(e)))
G=[sh(e) for e in gb]; GA=[ev(e) for e in gb]
rb=["4+3*(8-2)**2","(15-3)/(1+3)","2*3**2-4","50-(6+4)*3","5+(12/4)**2","3*4**2/6","(8+2)**2/(3+2)","-3+4*2","(5-8)**2*2","40/(2**2+1)","7-(3-9)/2","6+18/3**2"]
R=[sh(e) for e in rb]+["Brackets to make true: 3 + 4 × 5 = 35","Brackets to make true: 20 − 8 ÷ 4 = 3","Brackets to make true: 6 + 6 ÷ 3 − 1 = 3","Brackets to make true: 5 × 4 − 2 + 1 = 15"]
RA=[ev(e).replace("-","−") for e in rb]+["(3 + 4) × 5","(20 − 8) ÷ 4","(6 + 6) ÷ (3 + 1)","5 × (4 − 2 + 1)"]
assert (6+6)/(3+1)==3 and 5*(4-2+1)==15
K=["Brackets to make true: 2 × 3 + 4 × 5 = 70","Calculator: "+Fr("6.2 + 3.8","4.1 − 1.6"),"Calculator: "+Fr("√(12.5² − 3.5²)","2.4"),"Use 2, 3, 4 once each with + and × to make 14. Then to make 20.","Jo says 10 − 3 + 2 = 5. Explain her mistake.",
   "Calculator: "+Fr("4.6 + 2.8²","1.9 × 0.4")+" (2 d.p.)","Sam types 12 + 8 ÷ 4 into a calculator and gets 14. He wanted 5. What should he type?","Find the value of 3a² − 2b when a = −2 and b = 5.","Insert one pair of brackets to make 2 + 3² × 4 − 1 as large as possible. What is the answer?","Write a calculation using four 4s that equals 1, and one that equals 2."]
assert (D("6.2")+D("3.8"))/(D("4.1")-D("1.6"))==4 and abs(math.sqrt(12.5**2-3.5**2)/2.4-5)<1e-9 and (2+3)*4==20 and round((4.6+2.8**2)/(1.9*0.4),2)==16.37 and 12-10==2
KA=["2 × (3 + 4) × 5","4","5","2 + 3 × 4 = 14; (2 + 3) × 4 = 20","Work left to right: 10 − 3 + 2 = 9","16.37","(12 + 8) ÷ 4","2","(2 + 3²) × 4 − 1 = 43","e.g. (4 + 4) ÷ (4 + 4) = 1; 4 ÷ 4 + 4 ÷ 4 = 2"]
assert (2+9)*4-1==43
S["f-bidmas"]=dict(title="Order of operations",fs=13.5,pages=[[B("Good",G,GA,"Brackets, indices, then × and ÷, then + and −.","U976",cols=5),B("Great",R,RA,"Harder, and putting in brackets.","U976",cols=4),B("Killer",K,KA,"Exam-style problems.","U976",cols=2,grow=1.1)]])
# ---------- Standard form
sfm=lambda m,e: f"{m} × {sup(10,str(e).replace('-','−'))}"
G=["Write "+sfm(3,4)+" as an ordinary number","Write "+sfm("5.2",3)+" as an ordinary number","Write "+sfm(7,-2)+" as an ordinary number","Write "+sfm("4.1",-3)+" as an ordinary number","6000 in standard form","45 000 in standard form","380 000 000 in standard form","0.009 in standard form","0.00032 in standard form","2 500 000 in standard form",
   "Which is in standard form: 12 × 10³, 4.5 × 10², 0.8 × 10⁴?","Write "+sfm("9.06",5)+" as an ordinary number","0.05 in standard form","Write "+sfm(1,6)+" as an ordinary number","Bigger: "+sfm(3,5)+" or "+sfm(8,4)+"?","70 in standard form","Write "+sfm("6.07",-1)+" as an ordinary number","0.000 008 in standard form"]
GA=["30 000","5200","0.07","0.0041",sfm(6,3),sfm("4.5",4),sfm("3.8",8),sfm(9,-3),sfm("3.2",-4),sfm("2.5",6),"4.5 × 10²","906 000",sfm(5,-2),"1 000 000",sfm(3,5),sfm(7,1),"0.607",sfm(8,-6)]
R=["("+sfm(2,3)+") × ("+sfm(3,4)+")","("+sfm(4,5)+") × ("+sfm(5,2)+")","("+sfm(8,6)+") ÷ ("+sfm(2,2)+")","("+sfm(9,-2)+") ÷ ("+sfm(3,3)+")",sfm(3,4)+" + "+sfm(5,3),sfm(6,5)+" − "+sfm(4,4),
   "Order, smallest first: "+", ".join([sfm("4.2",3),sfm(9,2),sfm("1.5",4),sfm("3.8",3)]),"Calculator: ("+sfm("3.2",5)+") × ("+sfm("4.1",3)+")","Calculator: ("+sfm("7.2",8)+") ÷ ("+sfm("1.6",3)+")","("+sfm(6,4)+")²","Write 34 × 10⁵ in standard form","Write 0.45 × 10⁻² in standard form"]
RA=[sfm(6,7),sfm(2,8),sfm(4,4),sfm(3,-5),sfm("3.5",4),sfm("5.6",5),", ".join([sfm(9,2),sfm("3.8",3),sfm("4.2",3),sfm("1.5",4)]),sfm("1.312",9),sfm("4.5",5),sfm("3.6",9),sfm("3.4",6),sfm("4.5",-3)]
K=["The Earth’s mass is about "+sfm(6,24)+" kg and the Moon’s is "+sfm("7.3",22)+" kg. How many times heavier is the Earth (nearest whole number)?","A virus is "+sfm(2,-7)+" m long. How many would fit end to end in 1 cm?",
   "Light travels "+sfm(3,8)+" m in a second. How far in one minute? Give your answer in standard form.","Sam says "+sfm(12,5)+" is in standard form. Explain why not, and write it correctly.","Which is bigger, "+sfm(4,-3)+" or "+sfm(3,-4)+"? By how much?",
   "A city has "+sfm("2.4",6)+" people. "+sfm(6,5)+" are children. What fraction are children?","A sheet of paper is "+sfm(8,-3)+" cm thick. How tall is a pile of 500 sheets, in cm?","Work out "+Fr("("+sfm(3,4)+") × ("+sfm(6,5)+")",sfm(9,3))+". Give your answer in standard form.",
   "Put in order, smallest first: 0.0035, "+sfm("3.4",-3)+", "+sfm(35,-4)+", "+sfm("0.36",-2),"A country’s population is "+sfm("6.7",7)+". It grows by "+sfm("3.5",5)+". Write the new population in standard form."]
assert round(6e24/7.3e22)==82 and abs(0.01/2e-7-5e4)<1e-6 and 500*0.008==4.0
KA=["82","50 000 = "+sfm(5,4),sfm("1.8",10)+" m","The first number must be from 1 to less than 10: "+sfm("1.2",6),sfm(4,-3)+", by 0.0037",Fr(1,4),"4 cm",sfm(2,6),sfm("3.4",-3)+", 0.0035 = "+sfm(35,-4)+", "+sfm("0.36",-2),sfm("6.735",7)]
S["f-stdform"]=dict(title="Standard form",fs=13,pages=[[B("Good",G,GA,"Convert between ordinary numbers and standard form.","U330 U534",cols=4),B("Great",R,RA,"Calculate in standard form.","U264 U534",cols=4),B("Killer",K,KA,"Exam-style problems.","U264",cols=2,grow=1.1)]])
# ---------- Expanding & factorising (2 pages)
def pretty(s_):
    r=s_.replace("**2","²").replace("*","").replace("-"," − ").replace("+"," + ").replace("  "," ").strip()
    return ("−"+r[2:]) if r.startswith("− ") else r.replace("( − ","(−")
pe=lambda e: pretty(e.replace("*(","(").replace("**2","²"))
X=lambda e: pretty(str(sp.expand(sp.sympify(e))))
ge=["3*(x+2)","4*(a-1)","2*(3*x+5)","5*(2-y)","x*(x+4)","a*(b+3)","6*(2*p-3*q)","-2*(x+3)","7*(x+5)","3*(4-2*x)","y*(y-6)","2*x*(x+5)"]
gf=[("4*x+8","4(x + 2)"),("6*y-9","3(2y − 3)"),("10*a+15","5(2a + 3)"),("x**2+5*x","x(x + 5)"),("12*p-8","4(3p − 2)"),("3*a*b+6*a","3a(b + 2)"),("7*x-14","7(x − 2)"),("2*x**2+6*x","2x(x + 3)"),("15-5*y","5(3 − y)"),("9*x+3","3(3x + 1)"),("8*a-12*b","4(2a − 3b)"),("x**2-x","x(x − 1)")]
G=["Expand "+pe(e) for e in ge]+["Factorise "+pretty(e) for e,_ in gf]; GA=[X(e) for e in ge]+[f for _,f in gf]
re_=["3*(x+2)+4*(x-1)","5*(2*y+1)-3*(y+2)","x*(x+3)+2*x","2*(3*a-1)-4*(a-2)","4*(x+5)-2*(x-3)","x*(x-2)+3*(x+1)"]
R=["Expand and simplify "+pe(e) for e in re_]+["Factorise fully 12x² + 8x","Factorise fully 15ab − 10a","Factorise 9x + 12y − 3","Expand 2a(3a − 5)","Factorise fully 6x²y + 9xy","Expand −3(2 − 5x)"]
RA=[X(e) for e in re_]+["4x(3x + 2)","5a(3b − 2)","3(3x + 4y − 1)","6a² − 10a","3xy(2x + 3)","15x − 6"]
K=["A rectangle is 4 cm by (2x + 3) cm. Write and expand an expression for its area.","Show that 3(2x + 4) − 2(x + 6) = 4x","Factorise fully 18x²y − 12xy²","Find the missing terms: 5(□ + 3) = 10x + □",
   "Jo factorises 8x + 12 as 2(4x + 6). Is this fully factorised? Explain.","The perimeter of a rectangle is 6x + 10. One side is x + 2. Find the other side.","Show that 2(n + 3) + 2(n + 1) is always a multiple of 4.","Expand and simplify 3(2x − 1) − (x − 4)"]
assert sp.expand(3*(2*x-1)-(x-4))==5*x+1
KA=["4(2x + 3) = 8x + 12 cm²","6x + 12 − 2x − 12 = 4x","6xy(3x − 2y)","5(2x + 3) = 10x + 15","No: the HCF is 4, so 4(2x + 3)","2x + 3","4n + 8 = 4(n + 2)","5x + 1"]
de=["(x+2)*(x+3)","(x+5)*(x+1)","(x+4)*(x-2)","(x-3)*(x+6)","(x-5)*(x-2)","(x+3)**2","(x-4)**2","(x+7)*(x-7)"]
G2=["Expand and simplify "+pe(e).replace(")(",")(") for e in de]; GA2=[X(e) for e in de]
fq=[(5,6),(7,12),(8,15),(2,-8),(-1,-12),(-9,20),(6,9),(0,-25)]
def fac(bb,cc): return pretty(str(sp.factor(x**2+bb*x+cc)).replace("**2","²"))
R2=["Factorise x² + 5x + 6","Factorise x² + 7x + 12","Factorise x² + 8x + 15","Factorise x² + 2x − 8","Factorise x² − x − 12","Factorise x² − 9x + 20","Factorise x² + 6x + 9","Factorise x² − 25",
    "Expand (2x + 1)(x + 3)","Expand (3x − 2)(x + 4)","Solve x² + 5x + 6 = 0","Solve x² − 9x + 20 = 0"]
RA2=[fac(bb,cc) for bb,cc in fq]+[X("(2*x+1)*(x+3)"),X("(3*x-2)*(x+4)"),"x = −2 or x = −3","x = 4 or x = 5"]
K2=["Show that (x + 3)(x − 3) = x² − 9","Solve x² − x − 12 = 0","A square has side (x + 4) cm. Write its area as an expanded expression.","Factorise x² − 100, and hence work out 102² − 100² without a calculator? (Use 102² − 100² = (102 − 100)(102 + 100).)",
    "A rectangle is (x + 5) cm by (x + 2) cm. Its area is 40 cm². Show that x² + 7x − 30 = 0, and find x.","Solve x² + 2x = 15","Ali says (x + 3)² = x² + 9. Explain his mistake.","Find the integers a and b: (x + a)(x + b) = x² + 9x + 20"]
assert sp.solve(x**2+7*x-30,x)==[-10,3] and sp.solve(x**2+2*x-15,x)==[-5,3]
K2[3]="Use (a − b)(a + b) = a² − b² to work out 102² − 100² without a calculator."
KA2=["x² − 3x + 3x − 9 = x² − 9","x = 4 or x = −3","x² + 8x + 16 cm²","2 × 202 = 404","x² + 7x + 10 = 40 so x² + 7x − 30 = 0; x = 3","x = 3 or x = −5","(x + 3)² = x² + 6x + 9: he missed the 6x","a = 4, b = 5"]
S["f-expand"]=dict(title="Expanding & factorising",fs=13,pages=[[B("Good",G,GA,"Single brackets. Q1–12: expand. Q13–24: factorise.","U179 U365",cols=4),B("Great",R,RA,"Expand and simplify, and factorise fully.","U179 U365",cols=3),B("Killer",K,KA,"Exam-style problems.","U365 U179",cols=2,grow=1.1)],
  [B("Good",G2,GA2,"Double brackets: multiply every term in the first bracket by every term in the second.","U768",cols=4),B("Great",R2,RA2,"Factorising quadratics, and solving.","U178 U228",cols=4),B("Killer",K2,KA2,"Exam-style problems.","U178 U228",cols=2,grow=1.15)]])
# ---------- Rearranging
G=["y = x + 5","y = x − 3","y = 4x","y = "+Fr("x","2"),"P = 3a (make a the subject)","A = b + c (make b the subject)","s = t − 7 (t)","F = 10m (m)","k = "+Fr("n","5")+" (n)","A = lw (w)","a = b + c (c)","s = "+Fr("d","t")+" (d)","y = x + 2.5","y = 6x","V = 4h (h)","m = n − 12 (n)"]
GA=["x = y − 5","x = y + 3","x = "+Fr("y","4"),"x = 2y","a = "+Fr("P","3"),"b = A − c","t = s + 7","m = "+Fr("F","10"),"n = 5k","w = "+Fr("A","l"),"c = a − b","d = st","x = y − 2.5","x = "+Fr("y","6"),"h = "+Fr("V","4"),"n = m + 12"]
R=["y = 2x + 3","y = 5x − 4","P = 2l + 2w (l)","v = u + at (a)","A = "+Fr(1,2)+"bh (h)","C = 2πr (r)","y = "+Fr("x + 1","3"),"y = 3(x − 2)","y = "+Fr("x","4")+" − 5","T = 40w + 20 (w)","y = 7 − 2x","y = "+Fr("2x","5")]
RA=["x = "+Fr("y − 3","2"),"x = "+Fr("y + 4","5"),"l = "+Fr("P − 2w","2"),"a = "+Fr("v − u","t"),"h = "+Fr("2A","b"),"r = "+Fr("C","2π"),"x = 3y − 1","x = "+Fr("y","3")+" + 2","x = 4(y + 5)","w = "+Fr("T − 20","40"),"x = "+Fr("7 − y","2"),"x = "+Fr("5y","2")]
K=["T = 40w + 20 gives the cooking time T minutes for w kg. Make w the subject. Find w when T = 100.","F = "+Fr("9C","5")+" + 32. Make C the subject. Find C when F = 212.","Make x the subject: y = "+Fr("2x","3")+" − 1",
   "Sam rearranges y = 4x + 8 to x = y − 8 ÷ 4. What has he done wrong?","P = 2(l + w). Make w the subject.","Make r the subject of A = πr².","E = "+Fr(1,2)+"m"+sup("v",2)+". Make v the subject.","v² = u² + 2as. Make s the subject."]
KA=["w = "+Fr("T − 20","40")+"; w = 2","C = "+Fr("5(F − 32)","9")+"; C = 100","x = "+Fr("3(y + 1)","2"),"He needs brackets: x = (y − 8) ÷ 4","w = "+Fr("P","2")+" − l","r = √("+Fr("A","π")+")","v = √("+Fr("2E","m")+")","s = "+Fr("v² − u²","2a")]
S["f-rearr"]=dict(title="Rearranging formulae",fs=13.5,pages=[[B("Good",G,GA,"Make x the subject (or the letter in brackets). One step.","U675",cols=4),B("Great",R,RA,"Two steps. Make x the subject (or the letter in brackets).","U675 U181",cols=4,grow=1.1),B("Killer",K,KA,"Exam-style.","U181",cols=2,grow=1.1)]])
# ---------- Listing outcomes
SSP=o.SSP
G=["List the outcomes of flipping a coin twice.","Outcomes for a coin and a 1–3 spinner?","3 drinks and 4 cakes: how many choices?","2-digit numbers from cards 1, 5, 8 (no repeats)?","Outcomes when two dice are rolled?","Grid: P(total 7)?","Grid: P(total 12)?","Grid: P(total less than 4)?",
   "2 starters and 5 mains: how many meals?","Pairs from Ann, Ben and Cal?","Red or blue shirt; black, grey or white trousers: list the outfits.","Grid: most likely total?","Grid: P(double)?","Grid: P(total is 10 or more)?"]
GA=["HH, HT, TH, TT","H1, H2, H3, T1, T2, T3","12","15, 18, 51, 58, 81, 85","36",Fr(1,6),Fr(1,36),Fr(1,12),"10","AB, AC, BC","RB, RG, RW, BB, BG, BW","7",Fr(1,6),Fr(1,6)]
R=["A 3-digit code uses 0–9. How many codes?","2 letters (A–Z) then 1 digit: how many passwords?","Ways for 4 people to stand in a line?","Grid: P(total is prime)?","Dice and coin: P(head and a 6)?","3-digit numbers from 1, 2, 3, 4, no repeats?","4 breads, 5 fillings, with or without salad: choices?","A menu has 3 starters, 4 mains, 2 desserts. How many 3-course meals?",
   "How many 4-digit PINs use only odd digits?","Two 1–4 spinners are added. List the totals. P(total 5)?"]
RA=["1000","6760","24",Fr(15,36)+" = "+Fr(5,12),Fr(1,12),"24","40","24","625",Fr(4,16)+" = "+Fr(1,4)]
K=["How many even 3-digit numbers can be made from 1, 2, 3, 4, 5 with no repeats?","Two 1–4 spinners are multiplied. Find P(score over 6).","Ali has 5 T-shirts and some shorts. He can make 30 outfits. How many pairs of shorts?",
   "Two dice: P(the difference is 2)?","A captain and vice-captain are chosen from 8 players. How many ways?","A coin is flipped 3 times. List the outcomes. P(exactly 2 heads)?",
   "A café sells x types of sandwich and 4 drinks. There are 28 meal deals. Find x.","A dice is rolled twice. Find P(the second score is higher than the first)."]
assert sum(1 for t in itertools.permutations([1,2,3,4,5],3) if t[2]%2==0)==24 and sum(1 for i in range(1,5) for j in range(1,5) if i*j>6)==6 and sum(1 for i in range(1,7) for j in range(1,7) if abs(i-j)==2)==8 and sum(1 for i in range(1,7) for j in range(1,7) if j>i)==15
KA=["24","6 out of 16 = "+Fr(3,8),"6",Fr(8,36)+" = "+Fr(2,9),"56","HHH, HHT, HTH, THH, HTT, THT, TTH, TTT; "+Fr(3,8),"7",Fr(15,36)+" = "+Fr(5,12)]
S["f-counting"]=dict(title="Listing outcomes",fs=13,pages=[[B("Good",G,GA,"Q6–8 and Q12–14 use the grid. List systematically.","U714 U104",cols=2,pre=SSP,prew=230,split=8,cols2=3),B("Great",R,RA,"The product rule: multiply the numbers of choices.","U714 U104",cols=3),B("Killer",K,KA,"Exam-style problems.","U714",cols=2,grow=1.1)]])
# ---------- Relative frequency
RT=o.RT
G=["Relative frequency of red?","Relative frequency of green?","Most common colour?","Is the spinner fair? Explain.","A fair dice is rolled 60 times. Expected 6s?","A fair coin is flipped 50 times. Expected heads?","P(red) = 0.3. Reds in 200 spins?","P(win) = "+Fr(1,5)+". Wins in 40 games?",
   "A pin lands up 12 times in 40 throws. Relative frequency?","It rained on 20 of 80 days. Estimate P(rain).","Fair dice, 300 rolls: expected even numbers?","P(late) = 0.05. Late days in 180?","Fair spinner with 5 equal parts, 100 spins: expected for one part?","P(defective) = 0.02. Defective in 1500?"]
GA=["0.18","0.32","Green","Probably not: a fair spinner would give about 25 of each","10","25","60","8","0.3","0.25","150","9","20","30"]
R=["A coin lands heads 128 times in 200. Is it biased? Explain.","Jo gets six 3s in 20 rolls and says the dice is biased. Why might she be wrong?","Who has the better estimate: Sam (30 throws) or Kim (300)? Why?","A dice gives 32 fours in 120 rolls. Compare the relative frequency with the theory.",
   "Estimate the number of 4s in 600 rolls of that dice.","P(red) = 0.4. Expected reds in 75 spins?","A spinner: P(A) = 0.35, P(B) = 0.2, P(C) = x. Expected C in 400 spins?","A raffle sells 500 tickets. P(win) = 0.04. How many prizes?"]
RA=["Probably: expect about 100 heads","20 rolls is too few to tell","Kim: more trials give a better estimate",Fr(32,120)+" ≈ 0.27, against "+Fr(1,6)+" ≈ 0.17","160","30","180","20"]
K=["A bag has 20 red and blue counters. One is taken and replaced 50 times: 35 red. Estimate the number of red counters.","Two students test a coin. A: 40 heads in 100. B: 230 heads in 500. Combine the results to estimate P(heads).",
   "A biased dice: P(6) = 0.25. It is rolled 80 times. How many more 6s than expected from a fair dice?","A spinner lands on red 45 times in 150 spins. How many reds would you expect in 400 spins?","P(a seed grows) = 0.85. Jo plants 3 trays of 40 seeds. How many seeds would you expect not to grow?","Kim says ‘I rolled 10 sixes in 60 rolls, so the dice is fair.’ Is she right to be sure? Explain."]
KA=["14","0.45 (270 out of 600)","About 6.67 more (20 against 13.3)","120","18","No: it suggests it may be fair, but 60 rolls cannot prove it"]
S["f-relfreq"]=dict(title="Relative frequency",fs=13.5,pages=[[B("Good",G,GA,"Q1–4 use the table. Expected number = probability × trials.","U580 U166",cols=2,pre=RT,prew=320,split=4,cols2=4),B("Great",R,RA,"Experiments and fairness.","U166 U580",cols=2),B("Killer",K,KA,"Exam-style problems.","U166",cols=2,grow=1.1)]])
