import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

def venn(fname, labels=None):
    fig, ax = plt.subplots(figsize=(6.4, 3.6), dpi=200)
    ax.set_xlim(0, 640); ax.set_ylim(0, 360); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((20, 15), 600, 330, fill=False, lw=1.6, ec="black"))
    ax.text(38, 318, "ξ", fontsize=18, va="center")
    ax.add_patch(Circle((250, 180), 135, fill=False, lw=1.6))
    ax.add_patch(Circle((390, 180), 135, fill=False, lw=1.6))
    ax.text(140, 312, "A", fontsize=17, fontweight="bold")
    ax.text(485, 312, "B", fontsize=17, fontweight="bold")
    pos = [(180, 180), (320, 180), (460, 180), (560, 45)]
    for i, (x, y) in enumerate(pos):
        if labels:
            ax.text(x, y, str(labels[i]), fontsize=20, ha="center", va="center", fontweight="bold")
        else:
            ax.plot([x - 30, x + 30], [y - 12, y - 12], color="black", lw=1)
    fig.savefig(fname, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)

venn("/home/claude/ws/venn_blank.png")
answers = [(16, 8, 9, 27), (16, 24, 10, 40), (27, 18, 30, 45), (9, 27, 12, 36), (10, 50, 36, 54)]
for i, a in enumerate(answers, 1):
    venn(f"/home/claude/ws/venn_ans{i}.png", a)
