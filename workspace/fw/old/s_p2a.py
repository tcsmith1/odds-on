from fh import *
import sympy as sp
from fractions import Fraction as Q
from decimal import Decimal as D
S={}
sup=lambda b,e: f"{b}<sup>{e}</sup>"
x,y,a,b,p,q=sp.symbols('x y a b p q')
# ---------- Factors, multiples & primes
G=["List all the factors of 12.","List all the factors of 20.","List all the factors of 18.","Write the first five multiples of 6.","Write the first five multiples of 7.","Is 15 a prime number? Explain.",
   "List the prime numbers between 10 and 30.","Which of 4, 9, 11, 15 is prime?","Write down the factor pairs of 24.","List the common factors of 12 and 18.","Find the highest common factor (HCF) of 8 and 12.","Find the lowest common multiple (LCM) of 4 and 6.",
   "Is 36 a multiple of 8?","Find a number that is a multiple of both 3 and 5.","What is the smallest prime number?","Write down a factor of 35 that is prime."]
GA=["1, 2, 3, 4, 6, 12","1, 2, 4, 5, 10, 20","1, 2, 3, 6, 9, 18","6, 12, 18, 24, 30","7, 14, 21, 28, 35","No: 15 = 3 × 5","11, 13, 17, 19, 23, 29","11","1 × 24, 2 × 12, 3 × 8, 4 × 6","1, 2, 3, 6","4","12","No","e.g. 15 (any multiple of 15)","2","5 or 7"]
def pf(n):
    f=sp.factorint(n); return " × ".join(sup(k,v) if v>1 else str(k) for k,v in sorted(f.items()))
R=["Write 36 as a product of prime factors.","Write 60 as a product of prime factors.","Write 84 as a product of prime factors.","Write 150 as a product of prime factors.","Find the HCF of 24 and 36.","Find the LCM of 12 and 18.",
   "Find the HCF of 60 and 84.","Find the LCM of 8 and 10.","Is 91 prime? Explain.","Find the HCF and LCM of 15 and 25."]
RA=[pf(36),pf(60),pf(84),pf(150),str(sp.gcd(24,36)),str(sp.lcm(12,18)),str(sp.gcd(60,84)),str(sp.lcm(8,10)),"No: 91 = 7 × 13","HCF 5, LCM 75"]
K=["Bus A leaves every 12 minutes and bus B every 15 minutes. They both leave at 9:00. When do they next leave together?","Rolls come in packs of 6 and burgers in packs of 8. What is the smallest number of each you can buy to have the same number?",
   "Write 360 as a product of prime factors in index form.","The HCF of two numbers is 6 and the LCM is 72. One number is 18. Find the other.","Find the smallest number that is divisible by 2, 3, 4, 5 and 6.","Jo says all prime numbers are odd. Is she right?"]
assert sp.lcm(12,15)==60 and sp.lcm(6,8)==24 and sp.gcd(18,24)==6 and sp.lcm(18,24)==72 and sp.ilcm(2,3,4,5,6)==60
KA=["10:00 (LCM 60)","24 (4 packs of rolls, 3 packs of burgers)",pf(360),"24","60","No: 2 is prime and even"]
S["f-factors"]=dict(title="Factors, multiples & primes",cols=(4,2,2),fs=14,acols=(4,2,2),codes=("U211 U236","U739 U250","U751 U529"),grow=(1,1.1,1.1),
 ins=("Factors, multiples, primes, HCF and LCM.","Prime factors, HCF and LCM.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Order of operations
gb=["3+4*2","10-6/2","(3+4)*2","20/(2+3)","5*2+3*4","18-3*4","2+3**2","(2+3)**2","12/3+1","8-2*3+1","4*(6-1)","30/5*2","7+8/4","6**2/4","100-10*5","3*(2+4)-5"]
def sh(e): return e.replace("**2","²").replace("*"," × ").replace("/"," ÷ ").replace("-"," − ").replace("+"," + ")
def ev(e): v=sp.nsimplify(eval(e)); return str(v) if v.q==1 else str(float(v))
G=[sh(e) for e in gb]; GA=[ev(e) for e in gb]
rb=["4+3*(8-2)**2","(15-3)/(1+3)","2*3**2-4","50-(6+4)*3","5+(12/4)**2","3*4**2/6","(8+2)**2/(3+2)","-3+4*2"]
R=[sh(e) for e in rb]+["Put brackets in to make this true: 3 + 4 × 5 = 35","Put brackets in to make this true: 20 − 8 ÷ 4 = 3"]
RA=[ev(e).replace("-","−") for e in rb]+["(3 + 4) × 5 = 35","(20 − 8) ÷ 4 = 3"]
K=["Put brackets in to make this true: 2 × 3 + 4 × 5 = 70","Use a calculator: "+Fr("6.2 + 3.8","4.1 − 1.6"),"Work out √(16 + 9) × 2","Use 2, 3 and 4 once each with + and × to make 14.",
   "Jo says 10 − 3 + 2 = 5. Explain her mistake.","Use four 4s and any operations to make 1."]
assert 2*(3+4)*5==70 and (D("6.2")+D("3.8"))/(D("4.1")-D("1.6"))==4 and 2+3*4==14
KA=["2 × (3 + 4) × 5","4","10","2 + 3 × 4 = 14","Work left to right: 10 − 3 = 7, then 7 + 2 = 9","e.g. (4 + 4) ÷ (4 + 4)"]
S["f-bidmas"]=dict(title="Order of operations",cols=(4,3,2),fs=14.5,acols=(5,4,2),codes=("U976","U976","U976"),grow=(1,1,1),
 ins=("Brackets, indices, then × and ÷, then + and −.","Harder, and putting in brackets.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Standard form
def sfm(m,e): return f"{m} × {sup(10,str(e).replace('-','−'))}"
G=["Write "+sfm(3,4)+" as an ordinary number.","Write "+sfm("5.2",3)+" as an ordinary number.","Write "+sfm(7,-2)+" as an ordinary number.","Write "+sfm("4.1",-3)+" as an ordinary number.",
   "Write 6000 in standard form.","Write 45 000 in standard form.","Write 380 000 000 in standard form.","Write 0.009 in standard form.","Write 0.00032 in standard form.","Write 2 500 000 in standard form.",
   "Which is in standard form: 12 × 10³, 4.5 × 10², 0.8 × 10⁴?","Write "+sfm("9.06",5)+" as an ordinary number.","Write 0.05 in standard form.","Write "+sfm(1,6)+" as an ordinary number.","Which is bigger: "+sfm(3,5)+" or "+sfm(8,4)+"?","Write 70 in standard form."]
GA=["30 000","5200","0.07","0.0041",sfm(6,3),sfm("4.5",4),sfm("3.8",8),sfm(9,-3),sfm("3.2",-4),sfm("2.5",6),"4.5 × 10²","906 000",sfm(5,-2),"1 000 000",sfm(3,5),sfm(7,1)]
R=["("+sfm(2,3)+") × ("+sfm(3,4)+")","("+sfm(4,5)+") × ("+sfm(5,2)+")","("+sfm(8,6)+") ÷ ("+sfm(2,2)+")","("+sfm(9,-2)+") ÷ ("+sfm(3,3)+")","Work out "+sfm(3,4)+" + "+sfm(5,3)+". Give your answer in standard form.",
   "Order, smallest first: "+", ".join([sfm("4.2",3),sfm(9,2),sfm("1.5",4),sfm("3.8",3)]),"Use a calculator: ("+sfm("3.2",5)+") × ("+sfm("4.1",3)+")","Use a calculator: ("+sfm("7.2",8)+") ÷ ("+sfm("1.6",3)+")"]
RA=[sfm(6,7),sfm(2,8),sfm(4,4),sfm(3,-5),sfm("3.5",4),", ".join([sfm(9,2),sfm("3.8",3),sfm("4.2",3),sfm("1.5",4)]),sfm("1.312",9),sfm("4.5",5)]
assert D("3.2")*D("4.1")==D("13.12") and D("7.2")/D("1.6")==D("4.5")
K=["The mass of the Earth is about "+sfm(6,24)+" kg. The Moon is about "+sfm("7.3",22)+" kg. Roughly how many times heavier is the Earth?","A virus is "+sfm(2,-7)+" m long. How many would fit end to end in 1 cm?",
   "Light travels "+sfm(3,8)+" m in a second. How far does it travel in a minute? Give your answer in standard form.","Sam says "+sfm(12,5)+" is in standard form. Explain why not, and write it correctly.",
   "Which is bigger, "+sfm(4,-3)+" or "+sfm(3,-4)+"? Explain.","A city has "+sfm("2.4",6)+" people. "+sfm("6",5)+" of them are children. What fraction are children?"]
KA=["About 82 times ("+sfm(6,24)+" ÷ "+sfm("7.3",22)+" ≈ 82)",sfm(5,4)+" (50 000)",sfm("1.8",10)+" m","The first number must be between 1 and 10: "+sfm("1.2",6),sfm(4,-3)+" (0.004 &gt; 0.0003)",Fr(1,4)]
assert round(6e24/7.3e22)==82 and abs(0.01/2e-7-5e4)<1e-6
S["f-stdform"]=dict(title="Standard form",cols=(4,3,2),fs=14,acols=(4,3,2),codes=("U330 U534","U264 U534","U264"),grow=(1,1,1.05),
 ins=("Convert between ordinary numbers and standard form.","Calculate in standard form.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Expanding & factorising
def X(e): return str(sp.expand(sp.sympify(e)))
def pretty(s):
    r=s.replace("**2","²").replace("*","").replace("-"," − ").replace("+"," + ").replace("  "," ").strip()
    return ("−"+r[2:]) if r.startswith("− ") else r.replace("( − ","(−")
ge=["3*(x+2)","4*(a-1)","2*(3*x+5)","5*(2-y)","x*(x+4)","a*(b+3)","6*(2*p-3*q)","-2*(x+3)"]
gf=[("4*x+8","4(x + 2)"),("6*y-9","3(2y − 3)"),("10*a+15","5(2a + 3)"),("x**2+5*x","x(x + 5)"),("12*p-8","4(3p − 2)"),("3*a*b+6*a","3a(b + 2)"),("7*x-14","7(x − 2)"),("2*x**2+6*x","2x(x + 3)")]
for e,f in gf: assert sp.expand(sp.sympify(f.replace("(","*(").replace("−","-").replace("2y","2*y").replace("2a","2*a").replace("3p","3*p").replace("3a","3*a").replace("2x","2*x")))==sp.sympify(e)
def pe(e): return pretty(e.replace("*(","(").replace("**2","²"))
G=["Expand "+pe(e) for e in ge]+["Factorise "+pretty(e) for e,_ in gf]
GA=[pretty(str(sp.expand(sp.sympify(e)))) for e in ge]+[f for _,f in gf]
GA=[g.replace("x²","x²") for g in GA]
re_=["3*(x+2)+4*(x-1)","5*(2*y+1)-3*(y+2)","x*(x+3)+2*x","(x+2)*(x+3)","(x+5)*(x-2)","(x-4)**2"]
R=["Expand and simplify "+pe(e).replace(")(",")(") for e in re_]+["Factorise fully 12x² + 8x","Factorise fully 15ab − 10a","Factorise 9x + 12y − 3","Expand 2a(3a − 5)"]
RA=[pretty(str(sp.expand(sp.sympify(e)))) for e in re_]+["4x(3x + 2)","5a(3b − 2)","3(3x + 4y − 1)","6a² − 10a"]
K=["A rectangle is 4 cm by (2x + 3) cm. Write an expression for its area, and expand it.","Show that 3(2x + 4) − 2(x + 6) = 4x","Factorise fully 18x²y − 12xy²",
   "Find the missing terms: 5(□ + 3) = 10x + □","Expand and simplify (x + 3)(x − 3)","Jo factorises 8x + 12 as 2(4x + 6). Is this factorised fully? Explain."]
assert sp.expand(3*(2*x+4)-2*(x+6))==4*x and sp.factor(18*x**2*y-12*x*y**2)==6*x*y*(3*x-2*y)
KA=["4(2x + 3) = 8x + 12 cm²","6x + 12 − 2x − 12 = 4x","6xy(3x − 2y)","5(2x + 3) = 10x + 15","x² − 9","No: 4 is the HCF, so 4(2x + 3)"]
S["f-expand"]=dict(title="Expanding & factorising",cols=(4,3,2),fs=14,acols=(4,3,2),codes=("U179 U365","U179 U768 U365","U365 U768"),grow=(1,1.05,1.05),
 ins=("Q1–8: expand. Q9–16: factorise.","Expand and simplify, then double brackets.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Rearranging
G=["Make x the subject: y = x + 5","Make x the subject: y = x − 3","Make x the subject: y = 4x","Make x the subject: y = "+Fr("x","2"),"Make a the subject: P = 3a","Make b the subject: A = b + c",
   "Make t the subject: s = t − 7","Make m the subject: F = 10m","Make n the subject: k = "+Fr("n","5"),"Make w the subject: A = lw","Make c the subject: a = b + c","Make d the subject: s = "+Fr("d","t")]
GA=["x = y − 5","x = y + 3","x = "+Fr("y","4"),"x = 2y","a = "+Fr("P","3"),"b = A − c","t = s + 7","m = "+Fr("F","10"),"n = 5k","w = "+Fr("A","l"),"c = a − b","d = st"]
R=["Make x the subject: y = 2x + 3","Make x the subject: y = 5x − 4","Make l the subject: P = 2l + 2w","Make a the subject: v = u + at","Make h the subject: A = "+Fr(1,2)+"bh","Make r the subject: C = 2πr",
   "Make x the subject: y = "+Fr("x + 1","3"),"Make x the subject: y = 3(x − 2)"]
RA=["x = "+Fr("y − 3","2"),"x = "+Fr("y + 4","5"),"l = "+Fr("P − 2w","2"),"a = "+Fr("v − u","t"),"h = "+Fr("2A","b"),"r = "+Fr("C","2π"),"x = 3y − 1","x = "+Fr("y","3")+" + 2 (or "+Fr("y + 6","3")+")"]
K=["T = 40w + 20 gives the cooking time T minutes for w kg. Make w the subject, then find w when T = 100.","F = "+Fr("9C","5")+" + 32. Make C the subject.","Make x the subject: y = "+Fr("2x","3")+" − 1",
   "Sam rearranges y = 4x + 8 to x = y − 8 ÷ 4. What has he done wrong?","The perimeter of a rectangle is P = 2(l + w). Make w the subject.","Make u the subject: v² = u² + 2as"]
KA=["w = "+Fr("T − 20","40")+"; w = 2","C = "+Fr("5(F − 32)","9"),"x = "+Fr("3(y + 1)","2"),"He needs brackets: x = (y − 8) ÷ 4","w = "+Fr("P","2")+" − l","u = √(v² − 2as)"]
S["f-rearr"]=dict(title="Rearranging formulae",cols=(4,2,2),fs=14,acols=(4,3,2),codes=("U675","U675 U181","U181"),grow=(1,1.1,1.1),
 ins=("One step: do the opposite operation.","Two steps.","Harder."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Listing outcomes & sample spaces
SSP=tbl(["+","1","2","3","4","5","6"],[[str(i)]+[str(i+j) for j in range(1,7)] for i in range(1,7)],fs=11.5)
SSP='<div style="display: flex; flex-direction: column; gap: 4px; align-items: center"><p style="margin: 0; font-size: 12px; font-weight: 600">Two dice: total score</p>'+SSP+"</div>"
G=["List all the outcomes when a coin is flipped twice.","List all the outcomes for a coin and a spinner numbered 1, 2, 3.","A café has 3 drinks and 4 cakes. How many drink-and-cake choices are there?",
   "List all the 2-digit numbers you can make with the cards 1, 5, 8 (each used once).","How many outcomes when two dice are rolled?","Use the grid. Find P(total of 7).","Use the grid. Find P(total of 12).","Use the grid. Find P(total less than 4).",
   "A menu has 2 starters and 5 mains. How many meals of a starter and a main?","List the ways to pick 2 people from Ann, Ben and Cal.","Shirts: red, blue. Trousers: black, grey, white. List all the outfits.","Use the grid. What is the most likely total?"]
GA=["HH, HT, TH, TT","H1, H2, H3, T1, T2, T3","12","15, 18, 51, 58, 81, 85","36",Fr(6,36)+" = "+Fr(1,6),Fr(1,36),Fr(3,36)+" = "+Fr(1,12),"10","AB, AC, BC","RB, RG, RW, BB, BG, BW (6)","7"]
R=["A code is 3 digits, each 0 to 9. How many codes are there?","A password is 2 letters (A–Z) then 1 digit. How many passwords?","How many ways can 4 people stand in a line?","Use the grid. Find P(double).",
   "Use the grid. Find P(total is a prime number).","A dice and a coin. Find P(head and a 6).","How many 3-digit numbers can be made from 1, 2, 3, 4 with no repeats?","Sandwiches: 4 breads, 5 fillings, with or without salad. How many choices?"]
RA=["1000","6760","24",Fr(6,36)+" = "+Fr(1,6),Fr(15,36)+" = "+Fr(5,12),Fr(1,12),"24","40"]
import itertools
assert sum(1 for i in range(1,7) for j in range(1,7) if sp.isprime(i+j))==15 and len(list(itertools.permutations([1,2,3,4],3)))==24
K=["How many even 3-digit numbers can be made from 1, 2, 3, 4, 5 with no repeats?","A spinner (1–4) is spun twice and the scores are multiplied. Draw a sample space. Find P(score over 6).",
   "Ali has 5 T-shirts and some pairs of shorts. He can make 30 outfits. How many pairs of shorts?","Two dice are rolled. Find P(the difference is 2).","A team picks a captain and a vice-captain from 8 players. How many ways?","Find the number of 4-digit PINs that use only odd digits."]
assert sum(1 for t in itertools.permutations([1,2,3,4,5],3) if t[2]%2==0)==24 and sum(1 for i in range(1,5) for j in range(1,5) if i*j>6)==6 and sum(1 for i in range(1,7) for j in range(1,7) if abs(i-j)==2)==8
KA=["24","6 out of 16 = "+Fr(3,8),"6",Fr(8,36)+" = "+Fr(2,9),"56","625"]
S["f-counting"]=dict(title="Listing outcomes",cols=(3,2,2),fs=14,acols=(3,2,2),codes=("U714 U104","U714 U104","U714"),pre={"G":SSP},prew=230,split={"G":6},cols2={"G":3},grow=(1.4,1,1),
 ins=("Q6–8 and Q12 use the grid. List systematically.","The product rule: multiply the number of choices.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Relative frequency
RT=tbl(["Colour","Red","Blue","Green","Yellow"],[["Frequency","18","25","32","25"]],fs=12)
RT='<div style="display: flex; flex-direction: column; gap: 4px; align-items: center"><p style="margin: 0; font-size: 12px; font-weight: 600">A spinner is spun 100 times</p>'+RT+"</div>"
G=["Use the table. Find the relative frequency of red.","Find the relative frequency of green.","Which colour came up most often?","Do you think the spinner is fair? Explain.",
   "A fair dice is rolled 60 times. How many 6s would you expect?","A fair coin is flipped 50 times. How many heads would you expect?","P(red) = 0.3. The spinner is spun 200 times. How many reds would you expect?",
   "P(win) = "+Fr(1,5)+". The game is played 40 times. How many wins would you expect?","A drawing pin lands point up 12 times in 40 throws. Find the relative frequency.","In 80 days, it rained on 20. Estimate P(rain).","A fair dice is rolled 300 times. How many even numbers would you expect?","P(late) = 0.05. How many late days in 180 days?"]
GA=["0.18","0.32","Green","Probably not: a fair spinner would give about 25 of each","10","25","60","8","0.3","0.25","150","9"]
R=["A coin is flipped 200 times and lands heads 128 times. Is it biased? Explain.","Jo rolls a dice 20 times and gets six 3s. She says it is biased. Explain why she might be wrong.","Who has the better estimate: Sam (30 throws) or Kim (300 throws)? Why?",
   "A dice is rolled 120 times. A 4 comes up 32 times. Find the relative frequency, and compare with the theoretical probability.","Estimate how many times a 4 would come up in 600 rolls of the same dice.","P(red) = 0.4 for a biased coin-spinner. It is spun 75 times. Expected reds?"]
RA=["Probably: expect about 100 heads; 128 is a lot more","20 rolls is too few to tell","Kim: more trials give a better estimate",Fr(32,120)+" ≈ 0.27, more than "+Fr(1,6)+" ≈ 0.17","160","30"]
K=["A bag has red and blue counters. A counter is taken and replaced 50 times: 35 red. There are 20 counters. Estimate the number of red.","A spinner has P(A) = 0.35, P(B) = 0.2, P(C) = x. It is spun 400 times. How many C would you expect?",
   "A raffle sells 500 tickets. P(win a prize) = 0.04. How many prizes are there?","Two students test the same coin. A: 40 heads in 100. B: 230 heads in 500. Combine the results to estimate P(heads)."]
KA=["14","180 (x = 0.45)","20",Fr(270,600)+" = 0.45"]
S["f-relfreq"]=dict(title="Relative frequency",cols=(4,2,2),fs=14,acols=(4,2,2),codes=("U580 U166","U166 U580","U166"),pre={"G":RT},prew=320,split={"G":4},cols2={"G":4},grow=(1.2,1.1,1),
 ins=("Q1–4 use the table. Expected number = probability × number of trials.","Experiments and fairness.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
S["f-relfreq"]["cols"]=(2,2,2)
