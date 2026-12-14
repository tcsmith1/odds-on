from fractions import Fraction as Fr
from bgen import T
from fh import frac
from draw import pie, scatter, linegraph, side
TIER="H"; S={}
P=pie([("Bus 150°",150),("Walk 90°",90),("Car 72°",72),("Cycle 48°",48)],W=210,H=170,r=64,label="Pie chart: bus 150, walk 90, car 72, cycle 48 degrees")
assert 150+90+72+48==360 and 60*120/360==20 and 15/60*360==90 and 18*360/48==135 and 32*90/360==8 and 40*90/360==10 and Fr(3,9)*360==120
pc=T("Pie charts","S2",["pie_charts"],"U508 U172",
 G=[("In a pie chart of 60 students' favourite sports, football has an angle of 120°. How many chose football?","120/360 × 60 = 20"),
    ("15 out of 60 people chose tennis. What angle should tennis have in a pie chart?","15/60 × 360 = 90°")],
 R=[("The pie chart shows how students travel to school. 18 students cycle. How many students are there altogether?<br>"+P,"48° is 18 students: 360 ÷ 48 × 18 = 135"),
    ("Use the pie chart in Q3. What fraction of the students walk?",frac(Fr(1,4)))],
 K=[("Class A has 32 students and class B has 40. In both classes' pie charts, 'walk' has an angle of 90°. Dev says the same number of students walk in each class. Is he right?","No: 8 walk in A, 10 walk in B"),
    ("In a survey, tea : coffee : juice = 4 : 3 : 2. Work out the angle for coffee in a pie chart.",frac(Fr(3,9))+" × 360 = 120°")],grow=(0.7,1.8,0.8))
pts=[(1,18),(2,15),(3,13),(4,11),(5,9.5),(6,8),(7,6.5),(8,5),(3,6),(5,10),(6,7.5),(2,16)]
SC=scatter(pts,(0,10,2,1),(0,20,5,1),"Age of car (years)","Value (£1000s)",W=220,H=150)
g=(5-17.5)/7; c=17.5-g
assert round(g,2)==-1.79 and round(c,1)==19.3
sc=T("Scatter graphs","S6",["scatter"],"U277 U128",
 G=[("Describe the correlation shown.<br>"+SC,"Negative correlation"),("Which point does not fit the pattern?","(3, 6)")],
 R=[("Draw a line of best fit. Estimate the value of a car that is 4½ years old.","About £10 000 (accept £9 000 to £11 000)"),
    ("Explain why your estimate in Q9 should be fairly reliable.","4½ years is inside the data range (interpolation), and the correlation is strong")],
 K=[("Raj uses the line to estimate the value of a 15-year-old car. Give two reasons why this is unreliable.","It is outside the data (extrapolation); the line would give a value below zero"),
    ("A line of best fit passes through (1, 17.5) and (8, 5). Find its equation. What does the gradient mean?","y ≈ −1.79x + 19.3: a car loses about £1 790 of value each year")],grow=(1.9,0.8,0.9),weight=1.1)
v=[12,18,25,15,14,21,29,17]; LG=linegraph(v,["Q1","Q2","Q3","Q4"]*2,(0,30,10,5),"Quarter (2024, then 2025)","Sales (£1000s)",W=250,H=150)
assert (29-25)/25==0.16 and sum(v[4:])/4==20.25 and round((81-70)/70*100,1)==15.7
ts=T("Time series","S2",["time_series"],"U590 U193",
 G=[("Describe the seasonal pattern in the sales.<br>"+LG,"Lowest in Q1, rising to a peak in Q3, falling in Q4"),("What were the sales in Q2 2025?","£21 000")],
 R=[("Work out the percentage increase in sales from Q3 2024 to Q3 2025.","4 ÷ 25 = 16%"),("Work out the mean quarterly sales in 2025.","81 ÷ 4 = £20 250")],
 K=[("Work out the percentage increase in total yearly sales from 2024 to 2025, to 1 d.p.","70 to 81: 15.7%"),
    ("Predict the sales for Q1 2026. Give one reason why your prediction might be wrong.","About £16 000 (Q1 rose by £2 000); the trend may not continue")],grow=(1.9,0.8,0.9),weight=1.1)
assert 600/1000*50==30 and 60*80/12==400 and 3/50*12000==720
sm=T("Sampling","S1",["sampling"],"U162",
 G=[("What is the difference between a random sample and a biased sample?","Random: everyone has an equal chance of being chosen. Biased: some groups are more likely to be chosen"),
    ("Give one advantage of taking a sample rather than asking everyone.","Quicker and cheaper")],
 R=[("A school has 400 boys and 600 girls. A sample of 50 has boys and girls in the same proportion. How many girls are in the sample?","600/1000 × 50 = 30"),
    ("Ben asks people leaving a gym how often they exercise, to estimate for his whole town. Why is his sample biased?","People at a gym exercise more than most people")],
 K=[("60 fish are caught, tagged and released. Later, 80 fish are caught and 12 of them are tagged. Estimate the number of fish in the lake.","60 × 80 ÷ 12 = 400"),
    ("In a sample of 50 bulbs, 3 are faulty. A factory makes 12 000 bulbs a day. Estimate the number of faulty bulbs. State one assumption.","720; the sample is random and represents all the bulbs")],grow=(1,1,1),weight=0.9)
S["H4"]=dict(title="Pie charts, scatter graphs & sampling",pages=[[pc,sc],[ts,sm]])
