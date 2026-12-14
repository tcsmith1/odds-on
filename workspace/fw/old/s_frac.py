from fh import *
S={}
F=lambda a,b: Fr(a,b)
def simp(a,b): return frac(Q(a,b))
# ---------- Equivalent & simplifying
bars=[(4,1),(3,2),(5,3),(8,4)]
eqs=[(1,2,4),(1,2,10),(1,3,6),(1,4,8),(2,3,9),(3,4,12),(1,5,10),(2,5,10)]
sm=[(2,4),(3,6),(5,10),(4,8),(2,6),(6,8),(3,9),(4,10),(5,15),(6,10),(8,12),(9,12)]
G=[cq("What fraction is shaded?",bar(n,s)) for n,s in bars]+[eqf(a,b,None,d) for a,b,d in eqs]+["Simplify "+F(a,b) for a,b in sm]
GA=[F(s,n)+(" = "+simp(s,n) if Q(s,n).denominator!=n else "") for n,s in bars]+[str(Q(a,b)*d) for a,b,d in eqs]+[simp(a,b) for a,b in sm]
gs=[(12,18),(16,24),(18,30),(24,36),(21,35),(36,48)]
R=["Simplify fully "+F(a,b) for a,b in gs]+[eqf(3,4,15,None),eqf(2,5,None,35),eqf(None,9,20,36),
   "Which is larger, "+F(2,3)+" or "+F(3,5)+"?","Which is larger, "+F(3,4)+" or "+F(5,8)+"?","Write "+F(7,2)+" as a mixed number.","Write "+F(11,4)+" as a mixed number.",
   "Write "+Mx(2,1,3)+" as an improper fraction.","Write "+Mx(3,3,5)+" as an improper fraction."]
RA=[simp(a,b) for a,b in gs]+["20","14","5",F(2,3),F(3,4),Mx(3,1,2),Mx(2,3,4),F(7,3),F(18,5)]
assert Q(3,4)==Q(15,20) and Q(2,5)==Q(14,35) and Q(5,9)==Q(20,36) and Q(2,3)>Q(3,5) and Q(3,4)>Q(5,8)
assert sorted([Q(2,3),Q(3,4),Q(5,8),Q(7,12)])==[Q(7,12),Q(5,8),Q(2,3),Q(3,4)] and Q(12,20)==Q(15,25) and Q(9,24)==Q(3,8)
assert sorted([0.7,0.6,2/3,0.65])==[0.6,0.65,2/3,0.7] and Q(12,30)==Q(2,5)
K=["Write these in order, smallest first: "+", ".join(F(*x) for x in [(2,3),(3,4),(5,8),(7,12)]),
   "Write a fraction that is between "+F(1,3)+" and "+F(1,2)+".",
   "Sam says "+F(12,20)+" and "+F(15,25)+" are equivalent. Is he right? Show how you know.",
   cq("What fraction of the grid is shaded? Give your answer in its simplest form.",grid(4,6,9),True),
   "Write 40 minutes as a fraction of an hour, in its simplest form.",
   "Which of these is <strong>not</strong> equal to "+F(3,4)+"? &nbsp;"+", ".join(F(*x) for x in [(6,8),(9,12),(12,15),(15,20)]),
   "Write in order, smallest first: 0.7, "+F(3,5)+", "+F(2,3)+", 65%",
   "In a class of 30, 18 are girls. What fraction are boys? Give it in its simplest form."]
KA=[", ".join(F(*x) for x in [(7,12),(5,8),(2,3),(3,4)]),"e.g. "+F(5,12)+" (any fraction between 0.33 and 0.5)","Yes: both simplify to "+F(3,5),F(9,24)+" = "+F(3,8),F(2,3),F(12,15)+" (= "+F(4,5)+")",F(3,5)+", 65%, "+F(2,3)+", 0.7",F(12,30)+" = "+F(2,5)]
S["f-fracsimp"]=dict(title="Equivalent & simplifying fractions",cols=(4,3,2),fs=14,acols=(4,3,2),codes=("U646 U704","U746 U704","U746 U646"),grow=(1,1.15,1.3),
 ins=("Fractions of shapes, missing numbers, and simplifying.","Simplify fully, find missing numbers, compare, and mixed numbers.","Ordering and reasoning."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Fraction operations
def show(q): return frac(q,True)
same=[((1,5),'+',(2,5)),((3,7),'+',(2,7)),((5,9),'−',(2,9)),((7,8),'−',(3,8)),((2,6),'+',(1,6)),((4,10),'+',(3,10))]
mult=[((1,2),'+',(1,4)),((1,3),'+',(1,6)),((1,4),'+',(3,8)),((1,2),'−',(1,4)),((3,4),'−',(1,8)),((2,3),'−',(1,6)),((1,5),'+',(3,10)),((1,2),'+',(3,8))]
tims=[((1,2),'×',(1,3)),((1,4),'×',(1,2)),((2,3),'×',(1,5)),((3,4),'×',(1,2)),((2,5),'×',(2,3)),((1,3),'×',(3,4))]
whole=[(3,'×',(1,4)),(6,'×',(2,3)),(4,'×',(3,8)),((1,4),'×',8)]
OP={'+':lambda a,b:a+b,'−':lambda a,b:a-b,'×':lambda a,b:a*b,'÷':lambda a,b:a/b}
def q2(x): return Q(*x) if isinstance(x,tuple) else Q(x)
def d2(x): return F(*x) if isinstance(x,tuple) else str(x)
def dm(x): return Mx(*x) if isinstance(x,tuple) and len(x)==3 else d2(x)
def qm(x): return (x[0]+Q(x[1],x[2])) if isinstance(x,tuple) and len(x)==3 else q2(x)
allG=same+mult+tims+whole
G=[f"{d2(a)} {o} {d2(b)}" for a,o,b in allG]
GA=[show(OP[o](q2(a),q2(b))) for a,o,b in allG]
gr=[((2,3),'+',(1,4)),((3,5),'−',(1,3)),((5,6),'+',(3,4)),((7,8),'−',(2,3)),((3,4),'×',(2,9)),((5,6),'×',(3,10)),((1,2),'÷',(1,4)),((2,3),'÷',(4,5)),((3,8),'÷',(3,4)),((4,5),'÷',2),
    ((1,1,2),'+',(2,1,4)),((3,1,3),'−',(1,1,2)),((1,1,2),'×',(2,2,3)),((2,1,2),'÷',(1,1,4)),((2,2,5),'+',(1,3,4))]
R=[f"{dm(a)} {o} {dm(b)}" for a,o,b in gr]; RA=[show(OP[o](qm(a),qm(b))) for a,o,b in gr]
assert 1-Q(1,3)-Q(2,5)==Q(4,15) and Q(7,2)/Q(7,8)==4 and Q(7,3)*Q(8,5)==3+Q(11,15) and Q(3,4)-Q(7,12)==Q(1,6) and Q(3,4)*Q(2,3)==Q(1,2)
assert Q(5,3)+Q(11,4)==4+Q(5,12) and Q(5,2)*Q(6,5)==3 and Q(1,2)+Q(1,3)==Q(5,6)
K=["Sam eats "+F(1,3)+" of a pizza and Jo eats "+F(2,5)+" of it. What fraction of the pizza is left?","A plank is "+Mx(3,1,2)+" m long. It is cut into pieces "+F(7,8)+" m long. How many pieces?",
   "Work out "+Mx(2,1,3)+" × "+Mx(1,3,5)+". Give your answer as a mixed number.","Find the missing fraction: &nbsp;"+F(3,4)+" − "+BOX+" = "+F(1,6),
   "A tank is "+F(3,4)+" full. "+F(1,3)+" of the water in it is used. What fraction of the tank is full now?","Show that "+Mx(1,2,3)+" + "+Mx(2,3,4)+" = "+Mx(4,5,12),
   "A rectangle is "+Mx(2,1,2)+" cm long and "+Mx(1,1,5)+" cm wide. Work out its area.","Ali says "+F(1,2)+" + "+F(1,3)+" = "+F(2,5)+". Explain his mistake and give the correct answer."]
KA=[F(4,15),"4 pieces",Mx(3,11,15),F(7,12),F(1,2),F(20,12)+" + "+F(33,12)+" = "+F(53,12)+" = "+Mx(4,5,12),"3 cm²","He added the tops and the bottoms; "+F(3,6)+" + "+F(2,6)+" = "+F(5,6)]
S["f-fracarith"]=dict(title="Fraction operations",cols=(4,3,2),fs=14,acols=(4,3,2),codes=("U736 U475","U736 U475 U544","U544 U736"),grow=(1,1.15,1.3),
 ins=("Add, subtract and multiply. Give each answer in its simplest form.","All four operations. Mixed numbers at the end.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Fractions of amounts
unit=[(2,10),(2,36),(3,12),(4,20),(5,35),(10,60),(3,27),(4,48),(8,40),(6,42),(2,"£18"),(4,"100 cm")]
nonu=[(2,3,12),(3,4,20),(2,5,30),(3,10,50),(5,6,36),(3,8,24)]
oneof=[(5,10),(6,8),(4,12),(15,20),(8,10),(9,12)]
def amt(n,d,v):
    s=str(v); pre="£" if s.startswith("£") else ""; suf=" cm" if s.endswith(" cm") else ""; x=int(s.strip("£").replace(" cm",""))
    r=Q(n,d)*x; return pre+(str(r) if r.denominator==1 else str(float(r)))+suf
G=[F(1,d)+" of "+str(v) for d,v in unit]+[F(n,d)+" of "+str(v) for n,d,v in nonu]+[f"{a} out of {b}" for a,b in oneof]
GA=[amt(1,d,v) for d,v in unit]+[amt(n,d,v) for n,d,v in nonu]+[simp(a,b) for a,b in oneof]
R=[F(3,5)+" of £45",F(7,8)+" of 64 kg",F(5,12)+" of 60",F(2,9)+" of 108",F(4,7)+" of 63",F(3,4)+" of 18",
   "There are 32 students in a class. "+F(3,8)+" walk to school. How many walk?","A coat costs £80. In a sale it has "+F(1,4)+" off. What is the sale price?","Tom earns £240. He saves "+F(2,5)+" of it. How much does he save?",
   "Write 45 minutes as a fraction of an hour.","Write 40 cm as a fraction of 1 metre.","Write 18 as a fraction of 30, in its simplest form.",
   "Which is more: "+F(2,3)+" of 60 or "+F(3,4)+" of 56?","12 of the 28 students in a class are boys. What fraction are girls? Simplify.","Work out "+F(5,8)+" of £3.20"]
RA=["£27","56 kg","25","24","36","13.5","12","£60","£96",F(3,4),F(2,5),F(3,5),F(3,4)+" of 56 (42 &gt; 40)",F(4,7),"£2"]
assert Q(3,5)*45==27 and Q(7,8)*64==56 and Q(5,12)*60==25 and Q(2,9)*108==24 and Q(4,7)*63==36 and Q(3,4)*18==Q(27,2) and Q(3,8)*32==12 and Q(3,4)*80==60 and Q(2,5)*240==96
assert Q(45,60)==Q(3,4) and Q(40,100)==Q(2,5) and Q(18,30)==Q(3,5) and Q(2,3)*60==40 and Q(3,4)*56==42 and Q(16,28)==Q(4,7) and Q(5,8)*Q(320,100)==2
assert 18/Q(2,5)==45 and 60-20-Q(1,4)*40==30 and 840*Q(3,7)/4==90 and 12/(1-Q(1,3)-Q(2,5))==45 and Q(3,5)*85==51 and Q(5,8)*80==50 and Q(9,20)>Q(6,15) and Q(1,4)*500==125 and Q(350,2000)==Q(7,40)
K=[F(2,5)+" of a number is 18. What is the number?","Jo has £60. She spends "+F(1,3)+" of it on a game, then "+F(1,4)+" of what is left on food. How much does she have left?",
   "A school has 840 pupils. "+F(3,7)+" are in Key Stage 3. "+F(1,4)+" of the Key Stage 3 pupils are in Year 7. How many pupils are in Year 7?",
   "A bag has red, blue and green counters. "+F(1,3)+" are red and "+F(2,5)+" are blue. There are 12 green counters. How many counters are in the bag?",
   "Which is greater: "+F(3,5)+" of 85 or "+F(5,8)+" of 80? Show your working.","Ali saves £6 of his £15. Ben saves £9 of his £20. Who saves the greater fraction of his money?",
   F(3,4)+" of a 500 g bag of flour is used. How many grams are left?","Write 350 g as a fraction of 2 kg. Give your answer in its simplest form."]
KA=["45","£30 (spends £20, then £10)","90 (360 in KS3)","45 (green is "+F(4,15)+")",F(3,5)+" of 85 (51 &gt; 50)","Ben ("+F(9,20)+" &gt; "+F(2,5)+")","125 g",F(7,40)]
S["f-fracamt"]=dict(title="Fractions of amounts",cols=(4,3,2),fs=13.5,acols=(4,3,2),codes=("U881 U916","U916 U163","U916 U163"),grow=(1,1.15,1.3),
 ins=("Q1–18: find the fraction of each amount. Q19–24: write as a fraction in its simplest form.","Harder amounts, money, units and word problems.","Multi-step and reverse problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
