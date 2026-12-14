import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["mathtext.fontset"]="stix"
Q=[r"3x^2 + ax + b \equiv kx^2 + 8x - 5",
r"2x^2 + ax + c \equiv kx^2 + (k + 3)x + 4k",
r"6x^2 + ax + b \equiv kx^2 + (k - 1)x + 3a",
r"ax^2 + 12x + c \equiv 3x^2 + bx + (a + b)",
r"2x^2 + ax + b \equiv kx^2 + (k^2 - 1)x + (a - 7)",
r"4x^3 + ax^2 + bx + c \equiv kx^3 + (k + 1)x^2 + 2ax + (b - 3)",
r"6x^3 + ax^2 + bx + c \equiv kx^3 + (k - 2)x^2 + (a^2 + 2)x + \dfrac{b}{2}",
r"3x^3 + ax^2 + bx + c \equiv kx^3 + (1 - 2k)x^2 + (a^2 + k + 2)x - \dfrac{b}{3}",
r"(x + 3)(2x^2 + ax + 5) \equiv 2x^3 + 11x^2 + bx + c",
r"(x - 2)(ax^2 + bx + c) \equiv 3x^3 - 4x^2 - 11x + 14"]
for i,q in enumerate(Q,1):
    f=plt.figure(figsize=(0.01,0.01),dpi=300); f.text(0,0,"$"+q+"$",fontsize=18)
    f.savefig(f"eq/id{i}.png",bbox_inches="tight",pad_inches=0.03,facecolor="white"); plt.close(f)
