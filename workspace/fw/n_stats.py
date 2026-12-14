from fh import *
from fgen import B
import s_stats as o1, s_p2b as o2
from fractions import Fraction as Q
from statistics import mean, median, multimode
from geo import motion
S={}
def nn(x):
    x=Q(x).limit_denominator(1000); return str(x.numerator) if x.denominator==1 else (str(float(x)) if x.denominator in (2,4,5,8,10,20,25,40,50,100) else Fr(x.numerator,x.denominator))
cap=lambda t,s_: f'<div style="display: flex; flex-direction: column; gap: 4px; align-items: center"><p style="margin: 0; font-size: 12px; font-weight: 600">{t}</p>{s_}</div>'
# ---------- Averages
Ls=[[3,5,5,8,9],[2,7,4,7,10],[12,15,11,15,17,14],[6,1,8,3,2,4]]
G=[];GA=[]
for l in Ls:
    s_=", ".join(map(str,l))
    for w,f in (("mode",lambda l:multimode(l)[0] if len(multimode(l))==1 else None),("median",median),("mean",mean),("range",lambda l:max(l)-min(l))):
        v=f(l)
        if v is None: continue
        G.append(f"{w.capitalize()} of {s_}"); GA.append(nn(v))
G+=["Mean of 10, 20, 30","Range of 4, 19, 7, 12","Mode of red, blue, red, green","Median of 9, 3, 6","Mean of 2.5, 3.5, 6","Median of 4, 8, 1, 9, 3, 7, 5","Range of −3, 5, 2, −1","Mean of 7, 7, 7, 11"]
GA+=["20","15","Red","6","4","5","8","8"]
FT=cap("Goals scored in 20 matches",tbl(["Goals","0","1","2","3","4"],[["Frequency","3","7","5","4","1"]],fs=12))
d=[0]*3+[1]*7+[2]*5+[3]*4+[4]
R=["Mode?","Range?","Total goals scored?","Mean number of goals?","Median number of goals?","In what fraction of matches were 3 or more goals scored?",
   "The mean of 5 numbers is 8. What is their total?","Four numbers have mean 6. Three are 4, 5 and 9. Find the fourth.","The mean of 6, 8, x and 10 is 9. Find x.","Median of 1.2, 0.8, 1.5, 1.1","Shoe sizes 4, 5, 5, 6, 6, 6, 7, 8: mode and median?","Add one number to 3, 4, 8 to make the mean 6.",
   "Class A: mean 64, range 30. Class B: mean 58, range 12. Make two comparisons.","Write 5 numbers with mean 6 and range 0.","Write 4 numbers with median 5 and mode 3.","One house costs far more than the rest. Which average is best for typical price? Why?","Six numbers have mean 10. One number, 25, is removed. Find the new mean.","The mean of 3 numbers is 12. Two are 9 and 15. Find the third."]
RA=[nn(multimode(d)[0]),"4","33","1.65","1.5",Fr(5,20)+" = "+Fr(1,4),"40","6","12","1.15","Mode 6, median 6","9","A scored higher on average; B was more consistent","6, 6, 6, 6, 6","e.g. 3, 3, 7, 8","The median: the mean is pulled up by the expensive house","7","12"]
assert sum(d)==33 and len(d)==20 and median(d)==1.5 and (60-25)/5==7
K=["The mean of 4 numbers is 10. A fifth number is added and the mean becomes 12. Find the fifth number.","Write down five whole numbers with a mode of 4, a median of 5 and a mean of 6.",
   "The mean age of 3 children is 8. The mean age of 2 adults is 38. Find the mean age of all 5 people.","Ali’s mean in 4 tests is 72. What must he score in the 5th test to make his mean 75?",
   "Jo’s marks are 12, 15, x and 18. The range is 9 and x is the smallest mark. Find x and the mean.","Scores 1, 2, 3 have frequencies 3, a, 5. The mean score is 2.2. Find a.",
   "20 boys have a mean height of 165 cm. 15 girls have a mean of 158 cm. Find the mean height of all 35.","5 is added to every number in a set. What happens to the mean and to the range?",
   "Three whole numbers have mean 10, median 9 and range 9. Find them.","Team A’s mean is 2.1 goals in 10 games. Team B scores 2, 0, 3, 1, 4, 2, 2, 1. Which team has the higher mean?"]
assert 60-40==20 and mean([4,4,5,8,9])==6 and (24+76)/5==20 and 75*5-72*4==87 and Q(3+2*2+15,3+2+5)==Q(22,10) and (20*165+15*158)/35==162 and sorted([6,9,15])==[6,9,15] and sum([6,9,15])==30 and sum([2,0,3,1,4,2,2,1])==15
KA=["20","e.g. 4, 4, 5, 8, 9","20","87","x = 9; mean 13.5","a = 2","162 cm","The mean goes up by 5; the range stays the same","6, 9, 15","Team A (2.1 against 1.875)"]
S["f-averages"]=dict(title="Averages & range",fs=12,pages=[[B("Good",G,GA,"Mean, median, mode and range from lists.","U291 U456",cols=5),B("Great",R[:16],RA[:16],"Q24–29 use the table. Then missing values and comparing.","U569 U717",cols=3,pre=FT,prew=230,split=6,cols2=4,grow=1.05),B("Killer",K,KA,"Exam-style problems.","U717 U877",cols=2,grow=1.15)]])
# ---------- Charts & tables (2 pages, with pie charts)
PIC=cap("Ice creams sold",o1.picto([("Monday",4),("Tuesday",2.5),("Wednesday",3),("Thursday",5.5)],"= 4 ice creams"))
BAR=cap("Favourite fruit",o1.barchart(["Apple","Banana","Orange","Grape","Pear"],[8,5,3,6,2],10,2))
TALLY=lambda n_: "&nbsp;".join(["<s>||||</s>"]*(n_//5)+(["|"*(n_%5)] if n_%5 else []))
G1=["Ice creams sold on Monday?","On Tuesday?","On Wednesday?","On Thursday?","Total sold?","How many more on Thursday than Tuesday?","Most popular fruit?","How many chose banana?","How many more chose apple than orange?","How many people altogether?","What fraction chose grape?","Which fruit did 3 people choose?",
    f"Frequency of <span style='font-family: monospace; font-size: 14px'>{TALLY(8)}</span>?",f"Frequency of <span style='font-family: monospace; font-size: 14px'>{TALLY(12)}</span>?","Write 17 as a tally.","On Friday 14 ice creams were sold. How many circles?","Ten more people choose pear. How tall is the bar now?","Why must all the bars be the same width?"]
GA1=["16","10","12","22","60","12","Apple","5","5","24",Fr(1,4),"Orange","8","12","<span style='font-family: monospace'>"+TALLY(17)+"</span>","3½","12","Otherwise the chart is misleading: wider bars look bigger"]
TW=cap("How students travel to school",tbl(["","Walk","Bus","Car","Total"],[["Boys","15",BOX,"8","40"],["Girls",BOX,"12",BOX,"45"],["Total","35","29",BOX,"85"]],fs=12))
R1=["Copy and complete the two-way table.","How many girls take the bus?","What fraction of the boys walk?","How many students do not walk?","Which way is most popular for girls?","What percentage of all students come by car (1 d.p.)?",
    "Are boys or girls more likely to come by car? Show working.","A bar chart scale goes up in 5s. A bar is halfway between 15 and 20. Its value?","In a vertical line chart the line for ‘3 pets’ is 7 high. What does this mean?","A pictogram key is 1 circle = 6 cars. How many cars do 2¾ circles show?"]
RA1=["Boys bus 17, girls walk 20, girls car 13, car total 21","12",Fr(15,40)+" = "+Fr(3,8),"50","Walk (20)","24.7%","Boys: "+Fr(8,40)+" = 20%, girls "+Fr(13,45)+" ≈ 28.9%, so girls","17.5","7 people have 3 pets","16.5? no: 16½ → 16.5 cars is impossible; 2¾ × 6 = 16.5"]
RA1[6]="Girls: 13 of 45 ≈ 28.9%, boys 8 of 40 = 20%"; RA1[9]="16.5, so the key or count is wrong: check (2¾ × 6 = 16.5)"
R1[9]="A pictogram key is 1 circle = 8 cars. How many cars do 2¾ circles show?"; RA1[9]="22"
PIE=cap("Favourite sport of 24 students",o2.pie([("Football",180),("Rugby",90),("Tennis",60),("Golf",30)]))
G2=["What fraction chose football?","How many chose football?","How many chose rugby?","How many chose tennis?","How many chose golf?","What angle is one student?","Which sport did "+Fr(1,4)+" choose?","How many more chose rugby than golf?"]
GA2=[Fr(1,2),"12","6","4","2","15°","Rugby","4"]
PT=tbl(["Pet","Dog","Cat","Fish","None"],[["Frequency","15","10","5","6"]],fs=12)
R2=["36 people were asked about pets: "+PT+" Angle for dog?","Angle for cat?","Angle for fish?","Angle for none?","A pie chart shows 60 people. Angle for one person?","A pie chart shows 90 people. Angle for 25 people?",
    "A 72° sector is what fraction of the pie?","A pie chart shows 200 people. A sector is 90°. How many people?","A 135° sector is 45 people. How many people in total?","A pie chart shows 120 people. Walking is 105°. How many walk?"]
RA2=["150°","100°","50°","60°","6°","100°",Fr(1,5),"50","120","35"]
K=["School A (300 students): football is 120°. School B (600 students): football is 72°. Which school has more football fans? By how many?","Sam says the 90° sectors in two different pie charts stand for the same number of people. Explain why he could be wrong.",
   "In a pie chart, walking is 3 times the bus sector, and car is 80°. Bus and walking make up the rest. Find the bus angle.","In the ice cream pictogram, the key changes to 1 circle = 8. How many circles are needed for Thursday?",
   "A two-way table shows 60 students: 35 are girls; 18 boys and 20 girls have a dog. How many students do not have a dog?","Ice creams cost £1.50. How much was taken on Monday and Tuesday together?",
   "A bar chart’s vertical axis starts at 40 instead of 0. Why could it be misleading?","In the fruit survey, what percentage chose apple (1 d.p.)? Draw the apple sector angle for a pie chart.",
   "A pie chart of 180 people has sectors 100°, 140° and x°. Find x, and the number of people in that sector.","A pie chart shows how Jo spends £480. Rent is 150°, food 90°, and the rest is savings. How much does she save?"]
KA=["School B, by 20 (120 against 100)","It depends on the total in each pie chart","70° (4 parts = 280°)","2.75 circles","22","£39 (26 ice creams)","Small differences look much bigger","33.3%; 120°","x = 120°; 60 people","£160 (120°)"]
S["f-charts"]=dict(title="Charts, tables & pie charts",fs=12.5,pages=[[B("Good",G1,GA1,"Q1–6 use the pictogram; Q7–12 the bar chart. Then tallies.","U506 U363",cols=2,pre=PIC+'<div style="height: 8px"></div>'+BAR,prew=270,split=12,cols2=3),
   B("Great",R1,RA1,"Q19–25 use the two-way table.","U981 U557",cols=2,pre=TW,prew=300,split=7,cols2=3)],
  [B("Good",G2,GA2,"Pie charts: Q29–36 use the chart. A full turn is 360°.","U508",cols=2,pre=PIE,prew=250),B("Great",R2,RA2,"Working out angles, and reading pie charts.","U172 U508",cols=3),B("Killer",K,KA,"Exam-style problems.","U172 U363",cols=2,grow=1.15)]])
# ---------- Probability (2 pages)
G=["Rolling a 7 on a normal dice.","Getting heads when you flip a coin.","Rolling a number less than 6 on a dice.","The day after Monday is Tuesday.","It will snow in London in July.","Picking a red card from a normal pack of cards.",
   "A dice is rolled. P(4)?","P(even number)?","P(greater than 4)?","A coin is flipped. P(tails)?","A bag has 3 red and 2 blue. P(red)?","Same bag: P(blue)?","Same bag: P(green)?","A spinner has 8 equal parts: 3 red, 4 blue, 1 yellow. P(blue)?",
   "A letter is picked from MATHS. P(vowel)?","Cards 1 to 10: P(multiple of 3)?","Cards 1 to 10: P(even)?","P(red) = 0.3. P(not red)?","P(win) = 0.45. P(not win)?","P(rain) = "+Fr(3,8)+". P(no rain)?","A bag has 4 green and 6 yellow. P(green)?","A dice: P(1 or 2)?",
   "A 5-part spinner, numbers 1 to 5: P(odd)?","P(lose) = 0.8. P(not lose)?","A bag has 2 red, 3 blue and 5 white. P(not white)?","Cards 1 to 20: P(number ending in 5)?","A dice: P(prime number)?","Mark P(heads) on a 0 to 1 scale: what number?"]
GA=["Impossible","Even chance","Likely","Certain","Unlikely","Even chance",Fr(1,6),Fr(1,2),Fr(1,3),Fr(1,2),Fr(3,5),Fr(2,5),"0",Fr(1,2),Fr(1,5),Fr(3,10),Fr(1,2),"0.7","0.55",Fr(5,8),Fr(2,5),Fr(1,3),Fr(3,5),"0.2",Fr(1,2),Fr(1,10),Fr(1,2),"0.5"]
T1=tbl(["Colour","Red","Blue","Green"],[["P","0.2","0.35",""]],fs=11.5); T2=tbl(["Number","1","2","3","4"],[["P","0.1","0.3","0.25",""]],fs=11.5)
PT_='<div style="display: flex; flex-direction: column; gap: 6px; align-items: center"><p style="margin: 0; font-size: 12px; font-weight: 600">Spinner A</p>'+T1+'<p style="margin: 0; font-size: 12px; font-weight: 600">Spinner B</p>'+T2+"</div>"
R=["Spinner A: P(green)?","Spinner B: P(4)?","Spinner B: P(odd number)?","Spinner A: P(not blue)?","P(A) = x, P(B) = 2x, P(C) = 0.4. Find x.","20 counters: 5 red, 8 blue, the rest yellow. P(yellow)?","Same bag: P(red or blue)?","A dice: P(not a 6)?",
   "Only red and blue counters. P(red) = "+Fr(3,7)+". P(blue)?","A letter from PROBABILITY: P(B)?","Jo says P(rain) = 0.6 and P(no rain) = 0.5. Why is she wrong?","Cards 1 to 20: P(square number)?","4 milk, 3 dark and 5 white chocolates. P(not dark)?","More likely: a 6 on a dice, or a head on a coin?",
   "A spinner has P(red) = 0.15. How many reds in 200 spins?","A fair dice is rolled 300 times. How many even numbers expected?","P(late) = 0.05. How many late days in 180?","A coin is flipped 50 times: 28 heads. Relative frequency of heads?"]
RA=["0.45","0.35","0.35","0.65","0.2",Fr(7,20),Fr(13,20),Fr(5,6),Fr(4,7),Fr(2,11),"They must add to 1, but add to 1.1",Fr(1,5),Fr(3,4),"A head ("+Fr(1,2)+" &gt; "+Fr(1,6)+")","30","150","9","0.56"]
K=["P(red) = x, P(blue) = x, P(green) = 2x, P(yellow) = 0.2. Find P(green).","A bag has 4 red and 6 blue. 2 more red are added. Find P(red) now.","Only red and blue counters. P(red) = 0.4. There are 18 blue. How many red?",
   "Two coins are flipped. List all the outcomes. Find P(one head and one tail).","A bag has 3 red and some blue counters. P(red) = "+Fr(1,5)+". How many blue?","A biased spinner: P(1) = 0.3, P(2) = 0.25, P(3) = 0.15, P(4) = x. It is spun 400 times. Estimate how many 4s.",
   "Bag A has 3 red, 2 blue. Bag B has 5 red, 4 blue. Which bag gives the better chance of red? Show working.","A dice is rolled and a coin flipped. Find P(even number and a head).","Sam rolls a dice 60 times and gets twenty 6s. Is the dice fair? Explain.","P(rain on a day) = 0.3. In June (30 days), how many dry days would you expect?"]
KA=["0.4 (x = 0.2)",Fr(6,12)+" = "+Fr(1,2),"12 (30 counters)","HH, HT, TH, TT; "+Fr(2,4)+" = "+Fr(1,2),"12","120 (x = 0.3)","Bag A: "+Fr(3,5)+" = 0.6 &gt; "+Fr(5,9)+" ≈ 0.56",Fr(3,12)+" = "+Fr(1,4),"Probably not: expect about 10 sixes, 20 is a lot more","21"]
S["f-prob"]=dict(title="Probability",fs=13,pages=[[B("Good",G,GA,"Q1–6: impossible, unlikely, even chance, likely or certain? Then write probabilities as fractions. P(not) = 1 − P.","U803 U408",cols=4)],
  [B("Great",R,RA,"Q29–32 use the tables. Probabilities add up to 1. Expected number = probability × trials.","U683 U408 U580",cols=3,pre=PT_,prew=200,split=4,cols2=3),B("Killer",K,KA,"Exam-style problems.","U683 U104",cols=2,grow=1.15)]])
