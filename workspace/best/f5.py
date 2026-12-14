from fractions import Fraction as Fr
from bgen import T
from geo import ptree
from draw import scatter, linegraph, side
from fh import frac
TIER="F"; S={}
F=lambda n,d:frac(Fr(n,d))
tr=ptree(["Red","Blue"],["3/5",""],[["Red","Blue"],["Red","Blue"]],[["",""],["",""]],heads=("",""),W=340,H=150).replace("max-width: 340px","max-width: 290px")
assert Fr(3,5)**2==Fr(9,25) and 2*Fr(3,5)*Fr(2,5)==Fr(12,25) and Fr(4,7)*Fr(3,6)+Fr(3,7)*Fr(2,6)==Fr(3,7) and abs(0.6+0.4*0.8-0.92)<1e-12
tg=T("Probability tree diagrams","P8",["tree"],"U558 U729",
 G=[("A bag has 3 red and 2 blue counters. A counter is taken and put back, then a second is taken. Complete the tree diagram.<br>"+tr,"All red branches "+F(3,5)+", all blue branches "+F(2,5)),
    ("Use your tree diagram from Q1 to find P(red, then red).",F(9,25))],
 R=[("Use your tree diagram from Q1 to find P(one counter of each colour).",F(6,25)+" + "+F(6,25)+" = "+F(12,25)),
    ("The probability it rains on any day is 0.3. Draw a tree diagram for two days. Find P(it rains on both days).","0.3 × 0.3 = 0.09")],
 K=[("A bag has 4 green and 3 yellow sweets. Two are taken without replacement. Find P(both sweets are the same colour).",F(12,42)+" + "+F(6,42)+" = "+F(3,7)),
    ("P(Sam passes his driving test first time) = 0.6. If he fails, P(he passes the second time) = 0.8. Find P(he passes within two attempts).","0.6 + 0.4 × 0.8 = 0.92")],grow=(1.8,0.8,0.8))
pts=[(1,30),(2,38),(3,41),(4,50),(5,52),(6,61),(7,65),(8,72),(9,78),(3,48),(6,55),(8,80),(2,85)]
sc_svg=scatter(pts,(0,10,2,1),(0,100,20,10),"Hours of revision","Test score (%)",W=220,H=150)
sc=T("Scatter graphs","S6",["scatter"],"U199 U277 U128",
 G=[("What type of correlation does the scatter graph show?<br>"+sc_svg,"Positive correlation"),
    ("Describe the relationship between hours of revision and test score in words.","The more hours of revision, the higher the score")],
 R=[("Draw a line of best fit on the graph in Q7. Estimate the score of a student who revised for 5.5 hours.","About 57% (accept 52% to 62%)"),
    ("One student does not fit the pattern. Write down the coordinates of this point.","(2, 85)")],
 K=[("Explain why you should not use the line to estimate the score for 20 hours of revision.","20 hours is far outside the data (extrapolation), and scores cannot go above 100%"),
    ("Ice cream sales and cases of sunburn show positive correlation. Does eating ice cream cause sunburn? Explain.","No: correlation does not mean causation. Both go up in hot, sunny weather")],grow=(2.4,0.7,0.7))
v=[20,35,50,25,24,40,56,30]; lab=["Q1","Q2","Q3","Q4","Q1","Q2","Q3","Q4"]
lg=linegraph(v,lab,(0,60,10,5),"Quarter (2024, then 2025)","Sales (£1000s)",W=250,H=160)
assert (56-50)/50==0.12
ts=T("Time series","S2",["linegraph"],"U590 U193",
 G=[("The graph shows a shop's sales each quarter. What were the sales in Q3 2024?<br>"+lg,"£50 000"),
    ("In which quarter were sales highest each year?","Q3")],
 R=[("Describe the overall trend in sales.","Sales are increasing slightly from 2024 to 2025"),
    ("Describe the pattern within each year.","Sales rise from Q1 to a peak in Q3, then fall in Q4")],
 K=[("Work out the percentage increase in sales from Q3 2024 to Q3 2025.","6 ÷ 50 = 12%"),
    ("Predict the sales for Q1 2026. Give a reason.","About £28 000 (accept £26 000 to £30 000): Q1 sales rose by about £4 000 from 2024 to 2025")],grow=(1.9,0.8,0.9))
assert 900*12/40==270
sm=T("Sampling & types of data","S1, S4",["sampling"],"U162 U322",
 G=[("What is the difference between a population and a sample?","The population is the whole group; a sample is part of it"),
    ("Is height discrete or continuous data? Is the number of pets discrete or continuous?","Height: continuous. Number of pets: discrete")],
 R=[("Jo wants to know the favourite subject of students in her school. She asks 10 friends in her maths class. Give two reasons why her sample may be biased.","Too small; only her friends; only one class (and a maths class)"),
    ("Is each of these primary or secondary data? a) Results of your own survey b) Data from a website","a) Primary b) Secondary")],
 K=[("In a sample of 40 students, 12 walk to school. There are 900 students in the school. Estimate how many walk to school.","12/40 × 900 = 270"),
    ("Explain why a bigger sample usually gives a more reliable estimate.","Unusual results have less effect, so the sample is more likely to represent the population")],grow=(1,1.2,1))
S["F5"]=dict(title="Probability trees & statistics",pages=[[tg,sc],[ts,sm]])
