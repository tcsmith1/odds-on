from qh import *
META = {"tier": "Higher", "part": "Part 2", "num": 52, "name": "Similar shapes: length, area & volume", "calc": True}
k = 9/6; assert k == 1.5 and 8*k == 12 and 10.5/k == 7
assert 15/6*4 == 10 and (15/6)**2 == 6.25 and 5*9 == 45 and 8*27 == 216
assert 10/4*5 == 12.5 and 10/4*3.6 == 9.0 and round(9.0 - 3.6, 1) == 5.4
assert 160*1.5**3 == 540 and 96*1.5**2 == 216 and 10*(64/25)**0.5 == 16 and 80*1.5**3 == 270
assert round((1728/512)**(1/3)*16, 6) == 24 and round(720/(1.5**2), 6) == 320
assert round(480 - 480/27, 1) == 462.2
assert round(3.125/2.5**3, 6) == 0.2 and 2.5**2 == 6.25
assert 12*25000**2 == 7.5e9 and 7.5e9/1e10 == 0.75 and 2e10/25000**2 == 32
U = lambda u: f"Answer &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; {u}"
Q = [
 Q("Good", [2,1,1], stem("Triangles ABC and DEF are similar. Angle A = angle D and angle B = angle E."), img("n52_sim", 140),
   part("a", "Work out the scale factor of the enlargement from ABC to DEF.", 1, sp=0), part("b", "Work out the length of EF.", 2, ans=U("cm")), part("c", "Work out the length of AC.", 1, ans=U("cm"), sp=0)),
 Q("Good", [2,1], stem("A rectangle measures 4 cm by 6 cm. A similar rectangle has a longer side of 15 cm."), part("a", "Work out the length of its shorter side.", 2, ans=U("cm")),
   part("b", "How many times bigger is the area of the larger rectangle?", 1, sp=0)),
 Q("Good", [2,1], part("a", "A shape with area 5 cm² is enlarged by scale factor 3. Work out the area of the enlarged shape.", 2, ans=U("cm²")),
   part("b", "A solid with volume 8 cm³ is enlarged by scale factor 3. Work out the volume of the enlarged solid.", 1, ans=U("cm³"), sp=0)),
 Q("Great", [2,2,1], stem("In the diagram, BC is parallel to DE. AB = 4 cm, BD = 6 cm and BC = 5 cm."), img("n52_nest", 180),
   part("a", "Work out the length of DE.", 2, ans=U("cm")), part("b", "AC = 3.6 cm. Work out the length of CE.", 2, ans=U("cm")),
   part("c", "Explain why triangles ABC and ADE are similar.", 1, ans="", lines=1)),
 Q("Great", [2,1], stem("Two cylinders are mathematically similar. Their heights are 6 cm and 9 cm.", "The volume of the smaller cylinder is 160 cm³ and its surface area is 96 cm²."),
   part("a", "Work out the volume of the larger cylinder.", 2, ans=U("cm³")), part("b", "Work out the surface area of the larger cylinder.", 1, ans=U("cm²"), sp=0)),
 Q("Great", [2,2], part("a", "Two similar shapes have areas 25 cm² and 64 cm². A length on the smaller shape is 10 cm. Work out the corresponding length on the larger shape.", 2, ans=U("cm")),
   part("b", "Two similar solids have heights 4 cm and 6 cm. The smaller has volume 80 cm³. Work out the volume of the larger.", 2, ans=U("cm³"))),
 Q("Killer", [3,2], stem("Two jars are mathematically similar. Their volumes are 512 cm³ and 1728 cm³.", "The smaller jar is 16 cm tall."),
   part("a", "Work out the height of the larger jar.", 3, ans=U("cm")), part("b", "The surface area of the larger jar is 720 cm². Work out the surface area of the smaller jar.", 2, ans=U("cm²"))),
 Q("Killer", [4], stem("A solid cone has height 12 cm and volume 480 cm³.", "A small cone of height 4 cm is cut off the top. The small cone is similar to the large cone."),
   whole("Work out the volume of the remaining frustum. Give your answer to 1 decimal place.", 4, ans=U("cm³"), sp=3)),
 Q("Killer", [3,1], stem("Two statues are mathematically similar. The smaller is 10 cm tall and the larger is 25 cm tall.", "The larger statue has mass 3.125 kg. Both are made of the same material."),
   part("a", "Work out the mass of the smaller statue.", 3, ans=U("kg")), part("b", "Write down the ratio of their surface areas, small : large.", 1, sp=0)),
 Q("Killer", [4,1], stem("A map has scale 1 : 25 000"), part("a", "A wood has area 12 cm² on the map. Work out its real area in km².", 4, ans=U("km²")),
   part("b", "A lake has real area 2 km². Work out its area on the map.", 1, ans=U("cm²"), sp=0)),
]
MS = [
 (1,"(a)","1.5","1",""), (1,"(b)","12 cm","2","M1 8 × 1.5. A1 cao."), (1,"(c)","7 cm","1",""),
 (2,"(a)","10 cm","2","M1 scale factor 2.5. A1 cao."), (2,"(b)","6.25","1",""),
 (3,"(a)","45 cm²","2","M1 × 3². A1 cao."), (3,"(b)","216 cm³","1",""),
 (4,"(a)","12.5 cm","2","M1 scale factor 10 ÷ 4 = 2.5. A1 cao."), (4,"(b)","5.4 cm","2","M1 AE = 3.6 × 2.5 = 9. A1 cao."),
 (4,"(c)","Corresponding angles are equal (BC ∥ DE) and angle A is shared","1",""),
 (5,"(a)","540 cm³","2","M1 × 1.5³. A1 cao."), (5,"(b)","216 cm²","1",""),
 (6,"(a)","16 cm","2","M1 √(64 ÷ 25) = 1.6. A1 cao."), (6,"(b)","270 cm³","2","M1 × 1.5³. A1 cao."),
 (7,"(a)","24 cm","3","M1 1728 ÷ 512 = 3.375. M1 ∛ = 1.5. A1 cao."), (7,"(b)","320 cm²","2","M1 ÷ 1.5². A1 cao."),
 (8,"","462.2 cm³","4","M1 length scale factor " + fr("1","3") + ". M1 small volume = 480 ÷ 27 (17.8…). M1 480 − their small volume. A1 462.2."),
 (9,"(a)","0.2 kg","3","M1 scale factor 2.5. M1 3.125 ÷ 2.5³. A1 cao."), (9,"(b)","4 : 25 (1 : 6.25)","1",""),
 (10,"(a)","0.75 km²","4","M1 1 cm² represents 25 000² cm². M1 12 × 625 000 000 = 7.5 × 10<sup>9</sup> cm². M1 ÷ 10<sup>10</sup>. A1 cao."),
 (10,"(b)","32 cm²","1",""),
]
check(Q, MS)
