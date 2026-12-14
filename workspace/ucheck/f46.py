from qh import *
from fractions import Fraction as Fr
META = {"tier": "Foundation", "part": "Part 2", "num": 46, "name": "Frequency trees", "calc": False}
assert 80 - 50 == 30 and 50 - 35 == 15 and 30 - 12 == 18 and 15 + 18 == 33 and Fr(12, 80) == Fr(3, 20)
assert 40 - 22 == 18 and 22 - 9 == 13 and 18 - 10 == 8 and 9 + 10 == 19 and Fr(22, 40) == Fr(11, 20) and Fr(9, 40) and Fr(21, 40)
assert 80 - 50 == 30 and 50 - 30 == 20 and 30 - 6 == 24 and Fr(36, 80) == Fr(9, 20) and Fr(30, 36) == Fr(5, 6)
ad = 120*3//4; assert ad == 90 and ad*2//3 == 60 and 30 - 10 == 20 and Fr(30 + 20, 120) == Fr(5, 12)
assert 50 - 28 == 22 and 28 - 15 == 13 and 22 - 9 == 13 and Fr(24, 50) == Fr(12, 25)
b, g = 240*3//8, 240*5//8; assert (b, g) == (90, 150) and b*40//100 == 36 and g*30//100 == 45 and Fr(45, 81) == Fr(5, 9)
assert 80*3//4 == 60 and 60//5 == 12 and 20*3//4 == 15 and 12 + 15 == 27 and Fr(12, 27) == Fr(4, 9)
N = 80; assert Fr(3, 8)*N*Fr(2, 3) + Fr(5, 8)*N*Fr(1, 2) == 45
Q = [
 Q("Good", [2,1,1], stem("80 people visited a museum. Some were adults and some were children. Each person paid by card or by cash."), img("nf46_t1", 200),
   part("a", "Complete the frequency tree.", 2, ans="", sp=0), part("b", "How many people paid by cash?", 1, sp=0),
   part("c", "One person is chosen at random. What is the probability that they are a child who paid by card?", 1, sp=0)),
 Q("Good", [3,1], stem("40 students were asked if they walk to school. 22 said yes.", "9 of the students who walk are in Year 7. 10 of the students who do not walk are in Year 7."),
   part("a", "Complete the frequency tree.", 3, ans="", sp=0), img("nf46_blank", 190), part("b", "How many of the students are in Year 7?", 1, sp=0)),
 Q("Good", [1,1,1], stem("Use your frequency tree from question 2. A student is chosen at random."), part("a", "What is the probability that the student walks?", 1, sp=0),
   part("b", "What is the probability that the student walks and is in Year 7?", 1, sp=0), part("c", "What is the probability that the student is not in Year 7?", 1, sp=0)),
 Q("Great", [3,1,1], stem("80 pupils sat a test and 50 passed. 30 of the pupils who passed had revised. 6 of the pupils who failed had revised."),
   part("a", "Draw and complete a frequency tree.", 3, ans="", sp=4), part("b", "A pupil is chosen at random. What is the probability that they revised?", 1, sp=0),
   part("c", "What fraction of the pupils who revised passed?", 1, sp=0)),
 Q("Great", [3,1], stem("A gym has 120 members. " + fr("3", "4") + " of them are adults. " + fr("2", "3") + " of the adults use the pool. 10 junior members use the pool."),
   part("a", "Draw and complete a frequency tree.", 3, ans="", sp=4), part("b", "A member is chosen at random. What is the probability that they do not use the pool?", 1, sp=0)),
 Q("Great", [2,1], stem("A rescue centre has 50 dogs. 28 are large. 15 of the large dogs and 9 of the small dogs are over 5 years old."),
   part("a", "Draw and complete a frequency tree.", 2, ans="", sp=4), part("b", "A dog is chosen at random. What is the probability that it is over 5 years old?", 1, sp=0)),
 Q("Killer", [4,1], stem("There are 240 students in a year group. The ratio of boys to girls is 3 : 5", "40% of the boys and 30% of the girls have a pet."),
   part("a", "How many students have a pet? You may use a frequency tree.", 4, sp=4), part("b", "A student with a pet is chosen at random. What is the probability that it is a girl?", 1, sp=0)),
 Q("Killer", [4,1], stem("80 patients visited a clinic. Three times as many had flu as did not have flu.", fr("1", "5") + " of the patients with flu had been vaccinated. " + fr("3", "4") + " of the patients without flu had been vaccinated."),
   part("a", "How many of the patients had been vaccinated?", 4, sp=4), part("b", "A vaccinated patient is chosen at random. What is the probability that they had flu?", 1, sp=0)),
 Q("Killer", [2,1], stem("Lou draws this frequency tree: 100 people split into 60 and 40. The 60 then split into 35 and 30. The 40 split into 25 and 15."),
   part("a", "Explain the mistake in Lou's tree.", 2, ans="", lines=2), part("b", "The 35 is correct. What should the 30 be?", 1, sp=0)),
 Q("Killer", [4], stem("In a club, " + fr("3", "8") + " of the members are men and the rest are women.", fr("2", "3") + " of the men and " + fr("1", "2") + " of the women swim.", "45 members swim."),
   whole("How many members are in the club?", 4, sp=3)),
]
MS = [
 (1,"(a)","Child 30; adult cash 15; child cash 18","2","B2 all three. B1 one or two."), (1,"(b)","33","1",""), (1,"(c)",fr("12","80") + " = " + fr("3","20"),"1",""),
 (2,"(a)","Walk 22: Y7 9, not Y7 13. Not walk 18: Y7 10, not Y7 8","3","B1 22 and 18. B1 13. B1 8."), (2,"(b)","19","1",""),
 (3,"(a)",fr("22","40") + " = " + fr("11","20"),"1",""), (3,"(b)",fr("9","40"),"1",""), (3,"(c)",fr("21","40"),"1",""),
 (4,"(a)","Pass 50: revised 30, not 20. Fail 30: revised 6, not 24","3","B1 50 and 30. B1 20. B1 24."), (4,"(b)",fr("36","80") + " = " + fr("9","20"),"1",""), (4,"(c)",fr("30","36") + " = " + fr("5","6"),"1",""),
 (5,"(a)","Adults 90: pool 60, no 30. Juniors 30: pool 10, no 20","3","B1 90 and 30. B1 60 and 30. B1 10 and 20."), (5,"(b)",fr("50","120") + " = " + fr("5","12"),"1",""),
 (6,"(a)","Large 28: over 5 15, not 13. Small 22: over 5 9, not 13","2","B1 22. B1 13 and 13."), (6,"(b)",fr("24","50") + " = " + fr("12","25"),"1",""),
 (7,"(a)","81","4","M1 boys 90, girls 150. M1 40% of 90 = 36. M1 30% of 150 = 45. A1 81."), (7,"(b)",fr("45","81") + " = " + fr("5","9"),"1",""),
 (8,"(a)","27","4","M1 flu 60, no flu 20. M1 " + fr("1","5") + " × 60 = 12. M1 " + fr("3","4") + " × 20 = 15. A1 27."), (8,"(b)",fr("12","27") + " = " + fr("4","9"),"1",""),
 (9,"(a)","35 + 30 = 65, but the branches from 60 must add to 60","2","B1 identifies 35 and 30. B1 they must add to 60."), (9,"(b)","25","1",""),
 (10,"","80","4","M1 men who swim = " + fr("3","8") + " × " + fr("2","3") + " = " + fr("1","4") + " of members. M1 women who swim = " + fr("5","8") + " × " + fr("1","2") + " = " + fr("5","16") + ". M1 " + fr("9","16") + " of members = 45. A1 80."),
]
check(Q, MS)
