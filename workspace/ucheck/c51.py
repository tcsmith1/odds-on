from qh import *
from sympy import Matrix, Rational as R, symbols
META = {"tier": "Higher", "part": "Part 2", "num": 51, "name": "Vectors", "calc": False}
a_, b_ = Matrix([3, -2]), Matrix([-1, 4])
assert a_ + b_ == Matrix([2, 2]) and 2*a_ - b_ == Matrix([7, -8]) and 3*b_ == Matrix([-3, 12]) and a_ - b_ == Matrix([4, -6])
assert Matrix([4, -1]) - Matrix([1, 2]) == Matrix([3, -3]) and Matrix([1, 2]) + Matrix([2, 5]) == Matrix([3, 7])
assert Matrix([6, -4]) == 2*Matrix([3, -2]) and R(6, 3)*2 == 4 and R(-6, -2)*3 == 9
p, q = Matrix([2, 5]), Matrix([-1, 3]); assert q - 2*p == Matrix([-5, -7]) and (q + p)/3 == Matrix([R(1, 3), R(8, 3)])
a, b, c = symbols("a b c")
OP = a + R(1, 3)*(b - a); assert (OP - (R(2, 3)*a + R(1, 3)*b)).expand() == 0
assert (2*a + b - 6*a).expand() == b - 4*a
MN = R(1, 2)*b - R(1, 2)*a; assert (MN - R(1, 2)*(b - a)).expand() == 0
OM = a + R(1, 2)*c; OPv = R(2, 3)*OM; assert (OPv - (a + R(1, 3)*(c - a))).expand() == 0
A, B, C = bv("a"), bv("b"), bv("c")
Q = [
 Q("Good", [1,2,1,1], stem(A + " = " + cv("3", "−2") + " &nbsp;&nbsp; and &nbsp;&nbsp; " + B + " = " + cv("−1", "4"), "Write each as a column vector."),
   part("a", A + " + " + B, 1, sp=0), part("b", "2" + A + " − " + B, 2), part("c", "3" + B, 1, sp=0), part("d", A + " − " + B, 1, sp=0)),
 Q("Good", [1,1,1], stem("A is the point (1, 2) and B is the point (4, −1)."), part("a", "Write " + vec("AB") + " as a column vector.", 1, sp=0),
   part("b", "Write " + vec("BA") + " as a column vector.", 1, sp=0), part("c", vec("AC") + " = " + cv("2", "5") + ". Work out the coordinates of C.", 1, ans="( ______ , ______ )", sp=0)),
 Q("Good", [1,1,1], part("a", "Is " + cv("6", "−4") + " parallel to " + cv("3", "−2") + "? Give a reason.", 1, ans="", lines=1),
   part("b", cv("k", "6") + " is parallel to " + cv("2", "3") + ". Work out k.", 1, ans="k =", sp=0), part("c", cv("m", "−6") + " is parallel to " + cv("3", "−2") + ". Work out m.", 1, ans="m =", sp=0)),
 Q("Great", [1,1,2], stem("OAB is a triangle. " + vec("OA") + " = " + A + " and " + vec("OB") + " = " + B + ". M is the midpoint of AB."), img("n51_tri", 160),
   stem("Write each vector in terms of " + A + " and " + B + "."), part("a", vec("AB"), 1, sp=0), part("b", vec("AM"), 1, sp=0), part("c", vec("OM") + ". Simplify your answer.", 2)),
 Q("Great", [1,1,1], stem("OABC is a parallelogram. " + vec("OA") + " = " + A + " and " + vec("OC") + " = " + C + "."), img("n51_par", 140),
   stem("Write each vector in terms of " + A + " and " + C + "."), part("a", vec("OB"), 1, sp=0), part("b", vec("AC"), 1, sp=0),
   part("c", "N is the midpoint of OB. Find " + vec("AN") + ".", 1, sp=0)),
 Q("Great", [2,1], stem("<b>p</b> = " + cv("2", "5") + " &nbsp;&nbsp; and &nbsp;&nbsp; <b>q</b> = " + cv("−1", "3")),
   part("a", "<b>x</b> + 2<b>p</b> = <b>q</b>. Work out <b>x</b> as a column vector.", 2), part("b", "3<b>y</b> − <b>p</b> = <b>q</b>. Work out <b>y</b> as a column vector.", 1, sp=0)),
 Q("Killer", [3,1], stem("OAB is a triangle. " + vec("OA") + " = " + A + " and " + vec("OB") + " = " + B + ".", "P is the point on AB such that AP : PB = 1 : 2"),
   part("a", "Find " + vec("OP") + " in terms of " + A + " and " + B + ". Simplify your answer.", 3), part("b", "Find " + vec("PB") + " in terms of " + A + " and " + B + ".", 1, sp=0)),
 Q("Killer", [2,2,1], stem("ABCD is a quadrilateral. " + vec("AB") + " = 2" + A + ", &nbsp; " + vec("BC") + " = " + B + " &nbsp; and &nbsp; " + vec("DC") + " = 6" + A + "."),
   part("a", "Show that AB is parallel to DC.", 2, ans="", lines=2), part("b", "Find " + vec("AD") + " in terms of " + A + " and " + B + ".", 2),
   part("c", "What type of quadrilateral is ABCD?", 1, sp=0)),
 Q("Killer", [4,1], stem("OAB is a triangle. " + vec("OA") + " = " + A + " and " + vec("OB") + " = " + B + ".", "M is the midpoint of OA and N is the midpoint of OB."), img("n51_mn", 160),
   part("a", "Prove that MN is parallel to AB.", 4, ans="", sp=3), part("b", "Write down the ratio MN : AB.", 1, sp=0)),
 Q("Killer", [1,1,3], stem("OABC is a parallelogram. " + vec("OA") + " = " + A + " and " + vec("OC") + " = " + C + ".", "M is the midpoint of AB. P is the point on OM such that OP : PM = 2 : 1"), img("n51_par2", 140),
   part("a", "Find " + vec("OM") + " in terms of " + A + " and " + C + ".", 1, sp=0), part("b", "Find " + vec("OP") + " in terms of " + A + " and " + C + ".", 1, sp=0),
   part("c", "Prove that P lies on the line AC.", 3, ans="", sp=3)),
]
MS = [
 (1,"(a)",cv("2","2"),"1",""), (1,"(b)",cv("7","−8"),"2","M1 " + cv("6","−4") + " seen. A1 cao."), (1,"(c)",cv("−3","12"),"1",""), (1,"(d)",cv("4","−6"),"1",""),
 (2,"(a)",cv("3","−3"),"1",""), (2,"(b)",cv("−3","3"),"1",""), (2,"(c)","(3, 7)","1",""),
 (3,"(a)","Yes: " + cv("6","−4") + " = 2 × " + cv("3","−2"),"1",""), (3,"(b)","4","1",""), (3,"(c)","9","1",""),
 (4,"(a)",B + " − " + A,"1",""), (4,"(b)","½(" + B + " − " + A + ")","1",""), (4,"(c)","½(" + A + " + " + B + ")","2","M1 " + A + " + ½(" + B + " − " + A + "). A1 oe."),
 (5,"(a)",A + " + " + C,"1",""), (5,"(b)",C + " − " + A,"1",""), (5,"(c)","½(" + C + " − " + A + ")","1","−" + A + " + ½(" + A + " + " + C + ")."),
 (6,"(a)",cv("−5","−7"),"2","M1 <b>q</b> − 2<b>p</b>. A1 cao."), (6,"(b)",cv(fr("1","3"), fr("8","3")),"1",""),
 (7,"(a)",fr("2","3") + A + " + " + fr("1","3") + B,"3","M1 " + vec("AB") + " = " + B + " − " + A + ". M1 " + A + " + ⅓(" + B + " − " + A + "). A1 oe."), (7,"(b)","⅔(" + B + " − " + A + ")","1",""),
 (8,"(a)",vec("DC") + " = 3" + vec("AB"),"2","M1 6" + A + " = 3 × 2" + A + ". A1 multiple, so parallel."),
 (8,"(b)",B + " − 4" + A,"2","M1 " + vec("AB") + " + " + vec("BC") + " + " + vec("CD") + " = 2" + A + " + " + B + " − 6" + A + ". A1 cao."), (8,"(c)","Trapezium","1",""),
 (9,"(a)","Proof","4","M1 " + vec("MN") + " = −½" + A + " + ½" + B + ". M1 " + vec("AB") + " = " + B + " − " + A + ". M1 " + vec("MN") + " = ½" + vec("AB") + ". A1 a multiple, so parallel."),
 (9,"(b)","1 : 2","1",""),
 (10,"(a)",A + " + ½" + C,"1",""), (10,"(b)","⅔" + A + " + ⅓" + C,"1",""),
 (10,"(c)","Proof","3","M1 " + vec("AC") + " = " + C + " − " + A + ". M1 " + vec("AP") + " = −⅓" + A + " + ⅓" + C + " = ⅓(" + C + " − " + A + "). A1 " + vec("AP") + " = ⅓" + vec("AC") + ", a multiple with point A in common, so P lies on AC."),
]
check(Q, MS)
