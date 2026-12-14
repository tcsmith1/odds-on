from helpers import *
from diag import venn, tree
Fr=f
V1=venn("Venn diagram 1","12","8","15","15")
V2=venn("Venn diagram 2","9","6","11","4")
S={}
S["h-venn"]=dict(title="Venn diagrams & set notation",cols=(3,3,2),prew=200,fs=14,grow=(1,1.3,1.5),split={"G":9,"R":6},cols2={"G":3,"R":2},acols=(3,3,2),
 pre={"G":V1,"R":V2},
 ins=("Q1–9 use Venn diagram 1; n(A) is the number in A. Q10–12: ξ = {1, …, 10}, E = even numbers, T = multiples of 3.","Questions 13–18 use Venn diagram 2. Draw a Venn diagram for 19–24.","Conditional probability, algebra and three sets."),
 G=["n(A)","n(A ∩ B)","n(A ∪ B)","n(A′)","P(B)","P(A ∩ B)","P(A ∪ B)","P(A′)","P(neither A nor B)",
    "List E ∩ T","List E ∪ T","List T′"],
 GA=["20","8","35","30",Fr(23,50),Fr(4,25),Fr(7,10),Fr(3,5),Fr(3,10),"{6}","{2, 3, 4, 6, 8, 9, 10}","{1, 2, 4, 5, 7, 8, 10}"],
 R=["P(A ∩ B′)","P(A′ ∩ B)","P((A ∪ B)′)","P(A′ ∪ B)","P(A ∪ B′)","n(A′ ∩ B′)",
    "60 students: 35 play football, 28 play tennis, 10 play both. Find P(neither).","30 pupils: 18 have a dog, 12 a cat, 5 have neither. How many have both?","ξ = {1, …, 20}, A = prime numbers, B = odd numbers. List A′ ∩ B",
    "For Q21, find n(A ∩ B).","100 people: 62 like tea, 45 like coffee, 20 like neither. Find P(likes both).","40 people: 23 drive, 15 cycle, 8 do both. Find P(drives but does not cycle)."],
 RA=[Fr(3,10),Fr(11,30),Fr(2,15),Fr(7,10),Fr(19,30),"4",Fr(7,60),"5","{1, 9, 15}","7",Fr(27,100),Fr(3,8)],
 K=["Venn diagram 2: a member of B is chosen. Find P(A | B).","Venn diagram 2: find P(B | A).","Venn diagram 2: find P(A | B′).",
    "Show that the events A and B in Venn diagram 2 are not independent.",
    "ξ has 50 members: A only = 2x, A ∩ B = x, B only = 3x and 14 are in neither. Find x, then P(A).",
    "80 students: 45 study maths, 38 science, 9 neither. A science student is chosen: find P(maths too).",
    "P(A) = 0.5, P(B) = 0.4, P(A ∩ B) = 0.15. Find P((A ∪ B)′).","A and B are independent. P(A) = 0.6 and P(B) = 0.3. Find P(A ∩ B) and P(A ∪ B).",
    "n(ξ) = 60, n(A) = 32, n(B) = 25, n((A ∪ B)′) = 11. Find P(A | B).",
    "ξ = {1, …, 30}, A = multiples of 4, B = multiples of 6. A number is picked from A: find P(in B).",
    "100 pupils: 40 take French, 35 Spanish, 30 German; 12 take F and S, 10 F and G, 8 S and G, 3 all three. How many take none?",
    "For Q36, a pupil is chosen at random. Find P(French only)."],
 KA=[Fr(6,17),Fr(2,5),Fr(9,13),f"P(A) × P(B) = {Fr(15,30)} × {Fr(17,30)} = {Fr(17,60)}, but P(A ∩ B) = {Fr(1,5)} = {Fr(12,60)}","6x = 36, x = 6; P(A) = "+Fr(9,25),
    Fr(6,19)+" (12 do both)","0.25","0.18 and 0.72",Fr(8,25)+" (8 in both)",Fr(2,7)+" (12 and 24 out of 7)","22",Fr(21,100)])
S["h-trees"]=dict(title="Tree diagrams",cols=(2,2,2),prew=190,fs=13.5,grow=(1,1.25,1.45),split={"G":6},cols2={"G":3},acols=(3,3,2),
 pre={"G":tree("0.3")},
 ins=("Questions 1–6: a spinner lands on red with probability 0.3. It is spun twice.","Without replacement and dependent events. Draw a tree diagram.","Algebra, conditional probability and three events."),
 G=["Fill in the four missing probabilities.","P(red, red)","P(blue, blue)","P(red then blue)","P(one of each colour)","P(at least one red)",
    "A coin is flipped and a dice rolled. Find P(head and 6).","For Q7, find P(tail and an even number).","P(rain) = 0.4 each day, Sat and Sun. Find P(rain both days).",
    "For Q9, find P(rain on neither day).","A fair dice is rolled twice. Find P(two 6s).","For Q11, find P(no 6s)."],
 GA=["0.7 on every blue branch","0.09","0.49","0.21","0.42","0.51",Fr(1,12),Fr(1,4),"0.16","0.36",Fr(1,36),Fr(25,36)],
 R=["5 red and 3 blue counters. Two are taken without replacement. Find P(both red).","For Q13, find P(both blue).","For Q13, find P(both the same colour).",
    "For Q13, find P(one of each colour).","For Q13, find P(at least one blue).","4 black and 6 white socks. Two are taken at random. Find P(a matching pair).",
    "P(rain) = 0.2. If it rains, P(Sam late) = 0.3; if not, P(late) = 0.1. Find P(Sam is late).","For Q19, find P(Sam is not late).",
    "3 red, 2 green, 1 yellow ball. Two are taken without replacement. Find P(same colour).","For Q21, find P(one red and one green).",
    "A fair coin is flipped three times. Find P(exactly two heads).","A fair dice is rolled three times. Find P(at least one 6)."],
 RA=[Fr(5,14),Fr(3,28),Fr(13,28),Fr(15,28),Fr(9,14),Fr(7,15),"0.14","0.86",Fr(4,15),Fr(2,5),Fr(3,8),Fr(91,216)],
 K=["n balls, 3 red. Two are taken without replacement. P(both red) = "+Fr(1,15)+". Find n.",
    "4 red and x blue counters; two taken without replacement. P(both red) = "+Fr(1,6)+". Show that x² + 7x − 60 = 0 and find x.",
    "In Q19, Sam is late. Find P(it rained).","In Q13, the second counter is red. Find P(the first was red).",
    "Three counters are taken without replacement from the bag in Q13. Find P(all one colour).","For Q29, find P(at least one blue).",
    "Two dice are rolled and the total is 8. Find P(one shows a 6).",
    "P(Ali passes) = 0.8, P(Ben passes) = 0.65, independently. Find P(exactly one passes).","10 counters, x red. One is taken and replaced, twice. P(both red) = 0.36. Find x.",
    "6 milk and 4 dark chocolates. Sam eats two at random. Find P(at least one dark)."],
 KA=["n(n − 1) = 90, n = 10",f"{Fr(12,'(x + 4)(x + 3)')} = {Fr(1,6)}, so (x + 4)(x + 3) = 72, x² + 7x − 60 = 0; x = 5",Fr(3,7),Fr(4,7),Fr(11,56),Fr(23,28),Fr(2,5),"0.41","6",Fr(2,3)])
S["h-relfreq"]=dict(title="Relative frequency & two-way tables",cols=(3,2,2),fs=12.5,acols=(3,2,2),grow=(1,1.25,1.45),
 ins=("Expected outcomes and relative frequency.","Two-way tables and probability tables. Draw the table.","Problem solving."),
 G=["P(red) = 0.3. A spinner is spun 200 times. Estimate the reds.","A fair dice is rolled 120 times. Estimate the number of 6s.","28 heads in 50 flips. Find the relative frequency of heads.",
    "P(win) = 0.15. Estimate the wins in 60 games.","Only A, B or C can happen. P(A) = 0.2, P(B) = 0.35. Find P(C).","P(rain) = 0.65. Find P(no rain).",
    "A dice shows 4 in 62 of 300 rolls. Find the relative frequency of a 4.","3 red and 7 blue counters: one is taken and replaced 50 times. Estimate the reds.",
    "P(1) = 0.1, P(2) = 0.3, P(3) = 0.25, P(4) = x. Find x.","The spinner in Q9 is spun 80 times. Estimate the 2s.",
    "Better estimate of P(head): 10 flips or 1000 flips? Why?","P(head) = 0.6. The coin is flipped 45 times. Estimate the tails."],
 GA=["60","20","0.56","9","0.45","0.35",Fr(31,150)+" ≈ 0.21","15","0.35","24","1000: more trials give a more reliable estimate","18"],
 R=["80 students choose art or music. 45 are girls; 20 girls choose art; 18 boys choose music. Complete a two-way table.","For Q13, find P(a random student chose music).",
    "For Q13, a boy is chosen at random. Find P(he chose art).","P(1) = x, P(2) = 2x, P(3) = 0.2, P(4) = 0.35. Find P(2).",
    "P(red) = 0.25, P(blue) = 3x, P(green) = x, P(yellow) = 0.15. Find P(blue).","The spinner in Q17 is spun 300 times. Estimate the number of greens.",
    "After 50 spins, the relative frequency of red is 0.24. How many reds?",
    "A spinner is red or green. It lands green 420 times; the relative frequency of red is 0.3. How many reds?","60 cars are red or silver, petrol or electric. 22 are red, 15 silver cars are electric, 30 are petrol. Find P(a red car is electric).",
    "Ann gets 12 heads in 20 flips; Bob gets 104 in 200. Whose estimate of P(head) is more reliable? Give it."],
 RA=["Girls: art 20, music 25. Boys: art 17, music 18",Fr(43,80),Fr(17,35),"x = 0.15, P(2) = 0.3","x = 0.15, P(blue) = 0.45","45",
    "12","Total 600, so 180 reds",Fr(15,22),"Bob's (more flips): 0.52"],
 K=["Bag A has 4 red and 6 blue counters. Bag B has red : blue = 1 : 4. One counter is taken from each; two blues wins. Estimate the wins in 250 games.",
    "P(A shows 5) = 0.4, P(B shows 5) = 0.25. Both spinners are spun 200 times. Estimate how often both show 5.",
    "A biased dice: P(6) = 2x and every other score has probability x. Find x, then estimate the 6s in 210 rolls.",
    "200 students, boys : girls = 9 : 11. "+Fr(3,5)+" of the girls and 52 boys walk to school. A walker is chosen. Find P(it is a girl).",
    "A spinner is blue or yellow. After 600 spins the relative frequency of blue is 0.81. In 400 more spins it lands yellow 80 times. Find the relative frequency of yellow over all 1000 spins.",
    "P(A) = 0.3, P(B) = 0.5, independent. Tried 400 times: estimate how often exactly one happens.",
    "Scores 1, 2, 3, 4, 5 have probabilities 0.1, 0.2, x, x, 2x. Find P(an odd score).",
    
    "A game costs 50p; P(win £2) = 0.15. Estimate the stall's profit after 200 games.",
    "90 gym members are under or over 30, and either swim or run. 52 swim; 23 of the 40 over-30s run. A runner is chosen: find P(under 30).",
    "Red came up 84 times in 300 spins. Estimate the number of reds in 1000 spins."],
 KA=["P(two blues) = 0.6 × 0.8 = 0.48: about 120 wins","20","x = "+Fr(1,7)+"; about 60 sixes",Fr(33,59)+" (66 girls, 52 boys walk)","(114 + 80) ÷ 1000 = 0.194","200",
    "x = 0.175; P(odd) = 0.625","£100 − £60 = £40","Under-30s: 35 swim, 15 run, so "+Fr(15,38),"280"])
from restore import ins, drop
_r=S["h-relfreq"]
for d in ['Both spinners are spun 200 times','Tried 400 times','Red came up 84 times']: drop(_r,'K',d)
ins(_r,'K','Bag A has 4 red',"Box X: green : yellow = 1 : 3. Box Y: green : yellow = 2 : 5. One counter from each; two greens wins. There are 21 wins. Estimate the number of goes.","P(two greens) = "+Fr(1,14)+": about 294 goes")
ins(_r,'K','After 600 spins',"A biased coin lands tails 357 times. The relative frequency of heads is 0.3. How many heads?","Total 510, so 153 heads")
ins(_r,'K','90 gym members',"100 diners (30 children) choose fish, meat or veg. 12 children choose fish, 5 choose veg. 41 adults choose meat; 18 diners choose veg. Find P(child | meat).","Children: 13 meat; adults: 16 fish, 41 meat, 13 veg. "+Fr(13,54))
S["h-venn"]["codes"]=("U476 U748","U296 U748","U699 U821")
S["h-trees"]["codes"]=("U558","U729","U806 U729")
S["h-relfreq"]["codes"]=("U166 U580","U981 U246","U166 U246")
# ===== revision: fewer probability-table-with-x questions
from restore import ins as _ins, drop as _drop
_r=S["h-relfreq"]
i=[k for k,q in enumerate(_r["R"]) if q.startswith("P(1) = x, P(2) = 2x")][0]
_r["R"][i]="A bag holds 200 red, blue and green counters. P(red) = 0.35 and P(blue) = 0.4. How many are green?"; _r["RA"][i]="50"
i=[k for k,q in enumerate(_r["K"]) if q.startswith("Scores 1, 2, 3, 4, 5")][0]
_r["K"][i]="A fair coin is flipped and a fair dice rolled, 300 times. Estimate how often a head and a 6 appear together."; _r["KA"][i]="25 (P = "+Fr(1,12)+")"
_r["ins"]=_r["ins"][:2]+("Problem solving. Some questions need tree diagrams or ratio.",)
