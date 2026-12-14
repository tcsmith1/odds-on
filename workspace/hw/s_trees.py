from fractions import Fraction as F
from helpers import f as Fr
from geo import ptree
def fr(x):
    x=F(x).limit_denominator(1000); return str(x.numerator) if x.denominator==1 else Fr(x.numerator,x.denominator)
def stack(*p): return '<div style="display: flex; flex-direction: column; gap: 8px; align-items: center">'+"".join(f'<p style="margin: 0; font-size: 12px; font-weight: 600">{p[i]}</p>' if i%2==0 else p[i] for i in range(len(p)))+'</div>'
TA=ptree(["H","T"],["0.6",None],[["H","T"],["H","T"]],[[None,None],[None,None]],heads=("First flip","Second flip"))
TB=ptree(["Red","Blue"],["3/8",None],[["Red","Blue"],["Red","Blue"]],[[None,None],[None,None]],heads=("First counter","Second counter"))
TC=ptree(["Green","Yellow"],["4/10","6/10"],[["Green","Yellow"],["Green","Yellow"]],[["3/9",None],[None,None]],heads=("First sweet","Second sweet"))
TD=ptree(["Rain","No rain"],["0.3",None],[["Late","On time"],["Late","On time"]],[["0.4",None],[None,"0.85"]],heads=("Weather","Kai"))
pa,pb=F(6,10),F(3,8); g,y=F(4,10),F(6,10)
S={"h-trees":dict(title="Tree diagrams",cols=(1,1,2),split={"G":12,"R":12},prew=345,fs=13.5,acols=(2,2,2),afs=13,pages=[("G","R"),("K",)],grow=(1,1,1),codes=("U558","U729 U558","U806 U729"),
 pre={"G":stack("Tree A: a biased coin with P(head) = 0.6 is flipped twice.",TA,"Tree B: a bag has 3 red and 5 blue counters. One is taken and replaced, then another is taken.",TB),
      "R":stack("Tree C: a bag has 4 green and 6 yellow sweets. Two are taken without replacement.",TC,"Tree D: P(rain) = 0.3. If it rains, P(Kai is late) = 0.4. If not, P(Kai is late) = 0.15.",TD)},
 ins=("Q1–5 use Tree A; Q6–12 use Tree B.","Q13–18 use Tree C (without replacement); Q19–24 use Tree D.","Draw your own tree diagram for each question."),
 G=["Complete Tree A.","Find P(two heads).","Find P(two tails).","Find P(one head and one tail).","Find P(at least one head).",
    "Complete Tree B.","Find P(both red).","Find P(both blue).","Find P(one of each colour).","Find P(at least one red).","What should the four end probabilities in Tree B add up to?","The coin in Tree A is flipped twice, 50 times over. Estimate how often you get two heads."],
 GA=["T: 0.4; second flip: 0.6 and 0.4 on each pair","0.36","0.16","0.48","0.84","Blue: "+Fr(5,8)+"; second counter: "+Fr(3,8)+" and "+Fr(5,8)+" on each pair",fr(pb*pb),fr((1-pb)**2),fr(2*pb*(1-pb)),fr(1-(1-pb)**2),"1","18 (0.36 × 50)"],
 R=["Complete Tree C.","Find P(both green).","Find P(both yellow).","Find P(both the same colour).","Find P(different colours).","Find P(at least one green).",
    "Complete Tree D.","Find P(rain and Kai is late).","Find P(Kai is late).","Find P(Kai is on time).","Over 40 school days, estimate how many days Kai is late.","Kai is late. Find the probability that it rained."],
 RA=["Green then yellow "+Fr(6,9)+"; after yellow: green "+Fr(4,9)+", yellow "+Fr(5,9),fr(g*F(3,9)),fr(y*F(5,9)),fr(g*F(3,9)+y*F(5,9)),fr(g*F(6,9)+y*F(4,9)),fr(1-y*F(5,9)),
     "No rain 0.7; on time after rain 0.6; late after no rain 0.15","0.12","0.225 (0.12 + 0.105)","0.775","9 days (0.225 × 40)",fr(F(12,100)/F(225,1000))+" (0.12 ÷ 0.225)"],
 K=["A bag has n balls, 3 of them red. Two are taken without replacement. P(both red) = "+Fr(1,15)+". Find n.",
    "A bag has 4 red and x blue counters. Two are taken without replacement. P(both red) = "+Fr(1,6)+". Show that x² + 7x − 60 = 0 and find x. (Needs solving quadratics.)",
    "A bag has 5 red and 3 blue counters. Two are taken without replacement. Find P(at least one blue).","For the bag in Q27, the second counter is red. Find P(the first was red).",
    "Three counters are taken without replacement from a bag of 5 red and 3 blue. Find P(all the same colour).","A fair coin is flipped three times. Find P(exactly two heads).",
    "Two fair dice are rolled and the total is 8. Find P(one dice shows a 6).","P(Ali passes) = 0.8 and P(Ben passes) = 0.65, independently. Find P(exactly one passes).",
    "A bag has 10 counters, x of them red. One is taken and replaced, twice. P(both red) = 0.36. Find x.","A box has 6 milk and 4 dark chocolates. Sam eats two at random. Find P(at least one is dark).",
    "P(win) = 0.3 for each game. Kim plays until she wins, at most 3 games. Find P(she wins).","A spinner lands on 1, 2 or 3 with probabilities 0.5, 0.3, 0.2. It is spun twice. Find P(the total is 4)."],
 KA=["n = 10 (n(n − 1) = 90)",Fr(12,"(x + 4)(x + 3)")+" = "+Fr(1,6)+" gives x² + 7x − 60 = 0; x = 5",Fr(9,14),Fr(4,7),Fr(11,56),Fr(3,8),Fr(2,5),"0.41","x = 6",Fr(2,3),"0.657 (1 − 0.7³)","0.29 (1+3, 2+2, 3+1: 0.1 + 0.09 + 0.1)"])}
CHK=[(pb*pb,F(9,64)),((1-pb)**2,F(25,64)),(2*pb*(1-pb),F(15,32)),(1-(1-pb)**2,F(39,64)),(g*F(3,9),F(2,15)),(y*F(5,9),F(1,3)),(g*F(3,9)+y*F(5,9),F(7,15)),(g*F(6,9)+y*F(4,9),F(8,15)),(1-y*F(5,9),F(2,3)),
     (F(3,10)*F(4,10)+F(7,10)*F(15,100),F(225,1000)),(F(12,100)/F(225,1000),F(8,15)),(1-F(5,8)*F(4,7),F(9,14)),(F(5,8)*F(4,7)/F(5,8),F(4,7)),(F(5*4*3+3*2*1,8*7*6),F(11,56)),(F(3,8),F(3,8)),
     (F(5,10)*F(2,10)*2+F(3,10)**2,F(29,100)),(1-F(6,10)*F(5,9),F(2,3))]
