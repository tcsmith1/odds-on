from qh import *
import ufigs; ufigs.all25()
META = {"tier": "Higher", "num": 25, "name": "Transformations", "calc": False}
tr = lambda P, v: [(p[0]+v[0], p[1]+v[1]) for p in P]
A1 = [(-5,1),(-3,1),(-3,4)]; assert tr(A1,(5,-3)) == [(0,-2),(2,-2),(2,1)] and tr(A1,(2,-4)) == [(-3,-3),(-1,-3),(-1,0)]
assert [(-2-p[0], p[1]) for p in [(-5,1),(-2,1),(-2,4)]] == [(3,1),(0,1),(0,4)]
assert [(p[1], -p[0]) for p in [(1,1),(4,1),(1,3)]] == [(1,-1),(1,-4),(3,-1)]
assert [(-1+2*(p[0]+1), 2*p[1]) for p in [(0,1),(1,1),(0,3)]] == [(1,2),(3,2),(1,6)]
C = [(2,1),(4,1),(4,2)]; assert [(2-p[0], -p[1]) for p in C] == [(0,-1),(-2,-1),(-2,-2)] and [(p[1],p[0]) for p in C] == [(1,2),(1,4),(2,4)]
assert [(-2*p[0], -2*p[1]) for p in [(1,1),(3,1),(1,2)]] == [(-2,-2),(-6,-2),(-2,-4)]
T_ = [(1,1),(3,1),(3,2)]; r1 = [(-p[0], p[1]) for p in T_]; r2 = [(-p[1], p[0]) for p in r1]; assert r2 == [(-p[1], -p[0]) for p in T_]
assert [(p[0]/2, p[1]/2) for p in [(2,2),(6,2),(6,4)]] == [(1,1),(3,1),(3,2)]
assert (2-5, -3+1) == (-3,-2) and (1-(1-1), 1+(4-1)) == (1,4)
assert [(-p[0]/2, -p[1]/2) for p in [(2,2),(6,2),(2,4)]] == [(-1,-1),(-3,-1),(-1,-2)]
G = 285
Q = [
 Q("Good", [2,2], img("u25_tr", G), part("a", "Describe fully the single transformation that maps shape A onto shape B.", 2, ans="", lines=1),
   part("b", "Translate shape A by the vector " + cv(2, "−4") + ". Label the image C.", 2, ans="", sp=0)),
 Q("Good", [2,2], img("u25_ref", G), part("a", "Describe fully the single transformation that maps shape A onto shape B.", 2, ans="", lines=1),
   part("b", "Reflect shape A in the x-axis. Label the image D.", 2, ans="", sp=0)),
 Q("Good", [3], img("u25_rot", G), whole("Describe fully the single transformation that maps shape A onto shape B.", 3, ans="", lines=2)),
 Q("Great", [3], img("u25_enl", G), whole("Describe fully the single transformation that maps shape A onto shape B.", 3, ans="", lines=2)),
 Q("Great", [2,2], img("u25_c", G), part("a", "Rotate shape C 180° about the point (1, 0). Label the image E.", 2, ans="", sp=0), part("b", "Reflect shape C in the line y = x. Label the image F.", 2, ans="", sp=0)),
 Q("Great", [3,1], img("u25_neg", G), part("a", "Describe fully the single transformation that maps shape A onto shape B.", 3, ans="", lines=2), part("b", "How many times bigger is the area of B than the area of A?", 1, ans="Answer", sp=0)),
 Q("Killer", [1,2,2], img("u25_t", G), part("a", "Reflect shape T in the y-axis. Label the image U.", 1, ans="", sp=0), part("b", "Rotate shape U 90° anticlockwise about (0, 0). Label the image V.", 2, ans="", sp=0),
   part("c", "Describe fully the single transformation that maps shape T onto shape V.", 2, ans="", lines=1)),
 Q("Killer", [3,1], img("u25_half", G), part("a", "Describe fully the single transformation that maps shape A onto shape B.", 3, ans="", lines=2), part("b", "Write down the ratio area of A : area of B.", 1, ans="Answer", sp=0)),
 Q("Killer", [1,2,2], part("a", "A shape is translated by " + cv(2, "−3") + " and then by " + cv("−5", 1) + ". Write down the single vector that describes the combined translation.", 1, ans="Answer", sp=1),
   part("b", "The point (4, 1) is rotated 90° anticlockwise about the point (1, 1). Work out the coordinates of its image.", 2, ans="Answer ( ______ , ______ )", sp=2),
   part("c", "A shape is reflected in the line x = 2 and then in the line x = 5. Describe fully the single transformation that is equivalent to these two reflections.", 2, ans="", lines=2)),
 Q("Killer", [3,1], img("u25_p", G), part("a", "Enlarge shape P by scale factor −" + fr(1, 2) + ", centre (0, 0). Label the image Q.", 3, ans="", sp=0),
   part("b", "Explain why an enlargement of scale factor −1, centre (0, 0), is the same as a rotation.", 1, ans="", lines=1)),
]
MS = [
 (1,"(a)","Translation by "+cv(5, "−3"),"2","B1 translation. B1 vector."), (1,"(b)","Vertices (−3, −3), (−1, −3), (−1, 0)","2","B2 correct. B1 a translation of " + cv(2, "−4") + " with one error, or correct in one direction only."),
 (2,"(a)","Reflection in the line x = −1","2","B1 reflection. B1 x = −1."), (2,"(b)","Vertices (−5, −1), (−2, −1), (−2, −4)","2","B1 for a reflection in a line y = k."),
 (3,"","Rotation, 90° clockwise, centre (0, 0)","3","B1 rotation. B1 90° clockwise (or 270° anticlockwise). B1 centre (0, 0). Lose all marks for more than one transformation."),
 (4,"","Enlargement, scale factor 2, centre (−1, 0)","3","B1 enlargement. B1 scale factor 2. B1 centre."),
 (5,"(a)","Vertices (0, −1), (−2, −1), (−2, −2)","2","B1 correct orientation, wrong position."), (5,"(b)","Vertices (1, 2), (1, 4), (2, 4)","2","B1 reflection in a different diagonal line, or two vertices correct."),
 (6,"(a)","Enlargement, scale factor −2, centre (0, 0)","3","B1 enlargement. B1 −2. B1 centre."), (6,"(b)","4","1",""),
 (7,"(a)","U: (−1, 1), (−3, 1), (−3, 2)","1",""), (7,"(b)","V: (−1, −1), (−1, −3), (−2, −3)","2","B1 rotation about (0, 0) in the wrong direction, ft their U."),
 (7,"(c)","Reflection in the line y = −x","2","B1 reflection. B1 y = −x."),
 (8,"(a)","Enlargement, scale factor ½, centre (0, 0)","3","B1 enlargement. B1 ½. B1 centre."), (8,"(b)","4 : 1","1",""),
 (9,"(a)",cv("−3", "−2"),"1",""), (9,"(b)","(1, 4)","2","B1 for (1, −2) (clockwise) or a correct sketch."), (9,"(c)","Translation by "+cv(6, 0),"2","B1 translation. B1 vector."),
 (10,"(a)","Q: (−1, −1), (−3, −1), (−1, −2)","3","B1 correct size and orientation. B1 inverted (opposite side of the centre). B1 fully correct."),
 (10,"(b)","Every point maps to the opposite side of (0, 0) at the same distance: a rotation of 180° about (0, 0)","1",""),
]
check(Q, MS)
