import re, copy
from helpers import f as Fr
import s_more, s_prob
S={}; CHK=[]
def items(fn):
    t=open(fn).read()
    return [x[1] for x in re.findall(r'<p style="margin: 0; font-size: [\d.]+px; font-weight: 700; min-width: 26px">(\d+)\.</p><div[^>]*>(.*?)</div></div>',t,flags=re.S)]
# ---------- Percentages of amounts: keep Good/Great, new Killer
q=items('project/percentages.dc.html'); a=items('project/percentages-answers.dc.html')
S["percentages"]=dict(title="Percentages of amounts",cols=(4,3,2),fs=13.5,acols=(4,3,2),codes=("U554","U349 U671","U349 U533 U671"),
 ins=("No calculator. Work out.","Calculator: use a multiplier.","Problem solving: deals, successive changes and percentages of percentages. Compound interest is on its own sheet."),
 G=q[:12],GA=a[:12],R=q[12:24],RA=a[12:24],
 K=["Shop A: ⅓ off an £84 coat. Shop B: 30% off an £80 coat, plus £3 delivery. Which is cheaper, and by how much?","A shop takes 25% off, then a further 10% off the sale price. Jo says that is 35% off. Use a £120 item to show she is wrong.",
    "A plumber charges £45 an hour, plus 20% VAT. Find the bill for 3.5 hours.","Ella earns £31 000. She pays no tax on the first £12 570, and 20% on the rest. Find her tax.",
    "35% of the people at a concert are children. 40% of the children are girls. What percentage of the people are girls?","Find 12% of 35% of 2400.",
    "Show that 15% of 80 is the same as 80% of 15. Explain why this always works.","A 600 g bag of rice has 25% extra free. It costs £1.80. A 1 kg bag costs £2.30. Which is better value?",
    "Car insurance is £640. There is a 15% no-claims discount, then 10% off the new price for buying online. Find the price.","£2000 is invested at 3% simple interest. Find the total interest after 4 years.",
    "A tank holds 800 litres. It is 35% full. 120 litres are added. What percentage full is it now?","Council tax of £1850 rises by 3.5%. How much more is paid each year?"],
 KA=["A is cheaper by £3 (£56 against £59)","£120 → £90 → £81, which is 32.5% off","£189","£3686","14%","100.8","Both are 12: x% of y = xy ÷ 100 = y% of x","1 kg bag: 23p per 100 g against 24p","£489.60","£240","50%","£64.75"])
CHK+=[(84*2/3,56),(80*.7+3,59),(120*.75*.9,81),(45*3.5*1.2,189),((31000-12570)*.2,3686),(.35*.4*100,14),(.12*.35*2400,100.8),(180/7.5,24),(640*.85*.9,489.6),(2000*.03*4,240),((280+120)/8,50),(1850*.035,64.75)]
# ---------- Units at Higher level
S["h-units"]=dict(title="Units & conversions",cols=(4,3,2),fs=13.5,acols=(4,3,2),codes=("U388 U497","U248 U468 U388","U663 U468 U256"),
 ins=("Convert. Q11–12: use the rate given.","Area, volume and compound units. Use the conversions given.","Problem solving: convert inside the problem. Show your units."),
 G=["3.5 km to m","450 cm to m","2.3 kg to g","750 ml to litres","2.5 hours to minutes","85 mm to cm","1 h 45 min in hours","Which is longer: 1.2 km or 1150 m?",
    "How many 250 ml glasses can be filled from a 2 litre bottle?","A film starts at 19:40 and lasts 2 h 35 min. When does it end?","£1 = €1.16. Change £50 to euros.","5 miles = 8 km. Change 75 miles to km."],
 GA=["3500 m","4.5 m","2300 g","0.75 litres","150 minutes","8.5 cm","1.75 hours","1.2 km","8 glasses","22:15","€58","120 km"],
 R=["5 m² to cm²","40 000 cm² to m²","3 cm² to mm²","2 m³ to cm³","4500 cm³ to litres (1 litre = 1000 cm³)","2.4 hours in hours and minutes",
    "72 km/h to m/s","15 m/s to km/h","1 inch = 2.54 cm. Change 30 cm to inches.","£1 = $1.27. A book costs $40. Find its price in pounds.","A density of 8 g/cm³ in kg/m³","A rate of 1.5 litres per minute in ml per second"],
 RA=["50 000 cm²","4 m²","300 mm²","2 000 000 cm³","4.5 litres","2 h 24 min","20 m/s","54 km/h","11.8 inches","£31.50","8000 kg/m³","25 ml per second"],
 K=["A tank is 1.2 m by 50 cm by 40 cm. How many litres does it hold?","A tap drips 15 ml per second. How many litres is that per hour?",
    "1 inch = 2.54 cm and 1 foot = 12 inches. Who is taller, Amy (2 m) or Raj (6 feet 6 inches)? By how many cm?","A pool is 25 m by 10 m by 1.5 m. It fills at 50 litres per minute. How many hours does it take?",
    "5 miles = 8 km. A car uses 1 litre of fuel every 16 km. How many litres does it use for 200 miles?","A runner covers 100 m in 12.5 seconds. Find the speed in km/h.",
    "Which is faster: 30 m/s or 100 km/h? Show how you know.","A watch costs £85 in London and $105 in New York. £1 = $1.27. Where is it cheaper, and by how much in pounds?",
    "Ben says 1 m² = 100 cm². Explain his mistake and give the correct value.","A 0.5 m³ tank fills at 5 litres per minute. How long does it take? Give hours and minutes.",
    "1 litre of paint covers 12 m². A wall is 4.5 m by 280 cm. It needs two coats. How much paint is needed?","Gold has density 19.3 g/cm³. Find the mass, in kg, of a 2 cm by 3 cm by 10 cm gold bar."],
 KA=["240 litres","54 litres","Amy, by 1.88 cm (Raj is 198.12 cm)","125 hours (375 000 litres)","20 litres (320 km)","28.8 km/h","30 m/s (100 km/h ≈ 27.8 m/s)","New York, by £2.32 ($105 ≈ £82.68)",
     "1 m = 100 cm, so 1 m² = 100 × 100 = 10 000 cm²","1 hour 40 minutes (500 litres)","2.1 litres (25.2 m²)","1.158 kg"])
CHK+=[(120*50*40/1000,240),(15*3600/1000,54),(78*2.54,198.12),(25*10*1.5*1000/50/60,125),(200/5*8/16,20),(100/12.5*3.6,28.8),(100/3.6,27.78),(105/1.27,82.68),(85-105/1.27,2.32),(500/5,100),(4.5*2.8*2/12,2.1),(60*19.3/1000,1.158),
 (30/2.54,11.8),(40/1.27,31.5),(1500/60,25),(72/3.6,20),(15*3.6,54)]
# ---------- y = mx + c: add table of values and plotting
L=copy.deepcopy(s_more.S["h-lines"])
L["G"]=L["G"][:4]+["Complete the table for y = x − 2:<br>x: −2, 0, 2, 4<br>y: __, __, __, __","Plot y = x − 2 on the grid. Where does it meet line B?"]+L["G"][4:12]+[L["G"][13],L["G"][14]]
L["GA"]=L["GA"][:4]+["−4, −2, 0, 2","A line through (0, −2) and (2, 0); it meets B at (2.5, 0.5)"]+L["GA"][4:12]+[L["GA"][13],L["GA"][14]]
L["split"]={"G":6}; L["cols2"]={"G":5}; L["ins"]=("Q1–6 use the grid. Q7–12: give the gradient and the y-intercept.",)+L["ins"][1:]; L["codes"]=("U741 U669 U315",)+L["codes"][1:]
S["h-lines"]=L
# ---------- Probability essentials
SS='<table style="border-collapse: collapse; font-size: 12.5px; margin: 0 auto">'+"".join("<tr>"+"".join(
  f'<td style="border: 1px solid #16181D; width: 27px; height: 21px; text-align: center; padding: 0; {"font-weight: 700; background: #F2F0EA" if (i==0 or j==0) else ""}">{("+" if i==0 and j==0 else (j if i==0 else (i if j==0 else (i+j if (i,j) in [(1,1),(1,2),(2,1),(6,6),(3,4)] else ""))))}</td>' for j in range(7))+"</tr>" for i in range(7))+'</table>'
SS='<div style="display: flex; flex-direction: column; gap: 4px; align-items: center"><p style="margin: 0; font-size: 12px; font-weight: 600">Two fair dice: total score</p>'+SS+'</div>'
R0=s_prob.S["h-relfreq"]
S["h-relfreq"]=dict(title="Probability essentials",cols=(2,2,2),fs=13,acols=(3,2,2),pages=[("G","R"),("K",)],grow=(1,1,1),split={"G":4},cols2={"G":2},prew=200,pre={"G":SS},
 codes=("U408 U104 U714 U580","U166 U246","U558 U683 U369"),
 ins=("Q1–4 use the sample space diagram. Then listing, and probabilities that add to 1.","Relative frequency, expected outcomes and two-way tables.","AND and OR rules, listing and problem solving. Tree diagrams have their own sheet."),
 G=["Complete the sample space diagram.","Find P(total of 7).","Find P(total of 8).","Find P(the total is a prime number).",
    "A bag has 3 red, 5 blue and 2 green counters. Find P(blue).","P(rain) = 0.65. Find P(no rain).","P(1) = 0.1, P(2) = 0.3, P(3) = 0.25 and P(4) = x. Find x.","A coin is flipped and a spinner (1, 2 or 3) is spun. List all the outcomes.",
    "Use your list from Q8 to find P(head and an odd number).","P(red) = 0.3. A spinner is spun 200 times. Estimate the number of reds.","28 heads in 50 flips. Find the relative frequency of heads.","Which gives a better estimate of P(head): 10 flips or 1000 flips? Why?"],
 GA=["Totals 2 to 12; each row goes up by 1",Fr(6,36)+" = "+Fr(1,6),Fr(5,36),Fr(15,36)+" = "+Fr(5,12),Fr(5,10)+" = "+Fr(1,2),"0.35","0.35","H1, H2, H3, T1, T2, T3",Fr(2,6)+" = "+Fr(1,3),"60","0.56","1000 flips: more trials give a more reliable estimate"],
 R=R0["R"],RA=R0["RA"],
 K=["A and B are independent. P(A) = 0.3 and P(B) = 0.5. Find P(A and B).","A fair coin is flipped and a fair dice is rolled. Find P(head and a 6).","Red and blue are mutually exclusive. P(red) = 0.2 and P(blue) = 0.45. Find P(red or blue).",
    "P(pass theory) = 0.8 and P(pass practical) = 0.6, independently. Find P(passes exactly one).","P(red) = 0.4 on a spinner. It is spun twice. Find P(at least one red).","A fair dice is rolled three times. Find P(no sixes).",
    "A café sells 4 starters, 6 mains and 3 desserts. How many different three-course meals are there?",R0["K"][0],R0["K"][1],R0["K"][2],R0["K"][7],R0["K"][9]],
 KA=["0.15",Fr(1,12),"0.65","0.32 + 0.12 = 0.44","1 − 0.36 = 0.64",Fr(125,216),"72",R0["KA"][0],R0["KA"][1],R0["KA"][2],R0["KA"][7],R0["KA"][9]])
