from pick import pick, sgF, order
from testgen import P, Q
import tf1, tf2, tf4, tf5
names={"f-solve":("6","Equations"),"f-prob":("7","Probability"),"f-subst":("9","Substitution"),"f-pctamt":("11","% of amounts"),"f-indices":("29","Index laws"),"f-expand":("35","Expanding"),
       "f-realgraph":("38","Real-life graphs"),"f-relfreq":("41","Relative frequency"),"f-rearr":("44","Rearranging"),"f-venn":("45","Venn diagrams"),"f-ineq":("49","Inequalities")}
full={"f-solve":"Solving equations","f-prob":"Probability","f-subst":"Substitution","f-pctamt":"Percentages of amounts","f-indices":"Index laws","f-expand":"Expanding & factorising (page 1)",
      "f-realgraph":"Real-life graphs","f-relfreq":"Relative frequency","f-rearr":"Rearranging formulae","f-venn":"Venn diagrams","f-ineq":"Inequalities"}
assert 18/50*200==72 and 4*2+3==11 and 8+3==11
def add(q,*ps): q['parts']+=list(ps); return q
EXK=Q("f-expand","Killer",[P("A rectangle is 4 cm by (2x + 3) cm. Write an expression for its area. Expand the brackets.",2,"4(2x + 3) = 8x + 12 cm²","M1 4(2x + 3)",unit="cm²"),P("Show that 3(2x + 4) − 2(x + 6) = 4x",2,"6x + 12 − 2x − 12 = 4x","M1 expands both brackets, A1 shown",line=False)],calc=False)
qs=[add(pick("tf4",1),P("Simplify b⁶ ÷ b²",1,"b⁴"),P("Write 7 × 7 × 7 as a power of 7",1,"7³")),
    add(pick("tf4",7),P("Expand x(x + 5)",1,"x² + 5x"),P("Factorise 10x − 15",1,"5(2x − 3)")),
    add(pick("tf4",9),P("Use the graph to change 50 km into miles.",1,"About 31 miles (accept 30 to 32)",unit="miles")),
    add(pick("tf5",3),P("The spinner is spun 200 times. Estimate how many times it lands on red.",2,"72","M1 18/50 × 200")),
    add(pick("tf5",6),P("Make x the subject of y = x − 9",1,"x = y + 9",ans="x ="),P("Make x the subject of &nbsp;<span style=\"font-size: 1.3em\">"+__import__('fh').Fr("x","5")+"</span> = y",1,"x = 5y",ans="x =")),
    add(pick("tf5",7),P("How many study music but not art?",1,"5")),
    add(pick("tf5",11),P("Solve x + 3 &gt; 10",1,"x &gt; 7")),
    pick("tf1",15),add(pick("tf4",12),P("Simplify 3a²b × 4ab³",2,"12a³b⁴","B1 two of 12, a³, b⁴")),add(pick("tf4",18),P("Factorise fully 15ab + 10a",2,"5a(3b + 2)","B1 partly factorised")),
    add(pick("tf4",20,refs={"Q10":"Q3"}),P("Is 100 km more or less than 60 miles? Show how you decide.",2,"More: 60 miles = 96 km, so 100 km is more than 60 miles","M1 converts one into the other, A1 correct conclusion",ans="")),
    add(pick("tf5",15),P("Explain why the actual number of rainy days might be different.",1,"Probability only gives an estimate; the weather is random",ans="")),
    add(pick("tf5",23),P("Solve 2(x − 3) ≤ 8",2,"x ≤ 7","M1 x − 3 ≤ 4 or 2x − 6 ≤ 8")),
    pick("tf1",23),pick("tf1",24),pick("tf1",26),pick("tf2",19),pick("tf4",23),EXK,pick("tf4",31),
    add(pick("tf5",27),P("Amy rolls a dice 20 times and gets 6 sixes. Ben rolls it 300 times and gets 52 sixes. Whose results give the better estimate of P(six)? Explain.",2,"Ben's: more rolls give a more reliable estimate","B1 Ben, B1 reason about more trials",ans="")),
    pick("tf5",35)]
RK={k:(int(v[0]),k) for k,v in names.items()}
qs=order(qs,lambda t:RK[t])
T=dict(tier="Foundation",no=4,grade="Grade 4 tests",gnum=4,title="Grade 4 check: test 1",range="6 to 49",why="It checks the grade 4 topics, and the grade 4 parts of earlier topics. It tells you where to start if you are aiming for a 4.",names=names,full=full,qs=qs,sg=sgF(names))
print("marks",sum(p['marks'] for q in qs for p in q['parts']),"qs",len(qs))
