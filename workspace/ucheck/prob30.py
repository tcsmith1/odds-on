"""30-mark version: same 10 questions, trimmed parts. Answers checked in prob.py."""
import prob
from prob import fr, tbl
SUFFIX = "-30-marks"
Q = [
 ("Good", [2,1], f"""
  <p>Spinner A is numbered 1, 2 and 3. Spinner B is numbered 1, 2, 3 and 4. Both spinners are fair.</p>
  <p>Both spinners are spun and the two scores are <b>multiplied</b> together.</p>
  <div class="part"><span>(a)</span><div>Complete the table to show all the possible outcomes.</div><span class="mk">[2 marks]</span></div>
  {tbl([["×","1","2","3","4"],["1","1","2","",""],["2","","","",""],["3","","","","12"]], [70,70,70,70,70])}
  <div class="part"><span>(b)</span><div>Work out the probability that the score is an even number.</div><span class="mk">[1 mark]</span></div>
  <div class="ans">Answer</div>"""),
 ("Good", [2,1], f"""
  <p>A bag contains red, blue, green and white counters only. A counter is taken from the bag at random.</p>
  {tbl([["Colour","Red","Blue","Green","White"],["Probability","0.3","0.25","",""]], [120,80,80,80,80])}
  <p>The probability of green is the same as the probability of white.</p>
  <div class="part"><span>(a)</span><div>Work out the probability of white.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer</div>
  <div class="part"><span>(b)</span><div>A counter is taken at random and then replaced. This is done 80 times.<br>Work out an estimate for the number of times a blue counter is taken.</div><span class="mk">[1 mark]</span></div>
  <div class="ans">Answer</div>"""),
 ("Good", [2], f"""
  <p>A box contains 4 red pens, 6 blue pens and some black pens.</p>
  <p>A pen is taken from the box at random. The probability that it is black is {fr(1,3)}.</p>
  <p>Work out the number of black pens in the box.</p>
  <div class="mkrow"><span class="mk">[2 marks]</span></div>
  <div class="space s2"></div><div class="ans">Answer</div>"""),
 ("Great", [2,1], f"""
  <p>80 students each choose one sport: football, netball or hockey.</p>
  <div class="part"><span>(a)</span><div>Complete the two-way table.</div><span class="mk">[2 marks]</span></div>
  {tbl([["","Football","Netball","Hockey","Total"],["Year 10","18","","9","40"],["Year 11","","11","",""],["Total","35","","","80"]], [100,95,95,95,80])}
  <div class="part"><span>(b)</span><div>A <b>Year 11</b> student is chosen at random.<br>Write down the probability that this student chose netball.</div><span class="mk">[1 mark]</span></div>
  <div class="ans">Answer</div>"""),
 ("Great", [2,1], f"""
  <p>Amy, Ben and Cal each roll the same dice. They record how many times it lands on six.</p>
  {tbl([["","Amy","Ben","Cal"],["Number of rolls","20","50","130"],["Number of sixes","6","11","33"]], [150,90,90,90])}
  <div class="part"><span>(a)</span><div>Use all the results to work out the best estimate of the probability of rolling a six.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer</div>
  <div class="part"><span>(b)</span><div>Cal says, "The dice is fair."<br>Is he correct? Give a reason for your answer.</div><span class="mk">[1 mark]</span></div>
  <div class="lines"><div></div><div></div></div>"""),
 ("Great", [3], f"""
  <p>At a school fair, it costs 50p to spin a wheel once.</p>
  {tbl([["Prize","£2","£1","Nothing"],["Probability","0.1","0.2","0.7"]], [130,95,95,95])}
  <p>The wheel is spun 200 times. Work out an estimate of the profit the school makes.</p>
  <div class="mkrow"><span class="mk">[3 marks]</span></div>
  <div class="space s3"></div><div class="ans">Answer £</div>"""),
 ("Killer", [2,2], f"""
  <p>The probability that Tom's train is late on any day is 0.15. Whether it is late on one day is independent of any other day.</p>
  <p>Tom catches the train on Monday and on Tuesday.</p>
  <div class="part"><span>(a)</span><div>Work out the probability that the train is late on exactly one of the two days.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer</div>
  <div class="part"><span>(b)</span><div>Work out the probability that the train is late on at least one of the two days.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer</div>"""),
 ("Killer", [3], f"""
  <p>Box X contains green and yellow counters in the ratio 3 : 2</p>
  <p>Box Y contains green and yellow counters in the ratio 1 : 3</p>
  <p>In a game, one counter is taken at random from each box. Both counters are then put back.<br>The game is won if <b>both</b> counters are yellow.</p>
  <p>Jo plays the game a number of times. She wins 45 times.<br>Work out an estimate for the number of times Jo played the game.</p>
  <div class="mkrow"><span class="mk">[3 marks]</span></div>
  <div class="space s3"></div><div class="ans">Answer</div>"""),
 ("Killer", [2,1], f"""
  <p>A biased spinner can land on 1, 2, 3 or 4. The table shows some information about the probabilities.</p>
  {tbl([["Number","1","2","3","4"],["Probability","x","2x","3x","0.4"]], [120,80,80,80,80])}
  <div class="part"><span>(a)</span><div>Work out the value of x.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer &nbsp; x =</div>
  <div class="part"><span>(b)</span><div>The spinner is spun 150 times.<br>Work out an estimate for the number of times it lands on 3.</div><span class="mk">[1 mark]</span></div>
  <div class="ans">Answer</div>"""),
 ("Killer", [1,2], f"""
  <p>A password is one of the letters A, B, C, D or E, followed by two digits.<br>Each digit can be any number from 0 to 9. Digits can be repeated. For example, C07 and A55 are both passwords.</p>
  <div class="part"><span>(a)</span><div>Work out how many different passwords are possible.</div><span class="mk">[1 mark]</span></div>
  <div class="ans">Answer</div>
  <div class="part"><span>(b)</span><div>A password is chosen at random.<br>Work out the probability that it starts with a vowel and ends with 0.</div><span class="mk">[2 marks]</span></div>
  <div class="space s1"></div><div class="ans">Answer</div>"""),
]
assert sum(sum(q[1]) for q in Q) == 30
MS = [
 (1,"(a)","1 2 3 4 / 2 4 6 8 / 3 6 9 12","2","B2 all correct. B1 for at least 6 correct."),
 (1,"(b)",fr(8,12)+" or "+fr(2,3),"1","Accept equivalent fractions, decimals (0.67 or better) or percentages. Ft their table."),
 (2,"(a)","0.225","2","M1 1 − 0.3 − 0.25 (= 0.45). A1 0.225."),
 (2,"(b)","20","1","B1 cao."),
 (3,"","5","2",f"M1 4 + 6 = 10 is {fr(2,3)} of the pens, or b ÷ (10 + b) = {fr(1,3)}. A1 5."),
 (4,"(a)","Y10: 13 netball. Y11: 17, 11, 12, total 40. Totals: 35, 24, 21, 80","2","B2 all correct. B1 for at least 4 correct."),
 (4,"(b)",fr(11,40),"1","Denominator must be 40 (the Year 11 total)."),
 (5,"(a)",fr(50,200)+" = 0.25","2","M1 (6 + 11 + 33) ÷ (20 + 50 + 130). A1 0.25 oe."),
 (5,"(b)","No: 0.25 is much higher than "+fr(1,6)+", and there were 200 rolls","1","Must compare with "+fr(1,6)+" (≈ 0.17) and refer to the large number of rolls."),
 (6,"","£20","3","M1 200 × 0.5 = £100. M1 0.1 × 200 × 2 + 0.2 × 200 × 1 (= £80). A1 £20."),
 (7,"(a)","0.255","2","M1 0.15 × 0.85 (= 0.1275) or 2 × 0.15 × 0.85. A1 0.255."),
 (7,"(b)","0.2775","2","M1 1 − 0.85² or 0.0225 + 0.255. A1 0.2775. Ft their (a)."),
 (8,"","150","3",f"M1 {fr(2,5)} or {fr(3,4)} seen. M1 45 ÷ ({fr(2,5)} × {fr(3,4)}) or 45 ÷ {fr(3,10)}. A1 150."),
 (9,"(a)","0.1","2","M1 x + 2x + 3x + 0.4 = 1 or 6x = 0.6. A1 0.1."),
 (9,"(b)","45","1","B1 ft 3 × their x × 150."),
 (10,"(a)","500","1","B1 cao."),
 (10,"(b)",fr(1,25),"2",f"M1 {fr(2,5)} or {fr(1,10)} seen, or 20 passwords out of 500. A1 {fr(1,25)} oe."),
]
assert sum(int(m[3]) for m in MS) == 30
