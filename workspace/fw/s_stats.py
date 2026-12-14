from fh import *
from fractions import Fraction as Q
from statistics import mean, median, multimode
import math
S={}
def nn(x):
    x=Q(x).limit_denominator(1000); return str(x.numerator) if x.denominator==1 else (str(float(x)) if 1000%x.denominator==0 or x.denominator in (2,4,5,8,20,25,40) else Fr(x.numerator,x.denominator))
# ---------- Averages
Ls=[[3,5,5,8,9],[2,7,4,7,10],[12,15,11,15,17,14]]
G=[];GA=[]
for l in Ls:
    s=", ".join(map(str,l))
    for w,f in (("mode",lambda l:multimode(l)[0]),("median",median),("mean",mean),("range",lambda l:max(l)-min(l))):
        G.append(f"Find the {w} of {s}"); GA.append(nn(f(l)))
l4=[6,1,8,3,2]
for w,f in (("median",median),("mean",mean),("range",lambda l:max(l)-min(l))): G.append(f"Find the {w} of 6, 1, 8, 3, 2"); GA.append(nn(f(l4)))
G+=["Find the mean of 10, 20, 30","Find the range of 4, 19, 7, 12","Find the mode of red, blue, red, green","Find the median of 9, 3, 6","Find the mean of 2.5, 3.5, 6"]
GA+=["20","15","Red","6","4"]
FT=tbl(["Goals","0","1","2","3","4"],[["Frequency","3","7","5","4","1"]])
FT='<div style="display: flex; flex-direction: column; gap: 4px; align-items: center"><p style="margin: 0; font-size: 12.5px; font-weight: 600">Goals scored in 20 matches</p>'+FT+"</div>"
d=[0]*3+[1]*7+[2]*5+[3]*4+[4]
R=["What is the mode?","What is the range?","How many goals were scored altogether?","Work out the mean number of goals.","The mean of 5 numbers is 8. What is their total?","Four numbers have a mean of 6. Three of them are 4, 5 and 9. Find the fourth.",
   "The mean of 6, 8, x and 10 is 9. Find x.","Find the median of 1.2, 0.8, 1.5, 1.1","Shoe sizes: 4, 5, 5, 6, 6, 6, 7, 8. Find the mode and the median.","What number must be added to 3, 4 and 8 to make the mean 6?",
   "Class A: mean 64, range 30. Class B: mean 58, range 12. Write two comparisons.","Find the median of the goals data in the table."]
RA=[nn(multimode(d)[0]),str(max(d)-min(d)),str(sum(d)),nn(mean(d)),"40","6","12","1.15","Mode 6, median 6","9","A scored higher on average; B’s scores were more consistent (smaller range)",nn(median(d))]
assert mean([6,8,12,10])==9 and mean([3,4,8,9])==6 and median([1.2,0.8,1.5,1.1])==1.15
K=["The mean of 4 numbers is 10. A fifth number is added and the mean becomes 12. Find the fifth number.","Write down five numbers with a mode of 4, a median of 5 and a mean of 6.",
   "The mean age of 3 children is 8. The mean age of 2 adults is 38. Find the mean age of all 5 people.","Ali’s mean score in 4 tests is 72. What must he score in the 5th test to make his mean 75?",
   "Jo’s marks are 12, 15, x and 18. The range is 9, and x is the smallest mark. Find x.","Score 1, 2, 3 have frequencies 3, a, 5. The mean score is 2.2. Find a."]
assert 12*5-40==20 and mean([4,4,5,8,9])==6 and (24+76)/5==20 and 75*5-72*4==87 and Q(3+2*2+15,3+2+5)==Q(22,10)
KA=["20","e.g. 4, 4, 5, 8, 9","20","87","9","a = 2"]
S["f-averages"]=dict(title="Averages & range",cols=(4,2,2),fs=13.5,acols=(5,4,2),codes=("U291 U456","U569 U717","U717 U877"),pre={"R":FT},prew=250,split={"R":4},cols2={"R":2},grow=(1,1.3,1.1),
 ins=("Mean, median, mode and range from a list.","Q21–24 use the table. Then missing values and comparing.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Charts & tables
def icon(x,y,frac,r=8):
    if frac>=1: return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9FB7D9" stroke="#16181D" stroke-width="1.1"/>'
    a=360*frac; e=math.radians(a-90); large=1 if a>180 else 0
    return f'<path d="M{x} {y} L{x} {y-r} A{r} {r} 0 {large} 1 {x+r*math.cos(e):.1f} {y+r*math.sin(e):.1f} Z" fill="#9FB7D9" stroke="#16181D" stroke-width="1.1"/>'
def picto(rows,key,W=230):
    h=24*len(rows)+34; b=""
    for i,(lab,v) in enumerate(rows):
        y=18+i*24; b+=f'<text x="4" y="{y+4}" font-family="Inter, sans-serif" font-size="12" fill="#16181D">{lab}</text>'
        k=0
        while v>0: b+=icon(78+k*20,y,min(1,v)); v-=1; k+=1
        b+=f'<line x1="0" y1="{y+12}" x2="{W}" y2="{y+12}" stroke="#D5D2C6"/>'
    b+=icon(14,h-10,1)+f'<text x="28" y="{h-6}" font-family="Inter, sans-serif" font-size="12" fill="#16181D">{key}</text>'
    return f'<svg viewBox="0 0 {W} {h}" width="100%" style="display: block; max-width: {W}px" role="img" aria-label="Pictogram">{b}</svg>'
def barchart(cats,vals,ymax,step,W=250,H=170,ylab="Number of students"):
    ml,mb,mt=34,30,8; pw=W-ml-6; ph=H-mb-mt; bw=pw/len(cats)
    b="".join(f'<line x1="{ml}" y1="{mt+ph-ph*v/ymax:.1f}" x2="{W-6}" y2="{mt+ph-ph*v/ymax:.1f}" stroke="#E6E3DA"/>' for v in range(1,ymax) if v%step)
    for v in range(0,ymax+1,step):
        y=mt+ph-ph*v/ymax; b+=f'<line x1="{ml}" y1="{y:.1f}" x2="{W-6}" y2="{y:.1f}" stroke="#D5D2C6"/><text x="{ml-4}" y="{y+4:.1f}" font-family="Inter, sans-serif" font-size="11" text-anchor="end" fill="#16181D">{v}</text>'
    for i,(c,v) in enumerate(zip(cats,vals)):
        x=ml+i*bw+bw*0.2; h=ph*v/ymax; b+=f'<rect x="{x:.1f}" y="{mt+ph-h:.1f}" width="{bw*0.6:.1f}" height="{h:.1f}" fill="#9FB7D9" stroke="#16181D" stroke-width="1"/><text x="{x+bw*0.3:.1f}" y="{H-12}" font-family="Inter, sans-serif" font-size="11" text-anchor="middle" fill="#16181D">{c}</text>'
    b+=f'<line x1="{ml}" y1="{mt}" x2="{ml}" y2="{mt+ph}" stroke="#16181D" stroke-width="1.3"/><line x1="{ml}" y1="{mt+ph}" x2="{W-6}" y2="{mt+ph}" stroke="#16181D" stroke-width="1.3"/>'
    return f'<svg viewBox="0 0 {W} {H}" width="100%" style="display: block; max-width: {W}px" role="img" aria-label="Bar chart">{b}</svg>'
PIC=picto([("Monday",4),("Tuesday",2.5),("Wednesday",3),("Thursday",5.5)],"= 4 ice creams")
PIC='<div style="display: flex; flex-direction: column; gap: 4px"><p style="margin: 0; font-size: 12.5px; font-weight: 600">Ice creams sold</p>'+PIC+"</div>"
BAR=barchart(["Apple","Banana","Orange","Grape","Pear"],[8,5,3,6,2],10,2)
BAR='<div style="display: flex; flex-direction: column; gap: 4px"><p style="margin: 0; font-size: 12.5px; font-weight: 600">Favourite fruit</p>'+BAR+"</div>"
TALLY=lambda n: "&nbsp;".join(["<s>||||</s>"]*(n//5)+(["|"*(n%5)] if n%5 else []))
G=["How many ice creams were sold on Monday?","How many on Tuesday?","How many on Wednesday?","How many on Thursday?","How many were sold altogether?","How many more on Thursday than on Tuesday?",
   "Which fruit is the most popular?","How many students chose banana?","How many more chose apple than orange?","How many students are in the survey?"]
GA=["16","10","12","22","60","12","Apple","5","5","24"]
R=[f"Write the frequency for this tally: <span style='font-family: monospace; font-size: 15px'>{TALLY(n)}</span>" for n in (8,12)]+["Draw a tally for 17.","What fraction of the students in the bar chart chose grape?",
   "On Friday 14 ice creams were sold. How many circles should be drawn?","Ten more students choose pear. How tall should the pear bar be now?",
   "Club members: Year 7: 12 boys, 15 girls. Year 8: 9 boys, 14 girls. How many members altogether?","Using the club data, how many more girls than boys?","Using the club data, what fraction of Year 8 members are boys?",
   "In a vertical line chart, the line for ‘3 pets’ is 7 high. What does this mean?","A bar chart scale goes up in 5s. A bar is halfway between 15 and 20. What is its value?","Write down one thing that is wrong with a bar chart whose bars have different widths."]
RA=["8","12","<span style='font-family: monospace'>"+TALLY(17)+"</span>",Fr(6,24)+" = "+Fr(1,4),"3½ circles","12","50","8",Fr(9,23),"7 people have 3 pets","17.5","Bars should all be the same width (otherwise it is misleading)"]
K=["The pictogram key changes to 1 circle = 8 ice creams. How many circles for Thursday now?","What percentage of students chose apple?","Sam says ‘Twice as many chose apple as banana.’ Is he right? Explain.",
   "In the bar chart, how many students would choose pear if the survey was of 120 students in the same proportions?","Ice creams cost £1.50. How much money was taken on Monday and Tuesday together?","Give two reasons why a pictogram can be hard to read accurately."]
KA=["2.75 circles (22 ÷ 8)","33⅓% (8 out of 24)","No: 8 is not twice 5 (it would need 10)","10 (2 out of 24 is "+Fr(1,12)+")","£39 (26 ice creams)","e.g. parts of symbols are hard to judge; a big key hides small differences"]
S["f-charts"]=dict(title="Charts & tables",cols=(2,2,2),fs=13.5,acols=(4,3,2),codes=("U506 U363","U557 U981","U363 U506"),pre={"G":PIC+'<div style="height: 10px"></div>'+BAR},prew=270,grow=(1.6,1.2,1),
 ins=("Q1–6 use the pictogram. Q7–10 use the bar chart.","Tallies, tables and charts.","Interpreting."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Probability
G=["Rolling a 7 on a normal dice.","Getting heads when you flip a coin.","Rolling a number less than 6 on a dice.","The day after Monday is Tuesday.",
   "A dice is rolled. Find P(4).","A dice is rolled. Find P(even number).","A dice is rolled. Find P(number greater than 4).","A coin is flipped. Find P(tails).",
   "A bag has 3 red and 2 blue counters. Find P(red).","Same bag: find P(blue).","Same bag: find P(green).","A spinner has 8 equal parts: 3 red, 4 blue, 1 yellow. Find P(blue).",
   "A letter is picked from MATHS. Find P(vowel).","Cards are numbered 1 to 10. Find P(multiple of 3).","Cards 1 to 10: find P(even).","P(red) = 0.3. Find P(not red).",
   "P(win) = 0.45. Find P(not win).","P(rain) = "+Fr(3,8)+". Find P(no rain).","It will snow in London in July.","A bag has 4 green and 6 yellow counters. Find P(green).","Same bag: find P(yellow).","A dice is rolled. Find P(1 or 2).","A spinner has 5 equal parts numbered 1 to 5. Find P(odd).","P(lose) = 0.8. Find P(not lose)."]
GA=["Impossible","Even chance","Likely","Certain",Fr(1,6),Fr(1,2),Fr(2,6)+" = "+Fr(1,3),Fr(1,2),Fr(3,5),Fr(2,5),"0",Fr(4,8)+" = "+Fr(1,2),Fr(1,5),Fr(3,10),Fr(5,10)+" = "+Fr(1,2),"0.7","0.55",Fr(5,8),"Unlikely",Fr(4,10)+" = "+Fr(2,5),Fr(6,10)+" = "+Fr(3,5),Fr(2,6)+" = "+Fr(1,3),Fr(3,5),"0.2"] 
T1=tbl(["Colour","Red","Blue","Green"],[["P","0.2","0.35",""]],fs=11.5)
T2=tbl(["Number","1","2","3","4"],[["P","0.1","0.3","0.25",""]],fs=11.5)
PT='<div style="display: flex; flex-direction: column; gap: 6px; align-items: center"><p style="margin: 0; font-size: 12px; font-weight: 600">Spinner A</p>'+T1+'<p style="margin: 0; font-size: 12px; font-weight: 600">Spinner B</p>'+T2+"</div>"
R=["Spinner A lands on red, blue or green. Find P(green).","Spinner B is numbered 1 to 4. Find P(4).","P(A) = x, P(B) = 2x, P(C) = 0.4. These are the only outcomes. Find x.",
   "A bag has 20 counters: 5 red, 8 blue, the rest yellow. Find P(yellow).","Same bag: find P(red or blue).","A dice is rolled. Find P(not a 6).",
   "A bag has only red and blue counters. P(red) = "+Fr(3,7)+". Find P(blue).","A letter is picked from PROBABILITY. Find P(B).","Jo says P(rain) = 0.6 and P(no rain) = 0.5. Explain why she is wrong.",
   "Cards 1 to 20. Find P(square number).","A box has 4 milk, 3 dark and 5 white chocolates. Find P(not dark).","Which is more likely: a 6 on a dice, or a head on a coin? Explain."]
RA=["0.45","0.35","0.2",Fr(7,20),Fr(13,20),Fr(5,6),Fr(4,7),Fr(2,11),"They add to 1.1, but they must add to 1",Fr(4,20)+" = "+Fr(1,5),Fr(9,12)+" = "+Fr(3,4),"A head ("+Fr(1,2)+" &gt; "+Fr(1,6)+")"]
K=["P(red) = x, P(blue) = x, P(green) = 2x, P(yellow) = 0.2. Find P(green).","A bag has 4 red and 6 blue counters. 2 more red counters are added. Find P(red) now.","A bag has only red and blue counters. P(red) = 0.4. There are 18 blue counters. How many red?",
   "Two coins are flipped. List all the outcomes. Find P(two heads).","A spinner numbered 1 to 5 is spun and a coin is flipped. How many outcomes are there?","A bag has 3 red counters and some blue. P(red) = "+Fr(1,5)+". How many blue counters are there?"]
KA=["0.4 (x = 0.2)",Fr(6,12)+" = "+Fr(1,2),"12 (30 counters)","HH, HT, TH, TT; "+Fr(1,4),"10","12"]
S["f-prob"]=dict(title="Probability",pages=[("G",),("R","K")],pre={"R":PT},prew=200,split={"R":3},cols2={"R":3},cols=(4,3,2),fs=14,acols=(4,4,2),codes=("U803 U408","U683 U408","U683 U104"),grow=(1,1.2,1.05),
 ins=("Q1–4 and Q19: impossible, unlikely, even chance, likely or certain? Then write probabilities as fractions. P(not) = 1 − P.","Probabilities add up to 1. Q25–26 use the tables.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
