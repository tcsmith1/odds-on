import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from fractions import Fraction as F
plt.rcParams["mathtext.fontset"]="stix"
Q=[(r"\mathrm{0.}\dot{4}","4","9"),(r"\mathrm{2.}\dot{6}","8","3"),(r"\mathrm{0.}\dot{7}\dot{2}","8","11"),(r"\mathrm{0.}\dot{1}\dot{5}","5","33"),
(r"\mathrm{3.}\dot{6}\dot{8}","365","99"),(r"\mathrm{0.}\dot{7}2\dot{3}","241","333"),(r"\mathrm{0.8}\dot{3}","5","6"),(r"\mathrm{1.3}\dot{6}","41","30"),
(r"\mathrm{0.2}\dot{1}\dot{8}","12","55"),(r"\mathrm{2.0}\dot{4}\dot{5}","45","22")]
vals=["0.4444444444","2.6666666666","0.7272727272","0.1515151515","3.6868686868","0.723723723723","0.8333333333","1.3666666666","0.2181818181","2.0454545454"]
for i,((d,n,den),v) in enumerate(zip(Q,vals),1):
    assert abs(float(v)-int(n)/int(den))<1e-8, i
    assert F(int(n),int(den)).numerator==int(n)
    f=plt.figure(figsize=(0.01,0.01),dpi=300); f.text(0,0,r"$%s\ =\ \dfrac{%s}{%s}$"%(d,n,den),fontsize=22)
    f.savefig(f"eq/rd{i}.png",bbox_inches="tight",pad_inches=0.04,facecolor="white"); plt.close(f)
print("ok")
