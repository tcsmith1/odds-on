from pick import pick, sgH, order
from testgen import P, Q
import th3, th4
from fractions import Fraction as Fr
from fh import frac
from sympy import symbols, factor, expand
x=symbols('x'); F=lambda n,d:frac(Fr(n,d))
names={"h-transform":("25","Transformations"),"h-compound":("26","Compound interest"),"h-measures":("27","Speed, density"),"h-factorise":("28","Factorising"),"h-solvequad":("28","Solving quadratics"),
       "h-stdform":("30","Standard form"),"h-sequences":("31","Sequences"),"h-estim":("33","Estimation"),"h-identities":("34","Identities"),"h-primes":("35","Primes, HCF, LCM"),"h-averages":("36","Averages")}
full={"h-transform":"Transformations","h-compound":"Compound interest, growth & decay","h-measures":"Speed, density & pressure","h-factorise":"Factorising quadratics","h-solvequad":"Solving quadratic equations",
      "h-stdform":"Standard form","h-sequences":"Sequences","h-estim":"Estimation","h-identities":"Identities & equivalence","h-primes":"Primes, prime factors, HCF & LCM","h-averages":"Averages: lists, tables & grouped data"}
assert expand((x+2)*(x+5))==x**2+7*x+10 and expand((x+5)*(x-3))==x**2+2*x-15 and expand((x-4)*(x-6))==x**2-10*x+24
assert expand((x-9)*(x+9))==x**2-81 and expand(2*(x-3)*(x+3))==2*x**2-18 and expand((5*x-2)*(5*x+2))==25*x**2-4
assert 4*7-3==25 and 2*4**2+3==35 and (11+18)==29 and (sum([4,8,9,11,13]))/5==9
SQG=pick("th4",2); SQG['parts'].append(P("Work out the 20th term of the sequence.",1,"83","ft 20 × their 4 + their 3"))
IDG=pick("th4",4); IDG['parts'].append(P("5(x − b) ≡ 5x − 35. Work out b.",1,"7",ans="b ="))
AVG=pick("th4",6); AVG['parts'].append(P("Work out the range of the same numbers.",1,"9"))
PRG=pick("th4",5); PRG['parts'].append(P("Write down the prime numbers between 20 and 30.",1,"23 and 29",ans=""))
EST=pick("th4",23); EST['parts'].append(P("Is your estimate in (b) an overestimate or an underestimate? Give a reason.",1,"Overestimate: £11.95 was rounded up to £12 (and 39 up to 40)",ans=""))
PRK=pick("th4",25); PRK['parts'][2]['marks']=2; PRK['parts'][2]['guide']="M1 84 = 2² × 3 × 7, so it needs another 3 × 7"
AVK=pick("th4",26); AVK['parts'][1]['marks']=2; AVK['parts'][1]['guide']="M1 1360 + 18 = 1378, then ÷ 20"
qs=[pick("th3",2),pick("th3",3),pick("th3",4),
    Q("h-factorise","Good",[P("Factorise x² + 7x + 10",2,"(x + 2)(x + 5)","B1 one correct bracket"),P("Factorise x² + 2x − 15",2,"(x + 5)(x − 3)","B1 one correct bracket")],calc=False),
    pick("th3",5),pick("th3",6),SQG,pick("th4",3),IDG,PRG,AVG,
    pick("th3",10),pick("th3",11),pick("th3",12),
    Q("h-factorise","Great",[P("Factorise x² − 81",1,"(x − 9)(x + 9)"),P("Factorise fully 2x² − 18",2,"2(x − 3)(x + 3)","M1 2(x² − 9)")],calc=False),
    pick("th3",14),
    Q("h-sequences","Great",[P("Here is a geometric sequence: &nbsp;2, 6, 18, 54, … Write down the next term.",1,"162"),P("A Fibonacci-type sequence starts 3, 4, 7, 11, … Write down the next two terms.",1,"18, 29"),P("Write down the 5th triangular number.",1,"15")],calc=False),
    pick("th4",13),pick("th4",15,refs={"your answer to Q6":"your answer to Q10"}),pick("th4",16),
    pick("th3",20),pick("th3",22),EST,PRK,AVK]
RK={k:(int(v[0]),k) for k,v in names.items()}
qs=order(qs,lambda t:RK[t])
T=dict(tier="Higher",no=3,grade="Grade 5 tests",gnum=5,title="Grade 5 check: test 3",range="25 to 36",why="It tells you where to start on worksheets 25 to 36 if you are aiming for a 5.",names=names,full=full,qs=qs,sg=sgH(names))
print("marks",sum(p['marks'] for q in qs for p in q['parts']))
