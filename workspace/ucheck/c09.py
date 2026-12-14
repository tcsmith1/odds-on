from qh import *
import ufigs; ufigs.all09()
META = {"tier": "Higher", "num": 9, "name": "Area & perimeter", "calc": True}
assert 9*6 == 54 and 2*(9 + 7) == 32 and (7 + 13)/2*6 == 60 and 80/((7 + 13)/2) == 8
assert 12*7/2 == 42 and 42*100 == 4200 and 12*9 - 5*4 == 88 and 2*(12 + 9) == 42
assert 84/12 == 7 and 2*(12 + 7) == 38 and round(4*50**0.5, 1) == 28.3
assert 450*320/(40*40) == 90
assert round(15*9 - 12.6*6.6, 2) == 51.84 and round(12.6*6.6*4.5, 2) == 374.22
assert (65*2/5 - 6)/2 == 10
assert (2*(80 + 45) - 3)*12.5 + 85 == 3172.5
assert 18*9/2 == 81 and 4*9 == 36 and 6*12 == 72
Q = [
 Q("Good", [2,1], stem("The diagram shows a parallelogram."), img("u09_para", 128), part("a", "Work out its area.", 2, ans="Answer ________ cm²"), part("b", "Work out its perimeter.", 1, ans="Answer ________ cm", sp=0)),
 Q("Good", [2,1], stem("The diagram shows a trapezium."), img("u09_trap", 118), part("a", "Work out its area.", 2, ans="Answer ________ cm²"),
   part("b", "Another trapezium has the same parallel sides and an area of 80 cm². Work out its height.", 1, ans="Answer ________ cm")),
 Q("Good", [2,1], stem("A triangle has base 12 cm and perpendicular height 7 cm."), part("a", "Work out its area.", 2, ans="Answer ________ cm²"), part("b", "Write your answer to (a) in mm².", 1, ans="Answer ________ mm²", sp=0)),
 Q("Great", [2,2], stem("The diagram shows an L-shape."), img("u09_L", 140), part("a", "Work out its area.", 2, ans="Answer ________ cm²"), part("b", "Work out its perimeter.", 2, ans="Answer ________ cm")),
 Q("Great", [2,2], part("a", "A rectangle has area 84 cm² and length 12 cm. Work out its perimeter.", 2, ans="Answer ________ cm"),
   part("b", "A square has area 50 cm². Work out its perimeter. Give your answer to 1 decimal place.", 2, ans="Answer ________ cm")),
 Q("Great", [4], stem("A rectangular floor is 4.5 m long and 320 cm wide.", "It is covered with square tiles of side 40 cm. Tiles can be cut to fit."),
   whole("Work out how many tiles are needed.", 4, sp=3)),
 Q("Killer", [4,1], stem("A rectangular garden is 15 m by 9 m. A lawn is in the middle, with a path 1.2 m wide all the way round it."),
   part("a", "Work out the area of the path.", 4, ans="Answer ________ m²", sp=3), part("b", "Turf for the lawn costs £4.50 per m². Work out the cost of turf for the lawn.", 1, ans="Answer £")),
 Q("Killer", [4], stem("A trapezium has parallel sides of x cm and (x + 6) cm. Its perpendicular height is 5 cm.", "Its area is 65 cm²."), whole("Work out the value of x.", 4, ans="x =", sp=3)),
 Q("Killer", [5], stem("A rectangular field is 80 m by 45 m. A fence is put all the way round, except for a gate 3 m wide.", "Fencing costs £12.50 per metre. The gate costs £85."),
   whole("Work out the total cost of the fence and the gate.", 5, ans="Answer £", sp=3)),
 Q("Killer", [3,2], part("a", "A square has the same area as a triangle with base 18 cm and height 9 cm.<br>Work out the perimeter of the square.", 3, ans="Answer ________ cm", sp=2),
   part("b", "A rectangle has perimeter 36 cm. Its length is twice its width. Work out its area.", 2, ans="Answer ________ cm²")),
]
MS = [
 (1,"(a)","54 cm²","2","M1 9 × 6. A1 cao (not 9 × 7)."), (1,"(b)","32 cm","1",""),
 (2,"(a)","60 cm²","2","M1 ½ × (7 + 13) × 6. A1 cao."), (2,"(b)","8 cm","1","B1 80 ÷ 10."),
 (3,"(a)","42 cm²","2","M1 ½ × 12 × 7. A1 cao."), (3,"(b)","4200 mm²","1","Ft their (a) × 100."),
 (4,"(a)","88 cm²","2","M1 split into rectangles or 108 − 20. A1 cao."), (4,"(b)","42 cm","2","M1 missing sides 5 and 4 used, or 2 × (12 + 9). A1 cao."),
 (5,"(a)","38 cm","2","M1 84 ÷ 12 = 7. A1 cao."), (5,"(b)","28.3 cm","2","M1 √50 (= 7.07…). A1 28.3 (accept 28.28…)."),
 (6,"","90 tiles","4","M1 same units (450 × 320 or 4.5 × 3.2). M1 floor area 144 000 cm² (14.4 m²). M1 ÷ 1600 (0.16 m²). A1 90."),
 (7,"(a)","51.84 m²","4","M1 lawn 15 − 2.4 = 12.6 and 9 − 2.4 = 6.6. M1 12.6 × 6.6 (= 83.16). M1 135 − 83.16. A1 51.84."), (7,"(b)","£374.22","1","Ft their lawn area × 4.50."),
 (8,"","x = 10","4","M1 ½(x + x + 6) × 5 = 65. M1 5x + 15 = 65 or 2x + 6 = 26. M1 correct rearrangement. A1 10."),
 (9,"","£3172.50","5","M1 2 × (80 + 45) (= 250). M1 − 3 (= 247). M1 × 12.50 (= 3087.50). M1 + 85. A1 3172.50."),
 (10,"(a)","36 cm","3","M1 ½ × 18 × 9 = 81. M1 √81 = 9. A1 36."), (10,"(b)","72 cm²","2","M1 6w = 36 so width 6, length 12. A1 72."),
]
check(Q, MS)
