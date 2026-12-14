from helpers import *
# (display, sympy expr string, answer html)
G=[(pw(5,0),"5**0","1"),(pw(7,"−1"),"7**-1",f(1,7)),(pw(4,"−1"),"4**-1",f(1,4)),(pw(br(f(1,6)),"−1"),"Rational(1,6)**-1","6"),
   (pw(br(f(3,4)),"−1"),"Rational(3,4)**-1",f(4,3)),(pw(br(f(2,5)),0),"Rational(2,5)**0","1"),(pw("0.5","−1"),"Rational(1,2)**-1","2"),(pw("0.2","−1"),"Rational(1,5)**-1","5"),
   (pw(10,"−1"),"10**-1",f(1,10)+" or 0.1"),(pw(3,"−2"),"3**-2",f(1,9)),(pw(2,"−3"),"2**-3",f(1,8)),(pw(10,"−2"),"10**-2",f(1,100)+" or 0.01"),
   (pw(br(f(1,3)),"−2"),"Rational(1,3)**-2","9"),(pw(br(f(2,3)),"−2"),"Rational(2,3)**-2",f(9,4)),(pw("0.1","−2"),"Rational(1,10)**-2","100"),(f"{pw(8,0)} + {pw(8,'−1')}","8**0+Rational(1,8)",m(1,1,8))]
R_=[(pf(49,1,2),"49**Rational(1,2)","7"),(pf(64,1,3),"64**Rational(1,3)","4"),(pf(25,1,2,1),"25**Rational(-1,2)",f(1,5)),(pf(8,1,3,1),"8**Rational(-1,3)",f(1,2)),
   (pf(br(f(9,16)),1,2),"Rational(9,16)**Rational(1,2)",f(3,4)),(pf(br(f(27,125)),1,3),"Rational(27,125)**Rational(1,3)",f(3,5)),(pf(br(f(4,9)),1,2,1),"Rational(4,9)**Rational(-1,2)",f(3,2)),
   (pf(br(f(1,64)),1,3,1),"Rational(1,64)**Rational(-1,3)","4"),(pf("0.36",1,2),"Rational(36,100)**Rational(1,2)","0.6"),(pf("0.008",1,3),"Rational(8,1000)**Rational(1,3)","0.2"),
   (pf("0.25",1,2,1),"Rational(1,4)**Rational(-1,2)","2"),(pf(16,1,4),"16**Rational(1,4)","2"),(pf(81,1,4,1),"81**Rational(-1,4)",f(1,3)),
   (pf(br(f(1,32)),1,5),"Rational(1,32)**Rational(1,5)",f(1,2)),(pf("0.01",1,2,1),"Rational(1,100)**Rational(-1,2)","10")]
K=[(pf(8,2,3),"8**Rational(2,3)","4"),(pf(27,2,3,1),"27**Rational(-2,3)",f(1,9)),(pf(16,3,4),"16**Rational(3,4)","8"),(pf(25,3,2),"25**Rational(3,2)","125"),
   (pf(4,3,2,1),"4**Rational(-3,2)",f(1,8)),(pf(br(f(9,4)),3,2),"Rational(9,4)**Rational(3,2)",f(27,8)),(pf(br(f(8,27)),2,3,1),"Rational(8,27)**Rational(-2,3)",f(9,4)),
   (pf(br(f(16,81)),3,4,1),"Rational(16,81)**Rational(-3,4)",f(27,8)),(pf("0.04",3,2),"Rational(4,100)**Rational(3,2)","0.008"),(pf("0.25",3,2,1),"Rational(1,4)**Rational(-3,2)","8"),
   (pf("0.064",2,3),"Rational(64,1000)**Rational(2,3)","0.16"),(f"{pf(64,2,3,1)} × {pf(16,1,2)}","64**Rational(-2,3)*16**Rational(1,2)",f(1,4)),
   (f"{pf('x',3,2)} = 27. Find x.",None,"x = 9"),(f"{pw(9,'x')} = {f(1,27)}. Find x.",None,f"x = −{f(3,2)}"),(f"Write {f(1,R(8))} as a power of 2.",None,pf(2,3,2,1))]
S={"h-negidx":dict(title="Negative, zero & fractional indices",cols=(4,3,3),fs=15,afs=14,
 ins=("No calculator. Zero and negative powers. Give fractions in their simplest form.","Roots: a power of 1/n means the nth root.","Roots and powers: work out the root first, then the power."),
 G=[q for q,_,_ in G],GA=[a for _,_,a in G],R=[q for q,_,_ in R_],RA=[a for _,_,a in R_],K=[q for q,_,_ in K],KA=[a for _,_,a in K])}
CHECK=G+R_+K
S["h-negidx"]["codes"]=("U694","U985","U772")
