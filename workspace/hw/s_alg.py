from helpers import f as Fr, R
def sq(n): return R(str(n))
def p2(s): return s.replace("^2","²").replace("^3","³").replace("^4","⁴")
S={}
# ---------- factorising
S["h-factorise"]=dict(title="Factorising quadratics",cols=(4,4,3),fs=14,acols=(4,4,3),codes=("U365 U178","U963 U178","U858 U294"),
 ins=("Factorise fully.","Difference of two squares, and taking out a factor first.","Factorise ax² + bx + c, and simplify algebraic fractions."),
 G=["6x + 15","x² + 7x","8x²y − 12xy²","10a − 25ab","x² + 8x + 15","x² + 9x + 14","x² − 2x − 15","x² + 3x − 28","x² − 11x + 24","x² − x − 42","x² + 14x + 49","x² − 10x + 21"],
 GA=["3(2x + 5)","x(x + 7)","4xy(2x − 3y)","5a(2 − 5b)","(x + 3)(x + 5)","(x + 2)(x + 7)","(x − 5)(x + 3)","(x + 7)(x − 4)","(x − 3)(x − 8)","(x − 7)(x + 6)","(x + 7)²","(x − 3)(x − 7)"],
 R=["x² − 49","x² − 121","9x² − 16","4x² − 81y²","1 − 64x²","2x² − 18","3x² + 21x + 30","x⁴ − 16","49x² − 1","5x² − 20x − 60","Use factorising to work out 87² − 13²","x² − 0.25"],
 RA=["(x + 7)(x − 7)","(x + 11)(x − 11)","(3x + 4)(3x − 4)","(2x + 9y)(2x − 9y)","(1 + 8x)(1 − 8x)","2(x + 3)(x − 3)","3(x + 2)(x + 5)","(x² + 4)(x + 2)(x − 2)","(7x + 1)(7x − 1)","5(x − 6)(x + 2)","100 × 74 = 7400","(x + 0.5)(x − 0.5)"],
 K=["2x² + 7x + 3","3x² + 10x − 8","5x² − 13x + 6","6x² + x − 2","4x² − 4x − 15","10x² − 11x − 6","8x² + 22x + 15","12x² − 7x − 10",
    "Simplify "+Fr("x² + 5x + 6","x² − 9"),"Simplify "+Fr("2x² − x − 3","4x² − 9"),"Show that (n + 5)² − (n − 1)² is a multiple of 12.","Factorise fully 6x² − 24y²"],
 KA=["(2x + 1)(x + 3)","(3x − 2)(x + 4)","(5x − 3)(x − 2)","(3x + 2)(2x − 1)","(2x − 5)(2x + 3)","(5x + 2)(2x − 3)","(4x + 5)(2x + 3)","(4x − 5)(3x + 2)",Fr("x + 2","x − 3"),Fr("x + 1","2x + 3"),"= 12n + 24 = 12(n + 2)","6(x + 2y)(x − 2y)"])
FCHK=[("6*x+15","3*(2*x+5)"),("x**2+7*x","x*(x+7)"),("8*x**2*y-12*x*y**2","4*x*y*(2*x-3*y)"),("10*a-25*a*b","5*a*(2-5*b)"),("x**2+8*x+15","(x+3)*(x+5)"),("x**2+9*x+14","(x+2)*(x+7)"),("x**2-2*x-15","(x-5)*(x+3)"),("x**2+3*x-28","(x+7)*(x-4)"),("x**2-11*x+24","(x-3)*(x-8)"),("x**2-x-42","(x-7)*(x+6)"),("x**2+14*x+49","(x+7)**2"),("x**2-10*x+21","(x-3)*(x-7)"),
 ("x**2-49","(x+7)*(x-7)"),("x**2-121","(x+11)*(x-11)"),("9*x**2-16","(3*x+4)*(3*x-4)"),("4*x**2-81*y**2","(2*x+9*y)*(2*x-9*y)"),("1-64*x**2","(1+8*x)*(1-8*x)"),("2*x**2-18","2*(x+3)*(x-3)"),("3*x**2+21*x+30","3*(x+2)*(x+5)"),("x**4-16","(x**2+4)*(x+2)*(x-2)"),("49*x**2-1","(7*x+1)*(7*x-1)"),("5*x**2-20*x-60","5*(x-6)*(x+2)"),("87**2-13**2","7400"),("x**2-Rational(1,4)","(x+Rational(1,2))*(x-Rational(1,2))"),
 ("2*x**2+7*x+3","(2*x+1)*(x+3)"),("3*x**2+10*x-8","(3*x-2)*(x+4)"),("5*x**2-13*x+6","(5*x-3)*(x-2)"),("6*x**2+x-2","(3*x+2)*(2*x-1)"),("4*x**2-4*x-15","(2*x-5)*(2*x+3)"),("10*x**2-11*x-6","(5*x+2)*(2*x-3)"),("8*x**2+22*x+15","(4*x+5)*(2*x+3)"),("12*x**2-7*x-10","(4*x-5)*(3*x+2)"),
 ("(x**2+5*x+6)/(x**2-9)","(x+2)/(x-3)"),("(2*x**2-x-3)/(4*x**2-9)","(x+1)/(2*x+3)"),("(n+5)**2-(n-1)**2","12*(n+2)"),("6*x**2-24*y**2","6*(x+2*y)*(x-2*y)")]
# ---------- solving quadratics
S["h-solvequad"]=dict(title="Solving quadratic equations",cols=(4,3,3),fs=14,acols=(4,3,3),codes=("U228","U960 U665","U150 U665 U133"),
 ins=("Solve by factorising.","Factorise ax² + bx + c, or use the quadratic formula (give answers to 2 d.p.).","Form and solve. Show your working."),
 G=["x² + 6x + 8 = 0","x² − 7x + 10 = 0","x² + x − 20 = 0","x² − 4x − 21 = 0","x² − 9x = 0","x² − 64 = 0","x² + 10x + 25 = 0","x² = 3x + 18","x² − 13x + 36 = 0","x² + 2x − 35 = 0","x(x + 3) = 40","2x² − 50 = 0"],
 GA=["−2, −4","2, 5","4, −5","7, −3","0, 9","8, −8","−5","6, −3","4, 9","5, −7","5, −8","5, −5"],
 R=["2x² + 5x − 3 = 0","3x² − 11x + 6 = 0","4x² − 25 = 0","6x² + 7x − 5 = 0","x² + 4x − 7 = 0","x² − 6x + 2 = 0","2x² + 3x − 4 = 0","3x² − 5x − 1 = 0","5x² + 2x − 1 = 0","Show that x² + 3x + 5 = 0 has no real solutions.","(x + 2)(x − 4) = 7","2x² = 7x + 4"],
 RA=[Fr(1,2)+", −3",Fr(2,3)+", 3","±"+Fr(5,2),"−"+Fr(5,3)+", "+Fr(1,2),"1.32, −5.32","5.65, 0.35","0.85, −2.35","1.85, −0.18","0.29, −0.69","b² − 4ac = 9 − 20 = −11 < 0","5, −3","−"+Fr(1,2)+", 4"],
 K=["A rectangle is (x + 5) cm by (x − 2) cm. Its area is 60 cm². Find x.","Two consecutive positive integers have a product of 156. Find them.","A right-angled triangle has sides x, x + 2 and x + 4. Find x.",
    "Solve "+Fr(3,"x + 1")+" + "+Fr(2,"x − 2")+" = 1. Give answers to 2 d.p.","Solve "+Fr("x","x + 2")+" = "+Fr(3,"x")+". Give answers to 2 d.p.","A ball's height is h = 20t − 5t² metres. When is it 15 m high?",
    "Show that x² + 6x + 10 = 0 has no real roots.","x² + kx + 16 = 0 has exactly one solution. Find k.","A square lawn has a 2 m path all round it. The total area is 144 m². Find the lawn's side.",
    "Solve x⁴ − 13x² + 36 = 0","Solve (2x − 1)² = 3(2x − 1)","Solve x² − x − 12 < 0"],
 KA=["x = 7","12 and 13","x = 6","5.65, 0.35 (x² − 6x + 2 = 0)","4.37, −1.37","t = 1 s and t = 3 s","b² − 4ac = 36 − 40 = −4 < 0","k = 8 or −8","8 m","x = ±2, ±3",Fr(1,2)+", 2","−3 < x < 4"])
QCHK=[("x**2+6*x+8",[-2,-4]),("x**2-7*x+10",[2,5]),("x**2+x-20",[4,-5]),("x**2-4*x-21",[7,-3]),("x**2-9*x",[0,9]),("x**2-64",[8,-8]),("x**2+10*x+25",[-5]),("x**2-3*x-18",[6,-3]),("x**2-13*x+36",[4,9]),("x**2+2*x-35",[5,-7]),("x*(x+3)-40",[5,-8]),("2*x**2-50",[5,-5]),
 ("2*x**2+5*x-3",["1/2",-3]),("3*x**2-11*x+6",["2/3",3]),("4*x**2-25",["5/2","-5/2"]),("6*x**2+7*x-5",["-5/3","1/2"]),("x**2+4*x-7",[1.32,-5.32]),("x**2-6*x+2",[5.65,0.35]),("2*x**2+3*x-4",[0.85,-2.35]),("3*x**2-5*x-1",[1.85,-0.18]),("5*x**2+2*x-1",[0.29,-0.69]),("x**2+3*x+5",[]),("(x+2)*(x-4)-7",[5,-3]),("2*x**2-7*x-4",["-1/2",4]),
 ("(x+5)*(x-2)-60",[7,-10]),("x*(x+1)-156",[12,-13]),("x**2+(x+2)**2-(x+4)**2",[6,-2]),("3*(x-2)+2*(x+1)-(x+1)*(x-2)",[5.65,0.35]),("x**2-3*(x+2)",[4.37,-1.37]),("20*x-5*x**2-15",[1,3]),("x**2+6*x+10",[]),("(x+4)**2-144",[8,-16]),("x**4-13*x**2+36",[2,-2,3,-3]),("(2*x-1)**2-3*(2*x-1)",["1/2",2])]
# ---------- completing the square
S["h-cts"]=dict(title="Completing the square",cols=(4,3,3),fs=14,acols=(4,3,3),codes=("U397","U769 U589","U589 U769"),
 ins=("Write in the form (x + a)² + b.","Turning points, and solving by completing the square (leave answers in surd form).","When a ≠ 1, and working backwards."),
 G=["x² + 6x + 1","x² + 10x + 30","x² − 8x + 3","x² − 4x + 9","x² + 2x − 7","x² − 14x + 50","x² + 16x","x² − 6x","x² + 3x + 1","x² − 5x + 2","x² + 20x + 99","x² − 2x + 1"],
 GA=["(x + 3)² − 8","(x + 5)² + 5","(x − 4)² − 13","(x − 2)² + 5","(x + 1)² − 8","(x − 7)² + 1","(x + 8)² − 64","(x − 3)² − 9","(x + 1.5)² − 1.25","(x − 2.5)² − 4.25","(x + 10)² − 1","(x − 1)²"],
 R=["Turning point of y = (x − 4)² + 3","Turning point of y = (x + 6)² − 11","Turning point of y = x² + 8x + 5","Turning point of y = x² − 10x + 18","Turning point of y = x² + 2x + 9","Minimum value of x² − 6x + 14",
    "Solve x² + 4x − 3 = 0","Solve x² − 8x + 11 = 0","Solve x² + 6x + 2 = 0","Solve x² − 2x − 5 = 0","Show that x² − 6x + 11 is always positive.","Where does y = (x − 2)² − 9 cross each axis?"],
 RA=["(4, 3)","(−6, −11)","(−4, −11)","(5, −7)","(−1, 8)","5","−2 ± "+sq(7),"4 ± "+sq(5),"−3 ± "+sq(7),"1 ± "+sq(6),"(x − 3)² + 2 ≥ 2 > 0","x-axis: (5, 0), (−1, 0); y-axis: (0, −5)"],
 K=["Write 2x² + 12x + 7 in the form a(x + b)² + c","Write 3x² − 12x + 5 in the form a(x + b)² + c","Write 2x² + 6x − 1 in the form a(x + b)² + c","Write 5 + 4x − x² in the form a − (x − b)². State its maximum value.",
    "x² + bx + c ≡ (x − 3)² + 4. Find b and c.","y = x² + px + q has turning point (5, −2). Find p and q.","Solve 2x² − 8x + 3 = 0 by completing the square. Give exact answers.","The curve y = x² + 4x + k touches the x-axis. Find k.",
    "Find the turning point of y = 2x² − 4x + 7","Show that y = 2x − 10 never meets y = x² − 4x.","y = (x + a)² + b has its turning point at x = −2 and passes through (0, 7). Find a and b.","Find the greatest value of "+Fr(1,"x² − 4x + 7")],
 KA=["2(x + 3)² − 11","3(x − 2)² − 7","2(x + 1.5)² − 5.5","9 − (x − 2)²; maximum 9","b = −6, c = 13","p = −10, q = 23",Fr("4 ± "+sq(10),2),"k = 4","(1, 5)","x² − 6x + 10 = (x − 3)² + 1 > 0, so no solutions","a = 2, b = 3",Fr(1,3)])
CCHK=[("x**2+6*x+1","(x+3)**2-8"),("x**2+10*x+30","(x+5)**2+5"),("x**2-8*x+3","(x-4)**2-13"),("x**2-4*x+9","(x-2)**2+5"),("x**2+2*x-7","(x+1)**2-8"),("x**2-14*x+50","(x-7)**2+1"),("x**2+16*x","(x+8)**2-64"),("x**2-6*x","(x-3)**2-9"),("x**2+3*x+1","(x+Rational(3,2))**2-Rational(5,4)"),("x**2-5*x+2","(x-Rational(5,2))**2-Rational(17,4)"),("x**2+20*x+99","(x+10)**2-1"),("x**2-2*x+1","(x-1)**2"),
 ("x**2+8*x+5","(x+4)**2-11"),("x**2-10*x+18","(x-5)**2-7"),("x**2+2*x+9","(x+1)**2+8"),("x**2-6*x+14","(x-3)**2+5"),("x**2-6*x+11","(x-3)**2+2"),
 ("2*x**2+12*x+7","2*(x+3)**2-11"),("3*x**2-12*x+5","3*(x-2)**2-7"),("2*x**2+6*x-1","2*(x+Rational(3,2))**2-Rational(11,2)"),("5+4*x-x**2","9-(x-2)**2"),("x**2-10*x+23","(x-5)**2-2"),("2*x**2-4*x+7","2*(x-1)**2+5"),("x**2-6*x+10","(x-3)**2+1"),("x**2+4*x+7","(x+2)**2+3")]
CSOL=[("x**2+4*x-3","-2+sqrt(7)"),("x**2-8*x+11","4+sqrt(5)"),("x**2+6*x+2","-3+sqrt(7)"),("x**2-2*x-5","1+sqrt(6)"),("2*x**2-8*x+3","(4+sqrt(10))/2"),("(x-2)**2-9","5")]
# ---------- sequences
S["h-sequences"]=dict(title="Sequences",cols=(4,3,3),fs=14,acols=(4,3,3),codes=("U213 U498","U958 U680","U206 U171"),
 ins=("Linear sequences: term-to-term and nth term.","Geometric, Fibonacci-type and special sequences.","Quadratic nth terms and recurrence relations."),
 G=["Find the next two terms: 4, 9, 14, 19, …","Find the nth term: 3, 7, 11, 15, …","Find the nth term: 10, 8, 6, 4, …","Find the nth term: −5, −2, 1, 4, …","Find the 20th term of 6n − 4","Is 100 a term of 4n + 3? Explain.",
    "Which term of 5n − 3 is 147?","Find the nth term: 1.5, 2, 2.5, 3, …","Start at 2; rule ‘× 3 then + 1’. Find the next three terms.","Find the nth term: 20, 13, 6, −1, …","Find the first term of 8n − 3 that is over 100.","Find the nth term: 9, 17, 25, 33, …"],
 GA=["24, 29","4n − 1","12 − 2n","3n − 8","116","No: n = 24.25 is not a whole number","30th","0.5n + 1","7, 22, 67","27 − 7n","101 (n = 13)","8n + 1"],
 R=["Find the next term: 5, 10, 20, 40, …","Find the next term: 64, 32, 16, 8, …","Find the common ratio: 3, −6, 12, −24, …","Find the nth term: 3, 6, 12, 24, …",
    "Fibonacci-type: 2, 5, 7, 12, … Find the next two terms.","A Fibonacci-type sequence starts 3, x. Its 5th term is 30. Find x.","Find the nth term: 1, 4, 9, 16, …","Find the next two triangular numbers: 1, 3, 6, 10, …",
    "Write down the 5th cube number.","Find the next term: "+sq(2)+", 2, 2"+sq(2)+", 4, …","Find the next term: 0.5, 1.5, 4.5, 13.5, …","Write the first three terms of n² + 3."],
 RA=["80","4","−2","3 × 2<sup>n − 1</sup>","19, 31","x = 8 (5th term 6 + 3x)","n²","15, 21","125","4"+sq(2),"40.5","4, 7, 12"],
 K=["Find the nth term: 4, 7, 12, 19, 28, …","Find the nth term: 2, 9, 20, 35, 54, …","Find the nth term: 5, 11, 21, 35, 53, …","Find the nth term: 0, 6, 14, 24, 36, …",
    "Find the nth term: 3, 8, 15, 24, 35, …","Find the nth term: −2, 4, 14, 28, 46, …","u<sub>n+1</sub> = 3u<sub>n</sub> − 2 and u<sub>1</sub> = 2. Find u<sub>4</sub>.","u<sub>n+1</sub> = u<sub>n</sub>² − 1 and u<sub>1</sub> = 2. Find u<sub>3</sub>.",
    "Show that 100 is not a term of n² + 3n.","Which term of 2n² + n is 105?","A geometric sequence has first term 3 and 4th term 192. Find its nth term.","An arithmetic sequence has 5th term 23 and 9th term 43. Find its nth term."],
 KA=["n² + 3","2n² + n − 1","2n² + 3","n² + 3n − 4","n² + 2n","2n² − 4","28 (u₂ = 4, u₃ = 10)","8 (u₂ = 3)","n² + 3n − 100 = 0 gives n ≈ 8.6, not whole","7th","3 × 4<sup>n − 1</sup>","5n − 2"])
SEQ=[([4,7,12,19,28],"n**2+3"),([2,9,20,35,54],"2*n**2+n-1"),([5,11,21,35,53],"2*n**2+3"),([0,6,14,24,36],"n**2+3*n-4"),([3,8,15,24,35],"n**2+2*n"),([-2,4,14,28,46],"2*n**2-4"),
     ([3,7,11,15],"4*n-1"),([10,8,6,4],"12-2*n"),([-5,-2,1,4],"3*n-8"),([1.5,2,2.5,3],"n/2+1"),([20,13,6,-1],"27-7*n"),([9,17,25,33],"8*n+1"),([3,6,12,24],"3*2**(n-1)"),([3,12,48,192],"3*4**(n-1)")]
# ---------- proportion
S["h-proportion"]=dict(title="Direct & inverse proportion",cols=(3,3,2),fs=13,acols=(3,3,2),codes=("U721 U357","U407 U138","U407 U138 U238"),
 ins=("Direct and inverse proportion word problems.","Find the equation first, then use it.","Problem solving with proportion."),
 G=["5 pens cost £3.40. Find the cost of 8 pens.","A recipe for 4 uses 300 g of flour. How much for 10?","6 workers take 10 days. How long would 4 workers take?","A car uses 7 litres per 100 km. How much for 250 km?",
    "3 taps fill a tank in 40 minutes. How long would 5 taps take?","£1 = €1.15. Convert £80 to euros.","12 m of wire costs £18. Find the cost of 20 m.","At 60 km/h a journey takes 3 hours. How long at 45 km/h?",
    "y ∝ x, and y = 12 when x = 3. Find y when x = 7.","y ∝ "+Fr(1,"x")+", and y = 10 when x = 4. Find y when x = 8.","Better value: 400 g for £2.80 or 650 g for £4.42?","A prize gives 8 winners £45 each. How much each if 12 share it?"],
 GA=["£5.44","750 g","15 days","17.5 litres","24 minutes","€92","£30","4 hours","28","5","650 g (0.68p per g vs 0.7p per g)","£30"],
 R=["y ∝ x², y = 18 when x = 3. Find y when x = 5.","y ∝ "+sq("x")+", y = 12 when x = 9. Find y when x = 25.","y ∝ "+Fr(1,"x²")+", y = 5 when x = 2. Find y when x = 4.","P ∝ Q³, P = 16 when Q = 2. Find P when Q = 3.",
    "y ∝ "+Fr(1,sq("x"))+", y = 3 when x = 16. Find y when x = 4.","F ∝ "+Fr(1,"d²")+", F = 20 when d = 3. Find d when F = 5.","y ∝ x. When x = 2, y = 7. Find y when x = 5.","t is inversely proportional to s; t = 6 when s = 15. Write an equation for t.",
    "A ∝ r², A = 50 when r = 5. Find r when A = 200.","y ∝ x³. What happens to y when x doubles?","y ∝ "+Fr(1,"x²")+". What happens to y when x is tripled?","E ∝ v², E = 400 when v = 10. Find E when v = 15."],
 RA=["50 (y = 2x²)","20 (y = 4"+sq("x")+")","1.25 (y = "+Fr(20,"x²")+")","54 (P = 2Q³)","6 (y = "+Fr(12,sq("x"))+")","6","17.5","t = "+Fr(90,"s"),"10","It is multiplied by 8","It is divided by 9","900"],
 K=["y ∝ x², and x is inversely proportional to z. When z = 2, x = 6 and y = 36. Find y when z = 3.","The time to paint a fence is inversely proportional to the number of painters. 4 painters take 9 hours. How many more are needed to finish in 6 hours?",
    "y ∝ (x + 1)², and y = 32 when x = 3. Find x when y = 72 (x > 0).","Describe the graph of y = "+Fr("k","x")+" for x > 0.","x increases by 20% and y increases by 44%. Show this fits y ∝ x².",
    "h ∝ "+Fr(1,"r²")+". By what percentage does h change when r increases by 50%?","A sphere's mass is proportional to r³. A 2 cm sphere has mass 268 g. Find the mass of a 3 cm sphere.","y ∝ x and x ∝ "+Fr(1,"w")+". y = 10 when w = 5. Find y when w = 2.",
    "A string's frequency is inversely proportional to its length. 440 Hz when 0.65 m long. Find the frequency at 0.5 m.","a ∝ "+sq("b")+", a = 10 when b = 4. Find b when a = 15.","y = "+Fr("k","x³")+", y = 2 when x = 3. Find x when y = 16.","Pressure ∝ "+Fr(1,"volume")+". The volume falls by 20%. By what percentage does the pressure rise?"],
 KA=["16 (x = 4)","2 more (6 painters)","x = 5 (y = 2(x + 1)²)","A curve that decreases, never touching either axis","1.2² = 1.44","It falls by 55.6%","904.5 g","25","572 Hz","9","1.5","25%"])
import math
PCHK=[(3.40/5*8,5.44),(300/4*10,750),(6*10/4,15),(7*2.5,17.5),(3*40/5,24),(80*1.15,92),(18/12*20,30),(60*3/45,4),(12/3*7,28),(40/8,5),(45*8/12,30),(2*25,50),(4*5,20),(20/16,1.25),(2*27,54),(12/2,6),(math.sqrt(180/5),6),(7/2*5,17.5),(math.sqrt(200/2),10),(4*15**2,900),
 ((36/36)*(12/3)**2,16),(4*9/6-4,2),(math.sqrt(72/2)-1,5),(1-1/1.5**2,0.5556),(268*27/8,904.5),(50/2,25),(440*0.65/0.5,572),((15/5)**2,9),((54/16)**(1/3),1.5),(1/0.8-1,0.25)]
# ---------- bounds
S["h-bounds"]=dict(title="Bounds & error intervals",cols=(4,3,2),fs=13.5,acols=(4,3,2),codes=("U657 U301","U587","U587"),
 ins=("Write the error interval for x.","Upper and lower bounds of calculations.","Problem solving with bounds."),
 G=["x = 7.4 (1 d.p.)","x = 350 (nearest 10)","x = 8 cm (nearest cm)","x = 2.36 (2 d.p.)","x = 4000 (1 s.f.)","x = 0.6 (1 d.p.)","x = 72 kg (nearest kg)","x = 3.8 (truncated to 1 d.p.)","x = 15 (truncated to an integer)","x = 6.20 (2 d.p.)","x = 250 (nearest 50)","x = 0.047 (2 s.f.)"],
 GA=["7.35 ≤ x < 7.45","345 ≤ x < 355","7.5 ≤ x < 8.5","2.355 ≤ x < 2.365","3500 ≤ x < 4500","0.55 ≤ x < 0.65","71.5 ≤ x < 72.5","3.8 ≤ x < 3.9","15 ≤ x < 16","6.195 ≤ x < 6.205","225 ≤ x < 275","0.0465 ≤ x < 0.0475"],
 R=["a = 6 and b = 4 (nearest whole). Find the upper bound of a + b.","For Q13, find the lower bound of a − b.","A rectangle is 12 cm by 8 cm (nearest cm). Find the upper bound of its area.","For Q15, find the upper bound of the perimeter.",
    "100 m (nearest m) is run in 12.4 s (1 d.p.). Find the upper bound of the speed.","For Q17, find the lower bound of the speed.","a = 9.6 and b = 3.2 (1 d.p.). Find the upper bound of a ÷ b.","A square has side 5.0 cm (1 d.p.). Find the lower bound of its area.",
    "Mass 450 g (nearest 10 g), volume 60 cm³ (nearest cm³). Find the upper bound of the density.","x = 2.7, truncated to 1 d.p. Write the error interval for 2x.","An equilateral triangle has sides of 9 cm (nearest cm). Write the error interval for its perimeter.","a = 5.2 (1 d.p.). Find the lower bound of a²."],
 RA=["11","1","106.25 cm²","42 cm","8.14 m/s","7.99 m/s","3.06","24.5025 cm²","7.65 g/cm³","5.4 ≤ 2x < 5.6","25.5 ≤ P < 28.5","26.5225"],
 K=["A lift carries 600 kg (nearest 10 kg). Crates weigh 48 kg (nearest kg). What is the most crates it can definitely carry?","a = 3.67 (2 d.p.), b = 1.2 (1 d.p.). Work out a ÷ b to a suitable accuracy. Explain.",
    "A right-angled triangle has shorter sides of 6 cm and 8 cm (nearest cm). Find the upper bound of the hypotenuse.","Hypotenuse 10 cm (nearest cm), angle 30° (nearest degree). Find the lower bound of the opposite side.",
    "a = 8.6, b = 2.3, c = 1.5 (all 1 d.p.). Find the upper bound of "+Fr("a − b","c")+".","240 km (nearest 10 km) takes 3 hours (nearest 15 minutes). Find the upper bound of the average speed.",
    "A circle's area is 50 cm² (nearest cm²). Find the lower bound of its radius.","A field is 120 m by 80 m (nearest 5 m). Fencing costs £12 per metre. Find the maximum possible cost.",
    "A cube's volume is 64 cm³ (nearest cm³). Find the upper bound of its side.","A lift's limit is 2250 kg (nearest 10 kg). Explain why 30 people of 75 kg (nearest kg) might not be safe."],
 KA=["12 (595 ÷ 48.5 = 12.3)","UB 3.20, LB 2.93: both round to 3 (1 s.f.)","10.70 cm","4.68 cm","4.41","85.2 km/h","3.97 cm","£4920 (perimeter 410 m)","4.01 cm","They could weigh up to 2265 kg, more than the lower bound 2245 kg"])
BCHK=[(6.5+4.5,11),(5.5-4.5,1),(12.5*8.5,106.25),(2*(12.5+8.5),42),(100.5/12.35,8.14),(99.5/12.45,7.99),(9.65/3.15,3.06),(4.95**2,24.5025),(455/59.5,7.65),(5.15**2,26.5225),
 (595/48.5,12.27),(3.675/1.15,3.20),(3.665/1.25,2.93),(math.hypot(6.5,8.5),10.70),(9.5*math.sin(math.radians(29.5)),4.68),((8.65-2.25)/1.45,4.41),(245/2.875,85.2),(math.sqrt(49.5/math.pi),3.97),(2*(122.5+82.5)*12,4920),(64.5**(1/3),4.01),(30*75.5,2265)]
# ---------- surds
S["h-surds"]=dict(title="Surds",cols=(4,4,3),fs=14.5,acols=(4,4,3),codes=("U338 U633","U872 U499","U707 U281"),
 ins=("Simplify. No calculator.","Add, subtract and expand brackets. Simplify fully.","Rationalise the denominator, and problem solving."),
 G=[sq(12),sq(45),sq(72),sq(200),sq(3)+" × "+sq(12),sq(5)+" × "+sq(5),sq(2)+" × "+sq(7),sq(48)+" ÷ "+sq(3),"2"+sq(3)+" × 4"+sq(5),sq(98),Fr(sq(27),sq(3)),"("+sq(6)+")²"],
 GA=["2"+sq(3),"3"+sq(5),"6"+sq(2),"10"+sq(2),"6","5",sq(14),"4","8"+sq(15),"7"+sq(2),"3","6"],
 R=[sq(18)+" + "+sq(8),sq(75)+" − "+sq(12),"2"+sq(20)+" + "+sq(45),sq(3)+"(2 + "+sq(3)+")","(3 + "+sq(2)+")(1 + "+sq(2)+")","("+sq(5)+" − 2)("+sq(5)+" + 2)",
    "(2 + "+sq(7)+")²","(4 − "+sq(3)+")²",sq(8)+" × "+sq(6),sq(500)+" − 2"+sq(45),"(1 + "+sq(6)+")(2 − "+sq(6)+")","Find the area of a (3 + "+sq(5)+") by (3 − "+sq(5)+") rectangle."],
 RA=["5"+sq(2),"3"+sq(3),"7"+sq(5),"2"+sq(3)+" + 3","5 + 4"+sq(2),"1","11 + 4"+sq(7),"19 − 8"+sq(3),"4"+sq(3),"4"+sq(5),"−4 + "+sq(6),"4"],
 K=[Fr(6,sq(3)),Fr(10,sq(5)),Fr(7,sq(7)),Fr(3,"2"+sq(6)),Fr(1,"3 + "+sq(2)),Fr(4,sq(5)+" − 1"),Fr("2 + "+sq(3),"2 − "+sq(3)),sq(12)+" + "+Fr(18,sq(27)),
    "A right-angled triangle has shorter sides "+sq(3)+" and "+sq(6)+". Find the hypotenuse.","A square has area 72 cm². Find its side in surd form.","x"+sq(2)+" = "+sq(50)+" + "+sq(8)+". Find x.",Fr(sq(5)+" + "+sq(2),sq(5)+" − "+sq(2))],
 KA=["2"+sq(3),"2"+sq(5),sq(7),Fr(sq(6),4),Fr("3 − "+sq(2),7),sq(5)+" + 1","7 + 4"+sq(3),"4"+sq(3),"3","6"+sq(2)+" cm","7",Fr("7 + 2"+sq(10),3)])
SCHK=[("sqrt(12)","2*sqrt(3)"),("sqrt(45)","3*sqrt(5)"),("sqrt(72)","6*sqrt(2)"),("sqrt(200)","10*sqrt(2)"),("sqrt(3)*sqrt(12)","6"),("sqrt(2)*sqrt(7)","sqrt(14)"),("sqrt(48)/sqrt(3)","4"),("2*sqrt(3)*4*sqrt(5)","8*sqrt(15)"),("sqrt(98)","7*sqrt(2)"),("sqrt(27)/sqrt(3)","3"),
 ("sqrt(18)+sqrt(8)","5*sqrt(2)"),("sqrt(75)-sqrt(12)","3*sqrt(3)"),("2*sqrt(20)+sqrt(45)","7*sqrt(5)"),("sqrt(3)*(2+sqrt(3))","2*sqrt(3)+3"),("(3+sqrt(2))*(1+sqrt(2))","5+4*sqrt(2)"),("(sqrt(5)-2)*(sqrt(5)+2)","1"),("(2+sqrt(7))**2","11+4*sqrt(7)"),("(4-sqrt(3))**2","19-8*sqrt(3)"),("sqrt(8)*sqrt(6)","4*sqrt(3)"),("sqrt(500)-2*sqrt(45)","4*sqrt(5)"),("(1+sqrt(6))*(2-sqrt(6))","-4+sqrt(6)"),("(3+sqrt(5))*(3-sqrt(5))","4"),
 ("6/sqrt(3)","2*sqrt(3)"),("10/sqrt(5)","2*sqrt(5)"),("7/sqrt(7)","sqrt(7)"),("3/(2*sqrt(6))","sqrt(6)/4"),("1/(3+sqrt(2))","(3-sqrt(2))/7"),("4/(sqrt(5)-1)","sqrt(5)+1"),("(2+sqrt(3))/(2-sqrt(3))","7+4*sqrt(3)"),("sqrt(12)+18/sqrt(27)","4*sqrt(3)"),("sqrt(3+6)","3"),("sqrt(72)","6*sqrt(2)"),("(sqrt(50)+sqrt(8))/sqrt(2)","7"),("(sqrt(5)+sqrt(2))/(sqrt(5)-sqrt(2))","(7+2*sqrt(10))/3")]
# ===== revision: easiest first, representation, prerequisites
_f=S["h-factorise"]; order=[0,1,4,5,6,7,8,9,10,11,3,2]
_f["G"]=[_f["G"][i] for i in order]; _f["GA"]=[_f["GA"][i] for i in order]
_s=S["h-solvequad"]; _s["ins"]=("Solve by factorising. Prerequisite: factorising quadratics.",)+_s["ins"][1:]
_b=S["h-bounds"]
i=_b["R"].index("x = 2.7, truncated to 1 d.p. Write the error interval for 2x."); _b["R"][i]="x = 4.6 (1 d.p.). Write the error interval for 3x."; _b["RA"][i]="13.65 ≤ 3x < 13.95"
_b["ins"]=_b["ins"][:2]+("Problem solving. Some questions need Pythagoras, trigonometry or the area of a circle.",)
