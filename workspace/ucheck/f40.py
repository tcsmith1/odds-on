from qh import *
META = {"tier": "Foundation", "part": "Part 2", "num": 40, "name": "2D shapes, circles & symmetry", "calc": False}
assert 7*2 == 14 and 9/2 == 4.5 and 180 - 90 == 90 and 5*2 == 10
Q = [
 Q("Good", [1,1,1,1,1], stem("The diagram shows a circle with centre O."), img("nf40_circ", 200), stem("Write down the name of each part."),
   part("a", "A (a line from O to the circle)", 1, sp=0), part("b", "B (a line through O)", 1, sp=0), part("c", "C", 1, sp=0), part("d", "D (a line that touches the circle once)", 1, sp=0), part("e", "E (part of the circumference)", 1, sp=0)),
 Q("Good", [1,1,1,1], stem("Write down the name of each shape."), part("a", "A polygon with 5 sides", 1, sp=0), part("b", "A polygon with 8 sides", 1, sp=0),
   part("c", "A polygon with 10 sides", 1, sp=0), part("d", "A triangle with exactly two equal sides", 1, sp=0)),
 Q("Good", [1,1,1], part("a", "How many lines of symmetry does an equilateral triangle have?", 1, sp=0), part("b", "How many lines of symmetry does a rhombus have?", 1, sp=0),
   part("c", "What is the order of rotational symmetry of a square?", 1, sp=0)),
 Q("Great", [1,1,1,1], stem("Name each quadrilateral."), part("a", "Exactly one pair of parallel sides.", 1, sp=0), part("b", "Two pairs of equal adjacent sides.", 1, sp=0),
   part("c", "Four equal sides but no right angles.", 1, sp=0), part("d", "Four equal sides and four right angles.", 1, sp=0)),
 Q("Great", [1,1,1,1], part("a", "A circle has radius 7 cm. Write down its diameter.", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm", sp=0),
   part("b", "A circle has diameter 9 cm. Write down its radius.", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm", sp=0),
   part("c", "What is the name of the region between a chord and an arc?", 1, sp=0), part("d", "What is the name of the region between two radii and an arc?", 1, sp=0)),
 Q("Great", [1,1,1,1], part("a", "What is the order of rotational symmetry of a parallelogram?", 1, sp=0), part("b", "How many lines of symmetry does a regular octagon have?", 1, sp=0),
   part("c", "What is the order of rotational symmetry of a regular hexagon?", 1, sp=0), part("d", "What is the order of rotational symmetry of a rectangle?", 1, sp=0)),
 Q("Killer", [2,1], part("a", "Kim says, ‘Every square is a rhombus.’ Is she right? Explain.", 2, ans="", lines=2), part("b", "Is every rhombus a square? Explain.", 1, ans="", lines=1)),
 Q("Killer", [2,1,1], stem("Name each quadrilateral."), part("a", "My diagonals cross at right angles. I have exactly one line of symmetry.", 2, sp=0),
   part("b", "I have rotational symmetry of order 2 and no lines of symmetry.", 1, sp=0), part("c", "I have four lines of symmetry.", 1, sp=0)),
 Q("Killer", [1,2,1], part("a", "Name a triangle with no lines of symmetry.", 1, sp=0), part("b", "Can a triangle have exactly two lines of symmetry? Explain.", 2, ans="", lines=2),
   part("c", "Write down the size of each angle in an equilateral triangle.", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; °", sp=0)),
 Q("Killer", [1,1,1,2], stem("A circle has centre O and radius 5 cm."), part("a", "Point P is exactly 5 cm from O. Where is P?", 1, sp=0),
   part("b", "A tangent touches the circle at T. What is the angle between OT and the tangent?", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; °", sp=0),
   part("c", "How long is the longest chord of the circle?", 1, ans="Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; cm", sp=0),
   part("d", "AB is a chord that does not pass through O. What type of triangle is OAB? Explain.", 2, ans="", lines=2)),
]
MS = [
 (1,"(a)","Radius","1",""), (1,"(b)","Diameter","1",""), (1,"(c)","Chord","1",""), (1,"(d)","Tangent","1",""), (1,"(e)","Arc","1",""),
 (2,"(a)","Pentagon","1",""), (2,"(b)","Octagon","1",""), (2,"(c)","Decagon","1",""), (2,"(d)","Isosceles","1",""),
 (3,"(a)","3","1",""), (3,"(b)","2","1",""), (3,"(c)","4","1",""),
 (4,"(a)","Trapezium","1",""), (4,"(b)","Kite","1",""), (4,"(c)","Rhombus","1",""), (4,"(d)","Square","1",""),
 (5,"(a)","14 cm","1",""), (5,"(b)","4.5 cm","1",""), (5,"(c)","Segment","1",""), (5,"(d)","Sector","1",""),
 (6,"(a)","2","1",""), (6,"(b)","8","1",""), (6,"(c)","6","1",""), (6,"(d)","2","1",""),
 (7,"(a)","Yes: a square has four equal sides (and opposite sides parallel)","2","B1 yes. B1 reason."), (7,"(b)","No: a rhombus need not have right angles","1",""),
 (8,"(a)","Kite","2",""), (8,"(b)","Parallelogram","1",""), (8,"(c)","Square","1",""),
 (9,"(a)","Scalene","1",""), (9,"(b)","No: two lines of symmetry would make all three sides equal, giving three lines","2","B1 no. B1 reason."), (9,"(c)","60°","1",""),
 (10,"(a)","On the circle (circumference)","1",""), (10,"(b)","90°","1",""), (10,"(c)","10 cm (the diameter)","1",""),
 (10,"(d)","Isosceles: OA and OB are both radii","2","B1 isosceles. B1 reason."),
]
check(Q, MS)
