from qh import *
META = {"tier": "Foundation", "num": 3, "name": "Written methods", "calc": False}
assert 347+586 == 933 and 803-267 == 536 and 46*7 == 322 and 1000-457 == 543
assert 34*26 == 884 and 305*9 == 2745 and 672//8 == 84 and 672 % 8 == 0 and 945//7 == 135 and 945 % 7 == 0
assert 237*48 == 11376 and 1365 == 15*91 and 28*32 == 896 and -(-896//52) == 18
assert 375*24 == 9000 and 9000-2850 == 6150 and divmod(1000, 12) == (83, 4) and 12-4 == 8
assert [a for a in range(10) if (30+a)*7 % 10 == 6] == [8] and 38*7 == 266
assert 1728/32 == 54 and 1728/36 == 48
Q = [
 Q("Good", [1,1,1,1], stem("Work out"), part("a", "347 + 586", 1, sp=0), part("b", "803 − 267", 1, sp=0), part("c", "46 × 7", 1, sp=0), part("d", "1000 − 457", 1, sp=0)),
 Q("Good", [2,1], stem("Work out"), part("a", "34 × 26", 2), part("b", "305 × 9", 1, sp=0)),
 Q("Good", [2,2], stem("Work out"), part("a", "672 ÷ 8", 2), part("b", "945 ÷ 7", 2)),
 Q("Great", [3,1], part("a", "Work out 237 × 48", 3, sp=2), part("b", "Use your answer to part (a) to write down 2.37 × 4.8", 1, sp=0)),
 Q("Great", [3], whole("Work out 1365 ÷ 15", 3, sp=2)),
 Q("Great", [2,2], stem("A school has 28 classes. There are 32 students in each class."), part("a", "How many students are in the school?", 2),
   part("b", "All the students go on a trip. Each coach carries 52 students. How many coaches are needed?", 2)),
 Q("Killer", [3,2], stem("375 tickets for a concert are sold at £24 each. The concert costs £2850 to put on."), part("a", "How much money do the tickets make?", 3, ans="Answer £", sp=2), part("b", "Work out the profit.", 2, ans="Answer £")),
 Q("Killer", [3,1], stem("A farm packs 1000 eggs into boxes of 12."), part("a", "How many boxes can be filled, and how many eggs are left over?", 3, ans="Answer ______ boxes, ______ eggs left", sp=2),
   part("b", "How many more eggs are needed to fill one more box?", 1, sp=0)),
 Q("Killer", [3], stem("Here is a multiplication. The same digit goes in both boxes."), '<p style="margin-left:28px;font-size:18px">3 ☐ × 7 = 2 ☐ 6</p>', whole("Work out the missing digit.", 3, sp=2)),
 Q("Killer", [3,3], stem("A coach for a trip costs £1728. The cost is shared equally between the students who go."), part("a", "32 students go. How much does each student pay?", 3, ans="Answer £", sp=2),
   part("b", "4 more students then join the trip. How much less does each student now pay?", 3, ans="Answer £", sp=2)),
]
MS = [
 (1,"(a)","933","1",""), (1,"(b)","536","1",""), (1,"(c)","322","1",""), (1,"(d)","543","1",""),
 (2,"(a)","884","2","M1 a complete method (grid or column) with at most one error. A1 cao."), (2,"(b)","2745","1",""),
 (3,"(a)","84","2","M1 a complete method. A1 cao."), (3,"(b)","135","2","M1 a complete method. A1 cao."),
 (4,"(a)","11 376","3","M1 a complete method. M1 partial products 9480 and 1896 (or grid totals). A1 cao."), (4,"(b)","11.376","1","Ft their (a)."),
 (5,"","91","3","M1 a complete method, eg chunking or short division. M1 a correct partial step, eg 15 × 90 = 1350. A1 cao."),
 (6,"(a)","896","2","M1 28 × 32 complete method. A1 cao."), (6,"(b)","18","2","M1 896 ÷ 52 (17.2…). A1 18 (must round up)."),
 (7,"(a)","£9000","3","M1 a complete method for 375 × 24. A1 a correct partial product. A1 cao."), (7,"(b)","£6150","2","M1 9000 − 2850. A1 cao. Ft their (a)."),
 (8,"(a)","83 boxes, 4 eggs left","3","M1 1000 ÷ 12. A1 83. A1 4."), (8,"(b)","8","1","Ft 12 − their remainder."),
 (9,"","8 (38 × 7 = 266)","3","M1 7 × digit ends in 6, or trying a value. M1 checking 38 × 7. A1 8."),
 (10,"(a)","£54","3","M1 1728 ÷ 32. M1 a correct method. A1 cao."), (10,"(b)","£6","3","M1 1728 ÷ 36. A1 48. A1 6 ft their (a)."),
]
check(Q, MS)
