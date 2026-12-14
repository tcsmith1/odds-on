import copy
from fh import *
from fgen import B
import n_num2, n_p2b
from decimal import Decimal as D
S={}
# Rounding + error intervals
w=copy.deepcopy(n_num2.S["f-rounding"]); w["title"]="Rounding, estimating & error intervals"
g,r,k=w["pages"][0]
EI=[("n rounded to the nearest 10 is 70. Write the error interval for n.","65 ≤ n &lt; 75"),("y rounded to 1 d.p. is 2.6. Write the error interval for y.","2.55 ≤ y &lt; 2.65"),
    ("m rounded to the nearest whole number is 14. Write the error interval.","13.5 ≤ m &lt; 14.5"),("t truncated to 1 d.p. is 3.7. Write the error interval for t.","3.7 ≤ t &lt; 3.8"),
    ("k rounded to the nearest 100 is 400. Write the error interval for k.","350 ≤ k &lt; 450")]
r["q"]+= [q for q,_ in EI]; r["a"]+=[a for _,a in EI]
r["ins"]="Decimal places, significant figures, estimating by rounding to 1 s.f., and error intervals (Q45–49)."
r["codes"]="U731 U225 U657"
w["pages"]=[[g,r],[k]]; g["cols"]=4; r["cols"]=4; r["grow"]=1.0; k["grow"]=1.0
k["q"]+=["The width of a table is 85 cm to the nearest 5 cm. Write the error interval for the width.","A bag of flour weighs 1.5 kg to 1 decimal place. What is the lightest it could be?",
        "Jo truncates 6.893 to 1 decimal place. Ben rounds it to 1 decimal place. What answers do they get?","A number n is rounded to 2 significant figures as 4800. Write its error interval."]
k["a"]+=["82.5 ≤ w &lt; 87.5","1.45 kg","Jo 6.8, Ben 6.9","4750 ≤ n &lt; 4850"]
S["f-rounding"]=w
# Speed + density & pressure
w=copy.deepcopy(n_p2b.S["f-speed"]); w["title"]="Speed, density & pressure"
g,r,k=w["pages"][0]
DG=[("Mass 200 g, volume 50 cm³: density?","4 g/cm³"),("Density 3 g/cm³, volume 20 cm³: mass?","60 g"),("Mass 90 g, density 6 g/cm³: volume?","15 cm³"),
    ("Formula for density","Density = mass ÷ volume"),("A force of 50 N acts on 10 m²: pressure?","5 N/m²"),("Pressure 8 N/m² on an area of 5 m²: force?","40 N")]
g["q"]+=[q for q,_ in DG]; g["a"]+=[a for _,a in DG]; g["ins"]="Q1–14: speed. Q15–20: density = mass ÷ volume, pressure = force ÷ area."; g["codes"]="U151 U910 U527"
DR=[("A block 2 cm by 3 cm by 5 cm has mass 240 g. Find its density.","8 g/cm³"),("Gold has density 19.3 g/cm³. Find the mass of 4 cm³ of gold.","77.2 g"),
    ("A box with weight 600 N rests on 0.5 m². Find the pressure.","1200 N/m²"),("Which is denser: 300 g in 120 cm³, or 450 g in 200 cm³?","The first (2.5 g/cm³ against 2.25 g/cm³)")]
r["q"]+=[q for q,_ in DR]; r["a"]+=[a for _,a in DR]; r["ins"]="Hours and minutes, changing units, then density and pressure."; r["codes"]="U151 U910"
DK=[("30 cm³ of metal A (8 g/cm³) is melted with 20 cm³ of metal B (3 g/cm³). Find the density of the mixture.","(240 + 60) ÷ 50 = 6 g/cm³"),
    ("A cuboid measures 10 cm by 5 cm by 4 cm and has density 2.5 g/cm³. Find its mass in kg.","200 × 2.5 = 500 g = 0.5 kg")]
k["q"]+=[q for q,_ in DK]; k["a"]+=[a for _,a in DK]; k["codes"]="U151 U910 U527"
assert 240/30==8 and 19.3*4==77.2 and 600/0.5==1200 and 300/120==2.5 and 450/200==2.25 and (240+60)/50==6
S["f-speed"]=w
