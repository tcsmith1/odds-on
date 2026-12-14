from qh import *
from fractions import Fraction as Fr
META = {"tier": "Foundation", "part": "Part 2", "num": 45, "name": "Venn diagrams", "calc": False}
assert 14 + 6 == 20 and 14 + 6 + 18 + 12 == 50 and 14 + 18 == 32 and Fr(6, 50) == Fr(3, 25) and Fr(24, 50) == Fr(12, 25)
U = set(range(1, 16)); A = {n for n in U if n % 2}; B = {n for n in U if 12 % n == 0}
assert A & B == {1, 3} and A - B == {5, 7, 9, 11, 13, 15} and B - A == {2, 4, 6, 12} and U - (A | B) == {8, 10, 14}
assert len(A | B) == 12 and U - A == {2, 4, 6, 8, 10, 12, 14} and 9 not in (A & B)
assert Fr(len(A), 15) == Fr(8, 15) and Fr(len(U - B), 15) == Fr(3, 5) and Fr(2, 15)
assert 18 - 5 == 13 and 12 - 5 == 7 and 30 - 13 - 5 - 7 == 5 and Fr(5, 30) == Fr(1, 6)
x = 35 + 20 + 15 - 60; assert x == 10 and Fr(25, 60) == Fr(5, 12) and Fr(10, 60) == Fr(1, 6)
both = 45 + 38 + 27 - 100; assert both == 10 and Fr(10, 38) == Fr(5, 19)
s = (32 - 8 - 6)//3; assert s == 6 and 2*s == 12 and Fr(6 + 8, 32) == Fr(7, 16)
U2 = set(range(1, 21)); A2 = {n for n in U2 if n % 4 == 0}; B2 = {n for n in U2 if n % 6 == 0}
assert A2 & B2 == {12} and Fr(len(A2 | B2), 20) == Fr(7, 20) and Fr(20 - 7, 20) == Fr(13, 20) and B2 - A2 == {6, 18}
Q = [
 Q("Good", [1,1,1,1,1], stem("The Venn diagram shows how many of 50 people have a cat and how many have a dog."), img("nf45_v1", 170),
   part("a", "How many people have a cat?", 1, sp=0), part("b", "How many people have only a dog?", 1, sp=0), part("c", "How many people have neither?", 1, sp=0),
   part("d", "Show that there are 50 people altogether.", 1, ans="", sp=0), part("e", "How many people have exactly one of these pets?", 1, sp=0)),
 Q("Good", [3], stem("ξ = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15}", "A = odd numbers &nbsp;&nbsp;&nbsp; B = factors of 12"), whole("Complete the Venn diagram.", 3, ans="", sp=0), img("nf45_blank", 170)),
 Q("Good", [1,1], stem("Use the Venn diagram in question 1. One of the 50 people is chosen at random."), part("a", "Work out the probability that they have a cat and a dog.", 1, sp=0),
   part("b", "Work out the probability that they have a dog.", 1, sp=0)),
 Q("Great", [1,1,1,1], stem("Use your Venn diagram from question 2."), part("a", "List the members of A ∩ B.", 1, sp=0), part("b", "How many numbers are in A ∪ B?", 1, sp=0),
   part("c", "List the members of A′.", 1, sp=0), part("d", "Is 9 in A ∩ B? Give a reason.", 1, ans="", sp=0)),
 Q("Great", [1,1,1], stem("Use your Venn diagram from question 2. A number is chosen at random from ξ."), part("a", "Work out P(A).", 1, sp=0), part("b", "Work out P(B′).", 1, sp=0), part("c", "Work out P(A ∩ B).", 1, sp=0)),
 Q("Great", [3,1], stem("30 students were asked which sports they play. 18 play football (F), 12 play tennis (T) and 5 play both."),
   part("a", "Complete the Venn diagram.", 3, ans="", sp=0), img("nf45_blank2", 170), part("b", "A student is chosen at random. Work out the probability that they play neither sport.", 1, sp=0)),
 Q("Killer", [3,1,1], stem("60 people were asked about transport. 35 have a car, 20 have a bike, x have both and 15 have neither."),
   part("a", "Work out the value of x.", 3, ans="x ="), part("b", "Work out the probability that a person chosen at random has a car but no bike.", 1, sp=0),
   part("c", "Work out the probability that a person chosen at random has a bike but no car.", 1, sp=0)),
 Q("Killer", [3,2], stem("100 students were asked about their options. 45 study art, 38 study music and 27 study neither."),
   part("a", "How many students study both art and music?", 3), part("b", "A student who studies music is chosen at random. Work out the probability that they also study art.", 2)),
 Q("Killer", [3,1], stem("In a class of 32 students, 8 study both French and Spanish and 6 study neither.", "Twice as many students study only French as study only Spanish."),
   part("a", "How many students study only Spanish?", 3), part("b", "A student is chosen at random. Work out the probability that they study Spanish.", 1, sp=0)),
 Q("Killer", [1,2,1,1], stem("ξ = {whole numbers from 1 to 20} &nbsp;&nbsp; A = multiples of 4 &nbsp;&nbsp; B = multiples of 6"),
   part("a", "List the members of A ∩ B.", 1, sp=0), part("b", "A number is chosen at random from ξ. Work out P(A ∪ B).", 2),
   part("c", "Work out the probability that the number is in neither A nor B.", 1, sp=0), part("d", "Write down a number that is in B but not in A.", 1, sp=0)),
]
MS = [
 (1,"(a)","20","1",""), (1,"(b)","18","1",""), (1,"(c)","12","1",""), (1,"(d)","14 + 6 + 18 + 12 = 50","1",""), (1,"(e)","32","1",""),
 (2,"","A ∩ B: 1, 3. A only: 5, 7, 9, 11, 13, 15. B only: 2, 4, 6, 12. Outside: 8, 10, 14","3","B3 all correct. B2 three regions correct. B1 two regions correct."),
 (3,"(a)",fr("6","50") + " = " + fr("3","25"),"1",""), (3,"(b)",fr("24","50") + " = " + fr("12","25"),"1",""),
 (4,"(a)","1, 3","1",""), (4,"(b)","12","1",""), (4,"(c)","2, 4, 6, 8, 10, 12, 14","1",""), (4,"(d)","No: 9 is odd but not a factor of 12","1",""),
 (5,"(a)",fr("8","15"),"1",""), (5,"(b)",fr("9","15") + " = " + fr("3","5"),"1",""), (5,"(c)",fr("2","15"),"1",""),
 (6,"(a)","F only 13, both 5, T only 7, neither 5","3","B1 both 5. B1 13 and 7. B1 5 outside."), (6,"(b)",fr("5","30") + " = " + fr("1","6"),"1",""),
 (7,"(a)","x = 10","3","M1 35 + 20 − x + 15 = 60. M1 70 − x = 60. A1 cao."), (7,"(b)",fr("25","60") + " = " + fr("5","12"),"1",""), (7,"(c)",fr("10","60") + " = " + fr("1","6"),"1",""),
 (8,"(a)","10","3","M1 100 − 27 = 73. M1 45 + 38 − 73. A1 cao."), (8,"(b)",fr("10","38") + " = " + fr("5","19"),"2","M1 denominator 38. A1 oe."),
 (9,"(a)","6","3","M1 32 − 8 − 6 = 18. M1 3 parts = 18. A1 cao."), (9,"(b)",fr("14","32") + " = " + fr("7","16"),"1",""),
 (10,"(a)","12","1",""), (10,"(b)",fr("7","20"),"2","M1 lists A (4, 8, 12, 16, 20) and B (6, 12, 18). A1 cao."), (10,"(c)",fr("13","20"),"1",""), (10,"(d)","6 or 18","1",""),
]
check(Q, MS)
