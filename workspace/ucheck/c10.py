from qh import *
META = {"tier": "Higher", "num": 10, "name": "Laws of indices", "calc": False}
assert 9**3 * 27**2 == 3**12 and 8**5 == 2**15 and 81 == 3**4
assert 2**5 * 4**3 == 2**11 and 5**(2*6) // 5**3 == 5**9
assert 3**(4+1) * 9**4 == 3**13 and 3**4 == 81
assert 2**5 * 4**3 // 8**2 == 2**5 and 16**5 == 2**20
assert 2**5 * 2**3 // 2**4 == 16
def p(b, e): return f"{b}<sup>{e}</sup>"
Q = [
 Q("Good", [1,1,1], stem("Write each answer as a single power."), part("a", f"{p(6,4)} × {p(6,5)}", 1, sp=0), part("b", f"{p(9,8)} ÷ {p(9,3)}", 1, sp=0), part("c", f"({p(4,2)})<sup>5</sup>", 1, sp=0)),
 Q("Good", [1,1,1], stem("Simplify"), part("a", f"{p('y',3)} × {p('y',4)}", 1, sp=0), part("b", f"{p('m',10)} ÷ {p('m',4)}", 1, sp=0), part("c", f"({p('k',3)})<sup>3</sup>", 1, sp=0)),
 Q("Good", [1,1,1], part("a", f"Write down the value of {p(5,0)}", 1, sp=0), part("b", f"{p('x',7)} × {p('x','n')} = {p('x',12)}. Work out the value of n.", 1, ans="n =", sp=0),
   part("c", f"{p(3,5)} ÷ {p(3,'m')} = 3. Work out the value of m.", 1, ans="m =", sp=0)),
 Q("Great", [1,1,2], stem("Simplify"), part("a", f"4{p('a',5)} × 3{p('a',2)}", 1, sp=0), part("b", f"18{p('x',9)} ÷ 6{p('x',3)}", 1, sp=0), part("c", f"(3{p('y',4)})<sup>2</sup>", 2, sp=1)),
 Q("Great", [2,2], stem("Simplify fully"), part("a", fr(f"{p('x',4)} × {p('x',5)}", p('x',3)), 2), part("b", f"(2{p('a',3)}b)<sup>3</sup>", 2)),
 Q("Great", [2,1,1], part("a", f"Write {fr(f'{p(2,5)} × {p(2,3)}', p(2,4))} as a single power of 2.", 2), part("b", "Work out the value of your answer to (a).", 1, sp=0),
   part("c", f"Tom says {p(7,3)} × {p(7,2)} = {p(49,5)}. Is he correct? Explain your answer.", 1, lines=1)),
 Q("Killer", [3,1,1], part("a", f"Write {p(9,3)} × {p(27,2)} as a single power of 3.", 3, sp=2), part("b", f"Write {p(8,5)} as a power of 2.", 1, sp=0), part("c", "Write 81 as a power of 3.", 1, sp=0)),
 Q("Killer", [2,2], stem("Work out the value of x."), part("a", f"{p(2,'x')} × {p(4,3)} = {p(2,11)}", 2, ans="x ="), part("b", f"{p(5,'2x')} ÷ {p(5,3)} = {p(5,9)}", 2, ans="x =")),
 Q("Killer", [4,1], stem(f"{p(3,'x + 1')} × {p(9,'x')} = {p(3,13)}"), part("a", "Work out the value of x.", 4, ans="x =", sp=3), part("b", f"Hence work out the value of {p(3,'x')}.", 1, sp=0)),
 Q("Killer", [3,2], part("a", f"Show that {fr(f'{p(2,5)} × {p(4,3)}', p(8,2))} = {p(2,5)}", 3, ans="", sp=3), part("b", f"{p(16,'n')} = {p(2,20)}. Work out the value of n.", 2, ans="n =")),
]
MS = [
 (1,"(a)",p(6,9),"1",""), (1,"(b)",p(9,5),"1",""), (1,"(c)",p(4,10),"1",""),
 (2,"(a)",p('y',7),"1",""), (2,"(b)",p('m',6),"1",""), (2,"(c)",p('k',9),"1",""),
 (3,"(a)","1","1",""), (3,"(b)","5","1",""), (3,"(c)","4","1",""),
 (4,"(a)","12"+p('a',7),"1",""), (4,"(b)","3"+p('x',6),"1",""), (4,"(c)","9"+p('y',8),"2","B1 9 or "+p('y',8)+" seen. B1 cao."),
 (5,"(a)",p('x',6),"2","M1 "+p('x',9)+" seen. A1 cao."), (5,"(b)","8"+p('a',9)+p('b',3),"2","B1 two of 8, "+p('a',9)+", "+p('b',3)+". B1 cao."),
 (6,"(a)",p(2,4),"2","M1 "+p(2,8)+" seen. A1 cao."), (6,"(b)","16","1","Ft their (a)."), (6,"(c)","No: it is "+p(7,5)+", not "+p(7,10)+" ("+p(49,5)+")","1",""),
 (7,"(a)",p(3,12),"3","M1 "+p(9,3)+" = "+p(3,6)+". M1 "+p(27,2)+" = "+p(3,6)+". A1 "+p(3,12)+"."), (7,"(b)",p(2,15),"1",""), (7,"(c)",p(3,4),"1",""),
 (8,"(a)","x = 5","2","M1 "+p(4,3)+" = "+p(2,6)+" or x + 6 = 11. A1 cao."), (8,"(b)","x = 6","2","M1 2x − 3 = 9. A1 cao."),
 (9,"(a)","x = 4","4","M1 "+p(9,'x')+" = "+p(3,'2x')+". M1 "+p(3,'3x + 1')+". M1 3x + 1 = 13. A1 4."), (9,"(b)","81","1","Ft 3 to the power their x."),
 (10,"(a)","Shown","3","M1 "+p(4,3)+" = "+p(2,6)+". M1 "+p(8,2)+" = "+p(2,6)+". A1 "+p(2,11)+" ÷ "+p(2,6)+" = "+p(2,5)+"."), (10,"(b)","n = 5","2","M1 "+p(16,'n')+" = "+p(2,'4n')+". A1 cao."),
]
check(Q, MS)
