from fractions import Fraction as Fr
from testgen import P, Q
import sk as _sk
from draw import side
from fh import frac, tbl, rect, Fr as _FD
FD=lambda a,b:"<span style=\"font-size: 1.3em\">"+_FD(a,b)+"</span>"
from sympy import symbols, solve
x=symbols('x')
F=lambda n,d:frac(Fr(n,d))
names={"f-money":("1","Money"),"f-decimals":("2","Decimals"),"f-written":("3","Written methods"),"f-notation":("4","Algebra notation"),"f-powers":("5","Powers & roots"),
       "f-solve":("6","Solving equations"),"f-prob":("7","Probability"),"f-time":("8","Time"),"f-subst":("9","Substitution")}
full={"f-money":"Money & best buys","f-decimals":"Calculating with decimals","f-written":"Written methods","f-notation":"Algebraic notation & simplifying","f-powers":"Squares, cubes & roots",
      "f-solve":"Solving equations","f-prob":"Probability","f-time":"Time & timetables","f-subst":"Substitution"}
menu=tbl(["Item","Price"],[["Tea","£1.60"],["Sandwich","£3.45"],["Cake","£2.25"]],fs=12)
tt=tbl(["Station","08 15","08 50","09 25"],[["Market","08 42","09 17","09 52"]],fs=12)
assert round(1.35+0.85,2)==2.2 and round(5-2.2,2)==2.8 and round(20-(2*1.6+3.45+2*2.25),2)==8.85 and round(3*2.7,2)==8.1 and 1.8/6>2.7/10
assert round(4.7+3.85,2)==8.55 and round(6-2.36,2)==3.64 and round(3.6*0.4,2)==1.44 and round(7.2/0.3,6)==24 and int(4.5/0.35)==12 and round(4.5-12*0.35,2)==0.3
assert 347*6==2082 and 58*34==1972 and -(-640//53)==13 and 13*285==3705
assert solve(2*(2*x+3)+2*(x-1)-34)==[5]
assert 7**2==49 and 2**3+4**2==24 and 27-7==20 and round(6.25**0.5*2.4**3,2)==34.56 and 2**5>5**2
assert solve(7*x-4-(3*x+16))==[5] and solve(x+2*x+x+40-180)==[35]
assert round(1-0.2-0.45,2)==0.35 and round((1-0.3-0.25)/3*120)==18
assert (18*60+45+145)//60==21 and (18*60+45+145)%60==10
assert 2*4+3==11 and 4*3-5==7 and 2*7.5+2*4==23 and (30-18)/2==6 and 12+(-3)*5==-3 and (0-20)/(-2.5)==8
qs=[
 Q("f-money","Good",[P("A pen costs £1.35 and a ruler costs 85p. Work out the total cost.",1,"£2.20",ans="£"),P("Work out the change from £5.",1,"£2.80","ft 5 − their (a)",ans="£")],calc=False),
 Q("f-decimals","Good",[P("Work out 4.7 + 3.85",1,"8.55"),P("Work out 6 − 2.36",1,"3.64")],calc=False),
 Q("f-written","Good",[P("Work out 347 × 6",2,"2082","M1 for a correct method with one error")],calc=False),
 Q("f-notation","Good",[P("Simplify a + a + a + a",1,"4a"),P("Simplify 3 × y × y",1,"3y²")],calc=False),
 Q("f-powers","Good",[P("Work out 7²",1,"49"),P("Work out √81",1,"9")],calc=False),
 Q("f-solve","Good",[P("Solve x + 9 = 15",1,"x = 6",ans="x ="),P("Solve &nbsp;<span style=\"font-size: 1.3em\">"+_FD("x","4")+" = 7</span>",1,"x = 28",ans="x =")]),
 Q("f-prob","Good",[P("A bag has 3 red, 5 blue and 2 green counters. One is taken at random. Work out P(blue).",1,F(5,10)+" or "+F(1,2)),P("Work out P(not red).",1,F(7,10))]),
 Q("f-time","Good",[P("Write 4.35 pm using the 24-hour clock.",1,"16:35"),P("How many minutes are there in 2¼ hours?",1,"135",unit="minutes")]),
 Q("f-subst","Good",[P("a = 4 and b = 3. Work out 2a + b",1,"11"),P("Work out ab − 5",1,"7")]),
 Q("f-money","Great",[P("Amy buys 2 teas, 1 sandwich and 2 cakes. She pays with a £20 note. How much change does she get?<br>"+menu,3,"£8.85","M1 2 × 1.60 + 3.45 + 2 × 2.25 (= 11.15), M1 20 − their total, A1",ans="£")],calc=False),
 Q("f-decimals","Great",[P("Work out 3.6 × 0.4",1,"1.44"),P("Work out 7.2 ÷ 0.3",2,"24","M1 for 72 ÷ 3")],calc=False),
 Q("f-written","Great",[P("Use a written method to work out 58 × 34",3,"1972","M1 correct method (grid, column or Napier), M1 partial products 1740 and 232 (or equivalent), A1")],calc=False),
 Q("f-notation","Great",[P("Simplify 5x + 3y − 2x + 4y",2,"3x + 7y","B1 for 3x, B1 for 7y"),P("Simplify 12ab ÷ 4a",1,"3b")],calc=False),
 Q("f-powers","Great",[P("Work out 2³ + 4²",1,"24"),P("Work out 3³ − √49",2,"20","B1 for 27 or 7")],calc=False),
 Q("f-solve","Great",[P("Solve 7x − 4 = 3x + 16",3,"x = 5","M1 4x − 4 = 16 (or 7x − 3x), M1 4x = 20, A1",ans="x =")]),
 Q("f-prob","Great",[P("The probability that it rains tomorrow is 0.35. Work out the probability that it does not rain.",1,"0.65"),
                    P("A spinner lands on red, blue or green. P(red) = 0.2 and P(blue) = 0.45. Work out P(green).",2,"0.35","M1 1 − 0.2 − 0.45")]),
 Q("f-time","Great",[P("A film starts at 18:45. It lasts 2 hours 25 minutes. What time does it finish? Give your answer using the 24-hour clock.",2,"21:10","M1 for adding 2 h then 25 min (or 20:45 seen)"),P("Write your answer to (a) using the 12-hour clock.",1,"9.10 pm","ft their (a)")]),
 Q("f-subst","Great",[P("P = 2l + 2w. Work out P when l = 7.5 and w = 4",1,"23",ans="P ="),P("Work out w when P = 30 and l = 9",2,"w = 6","M1 30 = 18 + 2w",ans="w =")]),
 Q("f-money","Killer",[P("A bag of 6 apples costs £1.80. A bag of 10 apples costs £2.70. Lou needs exactly 30 apples. Work out the cheapest way to buy them, and the cost.",4,"3 bags of 10: £8.10","M1 30p per apple and 27p per apple (or 5 × 1.80 = 9.00 and 3 × 2.70 = 8.10), M1 compares, A1 3 bags of 10, A1 £8.10",ans="Cost £")],calc=False),
 Q("f-decimals","Killer",[P("A rope is 4.5 m long. Ben cuts as many pieces 0.35 m long as he can. How many pieces does he cut?",2,"12 pieces","M1 4.5 ÷ 0.35 or repeated adding, A1 12",unit="pieces"),P("How many centimetres of rope are left over?",2,"30 cm","M1 4.5 − 12 × 0.35 (ft their (a)), A1",unit="cm")],calc=False),
 Q("f-written","Killer",[P("640 students go on a trip. Each coach holds 53 students and costs £285. Work out the total cost of the coaches.",4,"£3705","M1 640 ÷ 53, A1 13 coaches (rounded up), M1 13 × 285, A1",ans="£")],calc=False),
 Q("f-notation","Killer",[P("A rectangle has length (2x + 3) cm and width (x − 1) cm. Write an expression for its perimeter. Simplify your answer.<br>"+rect(3,1.6,"2x + 3","x − 1",W=170,H=80),2,"6x + 4","M1 2(2x + 3) + 2(x − 1) or 4x + 6 + 2x − 2",unit="cm"),
                         P("The perimeter is 34 cm. Work out the value of x.",2,"x = 5","M1 6x + 4 = 34 (ft their (a))",ans="x =")],calc=False),
 Q("f-powers","Killer",[P("Use your calculator to work out √6.25 × 2.4³",2,"34.56","B1 for 2.5 or 13.824"),P("Which is bigger, 2⁵ or 5²? Show how you decide.",2,"2⁵ = 32 is bigger than 5² = 25","B1 for 32, B1 for 25 and conclusion",ans="Bigger:")]),
 Q("f-solve","Killer",[P(side("The angles in a triangle are x, 2x and x + 40 degrees. Form and solve an equation to find x. Then find the size of the largest angle.",_sk.triangle3("x","x + 40","2x","Triangle with angles x, 2x and x + 40"),w=190),4,"x = 35; largest angle 75°","M1 x + 2x + x + 40 = 180, M1 4x = 140, A1 x = 35, A1 75°",ans="Largest angle",unit="°")]),
 Q("f-prob","Killer",[P("A spinner is red, blue, yellow or green. P(red) = 0.3 and P(blue) = 0.25. Yellow is twice as likely as green. The spinner is spun 120 times. How many times would you expect it to land on green?",4,"18","M1 1 − 0.3 − 0.25 = 0.45, M1 0.45 ÷ 3, A1 P(green) = 0.15, A1 18")]),
 Q("f-time","Killer",[P("Jo must be at the market by 9.30 am. It takes her 12 minutes to walk from home to the station. Work out the latest time she can leave home.<br>"+tt,3,"8.38 am (08 38)","M1 chooses the 08 50 bus (arrives 09 17), M1 08 50 − 12 minutes, A1"),P("How long does the bus journey take?",1,"27 minutes",unit="minutes")]),
 Q("f-subst","Killer",[P("v = u + at. Work out v when u = 12, a = −3 and t = 5",1,"−3",ans="v ="),P("Work out t when v = 0, u = 20 and a = −2.5",2,"t = 8","M1 0 = 20 − 2.5t",ans="t =")])]
T=dict(tier="Foundation",no=1,grade="Grade 3 topics",title="Grade 3 check: test 1",range="1 to 9",names=names,full=full,qs=qs)
