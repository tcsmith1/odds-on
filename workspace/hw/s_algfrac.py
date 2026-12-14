from helpers import f as Fr
def F(a,b): return Fr(a,b)
S={"h-algfrac":dict(title="Algebraic fractions",cols=(4,3,2),fs=14,acols=(4,3,2),codes=("U103 U437 U685","U294 U685 U457 U824","U294 U685 U824"),
 ins=("Simplify. Q7–11: write as a single fraction. Q12: solve.","Factorise first, then cancel. Q19–22: single fraction. Q23–24: solve.","Solving, proving and spotting errors. Some need solving quadratics."),
 G=[F("6x",9),F("4x²","2x"),F("3x + 6",3),F("5x − 10","x − 2"),F("x² + 4x","x"),F("4x + 8","6x + 12"),F("x",3)+" + "+F("x",4),F("2x",5)+" − "+F("x",3),F("x",2)+" × "+F(6,"x"),F(3,"x")+" ÷ "+F(6,"x²"),F("x + 1",2)+" + "+F("x + 3",4),"Solve "+F("x",3)+" + "+F("x",5)+" = 8"],
 GA=[F("2x",3),"2x","x + 2","5","x + 4",F(2,3),F("7x",12),F("x",15),"3",F("x",2),F("3x + 5",4),"x = 15"],
 R=[F("x² + 5x + 6","x + 2"),F("x² − 9","x² + 3x"),F("x² − x − 12","x² − 16"),F("2x² + 7x + 3","x² − 9"),F("x² − 4x","x² − 2x − 8"),F("3x² − 12","6x + 12"),
    F(2,"x")+" + "+F(3,"x + 1"),F(4,"x − 2")+" − "+F(1,"x + 3"),F("x + 2",3)+" − "+F("x − 1",4),F("x + 3","x − 1")+" × "+F("x² − 1","x² + 3x"),"Solve "+F("x + 1",2)+" − "+F("x − 2",3)+" = 2","Solve "+F(5,"x + 1")+" = "+F(3,"x − 1")],
 RA=["x + 3",F("x − 3","x"),F("x + 3","x + 4"),F("2x + 1","x − 3"),F("x","x + 2"),F("x − 2",2),F("5x + 2","x(x + 1)"),F("3x + 14","(x − 2)(x + 3)"),F("x + 11",12),F("x + 1","x"),"x = 5","x = 4"],
 K=["Solve "+F(6,"x")+" + "+F(4,"x + 1")+" = 3","Show that "+F(1,"x − 1")+" − "+F(1,"x + 1")+" = "+F(2,"x² − 1"),"Simplify fully "+F("x² + 2x − 15","2x² − 7x + 3"),"Solve "+F("x","x + 2")+" + "+F(3,"x − 1")+" = 1",
    "Write "+F(3,"x + 2")+" + "+F("x − 4","x² − 4")+" as a single fraction.","Simplify "+F("2x² − 8","x² + 5x + 6")+" ÷ "+F("x − 2","x + 3"),"Solve "+F(3,"x − 1")+" − "+F(2,"x + 1")+" = 1","Show that "+F("x + 1","x")+" − "+F("x","x + 1")+" = "+F("2x + 1","x(x + 1)"),
    "Explain why "+F("x² − 9","x + 3")+" = x − 3 for every value of x except −3.","A rectangle is "+F("x + 2",3)+" cm by "+F(6,"x² − 4")+" cm. Show that its area is "+F(2,"x − 2")+" cm².","Sam says "+F("x + 6","x + 3")+" = 2 because he cancels the x’s and 6 ÷ 3 = 2. Explain his mistake.","Solve "+F("x + 3","x − 1")+" = "+F("x − 2","x − 4")],
 KA=["x = 3 or x = −"+F(2,3),F("(x + 1) − (x − 1)","(x − 1)(x + 1)")+" = "+F(2,"x² − 1"),F("x + 5","2x − 1"),"x = −8",F("4x − 10","x² − 4"),"2","x = 3 or x = −2",F("(x + 1)² − x²","x(x + 1)")+" = "+F("2x + 1","x(x + 1)"),
     "x² − 9 = (x + 3)(x − 3), so the (x + 3) cancels; at x = −3 the fraction is undefined",F("(x + 2) × 6","3(x − 2)(x + 2)")+" = "+F(2,"x − 2"),"You can only cancel factors, not terms. Try x = 1: 7/4 ≠ 2","x = 7"])}
