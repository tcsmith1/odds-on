import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["mathtext.fontset"]="stix"; plt.rcParams["font.family"]="STIXGeneral"
R=[(("2x + 5","x"),("5","y - 2")),(("x + 6","x"),("6","y - 1")),(("4x - 3","x"),("3","4 - y")),(("6 - x","x"),("6","y + 1")),(("5x + 2","2x"),("2","2y - 5")),(("5 - 2x","3x"),("5","3y + 2")),(("x + 5","x - 1"),("y + 5","y - 1")),(("3x + 1","x - 2"),("2y + 1","y - 3")),(("2x - 7","x + 4"),("4y + 7","2 - y")),(("4x + 3","2x - 1"),("y + 3","2y - 4"))]
def r(tex,fn):
    f=plt.figure(figsize=(0.01,0.01),dpi=300); f.text(0,0,"$"+tex+"$",fontsize=20)
    f.savefig(fn,bbox_inches="tight",pad_inches=0.03,transparent=False,facecolor="white"); plt.close(f)
for i,((n,d),(an,ad)) in enumerate(R,1):
    r(r"y = \frac{%s}{%s}"%(n,d),f"eq/q{i}.png")
    r(r"x = \frac{%s}{%s}"%(an,ad),f"eq/a{i}.png")
