from qh import *
from math import pi, isclose
META = {"tier": "Foundation", "part": "Part 2", "num": 42, "name": "Volume", "calc": True}
assert 5*4*3 == 60 and 6**3 == 216 and 2.5*4*10 == 100 and 120/(6*5) == 4 and 4**3 == 64
assert 8*3*2 == 48 and 2500/1000 == 2.5 and 100**3 == 1_000_000
assert 15*12 == 180 and 0.5*8*5*10 == 200 and 240/8 == 30
assert round(pi*16*9, 1) == 452.4 and round(pi*16*9/1000, 2) == 0.45
assert 2*(5*4 + 5*3 + 4*3) == 94 and 6*25 == 150
assert (12//3)*(9//3)*(6//3) == 24 and (12//2)*(9//2)*(6//2) == 72
assert 30000/(50*40) == 15 and 50*40*45 == 90000
assert round(1000/(pi*25), 1) == 12.7
assert (8*6 - 3*4)*10 == 360 and 360*0.5/100 == 1.8
U = lambda u: f"Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; {u}"
Q = [
 Q("Good", [2,1,1], part("a", "Work out the volume of a cuboid 5 cm long, 4 cm wide and 3 cm high.", 2, ans=U("cm³")),
   part("b", "Work out the volume of a cube with sides of 6 cm.", 1, ans=U("cm³"), sp=0), part("c", "Work out the volume of a cuboid measuring 2.5 cm by 4 cm by 10 cm.", 1, ans=U("cm³"), sp=0)),
 Q("Good", [2,1,1], part("a", "A cuboid has volume 120 cm³. Its length is 6 cm and its width is 5 cm. Work out its height.", 2, ans=U("cm")),
   part("b", "A cube has volume 64 cm³. Work out the length of one side.", 1, ans=U("cm"), sp=0), part("c", "The length of a cuboid is doubled. The width and height stay the same. What happens to the volume?", 1, ans="", sp=0)),
 Q("Good", [1,1,1,1], part("a", "How many 1 cm cubes fill a box 8 cm by 3 cm by 2 cm?", 1, sp=0), part("b", "How many cm³ are there in 1 litre?", 1, sp=0),
   part("c", "Change 2500 cm³ into litres.", 1, ans=U("litres"), sp=0), part("d", "How many cm³ are there in 1 m³?", 1, sp=0)),
 Q("Great", [2,2,1], part("a", "A prism has a cross-section of area 15 cm² and a length of 12 cm. Work out its volume.", 2, ans=U("cm³")),
   part("b", "A triangular prism has a triangular cross-section with base 8 cm and height 5 cm. The prism is 10 cm long. Work out its volume.", 2, ans=U("cm³")),
   part("c", "A prism has volume 240 cm³ and length 8 cm. Work out the area of its cross-section.", 1, ans=U("cm²"), sp=0)),
 Q("Great", [2,1], stem("A cylinder has radius 4 cm and height 9 cm."), part("a", "Work out its volume. Give your answer to 1 decimal place.", 2, ans=U("cm³")),
   part("b", "How many litres does it hold? Give your answer to 2 decimal places.", 1, ans=U("litres"), sp=0)),
 Q("Great", [3,1], part("a", "Work out the total surface area of a cuboid 5 cm by 4 cm by 3 cm.", 3, ans=U("cm²")), part("b", "Work out the surface area of a cube with sides of 5 cm.", 1, ans=U("cm²"), sp=0)),
 Q("Killer", [2,1], part("a", "How many 3 cm cubes fit inside a box 12 cm by 9 cm by 6 cm?", 2), part("b", "How many 2 cm cubes fit inside the same box?", 1, sp=0)),
 Q("Killer", [3,1], stem("A fish tank is a cuboid. Its base is 50 cm by 40 cm. It is 60 cm tall."), part("a", "30 litres of water are poured into the empty tank. Work out the depth of the water.", 3, ans=U("cm")),
   part("b", "How many more litres are needed to fill the tank?", 1, ans=U("litres"), sp=0)),
 Q("Killer", [3,1], stem("A cylinder has radius 5 cm and holds exactly 1 litre."), part("a", "Work out its height. Give your answer to 1 decimal place.", 3, ans=U("cm")),
   part("b", "Kai says, ‘If you double the radius, the volume doubles.’ Is he right? Explain.", 1, ans="", lines=1)),
 Q("Killer", [3,2], stem("A prism has an L-shaped cross-section. The L-shape is a rectangle 8 cm by 6 cm with a rectangle 3 cm by 4 cm cut from one corner.", "The prism is 10 cm long."),
   part("a", "Work out the volume of the prism.", 3, ans=U("cm³")), part("b", "The plastic used to make it costs 0.5p per cm³. Work out the cost of the plastic.", 2, ans="£")),
]
MS = [
 (1,"(a)","60 cm³","2","M1 5 × 4 × 3. A1 cao."), (1,"(b)","216 cm³","1",""), (1,"(c)","100 cm³","1",""),
 (2,"(a)","4 cm","2","M1 120 ÷ 30. A1 cao."), (2,"(b)","4 cm","1",""), (2,"(c)","It doubles","1",""),
 (3,"(a)","48","1",""), (3,"(b)","1000","1",""), (3,"(c)","2.5 litres","1",""), (3,"(d)","1 000 000","1",""),
 (4,"(a)","180 cm³","2","M1 15 × 12. A1 cao."), (4,"(b)","200 cm³","2","M1 ½ × 8 × 5 = 20. A1 cao."), (4,"(c)","30 cm²","1",""),
 (5,"(a)","452.4 cm³","2","M1 π × 4² × 9. A1 cao."), (5,"(b)","0.45 litres","1",""),
 (6,"(a)","94 cm²","3","M1 two of 20, 15, 12. M1 2 × (20 + 15 + 12). A1 cao."), (6,"(b)","150 cm²","1",""),
 (7,"(a)","24","2","M1 4 × 3 × 2. A1 cao. (648 ÷ 27 = 24 also gains full marks.)"), (7,"(b)","72","1","6 × 4 × 3 (only 4 fit across the 9 cm side)."),
 (8,"(a)","15 cm","3","M1 30 litres = 30 000 cm³. M1 30 000 ÷ 2000. A1 cao."), (8,"(b)","90 litres","1",""),
 (9,"(a)","12.7 cm","3","M1 π × 5² × h = 1000. M1 1000 ÷ 78.5… A1 cao."), (9,"(b)","No: the volume is multiplied by 4","1",""),
 (10,"(a)","360 cm³","3","M1 48 − 12 = 36 cm². M1 × 10. A1 cao."), (10,"(b)","£1.80","2","M1 360 × 0.5 = 180p. A1 cao."),
]
check(Q, MS)
