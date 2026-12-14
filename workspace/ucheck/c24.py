from qh import *
from sympy import symbols, expand, factor
META = {"tier": "Higher", "num": 24, "name": "Algebraic proof", "calc": False}
n, a, b, x = symbols("n a b x")
assert expand(n + n+1 + n+2) == 3*n+3 and expand(2*(x+5)+3*(x-1)) == 5*x+7 and expand((x+4)*(x-2)-x*(x+2)) == -8
assert expand(2*n+1+2*n+3) == 4*n+4 and expand((n+3)**2-(n-3)**2) == 12*n
assert expand((2*a+1)*(2*b+1)) == 4*a*b+2*a+2*b+1 and expand(2*a*(2*b+1)) == 4*a*b+2*a
assert expand((2*n+2)**2-(2*n)**2) == 8*n+4 and expand((x-3)**2+1) == x**2-6*x+10
assert expand(n**2+(n+1)**2) == 2*n**2+2*n+1 and expand(n+n+1+n+2+n+3) == 4*n+6
L = lambda k: '<div class="lines">' + "<div></div>"*k + "</div>"
Q = [
 Q("Good", [3], whole("Prove that the sum of any three consecutive integers is a multiple of 3", 3, ans="", lines=4)),
 Q("Good", [1,2], stem("Show that"), part("a", "2(x + 5) + 3(x − 1) ≡ 5x + 7", 1, ans="", lines=2), part("b", "(x + 4)(x − 2) − x(x + 2) ≡ −8", 2, ans="", lines=3)),
 Q("Good", [1,1,1], stem("Give a counter-example to show that each statement is false."), part("a", "The square of a number is always greater than the number.", 1, ans="", lines=1),
   part("b", "2n + 1 is always a prime number when n is a positive integer.", 1, ans="", lines=1), part("c", "All prime numbers are odd.", 1, ans="", lines=1)),
 Q("Great", [3], whole("Prove that the sum of any two consecutive odd numbers is a multiple of 4", 3, ans="", lines=4)),
 Q("Great", [3], whole("Prove that (n + 3)² − (n − 3)² is a multiple of 12 for all integer values of n.", 3, ans="", lines=4)),
 Q("Great", [3,2], part("a", "Prove that the product of any two odd numbers is odd.", 3, ans="", lines=4), part("b", "Prove that the product of an odd number and an even number is even.", 2, ans="", lines=3)),
 Q("Killer", [4], whole("Prove that the difference between the squares of two consecutive even numbers is a multiple of 4", 4, ans="", lines=5)),
 Q("Killer", [4,2], part("a", "Prove that x² − 6x + 10 &gt; 0 for all values of x.", 4, ans="", lines=4), part("b", "Write down the minimum value of x² − 6x + 10 and the value of x where it occurs.", 2, ans="Minimum ________ &nbsp; when x =", sp=1)),
 Q("Killer", [4], whole("Prove that the sum of the squares of any two consecutive integers is always odd.", 4, ans="", lines=5)),
 Q("Killer", [4,2], part("a", "Prove that the mean of any four consecutive integers is never an integer.", 4, ans="", lines=4), part("b", "Prove that the sum of any four consecutive integers is always even.", 2, ans="", lines=3)),
]
MS = [
 (1,"","n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1), which is a multiple of 3","3","B1 three consecutive integers in algebra. M1 sum 3n + 3. A1 factorised with a conclusion."),
 (2,"(a)","2x + 10 + 3x − 3 = 5x + 7","1",""), (2,"(b)","x² + 2x − 8 − x² − 2x = −8","2","M1 both expansions. A1 fully shown."),
 (3,"(a)","eg 0.5 (0.25 &lt; 0.5), or 1, or 0","1",""), (3,"(b)","eg n = 4 gives 9, which is not prime","1",""), (3,"(c)","2","1",""),
 (4,"","(2n + 1) + (2n + 3) = 4n + 4 = 4(n + 1)","3","B1 consecutive odd numbers in algebra. M1 4n + 4. A1 4(n + 1) with a conclusion."),
 (5,"","n² + 6n + 9 − (n² − 6n + 9) = 12n, which is a multiple of 12","3","M1 one correct expansion. M1 both correct, with the bracket handled. A1 12n with a conclusion."),
 (6,"(a)","(2a + 1)(2b + 1) = 4ab + 2a + 2b + 1 = 2(2ab + a + b) + 1, which is odd","3","B1 two different odd numbers in algebra. M1 expansion. A1 written as 2(…) + 1 with a conclusion. Using 2n + 1 for both: max B0 M1 A0."),
 (6,"(b)","2a(2b + 1) = 2(2ab + a), which is even","2","M1 expansion. A1 written as 2(…) with a conclusion."),
 (7,"","(2n + 2)² − (2n)² = 4n² + 8n + 4 − 4n² = 8n + 4 = 4(2n + 1)","4","B1 consecutive even numbers in algebra. M1 expansion. A1 8n + 4. A1 4(2n + 1) with a conclusion."),
 (8,"(a)","(x − 3)² + 1. Since (x − 3)² ≥ 0, the expression is ≥ 1, so it is always &gt; 0","4","M1 (x − 3)². A1 (x − 3)² + 1. M1 states that a square is ≥ 0. A1 full conclusion."),
 (8,"(b)","Minimum 1 when x = 3","2","B1 B1."),
 (9,"","n² + (n + 1)² = 2n² + 2n + 1 = 2(n² + n) + 1, which is odd","4","B1 consecutive integers in algebra. M1 expansion. A1 2n² + 2n + 1. A1 2(…) + 1 with a conclusion."),
 (10,"(a)","Sum = 4n + 6. Mean = (4n + 6)/4 = n + 1.5, which is never an integer","4","B1 four consecutive integers. M1 sum 4n + 6. M1 dividing by 4. A1 n + 1.5 with a conclusion."),
 (10,"(b)","4n + 6 = 2(2n + 3), which is even","2","M1 4n + 6. A1 2(2n + 3) with a conclusion."),
]
check(Q, MS)
