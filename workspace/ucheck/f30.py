from qh import *
META = {"tier": "Foundation", "num": 30, "name": "Sequences", "calc": False}
assert [5+4*k for k in range(6)][4:] == [21, 25] and 24*2 == 48
assert [3*n+2 for n in (1,2,3)] == [5, 8, 11] and 3*10+2 == 32 and (50-2)/3 == 16
assert [3*n+1 for n in (1,2,3,5,10)] == [4, 7, 10, 16, 31]
assert [4*n+3 for n in (1,2,3,4)] == [7, 11, 15, 19] and (63-3)/4 == 15
assert [23-3*n for n in (1,2,3,4)] == [20, 17, 14, 11] and min(n for n in range(1, 20) if 23-3*n < 0) == 8 and 23-3*8 == -1 and 23-90 == -67
assert 8+13 == 21 and 12+19 == 31 and 54*3 == 162 and 16/2 == 8
assert (100-1)/3 == 33 and (100+2)/5 != int((100+2)/5) and min(n for n in range(1, 50) if 3*n+1 > 100) == 34 and 3*34+1 == 103
assert (61-1)/3 == 20 and (100-1)/3 == 33
assert 4*7+1 == 50-3*7 == 29
assert [n*n-4 for n in (1,2,3)] == [-3, 0, 5] and 10**2-4 == 96
Q = [
 Q("Good", [1,1,1,1], part("a", "Write down the next two terms of 5, 9, 13, 17, …", 1, sp=0), part("b", "Write down the rule for continuing this sequence.", 1, sp=0),
   part("c", "Write down the next term of 3, 6, 12, 24, …", 1, sp=0), part("d", "What is the name of the sequence 1, 4, 9, 16, …?", 1, sp=0)),
 Q("Good", [2,1,1], stem("The nth term of a sequence is 3n + 2"), part("a", "Work out the first three terms.", 2), part("b", "Work out the 10th term.", 1, sp=0), part("c", "Which term is equal to 50?", 1, sp=0)),
 Q("Good", [2,1], stem("Pattern 1 uses 4 matchsticks. Pattern 2 uses 7 matchsticks. Pattern 3 uses 10 matchsticks. The patterns continue in the same way."),
   part("a", "How many matchsticks does pattern 5 use?", 2), part("b", "How many matchsticks does pattern 10 use?", 1, sp=0)),
 Q("Great", [2,2], stem("Here are the first four terms of a sequence: &nbsp; 7, 11, 15, 19, …"), part("a", "Work out an expression for the nth term.", 2), part("b", "Is 63 a term of the sequence? Show how you decide.", 2, ans="")),
 Q("Great", [2,1,1], stem("Here are the first four terms of a sequence: &nbsp; 20, 17, 14, 11, …"), part("a", "Work out an expression for the nth term.", 2), part("b", "Write down the first negative term.", 1, sp=0),
   part("c", "Work out the 30th term.", 1, sp=0)),
 Q("Great", [1,1,1,1], stem("Write down the next term of each sequence."), part("a", "1, 1, 2, 3, 5, 8, 13, …", 1, sp=0), part("b", "2, 5, 7, 12, 19, …", 1, sp=0), part("c", "2, 6, 18, 54, …", 1, sp=0), part("d", "64, 32, 16, …", 1, sp=0)),
 Q("Killer", [2,2,1], part("a", "Is 100 a term of the sequence with nth term 3n + 1? Show how you decide.", 2, ans=""), part("b", "Is 100 a term of the sequence with nth term 5n − 2? Show how you decide.", 2, ans=""),
   part("c", "Work out the first term of 3n + 1 that is greater than 100", 1, sp=0)),
 Q("Killer", [2,1,1], stem("Pattern 1 uses 4 matchsticks, pattern 2 uses 7 and pattern 3 uses 10, as in question 3."), part("a", "Work out an expression for the number of matchsticks in pattern n.", 2), part("b", "Which pattern uses 61 matchsticks?", 1, sp=0),
   part("c", "Could a pattern use exactly 100 matchsticks? Give a reason.", 1, ans="", lines=1)),
 Q("Killer", [4], stem("Sequence A has nth term 4n + 1. Sequence B has nth term 50 − 3n."), whole("For one value of n, the two sequences have the same term. Work out this term.", 4, sp=3)),
 Q("Killer", [2,2], stem("The nth term of a sequence is n² − 4"), part("a", "Work out the first three terms.", 2), part("b", "Which term of the sequence is 96?", 2)),
]
MS = [
 (1,"(a)","21, 25","1",""), (1,"(b)","Add 4","1",""), (1,"(c)","48","1",""), (1,"(d)","Square numbers","1",""),
 (2,"(a)","5, 8, 11","2","B1 two correct."), (2,"(b)","32","1",""), (2,"(c)","16th","1",""),
 (3,"(a)","16","2","M1 adding 3 each time. A1 cao."), (3,"(b)","31","1",""),
 (4,"(a)","4n + 3","2","B1 4n. B1 + 3."), (4,"(b)","Yes: 4n + 3 = 63 gives n = 15, a whole number","2","M1 4n + 3 = 63, or continuing the sequence. A1 yes with n = 15."),
 (5,"(a)","23 − 3n","2","B1 −3n. B1 23."), (5,"(b)","−1","1",""), (5,"(c)","−67","1",""),
 (6,"(a)","21","1",""), (6,"(b)","31","1",""), (6,"(c)","162","1",""), (6,"(d)","8","1",""),
 (7,"(a)","Yes: n = 33","2","M1 3n + 1 = 100. A1 yes with n = 33."), (7,"(b)","No: 5n = 102 gives n = 20.4, not a whole number","2","M1 5n − 2 = 100. A1 no with a reason."), (7,"(c)","103","1",""),
 (8,"(a)","3n + 1","2","B1 3n. B1 + 1."), (8,"(b)","Pattern 20","1",""), (8,"(c)","Yes: pattern 33 uses 3 × 33 + 1 = 100","1",""),
 (9,"","29","4","M1 4n + 1 = 50 − 3n. M1 7n = 49. A1 n = 7. A1 29."),
 (10,"(a)","−3, 0, 5","2","B1 two correct."), (10,"(b)","10th","2","M1 n² = 100. A1 cao."),
]
check(Q, MS)
