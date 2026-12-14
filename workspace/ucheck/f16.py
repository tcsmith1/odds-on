from qh import *
from sympy import symbols, solve
META = {"tier": "Foundation", "num": 16, "name": "Forming expressions & equations", "calc": False}
x, n, b = symbols("x n b")
assert solve(3*n+4-19) == [5] and solve(2*n-7-13) == [10]
assert solve(2*(2*x+1)+2*x-32) == [5] and solve(2*symbols("a")+3*4-36) == [12]
assert solve(x+40+2*x+20-180) == [40] and 2*40+20 == 100
assert solve(b+2*b+3-36) == [11] and 2*11+3 == 25
assert solve(2*(2*x+3)+x+4-30) == [4] and max(2*4+3, 4+4) == 11
assert abs(solve(3+1.2*symbols("m")-15)[0] - 10) < 1e-9
assert solve(n+n+1-47) == [23] and solve(n+n+2+n+4-78) == [24]
Q = [
 Q("Good", [1,1,1], stem("Write an expression for"), part("a", "n add 5", 1, sp=0), part("b", "3 times y", 1, sp=0), part("c", "x shared equally between 4", 1, sp=0)),
 Q("Good", [1,1,1], part("a", "Pens cost p pence each. Write an expression for the cost of 6 pens.", 1, sp=0), part("b", "Ali is a years old. Write an expression for his age in 5 years' time.", 1, sp=0),
   part("c", "A book costs £b. A pen costs £0.80 less than the book. Write an expression for the cost of the pen.", 1, ans="Answer £", sp=0)),
 Q("Good", [1,1,2], stem("I think of a number, n. I multiply it by 3 and then add 4. My answer is 19"), part("a", "Write an equation in n.", 1, sp=0), part("b", "Solve your equation.", 1, ans="n =", sp=0),
   part("c", "Kim thinks of a number, multiplies it by 2 and then subtracts 7. Her answer is 13. What number did she think of?", 2)),
 Q("Great", [2,2], stem("A rectangle has length (2x + 1) cm and width x cm."), part("a", "Write an expression for the perimeter. Simplify your answer.", 2), part("b", "The perimeter is 32 cm. Work out the value of x.", 2, ans="x =")),
 Q("Great", [1,2,1], stem("An adult ticket costs £a. A child ticket costs £c."), part("a", "Write an expression for the cost of 2 adult tickets and 3 child tickets.", 1, sp=0),
   part("b", "2 adult tickets and 3 child tickets cost £36 in total. A child ticket costs £4. Work out the value of a.", 2, ans="a ="),
   part("c", "Write a formula for T, the total cost in pounds of n adult tickets at £12 each.", 1, sp=0)),
 Q("Great", [3,1], stem("Two angles on a straight line are (x + 40)° and (2x + 20)°."), part("a", "Form an equation and solve it to find x.", 3, ans="x =", sp=2), part("b", "Work out the size of the larger angle.", 1, ans="Answer ________ °", sp=0)),
 Q("Killer", [4], stem("Ben has b sweets. Cara has 3 more than twice as many sweets as Ben. Together they have 36 sweets."), whole("How many sweets does Cara have?", 4, sp=3)),
 Q("Killer", [4], stem("An isosceles triangle has sides of length (2x + 3) cm, (2x + 3) cm and (x + 4) cm. Its perimeter is 30 cm."), whole("Work out the length of the longest side.", 4, ans="Answer ________ cm", sp=3)),
 Q("Killer", [2,2], stem("A taxi charges £3 plus £1.20 for each mile."), part("a", "Write a formula for the cost, £C, of a journey of m miles.", 2), part("b", "A journey costs £15. How many miles long was it?", 2, ans="Answer ________ miles")),
 Q("Killer", [3,3], part("a", "The sum of two consecutive whole numbers is 47. Form and solve an equation to find the two numbers.", 3, ans="Answer ______ and", sp=2),
   part("b", "The sum of three consecutive even numbers is 78. Form and solve an equation to find the three numbers.", 3, ans="Answer ______ , ______ and", sp=2)),
]
MS = [
 (1,"(a)","n + 5","1",""), (1,"(b)","3y","1",""), (1,"(c)",fr("x", 4),"1",""),
 (2,"(a)","6p","1",""), (2,"(b)","a + 5","1",""), (2,"(c)","b − 0.80","1",""),
 (3,"(a)","3n + 4 = 19","1",""), (3,"(b)","5","1",""), (3,"(c)","10","2","M1 2n − 7 = 13 or inverse operations. A1 cao."),
 (4,"(a)","6x + 2","2","M1 2(2x + 1) + 2x. A1 cao."), (4,"(b)","5","2","M1 6x + 2 = 32. A1 cao."),
 (5,"(a)","2a + 3c","1",""), (5,"(b)","12","2","M1 2a + 12 = 36. A1 cao."), (5,"(c)","T = 12n","1",""),
 (6,"(a)","40","3","M1 x + 40 + 2x + 20 = 180. M1 3x = 120. A1 cao."), (6,"(b)","100°","1",""),
 (7,"","25","4","M1 Cara = 2b + 3. M1 3b + 3 = 36. A1 b = 11. A1 25."),
 (8,"","11 cm","4","M1 2(2x + 3) + x + 4 = 30. M1 5x + 10 = 30. A1 x = 4. A1 11 (sides 11, 11, 8)."),
 (9,"(a)","C = 3 + 1.2m","2","B1 3 + 1.2m or 1.2m + 3 seen. B1 C = …"), (9,"(b)","10","2","M1 1.2m = 12. A1 cao."),
 (10,"(a)","23 and 24","3","M1 n + n + 1 = 47. M1 2n = 46. A1 both."), (10,"(b)","24, 26, 28","3","M1 n + n + 2 + n + 4 = 78. M1 3n = 72. A1 all three."),
]
check(Q, MS)
