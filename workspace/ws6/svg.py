S='<svg width="100%" viewBox="0 0 190 104" role="img" aria-label="{a}" style="display: block; margin-top: 4px; max-width: 190px"><g transform="translate(18,2)">{b}</g></svg>'
L=lambda x1,y1,x2,y2,w=2:f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#16181D" stroke-width="{w}"/>'
T=lambda x,y,t,s=16:f'<text x="{x}" y="{y}" font-family="Inter, sans-serif" font-size="{s}" fill="#16181D">{t}</text>'
P=lambda pts:f'<polygon points="{pts}" fill="none" stroke="#16181D" stroke-width="2"/>'
D=lambda x1,y1,x2,y2:f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#16181D" stroke-width="1.5" stroke-dasharray="4 3"/>'
RA=lambda x,y,dx,dy:f'<polyline points="{x+dx},{y} {x+dx},{y+dy} {x},{y+dy}" fill="none" stroke="#16181D" stroke-width="1.5"/>'
def svg(a,*parts): return S.format(a=a,b="".join(parts))
ANG=[
 svg("Straight line with angles 47 degrees and x",L(8,72,142,72),L(75,72,118,18),T(92,66,"47°"),T(52,64,"x")),
 svg("Angles around a point: 120, 95 and x",L(75,46,75,6),L(75,46,138,78),L(75,46,12,78),T(88,34,"120°"),T(66,76,"95°"),T(48,36,"x")),
 svg("Triangle with angles 52, 71 and x",P("12,82 140,82 58,10"),T(24,77,"52°"),T(98,77,"71°"),T(55,32,"x")),
 svg("Two straight lines crossing, 38 degrees and x",L(12,14,138,80),L(12,80,138,14),T(66,26,"38°"),T(34,52,"x")),
 svg("Isosceles triangle, base angle 65, apex x",P("28,84 122,84 75,8"),L(46,48,54,44,1.5),L(96,44,104,48,1.5),T(44,80,"65°"),T(71,30,"x")),
 svg("Quadrilateral with angles 90, 85, 110 and x",P("14,84 140,84 112,12 14,26"),RA(14,72,12,0),T(112,78,"85°"),T(80,32,"110°"),T(22,42,"x")),
 svg("Right angle split into 34 degrees and x",L(18,84,142,84),L(18,84,18,8),L(18,84,128,22),RA(18,72,12,0),T(64,78,"34°"),T(30,42,"x")),
 svg("Parallel lines with alternate angles 65 and x",L(8,24,142,24),L(8,70,142,70),f'<path d="M66 19 l8 5 l-8 5 M66 65 l8 5 l-8 5" fill="none" stroke="#16181D" stroke-width="1.5"/>',L(40,88,112,6),T(106,40,"65°"),T(26,64,"x")),
]
AREA=[
 svg("Rectangle 9 cm by 4 cm",P("20,20 130,20 130,70 20,70"),T(64,86,"9 cm"),T(134,49,"4 cm")),
 svg("Square with side 7 cm",P("45,10 115,10 115,80 45,80"),T(118,49,"7 cm")),
 svg("Triangle base 10 cm height 7 cm",P("12,80 138,80 52,12"),D(52,12,52,80),T(58,50,"7 cm"),T(66,99,"10 cm",14)),
 svg("Parallelogram base 12 cm height 5 cm",P("10,76 108,76 140,16 42,16"),D(42,16,42,76),T(46,50,"5 cm"),T(50,99,"12 cm",14)),
 svg("Trapezium parallel sides 6 cm and 10 cm, height 4 cm",P("12,76 138,76 104,20 46,20"),D(60,20,60,76),T(64,52,"4 cm"),T(64,14,"6 cm",14),T(62,99,"10 cm",14)),
 svg("Right-angled triangle 8 cm by 6 cm",P("24,82 132,82 24,14"),RA(24,70,12,0),T(64,99,"8 cm",14),T(-17,52,"6 cm",14),T(84,44,"10 cm",14)),
 svg("Triangle base 9 cm height 4 cm",P("14,80 136,80 100,18"),D(100,18,100,80),T(64,62,"4 cm"),T(62,99,"9 cm",14)),
 svg("L-shape: 8 cm by 6 cm with a 3 cm by 2 cm corner removed",P("20,12 92,12 92,30 128,30 128,84 20,84"),T(50,8,"5 cm",13),T(66,99,"8 cm",14),T(-17,52,"6 cm",13),T(96,24,"3 cm",13),T(130,60,"4 cm",13)),
]
AR=lambda pts:f'<path d="{pts}" fill="none" stroke="#16181D" stroke-width="1.5"/>'
ANG2=[
 svg("Triangle on a straight line: top angle 40, exterior angle 125, find x",L(4,82,176,82),P("30,82 140,82 80,14"),T(44,77,"x"),T(66,58,"40°"),T(138,76,"125°")),
 svg("Isosceles triangle with base extended: exterior angle 110, find apex x",L(30,82,176,82),P("30,82 120,82 75,14"),L(48,46,56,42,1.5),L(94,42,102,46,1.5),T(124,76,"110°"),T(71,38,"x")),
 svg("Triangle between parallel lines: 55 and 70 at the top, find x at the bottom",L(4,18,176,18),L(4,82,176,82),AR("M150 13 l8 5 l-8 5 M150 77 l8 5 l-8 5"),L(90,18,40,82),L(90,18,150,82),T(44,33,"55°"),T(78,56,"70°"),T(124,76,"x")),
 svg("Quadrilateral with one side extended: exterior 100, angles 85 and 95, find x",L(20,82,176,82),P("20,82 130,82 150,20 40,14"),T(134,76,"100°"),T(26,76,"85°"),T(44,34,"95°"),T(124,32,"x")),
]
