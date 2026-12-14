exec(open('content.py').read())
def pw(b,e): return f'{b}<sup>{e}</sup>'
def fr(a,b): return f(a,b)
G=[f"{pw(3,4)} × {pw(3,5)}",f"{pw(6,8)} ÷ {pw(6,3)}",f"({pw(5,2)})<sup>4</sup>",f"{pw(2,7)} × 2",f"{pw(9,6)} ÷ 9",f"({pw(7,3)})<sup>3</sup>",
   f"{pw('a',5)} × {pw('a',3)}",f"{pw('b',10)} ÷ {pw('b',4)}",f"({pw('c',2)})<sup>6</sup>",f"{pw(4,0)}",f"x × {pw('x',7)}",f"{pw('y',9)} ÷ {pw('y',9)}"]
GA=[pw(3,9),pw(6,5),pw(5,8),pw(2,8),pw(9,5),pw(7,9),pw('a',8),pw('b',6),pw('c',12),"1",pw('x',8),f"{pw('y',0)} = 1"]
R=[f"{pw(5,4)} × {pw(5,6)} ÷ {pw(5,3)}",fr(f"{pw(3,4)} × {pw(3,2)}",pw(3,5)),f"({pw(2,3)})<sup>4</sup> ÷ {pw(2,5)}",f"{pw(7,2)} × ({pw(7,3)})<sup>2</sup>",
   f"4{pw('a',3)} × 5{pw('a',6)}",f"18{pw('x',9)} ÷ 6{pw('x',4)}",f"(3{pw('y',4)})<sup>2</sup>",f"2{pw('a',2)}{pw('b',3)} × 7{pw('a',4)}b",
   fr(f"24{pw('m',8)}{pw('n',5)}",f"8{pw('m',2)}{pw('n',5)}"),fr(f"({pw('x',3)})<sup>4</sup> × {pw('x',2)}",pw('x',7)),f"(2{pw('p',5)})<sup>3</sup>",fr(f"6{pw('x',5)}{pw('y',2)} × 2{pw('x',3)}y",f"4{pw('x',6)}{pw('y',2)}")]
RA=[pw(5,7),"3",pw(2,7),pw(7,8),f"20{pw('a',9)}",f"3{pw('x',5)}",f"9{pw('y',8)}",f"14{pw('a',6)}{pw('b',4)}",f"3{pw('m',6)}",pw('x',7),f"8{pw('p',15)}","3x²y".replace("²","<sup>2</sup>")]
K=[f"Write {pw(2,3)} × {pw(4,2)} × 8 as a power of 2.",f"Write {pw(9,4)} × 27 as a power of 3.",f"Write {pw(25,3)} ÷ {pw(5,2)} as a power of 5.",f"Write {pw(4,5)} × 16 ÷ {pw(8,2)} as a power of 2.",
   f"Write {pw(100,3)} × 1000 as a power of 10.",f"Write {fr(f'{pw(16,2)} × {pw(8,3)}',pw(4,4))} as a power of 2.",f"Show that {pw(8,2)} × {pw(4,3)} = {pw(2,12)}",f"{pw(2,'n')} = {pw(8,3)} × {pw(2,4)}. Find n.",
   f"{pw(5,'x + 1')} = 125. Find x.",f"{pw(2,'x')} × {pw(4,'x')} = {pw(2,12)}. Find x.",f"({pw('a',3)})<sup>n</sup> × {pw('a',2)} = {pw('a',14)}. Find n.",f"Work out the value of {fr(f'{pw(6,5)} × {pw(6,2)}',f'{pw(6,4)} × {pw(6,3)}')}"]
KA=[f"{pw(2,3)} × {pw(2,4)} × {pw(2,3)} = {pw(2,10)}",f"{pw(3,8)} × {pw(3,3)} = {pw(3,11)}",f"{pw(5,6)} ÷ {pw(5,2)} = {pw(5,4)}",f"{pw(2,10)} × {pw(2,4)} ÷ {pw(2,6)} = {pw(2,8)}",
    f"{pw(10,6)} × {pw(10,3)} = {pw(10,9)}",f"{pw(2,8)} × {pw(2,9)} ÷ {pw(2,8)} = {pw(2,9)}",f"{pw(2,6)} × {pw(2,6)} = {pw(2,12)} ✓",f"{pw(2,9)} × {pw(2,4)} = {pw(2,13)}: n = 13",
    f"125 = {pw(5,3)}, so x + 1 = 3: x = 2",f"{pw(4,'x')} = {pw(2,'2x')}, so 3x = 12: x = 4","3n + 2 = 14: n = 4",f"{pw(6,7)} ÷ {pw(6,7)} = {pw(6,0)} = 1"]
