from helpers import f as Fr
from geo import histogram, cfgraph, boxplots, blankgrid, cf_func
def tbl(head,rows,extra=None):
    th="".join(f'<th style="border: 1px solid #16181D; padding: 2px 8px; font-weight: 600; background: #F2F0EA">{h}</th>' for h in head)
    tr="".join("<tr>"+"".join(f'<td style="border: 1px solid #16181D; padding: 1px 8px; text-align: center">{c}</td>' for c in r)+"</tr>" for r in rows)
    return f'<table style="border-collapse: collapse; font-size: 12.5px; margin: 0 auto 6px">'+f"<tr>{th}</tr>{tr}</table>"
def stack(*parts): return '<div style="display: flex; flex-direction: column; gap: 8px">'+"".join(parts)+"</div>"
S={}
# ---------------- histograms
H1=[(0,10,1.2),(10,15,3.6),(15,20,4.4),(20,30,2.6),(30,50,0.8)]
H1s=histogram(H1,0,50,10,2,5,1,0.2,"Waiting time, t (minutes)",title="Histogram A: clinic waiting times",H=228)
T1=[("0 < m ≤ 2",8),("2 < m ≤ 5",21),("5 < m ≤ 10",30),("10 < m ≤ 20",24),("20 < m ≤ 30",6)]
GR=blankgrid(0,30,5,1,8,1,0.2,"Mass, m (kg)","Frequency density",H=220)
H2=[(0,10,1.6),(10,20,2.8),(20,25,5.2),(25,40,1.8),(40,60,0.6)]
H2s=histogram(H2,0,60,10,2,6,1,0.2,"Height, h (cm)",ynums=False,title="Histogram B: plant heights (scale not shown)",omit=(4,),H=228)
H3=[(15,20,2),(20,25,5),(25,30,7),(30,40,2.5),(40,60,0.25)]
H3s=histogram(H3,10,60,10,5,8,1,0.25,"Time, t (minutes)",title="Histogram C: 5 km run times",H=228)
S["h-histograms"]=dict(title="Histograms",cols=(2,2,1),cols2={"G":3,"R":3},split={"G":6,"R":6,"K":12},prew=330,fs=13,acols=(3,3,2),
 pages=[("G","R"),("K",)],grow=(1,1,1),codes=("U983","U814 U185","U267 U983 U814"),
 pre={"G":H1s,"R":stack(tbl(["Mass, m (kg)","Frequency"],[(a,b) for a,b in T1]),GR),"K":stack(H2s,tbl(["Height, h (cm)","Frequency"],[("0 < h ≤ 10",16),("10 < h ≤ 20",""),("20 < h ≤ 25",""),("25 < h ≤ 40",27),("40 < h ≤ 60",12)]),H3s)},
 ins=("Q1–6 use Histogram A. Frequency = frequency density × class width.","Q13–24 use the table of parcel masses.","Q25–30 use Histogram B and its table. Q31–36 use Histogram C."),
 G=["How many people waited between 10 and 15 minutes?","How many waited between 20 and 30 minutes?","How many waited more than 30 minutes?","How many people are shown altogether?","How many waited 15 minutes or less?","Which class has the highest frequency density?",
    "A class has frequency 24 and width 8. Find its frequency density.","A bar has frequency density 2.5 and width 4. Find its frequency.","The class 20 < h ≤ 35 has frequency 45. Find its frequency density.","Why do histograms use frequency density, not frequency?","The bar for 50 < m ≤ 80 has frequency density 0.6. Find its frequency.","The class 1.5 < x ≤ 2 has frequency 14. Find its frequency density."],
 GA=["18","26","16","94","30","15 < t ≤ 20","3","10","3","Classes can have different widths: area shows frequency","18","28"],
 R=["Find the frequency density for 0 < m ≤ 2.","Find the frequency density for 2 < m ≤ 5.","Find the frequency density for 5 < m ≤ 10.","Find the frequency density for 10 < m ≤ 20.","Find the frequency density for 20 < m ≤ 30.","Draw the histogram on the grid.",
    "Which class has the most parcels?","Which bar is the tallest?","Estimate how many parcels weigh between 3 kg and 7 kg.","Estimate how many parcels weigh more than 15 kg.","What fraction of parcels weigh 5 kg or less?","Parcels over 20 kg cost extra. What percentage cost extra?"],
 RA=["4","7","6","2.4","0.6","Bar heights 4, 7, 6, 2.4, 0.6","5 < m ≤ 10 (30)","2 < m ≤ 5 (fd 7)","26 (14 + 12)","18 (12 + 6)",Fr(29,89),"6.7%"],
 K=["The 25 < h ≤ 40 bar shows 27 plants. Find its frequency density, then the scale.","Find the missing frequency for 10 < h ≤ 20.","Find the missing frequency for 20 < h ≤ 25.","Draw the missing bar for 40 < h ≤ 60. How tall is it?",
    "How many plants are there altogether?","Estimate how many plants are taller than 30 cm.","Estimate the mean run time.","Estimate the median run time.","Estimate the interquartile range of the run times.",
    "Estimate how many runners took more than 33 minutes.","The 20 < t ≤ 25 and 30 < t ≤ 40 bars both show 25 runners. Explain why one is lower.","A class 10 < x ≤ 25 has frequency density k and frequency 45. Find k."],
 KA=["1.8: one small square = 0.2","28","26","Frequency density 0.6","109","30 (18 + 12)","28.25 min (2825 ÷ 100)","27.1 min","9 min (Q1 23, Q3 32)","about 23 (17.5 + 5)","The 30–40 class is twice as wide, so its density is half","k = 3"])
HCHK=[(1.2*10+3.6*5+4.4*5+2.6*10+0.8*20,94),(1.2*10+3.6*5,30),(8/2,4),(21/3,7),(30/5,6),(24/10,2.4),(6/10,0.6),(7*2+6*2,26),(2.4*5+6,18),(6/89*100,6.7),
 (27/15,1.8),(2.8*10,28),(5.2*5,26),(12/20,0.6),(16+28+26+27+12,109),(1.8*10+12,30),((17.5*10+22.5*25+27.5*35+35*25+50*5)/100,28.25),(25+5*15/35,27.1),(30+10*5/25-(20+5*15/25),9),(2.5*7+5,22.5),(45/15,3)]
# ---------------- cumulative frequency & box plots
CF1=[(100,0),(120,6),(140,20),(160,46),(180,68),(200,80)]; f1,i1=cf_func(CF1)
CF1s=cfgraph(CF1,100,200,20,5,80,10,2,"Mass, m (grams)",title="Graph A: masses of 80 apples",H=206)
BP1=boxplots([(None,(180,230,260,300,390))],150,400,50,10,"Reaction time (ms)",title="Box plot B: reaction times")
T2=[("0 < t ≤ 10",4),("10 < t ≤ 20",12),("20 < t ≤ 30",18),("30 < t ≤ 40",16),("40 < t ≤ 50",8),("50 < t ≤ 60",2)]
CF2pts=[(0,0),(10,4),(20,16),(30,34),(40,50),(50,58),(60,60)]; f2,i2=cf_func(CF2pts)
GR2=blankgrid(0,60,10,2,60,10,2,"Time, t (minutes)","Cumulative frequency",H=196)
BP2=boxplots([("A",(6,9,11,13,18)),("B",(7,10,12,16,17))],4,20,2,0.5,"Battery life (hours)",title="Box plots: battery life of brands A and B")
CF3=[(100,0),(120,10),(140,35),(160,75),(180,105),(200,120)]; f3,i3=cf_func(CF3)
CF3s=cfgraph(CF3,100,200,20,5,120,20,5,"Height, h (cm)",title="Graph C: heights of 120 sunflowers",H=236)
r=lambda v:f"{v:.0f}"
S["h-cumfreq"]=dict(title="Cumulative frequency & box plots",cols=(2,2,1),cols2={"G":3,"R":3},split={"G":10,"R":6,"K":12},prew=330,fs=13,acols=(3,3,2),
 pages=[("G","R"),("K",)],grow=(1,1,1),codes=("U642 U837","U182 U879","U507 U642 U837"),
 pre={"G":stack(CF1s,BP1),"R":stack(tbl(["Time, t (minutes)","Frequency","Cumulative frequency"],[(a,b,"") for a,b in T2]),GR2),"K":stack(BP2,CF3s)},
 ins=("Q1–6 use Graph A. Q7–10 use Box plot B.","Q13–18: 60 people's puzzle times. Q19–24 are separate.","Comparing distributions. Q25–28 use the box plots, Q29–36 use Graph C."),
 G=["Estimate the median mass.","Estimate the lower quartile.","Estimate the upper quartile.","Estimate the interquartile range.","Estimate how many apples weigh less than 130 g.","Estimate how many apples weigh more than 170 g.",
    "Write down the median reaction time.","Find the range.","Find the interquartile range.","What fraction of reaction times were over 230 ms?","List the five values a box plot shows.","For 60 values, which cumulative frequency gives the median?"],
 GA=["about "+r(i1(40))+" g","140 g","about "+r(i1(60))+" g","about "+r(i1(60)-140)+" g","about "+r(f1(130)),"about "+r(80-f1(170)),"260 ms","210 ms","70 ms",Fr(3,4),"Minimum, lower quartile, median, upper quartile, maximum","30"],
 R=["Complete the cumulative frequency column.","Draw the cumulative frequency graph on the grid.","Estimate the median time.","Estimate the interquartile range.","Estimate how many took more than 45 minutes.","The fastest took 6 minutes and the slowest 58. Draw a box plot.",
    "Draw a box plot for: 3, 5, 6, 8, 9, 11, 12, 14, 15, 18, 21","Lowest 12, highest 47, median 30, lower quartile 22, IQR 14. Find the upper quartile.","A box plot has range 40 and minimum 15. Find the maximum.","What percentage of the data lies between the quartiles?",
    "Why can the IQR be better than the range for comparing data?","Use Graph A to estimate the percentage of apples over 150 g."],
 RA=["4, 16, 34, 50, 58, 60","Points plotted at (10, 4), (20, 16), …, (60, 60), joined smoothly","about "+r(i2(30))+" min","about "+r(i2(45)-i2(15))+" min (Q1 ≈ "+r(i2(15))+", Q3 ≈ "+r(i2(45))+")","about "+r(60-f2(45)),"6, "+r(i2(15))+", "+r(i2(30))+", "+r(i2(45))+", 58",
     "3, 6, 11, 15, 21","36","55","50%","It ignores extreme values","about "+r((80-f1(150))/80*100)+"%"],
 K=["Compare the battery life of brands A and B. Make two comparisons.","What percentage of brand B batteries last more than 10 hours?","Sam says more brand B batteries than brand A last over 12 hours. Explain why he is right.","Which brand would you buy? Use the box plots to explain.",
    "Estimate the median height.","Estimate the interquartile range.","The tallest 15 sunflowers win a prize. Estimate the smallest winning height.","Estimate the percentage of sunflowers between 130 cm and 170 cm.",
    "The shortest is 104 cm and the tallest 198 cm. Draw a box plot.","Another field has median 150 cm and IQR 40 cm. Compare it with Graph C.","Why is a median read from a cumulative frequency graph only an estimate?","Why is cumulative frequency plotted at the end of each class?"],
 KA=["B has the higher median (12 h vs 11 h), so lasts longer on average; A has the smaller IQR (4 h vs 6 h), so is more consistent","75%","B's median is 12, so half last over 12 h; A's median is 11, so fewer than half do","Either, with a reason: B for longer life, A for consistency",
     "about "+r(i3(60))+" cm","about "+r(i3(90)-i3(30))+" cm (Q1 ≈ "+r(i3(30))+", Q3 ≈ "+r(i3(90))+")","about "+r(i3(105))+" cm","about "+r((f3(170)-f3(130))/120*100)+"%","104, "+r(i3(30))+", "+r(i3(60))+", "+r(i3(90))+", 198",
     "Graph C has the higher median ("+r(i3(60))+" cm), so taller on average; the other field has the larger IQR, so its heights vary more" ,"The data is grouped, so the actual values are unknown","It counts everything up to the end of the class"])
# ===== revision: easiest first, prerequisites
_h=S["h-histograms"]; o=[5,0,1,2,3,4]+list(range(6,12))
_h["G"]=[_h["G"][i] for i in o]; _h["GA"]=[_h["GA"][i] for i in o]
_h["ins"]=_h["ins"][:2]+("Q25–30 use Histogram B and its table. Q31–36 use Histogram C (Q31 needs the mean from grouped data).",)
_c=S["h-cumfreq"]; o=[4,0,1,2,3,5]+list(range(6,12))
_c["G"]=[_c["G"][i] for i in o]; _c["GA"]=[_c["GA"][i] for i in o]
