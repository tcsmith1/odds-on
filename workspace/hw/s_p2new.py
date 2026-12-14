from fractions import Fraction as Fr
from math import gcd, sqrt
from sympy import symbols, expand, simplify, solve, Rational, factorint, sqrt as ssqrt, Eq
from helpers import f, m, R
x=symbols('x')
def sp(e): return f"<sup>{e}</sup>"
def E(a,n): return f"{a} × 10{sp(n)}"
def bx(t): return f'<span style="display: inline-block; border: 1.5px solid #16181D; border-radius: 3px; padding: 0 7px; margin: 0 2px; white-space: nowrap">{t}</span>'
def mach(*ops,inp="Input",out="Output"): return f"{inp} → "+" → ".join(bx(o) for o in ops)+f" → {out}"
def dot(d): return f'<span style="display: inline-block; position: relative">{d}<span style="position: absolute; left: 50%; top: -0.62em; transform: translateX(-50%); font-weight: 700">·</span></span>'
def rd(pre,rep,first_last=True):
    """pre: non-recurring part string like '0.1', rep: recurring digits string"""
    if len(rep)==1: return pre+dot(rep)
    return pre+dot(rep[0])+rep[1:-1]+dot(rep[-1])
S={}
# =================== FUNCTIONS (Top 30) ===================
G=[("f(x) = 3x + 5. Work out f(4).","17"),("f(x) = x² − 2x. Work out f(−3).","15"),("g(x) = 20 − 4x. Work out g(−2).","28"),("f(x) = 2x³. Work out f(3).","54"),
 (f"h(x) = {f('x + 7',2)}. Work out h(5).","6"),("f(x) = 5x − 3. Solve f(x) = 27.","x = 6"),("g(x) = x² + 1. Solve g(x) = 50.","x = 7 or x = −7"),(f"f(x) = {R('x + 9')}. Work out f(16).","5"),
 ("f(x) = 4x + 1. Write an expression for f(2a).","8a + 1"),("f(x) = 7 − x. Work out f(10).","−3"),
 ("Work out the output when the input is 6.<br>"+mach("× 4","− 1"),"23"),("Work out the input when the output is 35.<br>"+mach("× 4","− 1"),"9")]
assert 3*4+5==17 and 9+6==15 and 20+8==28 and 2*27==54 and (5+7)/2==6 and 6*4-1==23 and (35+1)/4==9
R_=[("f(x) = 2x + 3 and g(x) = x − 5. Work out fg(7).","g(7) = 2, f(2) = 7"),("f(x) = 2x + 3 and g(x) = x − 5. Work out gf(7).","f(7) = 17, g(17) = 12"),
 ("f(x) = 3x − 4. Find f⁻¹(x).",f"f⁻¹(x) = {f('x + 4',3)}"),(f"g(x) = {f('x + 2',5)}. Find g⁻¹(x).","g⁻¹(x) = 5x − 2"),("h(x) = 10 − 2x. Find h⁻¹(x).",f"h⁻¹(x) = {f('10 − x',2)}"),
 ("f(x) = x² and g(x) = x + 3. Find fg(x).","(x + 3)²"),("f(x) = x² and g(x) = x + 3. Find gf(x).","x² + 3"),("f(x) = 4x − 1 and g(x) = 2x + 5. Find fg(x).","4(2x + 5) − 1 = 8x + 19"),
 ("f(x) = 4x − 1 and g(x) = 2x + 5. Find gf(x).","2(4x − 1) + 5 = 8x + 3"),("f(x) = 5x + 2. Work out f⁻¹(17).","3"),("f(x) = x³. Work out f⁻¹(64).","4"),
 (f"f(x) = {f(12,'x')}, x ≠ 0. Show that f⁻¹(x) = f(x).",f"y = {f(12,'x')} gives x = {f(12,'y')}, so f⁻¹(x) = {f(12,'x')}")]
assert expand(4*(2*x+5)-1)==8*x+19 and expand(2*(4*x-1)+5)==8*x+3
K=[("f(x) = 3x + 1 and g(x) = x². Solve fg(x) = 49.","3x² + 1 = 49, x² = 16, x = 4 or −4"),("f(x) = 2x − 5. Solve f(x) = f⁻¹(x).",f"f⁻¹(x) = {f('x + 5',2)}; 4x − 10 = x + 5; x = 5"),
 ("f(x) = x² − 4 and g(x) = x + 2. Show that fg(x) = x(x + 4).","(x + 2)² − 4 = x² + 4x = x(x + 4)"),(f"f(x) = {f('2x + 1','x − 3')}. Find f⁻¹(x).",f"y(x − 3) = 2x + 1, so x(y − 2) = 3y + 1; f⁻¹(x) = {f('3x + 1','x − 2')}"),
 ("f(x) = 4x + a and f(3) = 19. Work out f⁻¹(11).","a = 7, so f⁻¹(11) = (11 − 7) ÷ 4 = 1"),("f(x) = x + 4 and g(x) = 2x². Solve gf(x) = fg(x).",f"2x² + 16x + 32 = 2x² + 4; 16x = −28; x = −{m(1,3,4)}"),
 ("f(x) = 3x − 2 and g(x) = ax + b. fg(x) = 6x + 13. Find a and b.","3ax + 3b − 2 = 6x + 13: a = 2, b = 5"),("f(x) = 2x + 3. Find ff(x) and solve ff(x) = 37.","ff(x) = 4x + 9; x = 7"),
 (f"g(x) = {f(1,'x + 2')}. Which value of x cannot be input? Give a reason.","x = −2: you cannot divide by 0"),("f(x) = 5 − x. Show that ff(x) = x.","f(5 − x) = 5 − (5 − x) = x")]
assert solve(3*x**2+1-49,x)==[-4,4] and solve(2*x-5-(x+5)/2,x)==[5] and expand((x+2)**2-4)==expand(x*(x+4))
assert solve(2*(x+4)**2-(2*x**2+4),x)==[Rational(-7,4)] and expand(2*(2*x+3)+3)==4*x+9 and solve(4*x+9-37,x)==[7]
yv=symbols('y'); assert simplify(((3*x+1)/(x-2)).subs(x,(2*yv+1)/(yv-3))-yv)==0
S["h-functions"]=dict(title="Functions",cols=(3,3,2),fs=14,acols=(3,2,2),
 codes=("U637","U895 U448 U996","U448 U996"),
 ins=("Substitute into a function, solve f(x) = k, and use function machines.","Composite functions fg(x) and inverse functions f⁻¹(x).","Exam-style: solve, prove and find unknowns. Show your working."),
 G=[a for a,_ in G],GA=[b for _,b in G],R=[a for a,_ in R_],RA=[b for _,b in R_],K=[a for a,_ in K],KA=[b for _,b in K])

# =================== STANDARD FORM ===================
G=[("Write 45 000 in standard form.",E(4.5,4)),("Write 3 600 000 in standard form.",E(3.6,6)),("Write 0.007 in standard form.",E(7,"−3")),("Write 0.000 052 in standard form.",E(5.2,"−5")),
 ("Write 802 000 000 in standard form.",E(8.02,8)),("Write 0.6 in standard form.",E(6,"−1")),(f"Write {E(3.2,5)} as an ordinary number.","320 000"),(f"Write {E(7,'−4')} as an ordinary number.","0.0007"),
 (f"Write {E(1.05,3)} as an ordinary number.","1050"),(f"Write {E(4.8,'−2')} as an ordinary number.","0.048"),(f"Write {E(34,5)} in standard form.",E(3.4,6)),(f"Write {E(0.25,'−3')} in standard form.",E(2.5,"−4")),
 (f"Write in order, smallest first:<br>{E(3.1,4)}, {E(2.9,5)}, {E(8,3)}, {E(3.05,4)}",f"{E(8,3)}, {E(3.05,4)}, {E(3.1,4)}, {E(2.9,5)}"),(f"Which is bigger, {E(6,'−3')} or {E(5,'−2')}?",f"{E(5,'−2')} (0.05 > 0.006)")]
assert 45000==4.5e4 and 0.000052==5.2e-5 and 34e5==3.4e6 and 0.25e-3==2.5e-4
def bk(a,n): return f"({E(a,n)})"
R_=[(f"{bk(3,4)} × {bk(2,5)}",E(6,9)),(f"{bk(4,3)} × {bk(5,6)}",E(2,10)),(f"{bk(8,7)} ÷ {bk(2,3)}",E(4,4)),(f"{bk(6,5)} ÷ {bk(3,'−2')}",E(2,7)),
 (f"{bk(3,'−4')} × {bk(7,'−2')}",E(2.1,"−5")),(f"{bk(1.2,4)} ÷ {bk(4,9)}",E(3,"−6")),(f"{E(4,5)} + {E(3,4)}",E(4.3,5)),(f"{E(6.2,'−3')} − {E(4,'−4')}",E(5.8,"−3")),
 (f"{bk(2,3)}²",E(4,6)),(f"{bk(5,'−4')}²",E(2.5,"−7")),(R(E(1.6,9)),E(4,4)),(f"{E(3.5,6)} ÷ 7000",E(5,2))]
from decimal import Decimal as D
for a,b in [(D(3e4)*D(2e5),D("6e9")),(D("8e7")/D("2e3"),D("4e4")),(D("6e5")/D("3e-2"),D("2e7")),(D("3e-4")*D("7e-2"),D("2.1e-5")),(D("1.2e4")/D("4e9"),D("3e-6")),(D("4e5")+D("3e4"),D("4.3e5")),(D("6.2e-3")-D("4e-4"),D("5.8e-3")),(D("5e-4")**2,D("2.5e-7")),(D("1.6e9").sqrt(),D("4e4")),(D("3.5e6")/7000,D("5e2"))]: assert a==b,(a,b)
K=[("A grain of sand has a mass of "+E(3,"−5")+" g. How many grains are in 1.2 kg of sand? Give your answer in standard form.",f"1200 ÷ ({E(3,'−5')}) = {E(4,7)}"),
 ("The Sun is "+E(1.5,8)+" km from Earth. Light travels at "+E(3,5)+" km per second. How many seconds does light from the Sun take to reach Earth?","500 seconds"),
 (f"A = {E(2.4,5)} and B = {E(6,3)}. How many times bigger is A than B?","40"),(f"a = {E(5,8)} and b = {E(2,'−3')}. Work out ab and a ÷ b, in standard form.",f"ab = {E(1,6)}; a ÷ b = {E(2.5,11)}"),
 ("A country has a population of "+E(6.7,7)+" and an area of "+E(2.4,5)+" km². Work out the number of people per km², to 2 significant figures.","280 (279.16…)"),
 (f"({E(4.5,'n')}) ÷ ({E(9,3)}) = {E(5,4)}. Work out n.","0.5 × 10ⁿ⁻³ = 5 × 10ⁿ⁻⁴, so n = 8"),
 (f"Show that ({E(6,4)})² ÷ ({E(1.2,3)}) = {E(3,6)}",f"{E(3.6,9)} ÷ ({E(1.2,3)}) = {E(3,6)}"),("A virus is "+E(1.2,"−7")+" m long. How many of these viruses, end to end, would make a line 3 mm long?",f"0.003 ÷ ({E(1.2,'−7')}) = {E(2.5,4)}"),
 (f"Work out ({E(4,6)} + {E(8,5)}) ÷ 2. Give your answer in standard form.",E(2.4,6)),(f"Ali says 0.000 34 = {E(3.4,4)}. Explain his mistake and give the correct answer.",f"The number is less than 1, so the power is negative: {E(3.4,'−4')}")]
for a,b in [(D(1200)/D("3e-5"),D("4e7")),(D("1.5e8")/D("3e5"),500),(D("2.4e5")/D("6e3"),40),(D("5e8")*D("2e-3"),D("1e6")),(D("5e8")/D("2e-3"),D("2.5e11")),(D("4.5e8")/D("9e3"),D("5e4")),(D("6e4")**2/D("1.2e3"),D("3e6")),(D("0.003")/D("1.2e-7"),D("2.5e4")),((D("4e6")+D("8e5"))/2,D("2.4e6"))]: assert a==b,(a,b)
assert round(6.7e7/2.4e5,-1)==280
S["h-stdform"]=dict(title="Standard form",cols=(2,3,2),fs=14,acols=(3,3,2),
 codes=("U330 U534","U264 U290","U264 U161"),
 ins=("Convert to and from standard form, and order numbers.","No calculator. Give each answer in standard form.","Exam-style problems. Q31 allows a calculator. Give answers in standard form where it helps."),
 G=[a for a,_ in G],GA=[b for _,b in G],R=[a for a,_ in R_],RA=[b for _,b in R_],K=[a for a,_ in K],KA=[b for _,b in K])

# =================== PRIMES, HCF & LCM ===================
def pf(n):
    d=factorint(n); return " × ".join(f"{p}{sp(e)}" if e>1 else str(p) for p,e in sorted(d.items()))
G=[(str(n),pf(n)) for n in (36,60,84,90,126,150,200,252)]
G+=[("List the prime numbers between 20 and 40.","23, 29, 31, 37"),("Find the HCF of 18 and 24.","6"),("Find the LCM of 6 and 8.","24"),("Find the HCF and the LCM of 15 and 35.","HCF 5, LCM 105")]
R_=[]
for a,b in [(72,120),(84,126),(90,150),(168,180)]:
    l=a*b//gcd(a,b); R_.append((f"{a} and {b}",f"{a} = {pf(a)}, {b} = {pf(b)}; HCF {gcd(a,b)}, LCM {l}"))
R_+=[(f"A = 2{sp(3)} × 3 × 5{sp(2)} and B = 2{sp(2)} × 3{sp(3)} × 5. Find the HCF of A and B. Leave it as a product of primes.",f"2{sp(2)} × 3 × 5 = 60"),
 (f"A = 2{sp(3)} × 3 × 5{sp(2)} and B = 2{sp(2)} × 3{sp(3)} × 5. Find the LCM of A and B. Leave it as a product of primes.",f"2{sp(3)} × 3{sp(3)} × 5{sp(2)} = 5400"),
 (f"x = 2{sp(4)} × 7 and y = 2 × 3{sp(2)} × 7{sp(2)}. Find the HCF and LCM of x and y.",f"HCF 2 × 7 = 14; LCM 2{sp(4)} × 3{sp(2)} × 7{sp(2)} = 7056"),
 ("Find the HCF and LCM of 12, 18 and 30.","HCF 6, LCM 180"),(f"360 = 2{sp(3)} × 3{sp(2)} × 5. Write 720 as a product of prime factors.",f"2{sp(4)} × 3{sp(2)} × 5"),
 (f"360 = 2{sp(3)} × 3{sp(2)} × 5. Write 1080 as a product of prime factors.",f"2{sp(3)} × 3{sp(3)} × 5"),(f"N = 2{sp(2)} × 3 × 7. Is N a multiple of 12? Give a reason.","Yes: N = 12 × 7"),
 ("Write 196 as a product of prime factors. Hence explain why 196 is a square number.",f"2{sp(2)} × 7{sp(2)} = (2 × 7)²: every power is even")]
assert gcd(2**3*3*25,4*27*5)==60 and 2**3*27*25//1==5400 and 2**4*9*49==7056 and gcd(gcd(12,18),30)==6 and pf(720)=="2<sup>4</sup> × 3<sup>2</sup> × 5" and pf(1080)=="2<sup>3</sup> × 3<sup>3</sup> × 5"
K=[("Buses on route A leave every 12 minutes. Buses on route B leave every 20 minutes. Both leave at 9 am. When do they next leave together?","LCM 60: 10 am"),
 ("Hot dogs come in packs of 8 and buns in packs of 10. What is the smallest number of each pack Jo can buy to have the same number of hot dogs and buns?","LCM 40: 5 packs of hot dogs, 4 packs of buns"),
 ("A rectangle 84 cm by 60 cm is cut into identical squares with no waste. What is the largest possible square, and how many are there?","HCF 12: 12 cm squares, 7 × 5 = 35"),
 ("The HCF of two numbers is 6 and their LCM is 72. One number is 18. Find the other.","6 × 72 ÷ 18 = 24"),
 ("Two numbers have an HCF of 7 and an LCM of 70. Both numbers are greater than 7. Find the two numbers.","14 and 35"),
 (f"n = 2{sp('a')} × 3{sp('b')}. n = 72. Find a and b.","a = 3, b = 2"),
 (f"m = 2{sp(3)} × 3 × 5{sp(2)}. Find the smallest whole number k so that mk is a square number.","k = 6 (gives 2⁴ × 3² × 5²)"),
 (f"Write 1200 as a product of prime factors. Hence find the smallest whole number you multiply 1200 by to make a cube number.",f"1200 = 2{sp(4)} × 3 × 5{sp(2)}; × 2² × 3² × 5 = 180"),
 ("Two lighthouses flash every 18 seconds and every 24 seconds. They flash together at midnight. How many times do they flash together in the next 10 minutes?","LCM 72 s; 600 ÷ 72 = 8.33…, so 8 times"),
 ("Explain why the LCM of two different prime numbers p and q is pq.","They share no common factor except 1, so HCF = 1 and LCM = pq ÷ 1 = pq")]
assert 84*60//(12*12)==35 and 6*72//18==24 and gcd(14,35)==7 and 14*35//7==70 and 2**3*9==72 and 600//72==8 and 1200*180==60**3
S["h-primes"]=dict(title="Primes, prime factors, HCF & LCM",cols=(4,2,2),fs=13.5,acols=(4,1,2),
 codes=("U739 U529","U250","U125 U250"),
 ins=("Q1–8: write each number as a product of prime factors, in index form. Q9–12: primes, HCF and LCM.","Q13–16: write both numbers as products of primes, then find the HCF and LCM (a Venn diagram may help).","Problem solving. Decide whether you need the HCF or the LCM."),
 G=[a for a,_ in G],GA=[b for _,b in G],R=[a for a,_ in R_],RA=[b for _,b in R_],K=[a for a,_ in K],KA=[b for _,b in K])

# =================== FDP & RECURRING DECIMALS ===================
G=[(f"Write {f(3,8)} as a decimal.","0.375"),(f"Write {f(7,20)} as a percentage.","35%"),("Write 0.45 as a fraction in its simplest form.",f(9,20)),("Write 0.125 as a fraction in its simplest form.",f(1,8)),
 ("Write 64% as a fraction in its simplest form.",f(16,25)),("Write 2.5% as a decimal.","0.025"),(f"Write {f(11,40)} as a decimal.","0.275"),("Write 1.35 as a mixed number.",m(1,7,20)),
 (f"Write in order, smallest first: {f(2,5)}, 0.38, 41%, {f(3,8)}",f"{f(3,8)}, 0.38, {f(2,5)}, 41%"),(f"Write in order, smallest first: 0.7, {f(5,8)}, 66%, {f(2,3)}",f"{f(5,8)}, 66%, {f(2,3)}, 0.7"),
 (f"Write {f(1,3)} as a recurring decimal using dot notation.",rd("0.","3")),(f"Write {f(2,11)} as a recurring decimal using dot notation.",rd("0.","18"))]
assert Fr(3,8)==Fr("0.375") and Fr(9,20)==Fr("0.45") and Fr(16,25)==Fr(64,100) and Fr(11,40)==Fr("0.275") and sorted([Fr(2,5),Fr("0.38"),Fr(41,100),Fr(3,8)])==[Fr(3,8),Fr("0.38"),Fr(2,5),Fr(41,100)] and sorted([Fr(7,10),Fr(5,8),Fr(66,100),Fr(2,3)])==[Fr(5,8),Fr(66,100),Fr(2,3),Fr(7,10)]
def rec(pre,rep):
    """value of 0.pre(rep recurring)"""
    a=len(pre); b=len(rep); n=int(pre+rep) if pre or rep else 0; mm=int(pre) if pre else 0
    return Fr(n-mm, (10**b-1)*10**a)
R_=[(f"Write {f(5,6)} as a recurring decimal.",rd("0.8","3")),(f"Write {f(4,9)} as a recurring decimal.",rd("0.","4")),(f"Write {f(7,11)} as a recurring decimal.",rd("0.","63")),(f"Write {f(2,7)} as a recurring decimal.",rd("0.","285714")),
 (f"Write {rd('0.','7')} as a fraction.",f(7,9)),(f"Write {rd('0.','36')} as a fraction in its simplest form.",f(4,11)),(f"Write {rd('0.','27')} as a fraction in its simplest form.",f(3,11)),(f"Write {rd('0.1','6')} as a fraction in its simplest form.",f(1,6)),
 (f"Write {rd('0.4','5')} as a fraction in its simplest form.",f(41,90)),(f"Write {rd('1.','3')} as a mixed number.",m(1,1,3)),(f"Write {rd('0.','123')} as a fraction in its simplest form.",f(41,333)),(f"Which is bigger, {rd('0.','6')} or 0.67? Give a reason.",f"0.67, because {rd('0.','6')} = 0.666… < 0.670")]
assert rec("","7")==Fr(7,9) and rec("","36")==Fr(4,11) and rec("","27")==Fr(3,11) and rec("1","6")==Fr(1,6) and rec("4","5")==Fr(41,90) and rec("","123")==Fr(41,333)
assert 2*10**6//7==285714 and Fr(7,11)==rec("","63") and Fr(5,6)==rec("8","3")
K=[(f"Prove algebraically that {rd('0.','45')} = {f(5,11)}.",f"x = 0.4545…, 100x = 45.4545…; 99x = 45; x = {f(45,99)} = {f(5,11)}"),(f"Prove algebraically that {rd('0.2','7')} = {f(5,18)}.",f"100x − 10x = 27.7… − 2.7… = 25; x = {f(25,90)} = {f(5,18)}"),
 (f"Prove algebraically that {rd('0.1','36')} = {f(3,22)}.",f"1000x − 10x = 136.36… − 1.36… = 135; x = {f(135,990)} = {f(3,22)}"),(f"Write {rd('0.','81')} + {rd('0.','18')} as a single number.",f"{f(81,99)} + {f(18,99)} = 1"),
 (f"Work out {rd('0.','3')} × {rd('0.','6')}. Give your answer as a fraction.",f"{f(1,3)} × {f(2,3)} = {f(2,9)}"),(f"Show that {rd('0.','9')} = 1.","x = 0.999…, 10x = 9.999…; 9x = 9; x = 1"),
 (f"Without dividing, explain why {f(7,40)} is a terminating decimal but {f(7,30)} is not.","40 = 2³ × 5 (only 2s and 5s); 30 = 2 × 3 × 5 has a factor 3"),
 (f"Write {rd('0.','5')} + {rd('0.','05')} as a fraction in its simplest form.",f"{f(5,9)} + {f(5,99)} = {f(60,99)} = {f(20,33)}"),
 (f"Write these in order, smallest first: {rd('0.','34')}, 0.34, {rd('0.3','4')}, {f(17,50)}",f"0.34 = {f(17,50)}, {rd('0.','34')} (0.3434…), {rd('0.3','4')} (0.3444…)"),
 (f"x = {rd('0.','1')}. Write 10x + {rd('0.','8')} as a fraction.",f"10 × {f(1,9)} + {f(8,9)} = {f(18,9)} = 2")]
assert rec("","45")==Fr(5,11) and rec("2","7")==Fr(5,18) and rec("1","36")==Fr(3,22) and rec("","81")+rec("","18")==1 and Fr(1,3)*Fr(2,3)==Fr(2,9) and rec("","5")+rec("","05")==Fr(20,33)
assert Fr(17,50)==Fr("0.34") < rec("","34") < rec("3","4") and 10*Fr(1,9)+Fr(8,9)==2
S["h-fdp"]=dict(title="FDP & recurring decimals",cols=(3,3,2),fs=14,acols=(3,3,2),
 codes=("U888 U594","U550 U689","U689"),
 ins=("No calculator. Convert between fractions, decimals and percentages, and order them.","Fractions to recurring decimals, and recurring decimals to fractions.","Proofs and problems with recurring decimals. Show every step."),
 G=[a for a,_ in G],GA=[b for _,b in G],R=[a for a,_ in R_],RA=[b for _,b in R_],K=[a for a,_ in K],KA=[b for _,b in K])
