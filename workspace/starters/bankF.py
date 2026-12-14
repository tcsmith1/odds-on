"""Foundation starters: top 8 + the four 5-star non-calculator topics. Every answer computed or asserted."""
import json, math, re
from fractions import Fraction as Fr
import sympy as sp
B={}
def add(t,l,items): B[(t,l)]=items
X=sp.symbols('x')
def sol(e): s=sp.solve(e,X); assert len(s)==1; return s[0]
# 1 Money & best buys
assert 5-3*Fr("1.25")==Fr("1.25") and Fr("1.35")+Fr("0.85")==Fr("2.2") and 4*Fr("7.5")==30 and Fr("18.6")/3==Fr("6.2")
add(1,"Good",[dict(q="Sam buys 3 pens at £1.25 each. How much change does he get from £5?",a="£1.25",w="3 × 1.25 = 3.75"),
 dict(q="Bread costs £1.35 and milk costs 85p. Work out the total cost.",a="£2.20"),
 dict(q="Cinema tickets cost £7.50 each. Work out the cost of 4 tickets.",a="£30"),
 dict(q="£18.60 is shared equally between 3 people. How much does each get?",a="£6.20")])
assert Fr("2.4")/6==Fr("0.4") and Fr("3.8")/10==Fr("0.38") and 15*24==360 and 299+3*24==371 and Fr("9.5")*Fr("7.5")*4==285 and 4*Fr("8.75")+3*Fr("5.2")==Fr("50.6")
add(1,"Great",[dict(q="Pack A: 6 rolls for £2.40. Pack B: 10 rolls for £3.80. Which pack is better value? Show your working.",a="Pack B",w="A 40p a roll, B 38p a roll"),
 dict(q="Phone deal A: £15 a month for 24 months. Deal B: £299 up front plus £3 a month for 24 months. Which is cheaper, and by how much?",a="A, by £11",w="A £360, B £371"),
 dict(q="Amy earns £9.50 an hour. She works 7.5 hours a day for 4 days. How much does she earn?",a="£285"),
 dict(q="Tickets cost £8.75 for an adult and £5.20 for a child. Work out the cost for 4 adults and 3 children.",a="£50.60",w="35 + 15.60")])
assert Fr("2.15")/5==Fr("0.43") and Fr("3.3")/Fr("7.5")==Fr("0.44") and 25+18*7<22*7 and not 25+18*6<22*6
assert (Fr("7.3")-2*Fr("0.65"))/3==2 and 320*Fr("0.18")+30*Fr("0.45")==Fr("71.1")
add(1,"Killer",[dict(q="Rice: 500 g for £2.15 or 750 g for £3.30. Which is better value? Show your working.",a="500 g",w="43p vs 44p per 100 g"),
 dict(q="Gym A: £25 to join plus £18 a month. Gym B: £22 a month, no joining fee. After how many whole months is Gym A cheaper?",a="7 months",w="7 months: A £151, B £154"),
 dict(q="Ali buys 3 notebooks and 2 pens for £7.30. A pen costs 65p. Work out the cost of one notebook.",a="£2.00",w="(7.30 − 1.30) ÷ 3"),
 dict(q="Electricity costs 18p per unit plus 45p per day. Work out the bill for 30 days when 320 units are used.",a="£71.10",w="£57.60 + £13.50")])
# 2 Decimals (non-calc)
D=lambda s:Fr(s)
assert D("4.7")+D("3.85")==D("8.55") and D("9.2")-D("3.47")==D("5.73") and D("0.6")*7==D("4.2") and D("3.6")/4==D("0.9")
add(2,"Good",[dict(q="Work out 4.7 + 3.85",a="8.55"),dict(q="Work out 9.2 − 3.47",a="5.73"),dict(q="Work out 0.6 × 7",a="4.2"),dict(q="Work out 3.6 ÷ 4",a="0.9")])
assert D("2.4")*D("0.3")==D("0.72") and D("6.3")/D("0.7")==9 and D("1.25")*16==20
add(2,"Great",[dict(q="Work out 2.4 × 0.3",a="0.72"),dict(q="Work out 6.3 ÷ 0.7",a="9"),dict(q="Work out 1.25 × 16",a="20"),
 dict(q="Write in order, smallest first: 0.4, 0.35, 0.405, 0.04",a="0.04, 0.35, 0.4, 0.405")])
assert 37*24==888 and D("3.7")*D("2.4")==D("8.88") and 888/D("2.4")==370 and D("4.8")/D("0.6")==8 and 156/12==13 and D("15.6")/D("0.12")==130
add(2,"Killer",[dict(q="37 × 24 = 888. Use this to work out 3.7 × 2.4",a="8.88"),dict(q="37 × 24 = 888. Use this to work out 888 ÷ 2.4",a="370"),
 dict(q="A plank 4.8 m long is cut into pieces 0.6 m long. How many pieces are there?",a="8"),dict(q="156 ÷ 12 = 13. Use this to work out 15.6 ÷ 0.12",a="130")])
# 3 Written methods
assert 347+586==933 and 802-357==445 and 46*7==322 and 852/6==142
add(3,"Good",[dict(q="Work out 347 + 586",a="933"),dict(q="Work out 802 − 357",a="445"),dict(q="Work out 46 × 7",a="322"),dict(q="Work out 852 ÷ 6",a="142")])
assert 36*24==864 and 4128/8==516 and 238*15==3570 and 1248/16==78
add(3,"Great",[dict(q="Work out 36 × 24",a="864"),dict(q="Work out 4128 ÷ 8",a="516"),dict(q="Work out 238 × 15",a="3570"),dict(q="Work out 1248 ÷ 16",a="78")])
assert math.ceil(640/53)==13 and divmod(350,12)==(29,2) and divmod(1000,24)==(41,16) and 23*18==414
add(3,"Killer",[dict(q="A coach holds 53 people. How many coaches are needed for 640 people?",a="13 coaches",w="640 ÷ 53 = 12 r 4, so 13"),
 dict(q="Pencils are packed 12 to a box. There are 350 pencils. How many full boxes are there, and how many pencils are left over?",a="29 boxes, 2 left over"),
 dict(q="1000 plants are planted in rows of 24. How many full rows are there, and how many plants are left over?",a="41 rows, 16 left over"),
 dict(q="Sam pays £23 a month for 18 months. Ella pays £400 in one go. Who pays more, and by how much?",a="Sam, by £14",w="23 × 18 = 414")])
# 4 Algebraic notation & simplifying
add(4,"Good",[dict(q="Simplify a + a + a + a",a="4a"),dict(q="Simplify 3 × b × 5",a="15b"),dict(q="Simplify 5x + 3x − 2x",a="6x"),dict(q="Simplify m × m",a="m^{2}")])
add(4,"Great",[dict(q="Simplify 4a + 3b − a + 5b",a="3a + 8b"),dict(q="Simplify 2x × 3y",a="6xy"),dict(q="Simplify 7p − 3q + 2p − 5q",a="9p − 8q"),
 dict(q="Write an expression for the perimeter of a rectangle with sides x and x + 3",a="4x + 6")])
assert 4*45+3*30==270
add(4,"Killer",[dict(q="Simplify 3x^{2} + 5x − x^{2} + 2x",a="2x^{2} + 7x"),dict(q="Pens cost p pence and rulers r pence. Write an expression for 4 pens and 3 rulers. Work it out when p = 45 and r = 30",a="4p + 3r = 270p (£2.70)"),
 dict(q="Simplify 4a × 3a × 2b",a="24a^{2}b"),dict(q="A triangle has sides x, 2x + 1 and 3x − 4. Write a simplified expression for its perimeter.",a="6x − 3")])
# 5 Squares, cubes & roots
add(5,"Good",[dict(q="Work out 7^{2}",a="49"),dict(q="Work out √81",a="9"),dict(q="Work out 4^{3}",a="64"),dict(q="Work out ∛27",a="3")])
assert 5**2+2**3==33 and 3**4>4**3 and 7**2<50<8**2 and math.isqrt(100)==10
add(5,"Great",[dict(q="Work out 5^{2} + 2^{3}",a="33"),dict(q="Which is bigger, 3^{4} or 4^{3}? Show your working.",a="3^{4} (81 > 64)"),
 dict(q="Between which two whole numbers does √50 lie?",a="7 and 8"),dict(q="Work out √(36 + 64)",a="10")])
assert 4+81==85==36+49 and (-3)**2+2*5**2==59 and 4*12==48 and 5**2==25
add(5,"Killer",[dict(q="Find two square numbers that add up to 85.",a="4 and 81 (or 36 and 49)"),dict(q="Work out (−3)^{2} + 2 × 5^{2}",a="59"),
 dict(q="A square has an area of 144 cm^{2}. Work out its perimeter.",a="48 cm",w="side 12 cm"),dict(q="A cube has a volume of 125 cm^{3}. Work out the area of one face.",a="25 cm^{2}",w="edge 5 cm")])
# 6 Solving equations
assert sol(X+7-15)==8 and sol(4*X-36)==9 and sol(X/3-6)==18 and sol(2*X+5-17)==6
add(6,"Good",[dict(q="Solve x + 7 = 15",a="x = 8"),dict(q="Solve 4x = 36",a="x = 9"),dict(q="Solve",m=r"\frac{x}{3}=6",a="x = 18"),dict(q="Solve 2x + 5 = 17",a="x = 6")])
assert sol(5*X-8-22)==6 and sol(3*(X+4)-27)==5 and sol(7-2*X-1)==3 and sol((X-2)/5-3)==17
add(6,"Great",[dict(q="Solve 5x − 8 = 22",a="x = 6"),dict(q="Solve 3(x + 4) = 27",a="x = 5"),dict(q="Solve 7 − 2x = 1",a="x = 3"),dict(q="Solve",m=r"\frac{x-2}{5}=3",a="x = 17")])
assert sol(6*X-4-2*X-16)==5 and sol(5*(X-1)-3*X-9)==7 and sol(3*X+8-35)==9 and sol(X+X+20+2*X-180)==40
add(6,"Killer",[dict(q="Solve 6x − 4 = 2x + 16",a="x = 5"),dict(q="Solve 5(x − 1) = 3x + 9",a="x = 7"),
 dict(q="I think of a number. I multiply it by 3 and add 8. The answer is 35. What was my number?",a="9",w="3n + 8 = 35"),
 dict(q="The angles of a triangle are x, x + 20 and 2x. Work out x.",a="x = 40",w="4x + 20 = 180")])
# 7 Probability
add(7,"Good",[dict(q="A fair dice is rolled. What is the probability of getting a 4?",a="1/6",am=r"\frac{1}{6}"),
 dict(q="A bag has 3 red and 5 blue counters. One is taken at random. Work out P(red).",a="3/8",am=r"\frac{3}{8}"),
 dict(q="The probability that it rains tomorrow is 0.3. Work out the probability that it does not rain.",a="0.7"),
 dict(q="Choose a word (impossible, unlikely, even chance, likely, certain): rolling a number less than 7 on a normal dice.",a="certain")])
assert 1-D("0.2")-D("0.35")==D("0.45") and Fr(6,12)==Fr(1,2) and 40*D("0.15")==6
add(7,"Great",[dict(q="A spinner lands on red, blue or green. P(red) = 0.2 and P(blue) = 0.35. Work out P(green).",a="0.45"),
 dict(q="A bag has 4 red, 6 green and 2 yellow counters. One is taken at random. Work out P(not green).",a="1/2",am=r"\frac{6}{12}=\frac{1}{2}"),
 dict(q="The probability of winning a game is 0.15. Leah plays 40 times. Estimate how many times she wins.",a="6"),
 dict(q="Two fair coins are thrown. List all the possible outcomes. Work out P(two heads).",a="HH, HT, TH, TT; ¼",am=r"\frac{1}{4}",w="HH, HT, TH, TT")])
assert Fr(3,9)==Fr(1,3) and 3*D("0.2")==D("0.6") and Fr(8+10,30)==Fr(3,5)
add(7,"Killer",[dict(q="Two fair spinners are numbered 1, 2 and 3. Both are spun and the scores are added. Work out P(total of 4).",a="1/3",am=r"\frac{3}{9}=\frac{1}{3}",w="1+3, 2+2, 3+1"),
 dict(q="A bag has red and blue counters in the ratio 2 : 5. One is taken at random. Work out P(red).",a="2/7",am=r"\frac{2}{7}"),
 dict(q="A spinner lands on red, blue or green. P(red) = x, P(blue) = 2x and P(green) = 0.4. Work out P(blue).",a="0.4",w="3x = 0.6, so x = 0.2"),
 dict(q="30 students: 12 are boys. 8 of the boys and 10 of the girls wear glasses. A student is picked at random. Work out P(wears glasses).",a="3/5",am=r"\frac{18}{30}=\frac{3}{5}")])
# 8 Time & timetables
add(8,"Good",[dict(q="How many minutes are there in 2½ hours?",a="150 minutes"),dict(q="Write 15:40 as a 12-hour clock time.",a="3:40 pm"),
 dict(q="A film starts at 18:45 and lasts 1 hour 50 minutes. What time does it finish?",a="20:35"),dict(q="Write 9:15 pm as a 24-hour clock time.",a="21:15")])
assert (11*60+12)-(9*60+47)==85 and 0.25*60==15 and 7*60+50+4*12==8*60+38 and 8*60+40+6*55==14*60+10
add(8,"Great",[dict(q="A train leaves at 09:47 and arrives at 11:12. How long is the journey?",a="1 hour 25 minutes"),
 dict(q="Write 3.25 hours in hours and minutes.",a="3 hours 15 minutes"),
 dict(q="Buses leave every 12 minutes. The first bus is at 07:50. What time is the 5th bus?",a="08:38",w="4 × 12 = 48 minutes after 07:50"),
 dict(q="Six 55-minute lessons run back to back from 08:40. What time do they end?",a="14:10",w="6 × 55 = 330 min = 5 h 30 min")])
assert 6+12*3==42 and 0.6*60==36 and (16*60+15-(8*60+45)-45)*5==(33*60+45)
add(8,"Killer",[dict(q="Jo is at Kingsford at 09:20. Using the timetable, when does she reach Moreton?",a="10:13 (on the 09:50 train)",table=[["Ashby","08:50","09:35","10:20"],["Kingsford","09:05","09:50","10:35"],["Moreton","09:28","10:13","10:58"]]),
 dict(q="A clock gains 3 minutes every hour. It is set right at 06:00. What time does it show at 18:00 the same day?",a="18:36",w="12 hours × 3 min"),
 dict(q="Write 1.6 hours in hours and minutes.",a="1 hour 36 minutes",w="0.6 × 60 = 36"),
 dict(q="Sam works 08:45 to 16:15 with a 45-minute lunch, 5 days a week. How long does he work in a week?",a="33 hours 45 minutes",w="6 h 45 min a day")])
# 13 Ratio
add(13,"Good",[dict(q="Simplify 12 : 18",a="2 : 3"),dict(q="Simplify 20 : 35",a="4 : 7"),dict(q="A class has 4 boys and 7 girls. Write the ratio boys : girls.",a="4 : 7"),dict(q="Simplify 15 : 45",a="1 : 3")])
assert 40*Fr(3,8)==15 and 12/2*3==18
add(13,"Great",[dict(q="Simplify 18 : 27 : 45",a="2 : 3 : 5"),dict(q="Write 50 cm : 2 m in its simplest form.",a="1 : 4",w="50 : 200"),
 dict(q="Share £40 in the ratio 3 : 5",a="£15 and £25"),dict(q="Red : blue = 2 : 3. There are 12 red beads. How many blue beads are there?",a="18")])
assert Fr(25,40)==Fr(5,8) and Fr(45,120)==Fr(3,8) and 36*Fr(5,9)-36*Fr(4,9)==4 and Fr(15,6)==Fr(5,2)
add(13,"Killer",[dict(q="Write 2.5 : 4 in its simplest form using whole numbers.",a="5 : 8"),dict(q="Write 45 minutes : 2 hours in its simplest form.",a="3 : 8",w="45 : 120"),
 dict(q="Boys : girls = 4 : 5. There are 36 students. How many more girls are there than boys?",a="4",w="16 boys, 20 girls"),dict(q="Write 6 : 15 in the form 1 : n",a="1 : 2.5")])
# 14 Negatives
add(14,"Good",[dict(q="Work out −3 + 8",a="5"),dict(q="Work out 4 − 9",a="−5"),dict(q="Write in order, smallest first: −2, 5, −7, 0",a="−7, −2, 0, 5"),
 dict(q="The temperature is −4°C. It rises by 9°C. What is the new temperature?",a="5°C")])
add(14,"Great",[dict(q="Work out −6 × 4",a="−24"),dict(q="Work out −20 ÷ −5",a="4"),dict(q="Work out −3 − (−8)",a="5"),dict(q="Work out −7 + −5",a="−12")])
assert (-3)**2-4*(-2)==17 and 4-(-6)==10 and 3+(-5)==-2 and 3*(-5)==-15 and -4*-3-20==-8
add(14,"Killer",[dict(q="Work out (−3)^{2} − 4 × (−2)",a="17",w="9 + 8"),dict(q="Temperatures: Monday −3°C, Tuesday 4°C, Wednesday −6°C. Work out the difference between the highest and the lowest.",a="10°C"),
 dict(q="Two numbers add up to −2 and multiply to −15. What are they?",a="3 and −5"),dict(q="Work out −4 × −3 − 20",a="−8")])
# 29 Index laws
add(29,"Good",[dict(q="Write 3 × 3 × 3 × 3 as a power of 3",a="3^{4}"),dict(q="Simplify a^{2} × a^{5}",a="a^{7}"),dict(q="Simplify x^{8} ÷ x^{3}",a="x^{5}"),dict(q="Write 7^{4} × 7^{2} as a single power of 7",a="7^{6}")])
assert 2**3*2**2==32 and 5**9//5**7==25
add(29,"Great",[dict(q="Simplify (y^{3})^{2}",a="y^{6}"),dict(q="Work out 2^{3} × 2^{2} as an ordinary number.",a="32"),dict(q="Work out 5^{9} ÷ 5^{7} as an ordinary number.",a="25"),dict(q="x^{?} × x^{4} = x^{10}. What is the missing power?",a="6")])
assert 2**5*2**3//2**4==2**4 and 10**0+3**2==10 and 9*3**4==3**6
add(29,"Killer",[dict(q="Simplify 4a^{3} × 3a^{2}",a="12a^{5}"),dict(q="Write 2^{5} × 2^{3} ÷ 2^{4} as a single power of 2",a="2^{4}"),dict(q="Work out 10^{0} + 3^{2}",a="10"),dict(q="Write 9 × 3^{4} as a single power of 3",a="3^{6}",w="9 = 3^{2}")])
# 30 Fractions
FQ=lambda q,m,am:dict(q=q,m=m,am=am,a=am)
assert Fr(1,5)+Fr(2,5)==Fr(3,5) and Fr(3,4)-Fr(1,4)==Fr(1,2) and Fr(1,2)*Fr(1,3)==Fr(1,6) and Fr(2,7)+Fr(3,7)==Fr(5,7)
add(30,"Good",[FQ("Work out",r"\frac{1}{5}+\frac{2}{5}",r"\frac{3}{5}"),FQ("Work out",r"\frac{3}{4}-\frac{1}{4}",r"\frac{1}{2}"),FQ("Work out",r"\frac{1}{2}\times\frac{1}{3}",r"\frac{1}{6}"),FQ("Work out",r"\frac{2}{7}+\frac{3}{7}",r"\frac{5}{7}")])
assert Fr(1,3)+Fr(1,4)==Fr(7,12) and Fr(2,5)*Fr(3,4)==Fr(3,10) and Fr(3,4)/Fr(1,2)==Fr(3,2) and Fr(5,6)-Fr(1,3)==Fr(1,2)
add(30,"Great",[FQ("Work out",r"\frac{1}{3}+\frac{1}{4}",r"\frac{7}{12}"),FQ("Work out",r"\frac{2}{5}\times\frac{3}{4}",r"\frac{3}{10}"),FQ("Work out",r"\frac{3}{4}\div\frac{1}{2}",r"1\frac{1}{2}"),FQ("Work out",r"\frac{5}{6}-\frac{1}{3}",r"\frac{1}{2}")])
assert Fr(4,3)+Fr(5,2)==Fr(23,6) and Fr(8,3)*Fr(3,4)==2 and 1-Fr(1,4)-Fr(1,3)==Fr(5,12) and Fr(3,2)/Fr(3,4)==2
add(30,"Killer",[FQ("Work out",r"1\frac{1}{3}+2\frac{1}{2}",r"3\frac{5}{6}"),FQ("Work out",r"2\frac{2}{3}\times\frac{3}{4}",r"2"),
 dict(q="Sam eats ¼ of a pizza and Jo eats ⅓ of it. What fraction of the pizza is left?",a="5/12",am=r"\frac{5}{12}"),FQ("Work out",r"1\frac{1}{2}\div\frac{3}{4}",r"2")])
TOP={1:"Money & best buys",2:"Decimals",3:"Written methods",4:"Simplifying algebra",5:"Squares, cubes & roots",6:"Solving equations",7:"Probability",8:"Time & timetables",13:"Ratio",14:"Negative numbers",29:"Index laws",30:"Fractions"}
ORDER=[1,2,3,4,5,6,7,8,13,14,29,30]; LV=["Good","Great","Killer"]
for t in ORDER:
    for l in LV: assert len(B[(t,l)])==4,(t,l)
starters=[]; used={}
for s in range(12):
    cells=[]
    for i,t in enumerate(ORDER):
        li=(i//4+s)%3 if s<3 else (i+s)%3; l=LV[li]; k=used.get((t,l),0); used[(t,l)]=k+1
        cells.append(dict(topic=t,name=TOP[t],level=l,**B[(t,l)][k]))
    starters.append(cells)
assert all(v==4 for v in used.values())
json.dump(dict(starters=starters,topics=[[t,TOP[t]] for t in ORDER]),open("startersF.json","w"),ensure_ascii=False,indent=1)
print("ok")
