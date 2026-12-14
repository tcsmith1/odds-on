"""Unit check: Higher Top 30 No. 1 Probability essentials. 10 exam-style questions, 40 marks. All answers checked."""
from fractions import Fraction as Fr
# Q1 products of 1-3 spinner and 1-4 spinner
prods = [a*b for a in (1,2,3) for b in (1,2,3,4)]
assert Fr(sum(p % 2 == 0 for p in prods), 12) == Fr(2,3) and Fr(sum(p > 6 for p in prods), 12) == Fr(1,4)
# Q2
w = (1 - 0.3 - 0.25)/2; assert abs(w - 0.225) < 1e-12 and 0.25*80 == 20
# Q3 4 red, 6 blue, b black, P(black)=1/3
b = 5; assert Fr(b, 10 + b) == Fr(1,3) and Fr(11,15) == Fr(6 + b, 15)
# Q4 two-way
y10 = dict(F=18, N=13, H=9); y11 = dict(F=17, N=11, H=12)
assert sum(y10.values()) == 40 and sum(y11.values()) == 40 and y10["F"] + y11["F"] == 35
assert Fr(y10["H"] + y11["H"], 80) == Fr(21,80) and Fr(11,40) == Fr(y11["N"], 40)
# Q5 relative frequency
assert 6 + 11 + 33 == 50 and 20 + 50 + 130 == 200 and Fr(50,200) == Fr(1,4) and Fr(1,4)*600 == 150
# Q6 game
assert 200*0.5 - (0.1*200*2 + 0.2*200*1) == 20
# Q7
assert round(0.15**2, 6) == 0.0225 and round(2*0.15*0.85, 6) == 0.255 and round(1 - 0.85**2, 6) == 0.2775
# Q8
pw = Fr(2,5)*Fr(3,4); assert pw == Fr(3,10) and 45 / pw == 150
# Q9
x = Fr(6,10)/6; assert x == Fr(1,10) and 3*x*150 == 45
# Q10
assert 5*10*10 == 500 and Fr(2,5)*Fr(1,10) == Fr(1,25)

def fr(a, b): return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'
def tbl(rows, widths=None, head_row=True, head_col=True, cls=""):
    h = f'<table class="t {cls}">'
    for i, r in enumerate(rows):
        h += "<tr>" + "".join(
            f'<td class="{"h" if (i == 0 and head_row) or (j == 0 and head_col) else ""}"{f" style=width:{widths[j]}px" if widths else ""}>{c}</td>'
            for j, c in enumerate(r)) + "</tr>"
    return h + "</table>"

Q = [  # (level, marks per part, html)
 ("Good", [2,1,1], f"""
  <p>Spinner A is numbered 1, 2 and 3. Spinner B is numbered 1, 2, 3 and 4. Both spinners are fair.</p>
  <p>Both spinners are spun and the two scores are <b>multiplied</b> together.</p>
  <div class="part"><span>(a)</span><div>Complete the table to show all the possible outcomes.</div><span class="mk">[2 marks]</span></div>
  {tbl([["×","1","2","3","4"],["1","1","2","",""],["2","","","",""],["3","","","","12"]], [70,70,70,70,70], cls="mid")}
  <div class="part"><span>(b)</span><div>Work out the probability that the score is an even number.</div><span class="mk">[1 mark]</span></div>
  <div class="ans">Answer</div>
  <div class="part"><span>(c)</span><div>Work out the probability that the score is greater than 6.</div><span class="mk">[1 mark]</span></div>
  <div class="ans">Answer</div>"""),
 ("Good", [2,2], f"""
  <p>A bag contains red, blue, green and white counters only.</p>
  <p>A counter is taken from the bag at random. The table shows some of the probabilities.</p>
  {tbl([["Colour","Red","Blue","Green","White"],["Probability","0.3","0.25","",""]], [120,80,80,80,80], head_col=True)}
  <p>The probability of green is the same as the probability of white.</p>
  <div class="part"><span>(a)</span><div>Work out the probability of white.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer</div>
  <div class="part"><span>(b)</span><div>A counter is taken at random and then replaced. This is done 80 times.<br>Work out an estimate for the number of times a blue counter is taken.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer</div>"""),
 ("Good", [2,1], f"""
  <p>A box contains 4 red pens, 6 blue pens and some black pens.</p>
  <p>A pen is taken from the box at random. The probability that it is black is {fr(1,3)}.</p>
  <div class="part"><span>(a)</span><div>Work out the number of black pens in the box.</div><span class="mk">[2 marks]</span></div>
  <div class="space s2"></div><div class="ans">Answer</div>
  <div class="part"><span>(b)</span><div>Work out the probability that the pen is <b>not</b> red.</div><span class="mk">[1 mark]</span></div>
  <div class="ans">Answer</div>"""),
 ("Great", [2,1,1], f"""
  <p>80 students each choose one sport: football, netball or hockey.</p>
  <div class="part"><span>(a)</span><div>Complete the two-way table.</div><span class="mk">[2 marks]</span></div>
  {tbl([["","Football","Netball","Hockey","Total"],["Year 10","18","","9","40"],["Year 11","","11","",""],["Total","35","","","80"]], [100,95,95,95,80])}
  <div class="part"><span>(b)</span><div>One of the 80 students is chosen at random.<br>Write down the probability that this student chose hockey.</div><span class="mk">[1 mark]</span></div>
  <div class="ans">Answer</div>
  <div class="part"><span>(c)</span><div>A <b>Year 11</b> student is chosen at random.<br>Write down the probability that this student chose netball.</div><span class="mk">[1 mark]</span></div>
  <div class="ans">Answer</div>"""),
 ("Great", [1,2,1], f"""
  <p>Amy, Ben and Cal each roll the same dice. They record how many times it lands on six.</p>
  {tbl([["","Amy","Ben","Cal"],["Number of rolls","20","50","130"],["Number of sixes","6","11","33"]], [150,90,90,90])}
  <div class="part"><span>(a)</span><div>Whose results give the most reliable estimate of the probability of rolling a six?<br>Give a reason for your answer.</div><span class="mk">[1 mark]</span></div>
  <div class="lines"><div></div><div></div></div>
  <div class="part"><span>(b)</span><div>Use all the results to work out the best estimate of the probability of rolling a six.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer</div>
  <div class="part"><span>(c)</span><div>Cal says, "The dice is fair."<br>Is he correct? Give a reason for your answer.</div><span class="mk">[1 mark]</span></div>
  <div class="lines"><div></div><div></div></div>"""),
 ("Great", [4], f"""
  <p>At a school fair, it costs 50p to spin a wheel once.</p>
  {tbl([["Prize","£2","£1","Nothing"],["Probability","0.1","0.2","0.7"]], [130,95,95,95])}
  <p>The wheel is spun 200 times.</p>
  <p>Work out an estimate of the profit the school makes.</p>
  <div class="mkrow"><span class="mk">[4 marks]</span></div>
  <div class="space s3"></div><div class="ans">Answer £</div>"""),
 ("Killer", [1,2,2], f"""
  <p>The probability that Tom's train is late on any day is 0.15. Whether it is late on one day is independent of any other day.</p>
  <p>Tom catches the train on Monday and on Tuesday.</p>
  <div class="part"><span>(a)</span><div>Work out the probability that the train is late on both days.</div><span class="mk">[1 mark]</span></div>
  <div class="ans">Answer</div>
  <div class="part"><span>(b)</span><div>Work out the probability that the train is late on exactly one of the two days.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer</div>
  <div class="part"><span>(c)</span><div>Work out the probability that the train is late on at least one of the two days.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer</div>"""),
 ("Killer", [2,2], f"""
  <p>Box X contains green and yellow counters in the ratio 3 : 2</p>
  <p>Box Y contains green and yellow counters in the ratio 1 : 3</p>
  <p>In a game, one counter is taken at random from each box. Both counters are then put back.<br>The game is won if <b>both</b> counters are yellow.</p>
  <div class="part"><span>(a)</span><div>Work out the probability of winning the game.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer</div>
  <div class="part"><span>(b)</span><div>Jo plays the game a number of times. She wins 45 times.<br>Work out an estimate for the number of times Jo played the game.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer</div>"""),
 ("Killer", [2,2], f"""
  <p>A biased spinner can land on 1, 2, 3 or 4. The table shows some information about the probabilities.</p>
  {tbl([["Number","1","2","3","4"],["Probability","x","2x","3x","0.4"]], [120,80,80,80,80])}
  <div class="part"><span>(a)</span><div>Work out the value of x.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer &nbsp; x =</div>
  <div class="part"><span>(b)</span><div>The spinner is spun 150 times.<br>Work out an estimate for the number of times it lands on 3.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer</div>"""),
 ("Killer", [2,2], f"""
  <p>A password is one of the letters A, B, C, D or E, followed by two digits.<br>Each digit can be any number from 0 to 9. Digits can be repeated.</p>
  <p>For example, C07 and A55 are both passwords.</p>
  <div class="part"><span>(a)</span><div>Work out how many different passwords are possible.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer</div>
  <div class="part"><span>(b)</span><div>A password is chosen at random.<br>Work out the probability that it starts with a vowel and ends with 0.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer</div>"""),
]
MARKS = [sum(q[1]) for q in Q]
assert sum(MARKS) == 40, sum(MARKS)

MS = [  # q, part, answer, marks, guidance
 (1,"(a)","1 2 3 4 / 2 4 6 8 / 3 6 9 12","2","B2 all correct. B1 for at least 6 correct."),
 (1,"(b)",fr(8,12)+" or "+fr(2,3),"1","Accept equivalent fractions, decimals (0.67 or better) or percentages."),
 (1,"(c)",fr(3,12)+" or "+fr(1,4),"1","Ft their table."),
 (2,"(a)","0.225","2","M1 1 − 0.3 − 0.25 (= 0.45). A1 0.225."),
 (2,"(b)","20","2","M1 0.25 × 80. A1 20."),
 (3,"(a)","5","2",f"M1 4 + 6 = 10 is {fr(2,3)} of the pens, or b ÷ (10 + b) = {fr(1,3)}. A1 5."),
 (3,"(b)",fr(11,15),"1","Ft their (a): (6 + their b) ÷ (10 + their b)."),
 (4,"(a)","Y10: 13 netball. Y11: 17, 11, 12, total 40. Totals: 35, 24, 21, 80","2","B2 all correct. B1 for at least 4 correct."),
 (4,"(b)",fr(21,80),"1","Ft their table."),
 (4,"(c)",fr(11,40),"1","Denominator must be 40 (the Year 11 total)."),
 (5,"(a)","Cal: he rolled the dice the most times","1","Must mention most rolls or trials."),
 (5,"(b)",fr(50,200)+" = 0.25","2","M1 (6 + 11 + 33) ÷ (20 + 50 + 130). A1 0.25 oe."),
 (5,"(c)","No: 0.25 is much higher than "+fr(1,6)+", and there were 200 rolls","1","Must compare with "+fr(1,6)+" (≈ 0.17) and refer to the large number of rolls."),
 (6,"","£20","4","M1 200 × 0.5 = £100 taken. M1 0.1 × 200 × 2 = £40 or 0.2 × 200 × 1 = £40. M1 100 − (40 + 40). A1 £20."),
 (7,"(a)","0.0225","1",""),
 (7,"(b)","0.255","2","M1 0.15 × 0.85 (= 0.1275) or 2 × 0.15 × 0.85. A1 0.255."),
 (7,"(c)","0.2775","2","M1 1 − 0.85² or 0.0225 + 0.255. A1 0.2775. Ft their (a) and (b)."),
 (8,"(a)",fr(3,10),"2",f"M1 {fr(2,5)} × {fr(3,4)}. A1 {fr(6,20)} or {fr(3,10)} oe."),
 (8,"(b)","150","2","M1 45 ÷ their (a). A1 150."),
 (9,"(a)","0.1","2","M1 x + 2x + 3x + 0.4 = 1 or 6x = 0.6. A1 0.1."),
 (9,"(b)","45","2","M1 3 × their x × 150. A1 45."),
 (10,"(a)","500","2","M1 5 × 10 × 10. A1 500."),
 (10,"(b)",fr(1,25),"2",f"M1 {fr(2,5)} or {fr(1,10)} seen, or 2 × 10 = 20 passwords out of 500. A1 {fr(1,25)} or {fr(20,500)} oe."),
]
assert sum(int(m[3]) for m in MS) == 40
