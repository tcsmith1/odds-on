from fh import *
from fgen import B
S={}
F=lambda a,b: Fr(a,b)
def sf(q): return frac(Q(q))
def sm(q): return frac(Q(q),True)
# ---------- Equivalent & simplifying
bars=[(4,1),(3,2),(5,3),(8,4),(6,4),(10,7)]
eqs=[(1,2,4),(1,2,10),(1,3,6),(1,4,8),(2,3,9),(3,4,12),(1,5,10),(2,5,10),(3,5,20),(5,6,18)]
smp=[(2,4),(3,6),(5,10),(4,8),(2,6),(6,8),(3,9),(4,10),(5,15),(6,10),(8,12),(9,12)]
G=[bar(n,s,W=64,H=18) for n,s in bars]+[eqf(a,b,None,d) for a,b,d in eqs]+[F(a,b) for a,b in smp]
GA=[F(s,n)+(" = "+sf(Q(s,n)) if Q(s,n).denominator!=n else "") for n,s in bars]+[str(Q(a,b)*d) for a,b,d in eqs]+[sf(Q(a,b)) for a,b in smp]
gs=[(12,18),(16,24),(18,30),(24,36),(21,35),(36,48),(45,60),(28,42)]
R=["Simplify fully "+F(a,b) for a,b in gs]+[eqf(3,4,15,None),eqf(2,5,None,35),eqf(None,9,20,36),eqf(7,None,28,48),
   "Which is larger, "+F(2,3)+" or "+F(3,5)+"? Show how you know.","Which is larger, "+F(5,8)+" or "+F(7,12)+"?","Write "+F(17,5)+" as a mixed number.","Write "+F(23,4)+" as a mixed number.",
   "Write "+Mx(3,2,7)+" as an improper fraction.","Write "+Mx(4,5,6)+" as an improper fraction.","Order, smallest first: "+F(1,2)+", "+F(3,8)+", "+F(5,12),"Order, smallest first: "+F(3,4)+", "+F(7,10)+", "+F(4,5)]
RA=[sf(Q(a,b)) for a,b in gs]+["20","14","5","12",F(2,3)+" ("+F(10,15)+" &gt; "+F(9,15)+")",F(5,8)+" ("+F(15,24)+" &gt; "+F(14,24)+")",Mx(3,2,5),Mx(5,3,4),F(23,7),F(29,6),F(3,8)+", "+F(5,12)+", "+F(1,2),F(7,10)+", "+F(3,4)+", "+F(4,5)]
assert Q(7,12)==Q(28,48) and Q(3,8)<Q(5,12)<Q(1,2) and Q(7,10)<Q(3,4)<Q(4,5)
K=["Write in order, smallest first: "+", ".join(F(*x) for x in [(5,6),(3,4),(7,9),(2,3)]),"Find a fraction exactly halfway between "+F(1,4)+" and "+F(1,3)+".","Which is closer to 1: "+F(7,8)+" or "+F(9,10)+"? Explain.",
   F("x","24")+" = "+F(5,8)+" and "+F(15,"y")+" = "+F(3,4)+". Find x + y.",cq("12 squares are shaded. How many more must be shaded so that "+F(3,5)+" of the grid is shaded?",grid(5,6,12,u=11)),
   "Sam says "+F(3,5)+" is bigger than "+F(2,3)+" because 5 is bigger than 3. Is he right? Show working.","Write "+F(84,126)+" in its simplest form.","A fraction is equivalent to "+F(3,7)+". Its numerator and denominator add up to 60. Find the fraction.",
   "Write in order, smallest first: "+Mx(1,2,3)+", "+F(7,4)+", 1.7, "+F(13,8),"Class A: 12 of 28 students are boys. Class B: 15 of 35 are boys. Show that the fraction of boys is the same."]
assert sorted([Q(5,6),Q(3,4),Q(7,9),Q(2,3)])==[Q(2,3),Q(3,4),Q(7,9),Q(5,6)] and (Q(1,4)+Q(1,3))/2==Q(7,24) and Q(84,126)==Q(2,3) and Q(18,42)==Q(3,7) and sorted([Q(5,3),Q(7,4),Q(17,10),Q(13,8)])==[Q(13,8),Q(5,3),Q(17,10),Q(7,4)] and Q(12,28)==Q(15,35)
KA=[", ".join(F(*x) for x in [(2,3),(3,4),(7,9),(5,6)]),F(7,24),F(9,10)+": it is "+F(1,10)+" away, "+F(7,8)+" is "+F(1,8)+" away","35 (x = 15, y = 20)","6 more (18 of 30)","No: "+F(2,3)+" = "+F(10,15)+" &gt; "+F(9,15)+" = "+F(3,5),F(2,3),F(18,42),F(13,8)+", "+Mx(1,2,3)+", 1.7, "+F(7,4),"Both simplify to "+F(3,7)]
S["f-fracsimp"]=dict(title="Equivalent & simplifying fractions",fs=12.5,pages=[[B("Good",G,GA,"Q1–6: what fraction is shaded? Q7–16: find the missing number. Q17–28: simplify.","U646 U704",cols=6),B("Great",R,RA,"Simplify fully, compare, order, and mixed numbers.","U746 U704",cols=4),B("Killer",K,KA,"Exam-style: compare, order and reason.","U746 U646",cols=2,grow=1.15)]])
# ---------- Fraction operations
OP={'+':lambda a,b:a+b,'−':lambda a,b:a-b,'×':lambda a,b:a*b,'÷':lambda a,b:a/b}
def q2(x): return (x[0]+Q(x[1],x[2])) if isinstance(x,tuple) and len(x)==3 else (Q(*x) if isinstance(x,tuple) else Q(x))
def d2(x): return Mx(*x) if isinstance(x,tuple) and len(x)==3 else (F(*x) if isinstance(x,tuple) else str(x))
def mk(L): return [f"{d2(a)} {o} {d2(b)}" for a,o,b in L],[sm(OP[o](q2(a),q2(b))) for a,o,b in L]
gl=[((1,5),'+',(2,5)),((3,7),'+',(2,7)),((5,9),'−',(2,9)),((7,8),'−',(3,8)),((2,6),'+',(1,6)),((4,10),'+',(3,10)),((5,11),'+',(4,11)),((9,10),'−',(3,10)),
    ((1,2),'+',(1,4)),((1,3),'+',(1,6)),((1,4),'+',(3,8)),((1,2),'−',(1,4)),((3,4),'−',(1,8)),((2,3),'−',(1,6)),((1,5),'+',(3,10)),((1,2),'+',(3,8)),
    ((1,2),'×',(1,3)),((1,4),'×',(1,2)),((2,3),'×',(1,5)),((3,4),'×',(1,2)),((2,5),'×',(2,3)),((1,3),'×',(3,4)),((3,5),'×',(1,4)),((5,6),'×',(1,2)),
    (3,'×',(1,4)),(6,'×',(2,3)),(4,'×',(3,8)),((1,4),'×',8)]
G,GA=mk(gl)
rl=[((2,3),'+',(1,4)),((3,5),'−',(1,3)),((5,6),'+',(3,4)),((7,8),'−',(2,3)),((4,5),'+',(1,6)),((3,4),'×',(2,9)),((5,6),'×',(3,10)),((1,2),'÷',(1,4)),((2,3),'÷',(4,5)),((3,8),'÷',(3,4)),((4,5),'÷',2),((5,7),'÷',(10,21)),
    ((1,1,2),'+',(2,1,4)),((3,1,3),'−',(1,1,2)),((2,3,4),'+',(1,5,6)),((4,1,5),'−',(2,2,3)),((1,1,2),'×',(2,2,3)),((2,1,2),'÷',(1,1,4)),((1,3,4),'×',4),((3,1,3),'÷',(1,1,9))]
R,RA=mk(rl)
K=["Show that "+Mx(1,2,3)+" × "+Mx(2,1,4)+" = "+Mx(3,3,4),"A rope is "+Mx(5,1,4)+" m long. How many "+F(3,4)+" m pieces can be cut from it?","Sam spends "+F(1,4)+" of his money on Monday and "+F(2,3)+" of what is left on Tuesday. What fraction of his money is left?",
   "Find the missing fraction: &nbsp;"+F(2,3)+" + "+BOX+" = "+Mx(1,1,4),"A rectangle is "+Mx(3,1,2)+" cm by "+Mx(2,2,5)+" cm. Find its area.","A triangle has base "+Mx(4,1,2)+" cm and height "+Mx(2,2,3)+" cm. Find its area.",
   "Which is larger: "+F(3,4)+" of "+Mx(2,2,3)+" or "+F(2,3)+" of "+Mx(3,1,4)+"? Show working.","Ali says "+F(1,2)+" ÷ "+F(1,4)+" = "+F(1,8)+". Explain his mistake and give the correct answer.",
   "A jug holds "+Mx(1,3,4)+" litres. A glass holds "+F(1,4)+" litre. Jo fills 5 glasses. What fraction of the jug is left?","Work out "+Mx(2,1,3)+" + "+Mx(1,3,4)+" − "+Mx(1,5,6)]
assert Q(5,3)*Q(9,4)==Q(15,4) and Q(21,4)/Q(3,4)==7 and Q(3,4)*Q(1,3)==Q(1,4) and Q(5,4)-Q(2,3)==Q(7,12) and Q(7,2)*Q(12,5)==Q(42,5) and Q(9,2)*Q(8,3)/2==6 and Q(3,4)*Q(8,3)==2 and Q(2,3)*Q(13,4)==Q(13,6) and (Q(7,4)-Q(5,4))/Q(7,4)==Q(2,7) and Q(7,3)+Q(7,4)-Q(11,6)==Q(9,4)
KA=[F(5,3)+" × "+F(9,4)+" = "+F(45,12)+" = "+Mx(3,3,4),"7 pieces",F(1,4),F(7,12),Mx(8,2,5)+" cm²","6 cm²",F(2,3)+" of "+Mx(3,1,4)+" ("+Mx(2,1,6)+" &gt; 2)","He multiplied; dividing gives "+F(1,2)+" × 4 = 2",F(2,7),Mx(2,1,4)]
S["f-fracarith"]=dict(title="Fraction operations",fs=13.5,pages=[[B("Good",G,GA,"Add, subtract and multiply. Simplify each answer.","U736 U475",cols=6),B("Great",R,RA,"All four operations, then mixed numbers.","U736 U475 U544",cols=5,grow=1.1),B("Killer",K,KA,"Exam-style problems. Show your working.","U544 U736",cols=2,grow=1.15)]])
# ---------- Fractions of amounts
unit=[(2,10),(2,36),(3,12),(4,20),(5,35),(10,60),(3,27),(4,48),(8,40),(6,42),(2,"£18"),(4,"100 cm")]
nonu=[(2,3,12),(3,4,20),(2,5,30),(3,10,50),(5,6,36),(3,8,24),(2,3,45),(3,4,60),(4,5,35),(5,8,40)]
oneof=[(5,10),(6,8),(4,12),(15,20),(8,10),(9,12)]
def amt(n,d,v):
    s=str(v); pre="£" if s.startswith("£") else ""; suf=" cm" if s.endswith(" cm") else ""; x=int(s.strip("£").replace(" cm",""))
    r=Q(n,d)*x; return pre+(str(r) if r.denominator==1 else str(float(r)))+suf
G=[F(1,d)+" of "+str(v) for d,v in unit]+[F(n,d)+" of "+str(v) for n,d,v in nonu]+[f"{a} out of {b}" for a,b in oneof]
GA=[amt(1,d,v) for d,v in unit]+[amt(n,d,v) for n,d,v in nonu]+[sf(Q(a,b)) for a,b in oneof]
R=[F(3,5)+" of £45",F(7,8)+" of 64 kg",F(5,12)+" of 60",F(2,9)+" of 108",F(4,7)+" of 63",F(3,4)+" of 18",F(5,8)+" of £3.20",F(7,10)+" of 2 km (in m)",
   "There are 32 students. "+F(3,8)+" walk to school. How many do not walk?","A £80 coat has "+F(1,4)+" off. Find the sale price.","Tom earns £240. He saves "+F(2,5)+". How much does he spend?","A 750 g bag of rice is "+F(2,3)+" used. How much is left?",
   "Write 45 minutes as a fraction of an hour.","Write 40 cm as a fraction of 1 metre.","Write 18 as a fraction of 30, in its simplest form.","Write 350 g as a fraction of 1 kg.",
   "Which is more: "+F(2,3)+" of 60 or "+F(3,4)+" of 56?","12 of 28 students are boys. What fraction are girls?","Write 25p as a fraction of £2.","Increase £60 by "+F(1,3)+"."]
RA=["£27","56 kg","25","24","36","13.5","£2","1400 m","20","£60","£144","250 g",F(3,4),F(2,5),F(3,5),F(7,20),F(3,4)+" of 56 (42 &gt; 40)",F(4,7),F(1,8),"£80"]
assert Q(5,8)*Q(320,100)==2 and Q(7,10)*2000==1400 and 240-96==144 and 750//3==250 and Q(35,100)==Q(7,20) and Q(25,200)==Q(1,8)
K=[F(2,5)+" of a number is 18. Find "+F(3,4)+" of the number.","Jo has £60. She spends "+F(1,3)+" on a game, then "+F(1,4)+" of what is left on food. How much has she left?",
   "A school has 840 pupils. "+F(3,7)+" are in Key Stage 3. "+F(1,4)+" of these are in Year 7. How many pupils are in Year 7?","A bag has red, blue and green counters. "+F(1,3)+" are red and "+F(2,5)+" are blue. There are 12 green. How many counters altogether?",
   "Ella earns £240. She spends "+F(3,8)+" on rent and 15% on food. How much does she have left?","Ali saves £6 of his £15. Ben saves £9 of his £20. Who saves the greater fraction? Show working.",
   "There are 30 students. "+F(2,5)+" are boys. "+F(1,4)+" of the boys and "+F(1,3)+" of the girls wear glasses. How many students wear glasses?","A tank holds 120 litres. It is "+F(3,8)+" full. How many more litres fill it?",
   "Shop A: "+F(1,3)+" off £84. Shop B: "+F(1,4)+" off £76. Which is cheaper, and by how much?","Write 350 g as a fraction of 2 kg, in its simplest form."]
assert 18/Q(2,5)*Q(3,4)==Q(135,4) and 240-90-36==114 and 12*Q(1,4)+18*Q(1,3)==9 and 120*Q(5,8)==75 and 84*Q(2,3)==56 and 76*Q(3,4)==57
KA=["33.75 (the number is 45)","£30","90","45","£114 (£90 rent, £36 food)","Ben ("+F(9,20)+" &gt; "+F(2,5)+")","9 (3 boys, 6 girls)","75 litres","Shop A by £1 (£56 against £57)",F(7,40)]
S["f-fracamt"]=dict(title="Fractions of amounts",fs=12,pages=[[B("Good",G,GA,"Q1–22: find the fraction of each amount. Q23–28: write as a fraction in its simplest form.","U881 U916",cols=6),B("Great",R,RA,"Harder amounts, money, units and writing one number as a fraction of another.","U916 U163",cols=4),B("Killer",K,KA,"Exam-style multi-step problems.","U916 U163",cols=2,grow=1.15)]])
