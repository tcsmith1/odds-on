from qh import *
from fractions import Fraction as F
import ufigs; ufigs.all15b()
META = {"tier": "Higher", "num": 15, "name": "Venn diagrams & set notation", "calc": False}
assert 14+6+9+11 == 40 and 14+6+9 == 29 and F(6,40) == F(3,20) and F(25,40) == F(5,8)
A={n for n in range(1,16) if n%2}; B={n for n in range(1,16) if n%3==0}
assert sorted(A&B) == [3,9,15] and sorted(A|B) == [1,3,5,6,7,9,11,12,13,15] and 15-len(A) == 7
assert (34-9, 9, 28-9, 60-34-28+9) == (25, 9, 19, 7) and F(44,60) == F(11,15)
assert F(8,30) == F(4,15) and F(5,30) == F(1,6) and F(22,30) == F(11,15)
assert 22+30-41 == 11 and (22-11, 30-11, 50-41) == (11, 19, 9) and F(29,40)
pr={2,3,5,7,11,13,17,19}; ev=set(range(2,21,2)); assert pr&ev == {2} and len(pr|ev) == 17 and 20-17 == 3
assert F(5,17) and F(5,13)
assert (58-10)/6 == 8 and F(16+11,58) == F(27,58)
assert round(0.4*0.5,2) == 0.2 and round(0.2/0.5,2) == 0.4
assert 18+15-6+5 == 32 and F(6,15) == F(2,5)
Q = [
 Q("Good", [1,1,1], stem("The Venn diagram shows information about 40 people."), img("u15_v1", 125),
   part("a", "A person is chosen at random. Work out P(A ∪ B).", 1, sp=0), part("b", "A person is chosen at random. Work out P(A ∩ B).", 1, sp=0), part("c", "Work out P(B′).", 1, sp=0)),
 Q("Good", [1,1,1], stem("On each Venn diagram, shade the region that represents the set given."),
   '<div style="display:flex;gap:26px"><div style="display:flex;flex-direction:column;gap:6px;flex:1"><div class="part"><span>(a)</span><div>A ∩ B</div>'+mk(1)+'</div><img src="file:///home/claude/ucheck/fig/u15_blank.png" style="height:112px;align-self:center"></div><div style="display:flex;flex-direction:column;gap:6px;flex:1"><div class="part"><span>(b)</span><div>(A ∪ B)′</div>'+mk(1)+'</div><img src="file:///home/claude/ucheck/fig/u15_blank.png" style="height:112px;align-self:center"></div></div>',
   part("c", "Which of these represents the shaded region? Circle your answer.", 1, ans="", sp=0), img("u15_sh", 112), '<p style="margin:4px 0 0 28px;display:flex;gap:42px;font-weight:600"><span style="border:1px solid #C9C6BA;padding:4px 10px">A′ ∩ B</span><span style="border:1px solid #C9C6BA;padding:4px 10px">A ∩ B′</span><span style="border:1px solid #C9C6BA;padding:4px 10px">A ∪ B′</span><span style="border:1px solid #C9C6BA;padding:4px 10px">B′</span></p>'),
 Q("Good", [2,1,1], stem("60 people were asked if they like tea or coffee. 34 like tea, 28 like coffee and 9 like both."),
   part("a", "Draw a Venn diagram to show this information.", 2, ans="", sp=2), part("b", "A person is chosen at random. Work out the probability they like neither.", 1, sp=0),
   part("c", "Work out the probability they like exactly one of the drinks.", 1, sp=0)),
 Q("Great", [1,1,2], stem("The Venn diagram shows the 30 students in a class. F = plays football, H = plays hockey."), img("u15_v2", 125),
   part("a", "Work out P(F ∩ H′).", 1, sp=0), part("b", "Work out P((F ∪ H)′).", 1, sp=0), part("c", "Work out P(F′ ∪ H).", 2, sp=1)),
 Q("Great", [3,1], stem("There are 50 students in a year group. 22 study art (A) and 30 study biology (B). 41 students study at least one of these subjects."),
   part("a", "Complete the Venn diagram.", 3, ans="", sp=0), img("u15_blank", 120), part("b", "A student is chosen at random. Work out P(A ∩ B′).", 1, sp=0)),
 Q("Great", [1,2,1], stem("ξ = {integers from 1 to 20}", "P = {prime numbers} &nbsp;&nbsp; E = {even numbers}"),
   part("a", "List the members of P ∩ E.", 1, sp=0), part("b", "A number is chosen at random from ξ. Work out P(P ∪ E).", 2), part("c", "List the members of P′ ∩ E′.", 1, sp=0)),
 Q("Killer", [2,2], stem("Here is the Venn diagram from question 4 again."), img("u15_v2", 120),
   part("a", "A student who plays hockey is chosen at random. Work out the probability they also play football.", 2),
   part("b", "A student who plays football is chosen at random. Work out the probability they also play hockey.", 2)),
 Q("Killer", [2,2], stem("The Venn diagram shows information about the 58 members of ξ."), img("u15_v3", 120),
   part("a", "Work out the value of x.", 2, ans="x ="), part("b", "A member is chosen at random. Work out P(A).", 2)),
 Q("Killer", [3,1,1], stem("P(A) = 0.4, P(B) = 0.5 and P(A ∩ B) = 0.2"),
   part("a", "Work out P(A′ ∩ B′). You may draw a Venn diagram to help.", 3, sp=2), part("b", "Are A and B independent? Give a reason.", 1, lines=1),
   part("c", "Given that B happens, work out the probability that A happens.", 1, sp=0)),
 Q("Killer", [3,2], stem("There are 32 students in a class. 18 study history and 15 study geography.", "x students study both. 5 students study neither."),
   part("a", "Work out the value of x.", 3, ans="x =", sp=2), part("b", "A student who studies geography is chosen at random. Work out the probability they also study history.", 2)),
]
MS = [
 (1,"(a)",fr(29,40),"1",""), (1,"(b)",fr(6,40)+" = "+fr(3,20),"1",""), (1,"(c)",fr(25,40)+" = "+fr(5,8),"1",""),
 (2,"(a)","The overlap of A and B shaded only","1",""), (2,"(b)","Only the region outside both circles shaded","1",""), (2,"(c)","A ∩ B′","1",""),
 (3,"(a)","Tea only 25, both 9, coffee only 19, neither 7","2","B1 9 in the overlap with 25 and 19. B1 7 outside."), (3,"(b)",fr(7,60),"1","Ft their diagram."),
 (3,"(c)",fr(44,60)+" = "+fr(11,15),"1","Ft their diagram."),
 (4,"(a)",fr(8,30)+" = "+fr(4,15),"1",""), (4,"(b)",fr(5,30)+" = "+fr(1,6),"1",""), (4,"(c)",fr(22,30)+" = "+fr(11,15),"2","M1 5 + 12 + 5. A1 cao."),
 (5,"(a)","A only 11, both 11, B only 19, outside 9","3","M1 22 + 30 − 41 = 11 for the overlap. A1 11 and 19 in the correct regions. B1 9 outside (50 − 41)."), (5,"(b)",fr(11,50),"1","Ft their diagram."),
 (6,"(a)","{2}","1",""), (6,"(b)",fr(17,20),"2","M1 17 numbers in P ∪ E (8 primes and 10 evens with 2 counted once). A1 cao."), (6,"(c)","{1, 9, 15}","1",""),
 (7,"(a)",fr(5,17),"2","M1 denominator 17. A1 cao."), (7,"(b)",fr(5,13),"2","M1 denominator 13. A1 cao."),
 (8,"(a)","x = 8","2","M1 2x + x + 3 + 3x + 7 = 58. A1 cao."), (8,"(b)",fr(27,58),"2","M1 16 + 11. A1 cao. Ft their x."),
 (9,"(a)","0.3","3","M1 A only 0.2 and B only 0.3. M1 1 − (0.2 + 0.2 + 0.3). A1 0.3."), (9,"(b)","Yes: 0.4 × 0.5 = 0.2 = P(A ∩ B)","1",""), (9,"(c)","0.4","1","0.2 ÷ 0.5."),
 (10,"(a)","x = 6","3","M1 18 − x + x + 15 − x + 5 = 32 or 18 + 15 − x + 5 = 32. M1 38 − x = 32. A1 6."), (10,"(b)",fr(6,15)+" = "+fr(2,5),"2","M1 denominator 15. A1 cao. Ft their x."),
]
check(Q, MS)
