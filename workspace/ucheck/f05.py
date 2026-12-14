from qh import *
META = {"tier": "Foundation", "num": 5, "name": "Squares, cubes & roots", "calc": False}
L = [4, 8, 15, 25, 27, 36, 49, 64]
assert [n for n in L if int(n**.5)**2 == n] == [4, 25, 36, 49, 64] and [n for n in L if round(n**(1/3))**3 == n] == [8, 27, 64]
assert 7**2 == 49 and 9**2 == 81 and 2**3 == 8 and 5**2+2**3 == 33 and 5**3 == 125 and 10**3 == 1000
assert 7**2 < 50 < 8**2 and 50-49 < 64-50 and round(20**.5) == 4 and 4**2*3 == 48
assert (36+64)**.5 == 10 and (-4)**3 == -64 and round(0.3**2, 2) == 0.09
assert 12**2 == 144 and 4*12 == 48 and 3**3 == 27 and 4**3 == 64
assert 36+64 == 100 and 27-8 == 19 and 3**2*2**3 - 12 == 60 and (2+3)**2 - (2**2+3**2) == 12
assert sorted([49**.5, 2**3, 3**2, 121**.5]) == [7, 8, 9, 11] and 1.5**2 == 2.25
assert 150/6 == 25 and 5**3 == 125 and 10**3 == 1000
Q = [
 Q("Good", [1,1,1], stem("Work out"), part("a", "7²", 1, sp=0), part("b", rt(81), 1, sp=0), part("c", "2³", 1, sp=0)),
 Q("Good", [1,1,1], stem("Here is a list of numbers."), '<p style="margin-left:28px;font-size:16px">4 &nbsp;&nbsp; 8 &nbsp;&nbsp; 15 &nbsp;&nbsp; 25 &nbsp;&nbsp; 27 &nbsp;&nbsp; 36 &nbsp;&nbsp; 49 &nbsp;&nbsp; 64</p>',
   part("a", "Write down all the square numbers in the list.", 1, sp=0), part("b", "Write down all the cube numbers in the list.", 1, sp=0), part("c", "Write down the number in the list that is neither a square number nor a cube number.", 1, sp=0)),
 Q("Good", [1,1,1], stem("Work out"), part("a", "5² + 2³", 1, sp=0), part("b", "∛125", 1, sp=0), part("c", "10³", 1, sp=0)),
 Q("Great", [2,1,1], part("a", rt(50) + " lies between two consecutive whole numbers. Write down the two whole numbers, and say which one " + rt(50) + " is closer to.", 2, ans="Between ______ and ______ , closer to"),
   part("b", "Work out 4² × 3", 1, sp=0), part("c", "Write " + rt(20) + " to the nearest whole number.", 1, sp=0)),
 Q("Great", [2,1,1], stem("Work out"), part("a", rt("36 + 64"), 2), part("b", "(−4)³", 1, sp=0), part("c", "0.3²", 1, sp=0)),
 Q("Great", [1,1,1,1], part("a", "A square has an area of 144 cm². Work out the length of one side.", 1, ans="Answer ________ cm", sp=0), part("b", "Work out the perimeter of the square.", 1, ans="Answer ________ cm", sp=0),
   part("c", "A cube has a volume of 27 cm³. Work out the length of one edge.", 1, ans="Answer ________ cm", sp=0), part("d", "Another cube has edges of 4 cm. Work out its volume.", 1, ans="Answer ________ cm³", sp=0)),
 Q("Killer", [2,2,1], part("a", "Write down two square numbers that add up to 100", 2, ans="Answer ______ and"), part("b", "Write down two cube numbers that have a difference of 19", 2, ans="Answer ______ and"),
   part("c", "Write down the smallest square number bigger than 25 that is a multiple of 5", 1, sp=0)),
 Q("Killer", [3,2], stem("Work out"), part("a", "3² × 2³ − " + rt(144), 3, sp=2), part("b", "(2 + 3)² − (2² + 3²)", 2)),
 Q("Killer", [2,2], part("a", "Write these in order of size. Start with the smallest.<br>3² &nbsp;&nbsp;&nbsp; " + rt(121) + " &nbsp;&nbsp;&nbsp; 2³ &nbsp;&nbsp;&nbsp; " + rt(49), 2), part("b", "Work out 1.5²", 2)),
 Q("Killer", [4,1], stem("A cube has a total surface area of 150 cm²."), part("a", "Work out the volume of the cube.", 4, ans="Answer ________ cm³", sp=3),
   part("b", "Is 1000 a square number, a cube number or neither? Give a reason.", 1, ans="", lines=1)),
]
MS = [
 (1,"(a)","49","1",""), (1,"(b)","9","1",""), (1,"(c)","8","1",""),
 (2,"(a)","4, 25, 36, 49, 64","1",""), (2,"(b)","8, 27, 64","1",""), (2,"(c)","15","1",""),
 (3,"(a)","33","1",""), (3,"(b)","5","1",""), (3,"(c)","1000","1",""),
 (4,"(a)","7 and 8, closer to 7","2","B1 7 and 8. B1 7, with 49 and 64 seen or implied."), (4,"(b)","48","1",""), (4,"(c)","4","1",""),
 (5,"(a)","10","2","M1 √100. A1 cao."), (5,"(b)","−64","1",""), (5,"(c)","0.09","1",""),
 (6,"(a)","12 cm","1",""), (6,"(b)","48 cm","1",""), (6,"(c)","3 cm","1",""), (6,"(d)","64 cm³","1",""),
 (7,"(a)","36 and 64","2","B1 one square number from a correct attempt."), (7,"(b)","27 and 8","2","B1 one cube number from a correct attempt."), (7,"(c)","100","1",""),
 (8,"(a)","60","3","M1 9 × 8 = 72. M1 √144 = 12. A1 cao."), (8,"(b)","12","2","M1 25 and 13. A1 cao."),
 (9,"(a)","√49, 2³, 3², √121","2","M1 7, 8, 9, 11 seen. A1 cao in original form."), (9,"(b)","2.25","2","M1 1.5 × 1.5 with a correct method. A1 cao."),
 (10,"(a)","125 cm³","4","M1 150 ÷ 6 = 25. M1 √25 = 5. M1 5³. A1 cao."), (10,"(b)","Cube number: 10 × 10 × 10 = 1000","1","Accept 'not a square number' with √1000 not a whole number."),
]
check(Q, MS)
