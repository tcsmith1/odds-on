from helpers import f as Fr
def eq(a,b): return f'<span style="display: inline-flex; flex-direction: column; line-height: 1.35">{a}<br>{b}</span>'
S={"h-simul":dict(title="Simultaneous equations",cols=(4,3,2),fs=13.5,acols=(4,3,2),codes=("U760 U757","U760 U137","U547 U269 U836"),
 ins=("Solve each pair. Q1–6: add or subtract to eliminate. Q7–8: substitute.","Multiply first, then eliminate. Q19–24: form the equations yourself.","Linear and quadratic pairs (needs solving quadratics), and problem solving."),
 G=[eq("x + y = 10","x − y = 4"),eq("2x + y = 11","x + y = 7"),eq("3x + 2y = 16","x − 2y = 0"),eq("x + 3y = 13","x + y = 7"),eq("2x + 3y = 12","2x + y = 8"),eq("5x − y = 13","2x + y = 8"),
    eq("y = 2x + 1","y = x + 4"),eq("y = 3x","x + y = 12"),eq("4x + y = 18","2x + y = 10"),eq("3x − 2y = 5","x + 2y = 7"),
    "Two numbers add to 25 and differ by 7. Find them.","Does x = 2, y = 5 solve both 3x + y = 11 and x + 2y = 12?"],
 GA=["x = 7, y = 3","x = 4, y = 3","x = 4, y = 2","x = 4, y = 3","x = 3, y = 2","x = 3, y = 2","x = 3, y = 7","x = 3, y = 9","x = 4, y = 2","x = 3, y = 2","16 and 9","Yes: 6 + 5 = 11 and 2 + 10 = 12"],
 R=[eq("3x + 2y = 19","x + 4y = 13"),eq("2x + 5y = 24","3x − 2y = 17"),eq("4x + 3y = 6","3x + 2y = 5"),eq("5x + 2y = 1","3x − 4y = 24"),eq("2x − 3y = 13","5x + 2y = 4"),eq("½x + y = 7","x − y = 2"),
    "3 apples and 2 pears cost £1.60. 2 apples and 5 pears cost £2.35. Find the cost of each.","2 adult and 3 child tickets cost £41. 1 adult and 4 child tickets cost £38. Find the cost of each ticket.","Find where y = 3x − 5 and 2x + y = 15 meet.",
    "y = mx + c passes through (1, 5) and (3, 11). Find m and c.","One number is 4 more than twice another. They add up to 31. Find the numbers.","A gym charges a joining fee plus a monthly cost. 3 months cost £85 and 7 months cost £165. Find the fee and the monthly cost."],
 RA=["x = 5, y = 2","x = 7, y = 2","x = 3, y = −2","x = 2, y = −4.5","x = 2, y = −3","x = 6, y = 4","Apple 30p, pear 35p","Adult £10, child £7","(4, 7)","m = 3, c = 2","9 and 22","Fee £25, £20 a month"],
 K=[eq("y = x + 1","x² + y² = 25"),eq("y = 2x − 1","y = x² − 4"),eq("x − y = 2","x² − y² = 32"),eq("y = 2x + 4","y = x² + 3x − 2"),eq("y = 2x","x² + y² = 20"),
    "Show that the line y = 2x + 10 does not meet the curve y = x² − 4x + 20.","Find where the line x + 2y = 10 meets the circle x² + y² = 25.","ax + by = 7 and bx + ay = 8 have the solution x = 2, y = 1. Find a and b.",
    "A rectangle has perimeter 34 cm and area 60 cm². Find its length and width.","Adding 1 to the top and bottom of a fraction gives "+Fr(2,3)+". Subtracting 1 from the top and bottom gives "+Fr(1,2)+". Find the fraction.",
    "Explain why 2x + 3y = 6 and 4x + 6y = 15 have no solution.","4 teas and 3 coffees cost £10.90. 3 teas and 5 coffees cost £13.40. Find the cost of a coffee."],
 KA=["x = 3, y = 4 or x = −4, y = −3","x = 3, y = 5 or x = −1, y = −3","x = 9, y = 7 (since x + y = 16)","x = 2, y = 8 or x = −3, y = −2","x = 2, y = 4 or x = −2, y = −4","x² − 6x + 10 = 0 has b² − 4ac = −4 < 0, so no solutions","(4, 3) and (0, 5)","a = 2, b = 3","12 cm by 5 cm",Fr(3,5),"The lines are parallel (4x + 6y = 12 ≠ 15)","£1.90"])}
