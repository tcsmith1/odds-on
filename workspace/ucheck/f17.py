from qh import *
import ufigs; ufigs.all17f()
META = {"tier": "Foundation", "num": 17, "name": "Area", "calc": True}
assert (8*5, 7*7, 10*6/2, 2.5*4) == (40, 49, 30, 10) and 9*4 == 36 and 45/9 == 5 and 48/8 == 6 and 2*(8+6) == 28
assert (6+10)/2*5 == 40 and 2*24/8 == 6
assert 10*5 + 6*3 == 68 and 10+5+4+3+6+8 == 36
assert 3*2.5 == 7.5 and 7.5/0.25 == 30 and 30*3.5 == 105
A = 4.2*2.5 - 1.2*0.8; assert round(A, 2) == 9.54 and -(-A//3) == 4 and 4*6.50 == 26
assert (16*9)**.5 == 12 and 2*(16+9) - 4*12 == 2
assert 12*8 - 10*6 == 36 and 36*15 == 540
assert 6*4 + 6*3/2 == 33 and round(33*4.20, 2) == 138.60
Q = [
 Q("Good", [1,1,1,1], stem("Work out the area of"), part("a", "a rectangle 8 cm long and 5 cm wide", 1, ans="Answer ________ cm²", sp=0), part("b", "a square with sides of 7 cm", 1, ans="Answer ________ cm²", sp=0),
   part("c", "a triangle with base 10 cm and perpendicular height 6 cm", 1, ans="Answer ________ cm²", sp=0), part("d", "a rectangle 2.5 m long and 4 m wide", 1, ans="Answer ________ m²", sp=0)),
 Q("Good", [2,1], part("a", "A parallelogram has base 9 cm and perpendicular height 4 cm. Work out its area.", 2, ans="Answer ________ cm²"),
   part("b", "Another parallelogram has area 45 cm² and base 9 cm. Work out its perpendicular height.", 1, ans="Answer ________ cm", sp=0)),
 Q("Good", [2,1], stem("A rectangle has an area of 48 cm². Its length is 8 cm."), part("a", "Work out its width.", 2, ans="Answer ________ cm"), part("b", "Work out its perimeter.", 1, ans="Answer ________ cm", sp=0)),
 Q("Great", [2,2], part("a", "A trapezium has parallel sides of 6 cm and 10 cm. The perpendicular distance between them is 5 cm. Work out its area.", 2, ans="Answer ________ cm²"),
   part("b", "A triangle has an area of 24 cm² and a base of 8 cm. Work out its perpendicular height.", 2, ans="Answer ________ cm")),
 Q("Great", [3,1], stem("The diagram shows the plan of a room. All the corners are right angles."), img("f17_L", 175), part("a", "Work out the area of the room.", 3, ans="Answer ________ m²", sp=2),
   part("b", "Work out the perimeter of the room.", 1, ans="Answer ________ m", sp=1)),
 Q("Great", [1,2,1], stem("A floor is a rectangle 3 m long and 2.5 m wide."), part("a", "Work out the area of the floor.", 1, ans="Answer ________ m²", sp=0),
   part("b", "The floor is covered with square tiles of side 50 cm. How many tiles are needed?", 2), part("c", "Each tile costs £3.50. Work out the total cost of the tiles.", 1, ans="Answer £", sp=0)),
 Q("Killer", [3,2], stem("A wall is 4.2 m long and 2.5 m high. It has a window 1.2 m wide and 0.8 m high."), part("a", "Work out the area of wall to be painted.", 3, ans="Answer ________ m²", sp=2),
   part("b", "1 litre of paint covers 3 m². Paint is sold in 1-litre tins costing £6.50 each. Work out the cost of the paint needed for one coat.", 2, ans="Answer £")),
 Q("Killer", [3,1], stem("A rectangle measures 16 cm by 9 cm. A square has the same area as the rectangle."), part("a", "Work out the length of a side of the square.", 3, ans="Answer ________ cm", sp=2),
   part("b", "Work out the difference between the perimeter of the rectangle and the perimeter of the square.", 1, ans="Answer ________ cm", sp=1)),
 Q("Killer", [4,1], stem("A rectangular garden is 12 m long and 8 m wide. A path 1 m wide runs around the inside edge of the garden. The rest is grass."),
   part("a", "Work out the area of the path.", 4, ans="Answer ________ m²", sp=3), part("b", "The path is paved at a cost of £15 per m². Work out the cost.", 1, ans="Answer £", sp=0)),
 Q("Killer", [3,1], stem("The diagram shows the end of a shed. It is a rectangle with a triangle on top."), img("f17_house", 165), part("a", "Work out the area of the end of the shed.", 3, ans="Answer ________ m²", sp=2),
   part("b", "Paint costs £4.20 per m². Work out the cost of painting this end.", 1, ans="Answer £", sp=0)),
]
MS = [
 (1,"(a)","40","1",""), (1,"(b)","49","1",""), (1,"(c)","30","1",""), (1,"(d)","10","1",""),
 (2,"(a)","36","2","M1 9 × 4. A1 cao."), (2,"(b)","5","1",""),
 (3,"(a)","6","2","M1 48 ÷ 8. A1 cao."), (3,"(b)","28","1",""),
 (4,"(a)","40","2","M1 ½ × (6 + 10) × 5. A1 cao."), (4,"(b)","6","2","M1 24 = ½ × 8 × h. A1 cao."),
 (5,"(a)","68","3","M1 splitting into two rectangles with correct dimensions. M1 10 × 5 + 6 × 3 (or 6 × 8 + 4 × 5). A1 cao."), (5,"(b)","36","1",""),
 (6,"(a)","7.5","1",""), (6,"(b)","30","2","M1 tile area 0.25 m², or 6 tiles by 5 tiles. A1 cao."), (6,"(c)","£105","1",""),
 (7,"(a)","9.54","3","M1 4.2 × 2.5 (= 10.5). M1 1.2 × 0.8 (= 0.96). A1 cao."), (7,"(b)","£26","2","M1 9.54 ÷ 3 = 3.18 so 4 tins. A1 cao."),
 (8,"(a)","12","3","M1 16 × 9 = 144. M1 √144. A1 cao."), (8,"(b)","2","1","50 − 48."),
 (9,"(a)","36","4","M1 12 × 8 = 96. M1 grass 10 × 6. A1 60. A1 36."), (9,"(b)","£540","1",""),
 (10,"(a)","33","3","M1 6 × 4 = 24. M1 ½ × 6 × 3 = 9. A1 cao."), (10,"(b)","£138.60","1",""),
]
check(Q, MS)
