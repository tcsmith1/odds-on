from helpers import f as Fr
def tbl(rows):
    tr="".join(f'<tr><td style="border: 1px solid #16181D; padding: 2px 8px; font-weight: 700; background: #F2F0EA; text-align: center">{a}</td><td style="border: 1px solid #16181D; padding: 2px 10px">{b}</td><td style="border: 1px solid #16181D; width: 90px"></td></tr>' for a,b in rows)
    return f'<div style="display: flex; flex-direction: column; gap: 4px; align-items: center"><p style="margin: 0; font-size: 12px; font-weight: 600">Equation, identity, formula or expression?</p><table style="border-collapse: collapse; font-size: 13px">{tr}</table></div>'
T=tbl([("A","3x + 5 = 20"),("B","2(x + 3) ≡ 2x + 6"),("C","A = πr²"),("D","4x − 7y"),("E","v = u + at"),("F","x² − 9 ≡ (x + 3)(x − 3)"),("G","5x − 2 = 3x + 8"),("H","3a + 2b − a")])
S={"h-identities":dict(title="Identities & equivalence",cols=(2,2,2),split={"G":2},cols2={"G":4},prew=330,fs=13.5,acols=(3,2,2),pre={"G":T},
 codes=("U179","U179 U768","U768 U606 U397"),
 ins=("Q1–2 use the table. Q3–12: find the value of a or b. ≡ means true for every value of x.","Three or more unknowns. Expand, then match the coefficients of each power of x.","Double brackets, quadratics and harder identities. Q35–36 need completing the square."),
 G=["Write equation, identity, formula or expression next to each of A to H.","Write = or ≡ in each box.<br>(a) 4(x + 1) ☐ 4x + 4<br>(b) 4x + 1 ☐ 9<br>(c) x + x ☐ 2x",
    "4(x + a) ≡ 4x + 12","a(x − 5) ≡ 3x − 15","6x + a ≡ 2(3x + 7)","a(2x + 3) ≡ 10x + 15","3(x − b) ≡ 3x − 21","5(2x + 1) + a ≡ 10x + 9","ax + 12 ≡ 4(2x + 3)","2(x + 4) + 3(x + b) ≡ 5x + 14","x² + ax ≡ x(x + 9)","4(2x − b) ≡ ax − 20. Find a and b."],
 GA=["A equation, B identity, C formula, D expression, E formula, F identity, G equation, H expression","(a) ≡  (b) =  (c) ≡","a = 3","a = 3","a = 14","a = 5","b = 7","a = 4","a = 8","b = 2","a = 9","a = 8, b = 5"],
 R=["a(4x − 6) ≡ 20x + 2b","6(3x + d) ≡ cx − 24","(a − 2)x + 3b ≡ 7x + 12","a(2x + 5) + b ≡ 8x + 23","3(ax + 2) + 2(x + b) ≡ 14x + 16","ax² + bx + c ≡ 2x(x − 3) + 4(x + 5)",
    "(a + 1)x² + (b − 3)x + c ≡ 4x² + 2x − 7","2(ax + 3) + b(x − 1) ≡ 11x + 3","x(ax + b) + c(x + 2) ≡ 5x² + 7x + 6","ax + b ≡ 3(cx + 4) − 2, and a = 12. Find b and c.",
    "a(x + b) + c ≡ 6x + 11, where a, b and c are positive integers. Find one set of values.","4(x + a) − 3(x − b) ≡ x + 19, where a and b are positive integers. Find all the possible pairs."],
 RA=["a = 5, b = −15","c = 18, d = −4","a = 9, b = 4","a = 4, b = 3","a = 4, b = 5","a = 2, b = −2, c = 20","a = 3, b = 5, c = −7","a = 4, b = 3","a = 5, b = 4, c = 3","b = 10, c = 4","a = 6, then 6b + c = 11: b = 1, c = 5","4a + 3b = 19: a = 1, b = 5 or a = 4, b = 1"],
 K=["(x + a)(x + 4) ≡ x² + bx + 20","(x + a)(x − 3) ≡ x² + bx − 21","(2x + a)(x − b) ≡ 2x² + 3x − 20, where a and b are integers","(x + a)(x + 2a) ≡ x² + bx + 50. Find the two possible values of b.",
    "(ax + 3)² ≡ 4x² + bx + c, where a > 0","(x + a)(bx − 5) ≡ 3x² + 7x + c","4x³ + ax² + bx + c ≡ kx³ + (1 − k)x² + (a² − 7)x + "+Fr("b",2)+". Find a, b, c and k.","ax² + bx + c ≡ (2x − 3)² − (x + 1)(x − 4)",
    "(x + a)(x + b) ≡ x² + 2x − 15, where a > b","Show that (n + 3)² − (n − 1)(n + 7) ≡ 16","a(x − b)² + c ≡ 2x² − 12x + 23","Write x² + 10x + 31 in the form (x + p)² + q. Hence state the minimum value of x² + 10x + 31."],
 KA=["a = 5, b = 9","a = 7, b = 4","a = −5, b = −4","a = ±5, so b = 15 or b = −15","a = 2, b = 12, c = 9","b = 3, a = 4, c = −20","k = 4, a = 1 − 4 = −3, b = (−3)² − 7 = 2, c = 1","a = 3, b = −9, c = 13","a = 5, b = −3","n² + 6n + 9 − (n² + 6n − 7) = 16 for every n","a = 2, b = 3, c = 5","(x + 5)² + 6; minimum value 6"])}
