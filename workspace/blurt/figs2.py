import sys; sys.path.insert(0, "/home/claude/blurt")
from bfigs import *
from matplotlib.patches import Circle, Wedge, Polygon as PG, Ellipse, Arc, Rectangle, FancyArrowPatch
GR = "#9A9890"; GRN = "#3D6B35"; LT = "#FDEDE7"; LB = "#E3ECF7"

def blank(w, h):
    f, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return f, ax
def L(ax, p, q, c=INK, lw=1.4, ls="-", z=2): ax.plot([p[0], q[0]], [p[1], q[1]], color=c, lw=lw, ls=ls, zorder=z, solid_capstyle="round")
def A(ax, p, q, c=INK, lw=1.4, ms=9): ax.annotate("", q, p, arrowprops=dict(arrowstyle="-|>", color=c, lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0))
def tx(ax, x, y, s, fs=8, c=INK, **k): ax.text(x, y, s, fontsize=fs, color=c, **k)
def dot(ax, p, c=INK, ms=3): ax.plot(*p, "o", color=c, ms=ms, zorder=5)
def tick(ax, p, q, n=1, s=0.09):
    p, q = np.array(p, float), np.array(q, float); m = (p + q) / 2; d = (q - p) / np.linalg.norm(q - p); nrm = np.array([-d[1], d[0]])
    for i in range(n):
        c = m + d * (i - (n - 1) / 2) * 0.07; L(ax, c - nrm * s, c + nrm * s, lw=1)
def parr(ax, p, q, n=1, t=0.5):
    p, q = np.array(p, float), np.array(q, float); d = (q - p) / np.linalg.norm(q - p)
    for i in range(n):
        c = p + (q - p) * t + d * i * 0.09; ax.annotate("", c + d * 0.06, c - d * 0.06, arrowprops=dict(arrowstyle="->", color=INK, lw=1, mutation_scale=7))
def rangle(ax, p, d1, d2, s=0.13, c=INK):
    p, d1, d2 = [np.array(v, float) for v in (p, d1, d2)]; d1 /= np.linalg.norm(d1); d2 /= np.linalg.norm(d2)
    ax.plot(*zip(p + s * d1, p + s * (d1 + d2), p + s * d2), color=c, lw=0.9)
def axes2(ax, xl, yl, lab=("x", "y"), grid=True, fs=7):
    ax.set_xlim(*xl); ax.set_ylim(*yl)
    if grid:
        for x in range(int(np.ceil(xl[0])), int(np.floor(xl[1])) + 1): ax.axvline(x, color="#E7E5DE", lw=0.5, zorder=0)
        for y in range(int(np.ceil(yl[0])), int(np.floor(yl[1])) + 1): ax.axhline(y, color="#E7E5DE", lw=0.5, zorder=0)
    x0 = max(xl[0], 0) if xl[0] <= 0 <= xl[1] else xl[0]; y0 = 0 if yl[0] <= 0 <= yl[1] else yl[0]
    A(ax, (xl[0], y0), (xl[1], y0), lw=0.9, ms=7); A(ax, (x0, yl[0]), (x0, yl[1]), lw=0.9, ms=7)
    tx(ax, xl[1], y0 - 0.15 * (yl[1] - yl[0]) / 6, lab[0], fs, ha="right", va="top", style="italic"); tx(ax, x0 + 0.12 * (xl[1] - xl[0]) / 6, yl[1], lab[1], fs, va="top", style="italic")

# ---------------- Foundation ----------------
def p_scale():
    f, ax = blank(3.3, 0.75)
    L(ax, (0, 0), (10, 0), lw=1.6)
    for x, lab, w in [(0, "0", "impossible"), (2.5, "", "unlikely"), (5, "½", "evens"), (7.5, "", "likely"), (10, "1", "certain")]:
        L(ax, (x, -0.25), (x, 0.25), lw=1.2 if lab else 0.8)
        if lab: tx(ax, x, 0.45, lab, 9, ha="center", va="bottom", fontweight="bold")
        tx(ax, x, -0.45, w, 7.5, ha="center", va="top", c=OR if lab else MUTED_ if False else INK)
    ax.set_xlim(-0.9, 10.9); ax.set_ylim(-1.3, 1.3); sv(f, "p_scale")
MUTED_ = None

def numline():
    f, ax = blank(3.3, 0.85)
    A(ax, (-6.6, 0), (6.6, 0), lw=1.2, ms=8); A(ax, (6.6, 0), (-6.6, 0), lw=1.2, ms=8)
    for x in range(-6, 7):
        L(ax, (x, -0.18), (x, 0.18), lw=0.9); tx(ax, x, -0.32, str(x).replace("-", "−"), 7, ha="center", va="top")
    ax.annotate("", (-2, 0.35), (3, 0.35), arrowprops=dict(arrowstyle="-|>", color=OR, lw=1.4, connectionstyle="arc3,rad=0.35", mutation_scale=9))
    tx(ax, 0.5, 1.45, "3 − 5 = −2", 8, c=OR, ha="center", fontweight="bold")
    tx(ax, -6.4, 0.55, "smaller", 7, c=BLU); tx(ax, 6.4, 0.55, "bigger", 7, c=BLU, ha="right")
    ax.set_xlim(-6.9, 6.9); ax.set_ylim(-0.9, 1.8); sv(f, "numline")

def areas():
    f, ax = blank(3.4, 1.15)
    PGc = lambda pts, fc=LB: ax.add_patch(PG(pts, closed=True, fc=fc, ec=INK, lw=1.3))
    PGc([(0, 0), (2.2, 0), (2.2, 1.3), (0, 1.3)]); tx(ax, 1.1, -0.12, "length", 7, ha="center", va="top"); tx(ax, 2.3, 0.65, "width", 7, va="center")
    tx(ax, 1.1, 1.45, "Rectangle: l × w", 7.5, ha="center", fontweight="bold")
    PGc([(3.2, 0), (5.6, 0), (4.1, 1.3)], LT); L(ax, (4.1, 0), (4.1, 1.3), c=OR, lw=1.1, ls=(0, (2, 1.5))); rangle(ax, (4.1, 0), (1, 0), (0, 1), 0.13, OR)
    tx(ax, 4.15, 0.55, "h", 8, c=OR, fontweight="bold", style="italic"); tx(ax, 4.4, -0.12, "base", 7, ha="center", va="top"); tx(ax, 4.4, 1.45, "Triangle: ½ × b × h", 7.5, ha="center", fontweight="bold")
    PGc([(6.5, 0), (8.6, 0), (9.2, 1.3), (7.1, 1.3)]); L(ax, (7.1, 0), (7.1, 1.3), c=OR, lw=1.1, ls=(0, (2, 1.5))); rangle(ax, (7.1, 0), (1, 0), (0, 1), 0.13, OR)
    tx(ax, 7.17, 0.55, "h", 8, c=OR, fontweight="bold", style="italic"); tx(ax, 7.55, -0.12, "base", 7, ha="center", va="top"); tx(ax, 7.85, 1.45, "Parallelogram: b × h", 7.5, ha="center", fontweight="bold")
    ax.set_xlim(-0.2, 9.5); ax.set_ylim(-0.5, 1.75); sv(f, "areas")

def circ_rd():
    f, ax = blank(1.5, 1.4)
    ax.add_patch(Circle((0, 0), 1, fill=False, ec=INK, lw=1.4)); dot(ax, (0, 0))
    L(ax, (-1, 0), (1, 0), c=BLU, lw=1.6); tx(ax, 0, -0.18, "diameter", 7.5, c=BLU, ha="center", va="top")
    L(ax, (0, 0), (0.6, 0.8), c=OR, lw=1.6); tx(ax, 0.05, 0.5, "radius", 7.5, c=OR, ha="right")
    tx(ax, 0, 1.12, "d = 2r", 8.5, ha="center", fontweight="bold")
    ax.set_xlim(-1.15, 1.15); ax.set_ylim(-1.1, 1.45); sv(f, "circ_rd")

def coord():
    f, ax = plt.subplots(figsize=(1.85, 1.75)); ax.set_aspect("equal"); ax.axis("off")
    axes2(ax, (-0.6, 5.6), (-0.6, 4.6))
    for i in range(1, 6): tx(ax, i, -0.15, str(i), 6, ha="center", va="top")
    for i in range(1, 5): tx(ax, -0.15, i, str(i), 6, ha="right", va="center")
    L(ax, (3, -0.4), (3, 4.4), c=BLU, lw=1.5); tx(ax, 3.1, 4.25, "x = 3", 7, c=BLU, fontweight="bold")
    L(ax, (-0.4, 2), (5.4, 2), c=GRN, lw=1.5); tx(ax, 4.0, 2.15, "y = 2", 7, c=GRN, fontweight="bold")
    A(ax, (0, 0), (4, 0), c=OR, lw=1.3); A(ax, (4, 0), (4, 1), c=OR, lw=1.3); dot(ax, (4, 1), OR, 4); tx(ax, 4.15, 0.8, "(4, 1)", 7, c=OR, fontweight="bold")
    sv(f, "coord")

def quads(name="quads", diag=False):
    f, axs = plt.subplots(2, 3, figsize=(3.4, 2.0))
    shapes = [("Square", [(0, 0), (1, 0), (1, 1), (0, 1)], "t4"), ("Rectangle", [(0, 0), (1.5, 0), (1.5, 0.9), (0, 0.9)], "t22"),
              ("Rhombus", [(0, 0), (1, 0), (1.5, 0.87), (0.5, 0.87)], "t4"), ("Parallelogram", [(0, 0), (1.3, 0), (1.7, 0.9), (0.4, 0.9)], "t22"),
              ("Trapezium", [(0, 0), (1.6, 0), (1.2, 0.9), (0.4, 0.9)], "p1"), ("Kite", [(0.6, 0), (1.15, 0.75), (0.6, 1.05), (0.05, 0.75)], "kite")]
    for ax, (nm, pts, mk) in zip(axs.flat, shapes):
        ax.set_aspect("equal"); ax.axis("off"); ax.add_patch(PG(pts, closed=True, fc=LB, ec=INK, lw=1.2))
        P_ = [np.array(p, float) for p in pts]; sides = [(P_[i], P_[(i + 1) % 4]) for i in range(4)]
        if mk == "t4":
            for s in sides: tick(ax, *s, 1, 0.06)
        if mk == "t22":
            for i, s in enumerate(sides): tick(ax, *s, 1 + i % 2, 0.06)
            if nm == "Parallelogram": parr(ax, *sides[0], 1); parr(ax, sides[2][1], sides[2][0], 1); parr(ax, *sides[1], 2); parr(ax, sides[3][1], sides[3][0], 2)
        if nm == "Rhombus": parr(ax, *sides[0], 1, 0.3); parr(ax, sides[2][1], sides[2][0], 1, 0.3)
        if mk == "p1": parr(ax, *sides[0], 1); parr(ax, sides[2][1], sides[2][0], 1)
        if mk == "kite": tick(ax, *sides[0], 1, 0.06); tick(ax, *sides[3], 1, 0.06); tick(ax, *sides[1], 2, 0.06); tick(ax, *sides[2], 2, 0.06)
        if nm in ("Square", "Rectangle"):
            for i in range(4): rangle(ax, P_[i], P_[(i + 1) % 4] - P_[i], P_[i - 1] - P_[i], 0.1)
        if diag and nm in ("Rhombus", "Kite", "Square"):
            L(ax, P_[0], P_[2], c=OR, lw=0.9, ls=(0, (2, 1.5))); L(ax, P_[1], P_[3], c=OR, lw=0.9, ls=(0, (2, 1.5)))
        xs, ys = zip(*pts); ax.set_xlim(min(xs) - 0.15, max(max(xs), min(xs) + 1.75) + 0.1); ax.set_ylim(-0.35, 1.15)
        ax.text((min(xs) + max(xs)) / 2, -0.08, nm, fontsize=7, ha="center", va="top")
    plt.subplots_adjust(wspace=0.08, hspace=0.12); sv(f, name)

def ineq_nl():
    f, axs = plt.subplots(2, 1, figsize=(3.3, 1.15))
    for ax, (desc, a, ac, b, bc) in zip(axs, [("x > −1", -1, False, None, None), ("−2 ≤ n < 3", -2, True, 3, False)]):
        ax.axis("off"); ax.set_xlim(-4.8, 5.4); ax.set_ylim(-0.9, 0.7)
        L(ax, (-4.4, 0), (4.4, 0), lw=1)
        for x in range(-4, 5): L(ax, (x, -0.12), (x, 0.12), lw=0.8); tx(ax, x, -0.25, str(x).replace("-", "−"), 6.5, ha="center", va="top")
        end = b if b is not None else 4.4
        L(ax, (a, 0.38), (end, 0.38), c=OR, lw=1.8)
        if b is None: A(ax, (3.9, 0.38), (4.6, 0.38), c=OR, lw=1.8)
        for x, closed in [(a, ac)] + ([(b, bc)] if b is not None else []):
            ax.plot(x, 0.38, "o", ms=6, mfc=OR if closed else "white", mec=OR, mew=1.5, zorder=5)
        tx(ax, -4.7, 0.3, desc, 8, fontweight="bold", va="center", ha="left")
    axs[0].set_xlim(-6.2, 5.4); axs[1].set_xlim(-6.2, 5.4)
    tx(axs[1], 4.9, -0.2, "", 6)
    sv(f, "ineq_nl")

def venn():
    f, axs = plt.subplots(1, 3, figsize=(3.4, 1.05))
    import matplotlib.path as mpath
    for ax, (lab, mode) in zip(axs, [(r"$A \cap B$", "and"), (r"$A \cup B$", "or"), (r"$A'$", "not")]):
        ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.65, 1.65); ax.set_ylim(-1.25, 1.2)
        box = Rectangle((-1.55, -1.0), 3.1, 2.0, fc="#E8A98C" if mode == "not" else "white", ec=INK, lw=1)
        ax.add_patch(box)
        cA = Circle((-0.4, 0), 0.75, fc="none", ec=INK, lw=1.1, zorder=3); cB = Circle((0.4, 0), 0.75, fc="none", ec=INK, lw=1.1, zorder=3)
        if mode == "or":
            ax.add_patch(Circle((-0.4, 0), 0.75, fc="#E8A98C", ec="none")); ax.add_patch(Circle((0.4, 0), 0.75, fc="#E8A98C", ec="none"))
        if mode == "not": ax.add_patch(Circle((-0.4, 0), 0.75, fc="white", ec="none", zorder=2))
        if mode == "and":
            clip = Circle((0.4, 0), 0.75, transform=ax.transData)
            p = ax.add_patch(Circle((-0.4, 0), 0.75, fc="#E8A98C", ec="none")); p.set_clip_path(clip)
        ax.add_patch(cA); ax.add_patch(cB)
        tx(ax, -1.25, 0.55, "A", 7.5, fontweight="bold", ha="center"); tx(ax, 1.25, 0.55, "B", 7.5, fontweight="bold", ha="center"); tx(ax, -1.47, -0.92, "ξ", 7.5)
        tx(ax, 0, -1.1, lab, 8, ha="center", va="top", fontweight="bold")
    sv(f, "venn")

def dt():
    f, ax = plt.subplots(figsize=(2.5, 1.55)); ax.axis("off")
    ax.set_xlim(-0.3, 6.6); ax.set_ylim(-0.9, 4.4)
    A(ax, (0, 0), (6.4, 0), lw=0.9, ms=7); A(ax, (0, 0), (0, 4.2), lw=0.9, ms=7)
    tx(ax, 6.4, -0.15, "time", 7, ha="right", va="top"); tx(ax, 0.1, 4.15, "distance", 7, va="top")
    pts = [(0, 0), (2, 3), (3.2, 3), (5.8, 0)]
    for (p, q), c in zip(zip(pts, pts[1:]), [OR, BLU, GRN]): L(ax, p, q, c=c, lw=1.8)
    tx(ax, 1.5, 0.5, "steady\nspeed", 7, c=OR, ha="left"); tx(ax, 2.6, 3.15, "stopped", 7, c=BLU, ha="center", va="bottom")
    tx(ax, 4.7, 1.9, "coming\nback", 7, c=GRN)
    tx(ax, 2.9, -0.45, "steeper = faster", 7, ha="center", va="top", style="italic")
    sv(f, "dt")

def samp():
    f, ax = blank(2.6, 1.1)
    for j, h in enumerate(["H", "T"]):
        for i in range(6):
            ax.add_patch(Rectangle((i, -j), 1, 1, fc=LT if (h == "H" and (i + 1) % 2 == 0) else "white", ec=INK, lw=0.8))
            tx(ax, i + 0.5, -j + 0.5, f"{h}{i+1}", 7, ha="center", va="center")
        tx(ax, -0.2, -j + 0.5, h, 8, ha="right", va="center", fontweight="bold")
    for i in range(6): tx(ax, i + 0.5, 1.15, str(i + 1), 8, ha="center", va="bottom", fontweight="bold")
    tx(ax, 6.2, 0.5, "12 outcomes\nP(H, even)\n= 3 out of 12", 7, va="center", c=OR)
    ax.set_xlim(-0.6, 8.6); ax.set_ylim(-1.15, 1.6); sv(f, "samp")

def poly():
    f, ax = blank(1.75, 1.55)
    n = 5; pts = [np.array([np.cos(np.radians(-90 + 360 * i / n + 36)), np.sin(np.radians(-90 + 360 * i / n + 36))]) for i in range(n)]
    ax.add_patch(PG(pts, closed=True, fc=LB, ec=INK, lw=1.3))
    P0, P1, Pm = pts[0], pts[1], pts[-1]; ext = P0 + (P0 - Pm) * 0.75; L(ax, P0, ext, lw=1.2, ls=(0, (3, 2)))
    a_in1 = np.degrees(np.arctan2(*(P1 - P0)[::-1])); a_in2 = np.degrees(np.arctan2(*(Pm - P0)[::-1])); a_ex = np.degrees(np.arctan2(*(ext - P0)[::-1]))
    ax.add_patch(Arc(P0, 0.62, 0.62, theta1=a_in1, theta2=a_in2 if a_in2 > a_in1 else a_in2 + 360, color=BLU, lw=1.3))
    ax.add_patch(Arc(P0, 0.8, 0.8, theta1=a_ex, theta2=a_in1, color=OR, lw=1.3))
    tx(ax, P0[0] - 0.33, P0[1] + 0.12, "interior", 6.5, c=BLU, ha="right"); tx(ax, ext[0] + 0.02, ext[1] + 0.12, "exterior", 6.5, c=OR)
    ax.set_xlim(-1.2, 1.55); ax.set_ylim(-1.0, 1.15); sv(f, "poly")

def ftree():
    f, ax = blank(2.7, 1.35)
    def nd(x, y, s, c=INK): ax.text(x, y, s, fontsize=8, ha="center", va="center", color=c, fontweight="bold", bbox=dict(fc="white", ec=c, boxstyle="round,pad=0.25", lw=0.9))
    nd(0, 0, "100");
    for y, s, lab in [(0.75, "60", "boys"), (-0.75, "40", "girls")]:
        L(ax, (0.35, 0), (1.45, y), lw=1); nd(1.8, y, s); tx(ax, 1.05, y * 0.62 + (0.12 if y > 0 else -0.12), lab, 6.5, ha="right", va="center")
        for dy, s2, l2 in [(0.32, "45" if y > 0 else "?", "walk"), (-0.32, "15" if y > 0 else "28", "bus")]:
            L(ax, (2.15, y), (3.2, y + dy), lw=1); nd(3.55, y + dy, s2, OR if s2 == "?" else INK); tx(ax, 3.9, y + dy, l2, 6.5, va="center")
    tx(ax, 4.55, -0.42, "? = 40 − 28 = 12", 7, c=OR, va="center")
    ax.set_xlim(-0.4, 6.4); ax.set_ylim(-1.25, 1.25); sv(f, "ftree")

def hcf():
    f, ax = blank(2.5, 1.3)
    ax.add_patch(Ellipse((-0.55, 0), 1.7, 1.25, fc=LB, ec=INK, lw=1.1, alpha=0.7)); ax.add_patch(Ellipse((0.55, 0), 1.7, 1.25, fc=LT, ec=INK, lw=1.1, alpha=0.7))
    ax.add_patch(Ellipse((-0.55, 0), 1.7, 1.25, fc="none", ec=INK, lw=1.1))
    tx(ax, -1.0, 0.72, "12", 8, ha="center", fontweight="bold"); tx(ax, 1.0, 0.72, "18", 8, ha="center", fontweight="bold")
    tx(ax, -0.95, 0, "2", 9, ha="center", va="center"); tx(ax, 0, 0.18, "2", 9, ha="center", va="center"); tx(ax, 0, -0.2, "3", 9, ha="center", va="center"); tx(ax, 0.95, 0, "3", 9, ha="center", va="center")
    tx(ax, 1.6, 0.32, "HCF = 2 × 3 = 6", 7.5, c=OR, fontweight="bold"); tx(ax, 1.6, -0.2, "LCM = 2 × 2 × 3 × 3\n= 36", 7.5, c=BLU, fontweight="bold", va="top")
    ax.set_xlim(-1.5, 3.4); ax.set_ylim(-0.85, 0.95); sv(f, "hcf")

def line():
    f, ax = plt.subplots(figsize=(1.9, 1.75)); ax.set_aspect("equal"); ax.axis("off")
    axes2(ax, (-1.6, 4.6), (-1.6, 6.6))
    xs = np.array([-1.3, 3.2]); ax.plot(xs, 2 * xs - 0 + -1 + 2, color=INK, lw=1.6)  # y = 2x + 1
    L(ax, (1, 3), (2, 3), c=BLU, lw=1.3); L(ax, (2, 3), (2, 5), c=OR, lw=1.3)
    tx(ax, 1.5, 2.85, "1", 7, c=BLU, ha="center", va="top", fontweight="bold"); tx(ax, 2.1, 4.0, "2", 7, c=OR, va="center", fontweight="bold")
    dot(ax, (0, 1), GRN, 4); tx(ax, -0.15, 1.15, "c = 1", 7, c=GRN, ha="right", fontweight="bold")
    tx(ax, 2.5, 5.7, "y = 2x + 1", 7.5, fontweight="bold", ha="left"); tx(ax, 2.35, 2.5, "m = " + "2 ÷ 1 = 2", 6.8, c=OR)
    sv(f, "line")

def circ_parts(name="circ_parts"):
    f, ax = blank(2.2, 1.75)
    ax.add_patch(Wedge((0, 0), 1, 200, 260, fc=LB, ec="none")); ax.add_patch(Circle((0, 0), 1, fill=False, ec=INK, lw=1.3)); dot(ax, (0, 0), ms=2)
    L(ax, (0, 0), (np.cos(np.radians(200)), np.sin(np.radians(200))), lw=1.1); L(ax, (0, 0), (np.cos(np.radians(260)), np.sin(np.radians(260))), lw=1.1)
    tx(ax, -0.5, -0.5, "sector", 6.8, c=BLU, ha="center", va="center", fontweight="bold")
    c1, c2 = np.radians(25), np.radians(115); p1, p2 = np.array([np.cos(c1), np.sin(c1)]), np.array([np.cos(c2), np.sin(c2)])
    th = np.linspace(c1, c2, 40); ax.fill(np.r_[np.cos(th)], np.r_[np.sin(th)], fc=LT, ec="none")
    L(ax, p1, p2, c=OR, lw=1.4); tx(ax, 0.02, 0.52, "chord", 6.8, c=OR, ha="center", fontweight="bold"); tx(ax, 0.35, 0.86, "segment", 6.3, c=INK, ha="center")
    a = np.radians(-30); P_ = np.array([np.cos(a), np.sin(a)]); d = np.array([-np.sin(a), np.cos(a)])
    L(ax, P_ - 0.75 * d, P_ + 0.75 * d, c=GRN, lw=1.4); tx(ax, 1.42, -0.95, "tangent", 6.8, c=GRN, fontweight="bold")
    th = np.linspace(np.radians(140), np.radians(185), 30); ax.plot(1.0 * np.cos(th), 1.0 * np.sin(th), color="#6A2C91", lw=3, solid_capstyle="round")
    tx(ax, -1.12, 0.48, "arc", 6.8, c="#6A2C91", ha="right", fontweight="bold")
    ax.set_xlim(-1.4, 1.95); ax.set_ylim(-1.15, 1.15); sv(f, name)

def bearing():
    f, ax = blank(2.3, 1.9)
    A_, B_ = np.array([0, 0]), np.array([2.0 * np.sin(np.radians(60)), 2.0 * np.cos(np.radians(60))])
    for p in (A_, B_): A(ax, p, p + np.array([0, 0.95]), lw=1.1, ms=7); tx(ax, p[0], p[1] + 1.0, "N", 7.5, ha="center", va="bottom", fontweight="bold")
    L(ax, A_, B_, lw=1.4); dot(ax, A_); dot(ax, B_); tx(ax, -0.12, -0.1, "A", 8, ha="right", va="top", fontweight="bold"); tx(ax, B_[0] - 0.2, B_[1] + 0.1, "B", 8, va="bottom", ha="right", fontweight="bold")
    ax.add_patch(Arc(A_, 0.9, 0.9, theta1=30, theta2=90, color=OR, lw=1.5)); tx(ax, 0.32, 0.6, "060°", 7, c=OR, fontweight="bold")
    ax.add_patch(Arc(B_, 0.7, 0.7, theta1=210, theta2=90 + 360 if False else 450, color=BLU, lw=1.3))
    tx(ax, B_[0] + 0.42, B_[1] - 0.05, "240°", 7, c=BLU, fontweight="bold")
    tx(ax, -0.5, -0.45, "bearing of B from A: 060°\nback bearing (A from B): 060° + 180° = 240°", 6.6, va="top")
    ax.set_xlim(-0.6, 2.55); ax.set_ylim(-1.15, 2.2); sv(f, "bearing")

def loci():
    f, axs = plt.subplots(1, 4, figsize=(3.45, 1.05))
    for ax in axs: ax.set_aspect("equal"); ax.axis("off")
    ax = axs[0]; P1, P2 = np.array([-0.55, 0]), np.array([0.55, 0]); dot(ax, P1); dot(ax, P2)
    for p, s in ((P1, 1), (P2, -1)): ax.add_patch(Arc(p, 1.6, 1.6, theta1=(-58 if s > 0 else 122), theta2=(58 if s > 0 else 238), color=GR, lw=0.7))
    L(ax, (0, -0.85), (0, 0.85), c=OR, lw=1.5); ax.set_xlim(-0.95, 0.95); ax.set_ylim(-1.3, 0.95)
    tx(ax, 0, -0.95, "2 points:\nperp. bisector", 6.3, ha="center", va="top")
    ax = axs[1]; O = np.array([-0.6, -0.5]); L(ax, O, O + 1.5 * np.array([1, 0])); L(ax, O, O + 1.5 * np.array([np.cos(np.radians(60)), np.sin(np.radians(60))]))
    L(ax, O, O + 1.5 * np.array([np.cos(np.radians(30)), np.sin(np.radians(30))]), c=OR, lw=1.5)
    ax.add_patch(Arc(O, 1.2, 1.2, theta1=-5, theta2=65, color=GR, lw=0.7)); ax.set_xlim(-0.95, 0.95); ax.set_ylim(-1.3, 0.95)
    tx(ax, 0, -0.95 + 0.0, "2 lines:\nangle bisector", 6.3, ha="center", va="top")
    ax = axs[2]; dot(ax, (0, 0)); ax.add_patch(Circle((0, 0), 0.65, fill=False, ec=OR, lw=1.5)); L(ax, (0, 0), (0.65, 0), lw=0.8, ls=(0, (2, 1.5))); tx(ax, 0.32, 0.04, "r", 6.5, ha="center")
    ax.set_xlim(-0.95, 0.95); ax.set_ylim(-1.3, 0.95); tx(ax, 0, -0.95, "from a point:\ncircle", 6.3, ha="center", va="top")
    ax = axs[3]; L(ax, (-0.4, 0), (0.4, 0), lw=1.6); r = 0.42
    L(ax, (-0.4, r), (0.4, r), c=OR, lw=1.5); L(ax, (-0.4, -r), (0.4, -r), c=OR, lw=1.5)
    ax.add_patch(Arc((-0.4, 0), 2 * r, 2 * r, theta1=90, theta2=270, color=OR, lw=1.5)); ax.add_patch(Arc((0.4, 0), 2 * r, 2 * r, theta1=-90, theta2=90, color=OR, lw=1.5))
    ax.set_xlim(-0.95, 0.95); ax.set_ylim(-1.3, 0.95); tx(ax, 0, -0.95 + 0.0, "from a line:\nsausage shape", 6.3, ha="center", va="top")
    plt.subplots_adjust(wspace=0.05); sv(f, "loci")

def tree(name="tree", wr=False):
    f, ax = blank(2.8, 1.65)
    def lab(p, q, s, c=INK, up=True):
        m = (np.array(p) + np.array(q)) / 2; ax.text(m[0] - 0.05, m[1] + (0.12 if up else -0.12), s, fontsize=7.5, color=c, ha="center", va="bottom" if up else "top", fontweight="bold")
    if wr: p1 = [("R", "5/8"), ("B", "3/8")]; p2 = {"R": [("R", "4/7"), ("B", "3/7")], "B": [("R", "5/7"), ("B", "2/7")]}
    else: p1 = [("R", "0.3"), ("B", "0.7")]; p2 = {"R": [("R", "0.3"), ("B", "0.7")], "B": [("R", "0.3"), ("B", "0.7")]}
    out = []
    for i, (c1, pa) in enumerate(p1):
        y1 = 0.8 if i == 0 else -0.8; L(ax, (0, 0), (1.3, y1), lw=1.1); lab((0, 0), (1.3, y1), pa, BLU, i == 0); tx(ax, 1.42, y1, c1, 8, va="center", fontweight="bold")
        for j, (c2, pb) in enumerate(p2[c1]):
            y2 = y1 + (0.38 if j == 0 else -0.38); L(ax, (1.62, y1), (2.9, y2), lw=1.1); lab((1.62, y1), (2.9, y2), pb, OR if wr else BLU, j == 0)
            tx(ax, 3.0, y2, c2, 8, va="center", fontweight="bold"); out.append((y2, c1 + c2, pa, pb))
    for y2, o, pa, pb in out:
        if wr:
            from fractions import Fraction as Fr
            v = Fr(pa) * Fr(pb); s = f"{pa} × {pb} = {v.numerator}/{v.denominator}"
        else: s = f"{pa} × {pb} = {float(pa) * float(pb):.2f}"
        tx(ax, 3.35, y2, s, 6.6, va="center")
    tx(ax, 0, -1.55, "Along the branches: ×.   Between outcomes: +." + ("   Second branches change." if wr else ""), 6.6, va="center", c=INK)
    ax.set_xlim(-0.1, 5.6); ax.set_ylim(-1.75, 1.35); sv(f, name)

def plan():
    f, axs = plt.subplots(1, 4, figsize=(3.45, 1.05), gridspec_kw=dict(width_ratios=[1.35, 1, 1, 1]))
    for ax in axs: ax.set_aspect("equal"); ax.axis("off")
    ax = axs[0]
    def iso(x, y, z): return np.array([x + 0.5 * y, z + 0.4 * y])
    back = [([(0,0,2),(1,0,2),(1,1,2),(0,1,2)], "#F1F0EA"), ([(1,0,1),(2,0,1),(2,1,1),(1,1,1)], "#F1F0EA"),
            ([(1,0,1),(1,1,1),(1,1,2),(1,0,2)], "#D9E4F2"), ([(2,0,0),(2,1,0),(2,1,1),(2,0,1)], "#D9E4F2"),
            ([(0,0,0),(2,0,0),(2,0,1),(1,0,1),(1,0,2),(0,0,2)], "#F6E3D8")]
    for fc, c in back: ax.add_patch(PG([iso(*p) for p in fc], closed=True, fc=c, ec=INK, lw=0.9))
    A(ax, (1.0, -0.85), (1.0, -0.08), c=OR, lw=1, ms=6); tx(ax, 1.0, -0.9, "front", 6.3, c=OR, ha="center", va="top")
    ax.set_xlim(-0.2, 2.7); ax.set_ylim(-1.3, 2.6)
    def grid2(ax, rects, t):
        for (x, y, w, h) in rects: ax.add_patch(Rectangle((x, y), w, h, fc="white", ec=INK, lw=1))
        ax.set_xlim(-0.3, 2.3); ax.set_ylim(-1.3, 2.6); tx(ax, 1, -0.2, t, 6.3, ha="center", va="top")
    grid2(axs[1], [(0, 0, 1, 2), (1, 0, 1, 1)], "front\nelevation")
    grid2(axs[2], [(0.5, 0, 1, 2)], "side\nelevation"); axs[2].plot([0.5, 1.5], [1, 1], color=INK, lw=1)
    grid2(axs[3], [(0, 0.5, 1, 1), (1, 0.5, 1, 1)], "plan\n(from above)")
    plt.subplots_adjust(wspace=0.08); sv(f, "plan")

def scatter():
    f, axs = plt.subplots(1, 3, figsize=(3.4, 1.05)); rng = np.random.default_rng(4)
    for ax, (t, s) in zip(axs, [("positive", 1), ("negative", -1), ("none", 0)]):
        ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.set_xticks([]); ax.set_yticks([])
        for sp in ("top", "right"): ax.spines[sp].set_visible(False)
        x = rng.uniform(1, 9, 14); y = (5 + s * 0.85 * (x - 5) + rng.normal(0, 1.1 if s else 2.4, 14)).clip(0.6, 9.4)
        ax.plot(x, y, "x", color=BLU, ms=3.5, mew=1)
        if s: xs = np.array([0.8, 9.2]); ax.plot(xs, 5 + s * 0.85 * (xs - 5), color=OR, lw=1.3)
        ax.set_title(t, fontsize=7.5, pad=2)
    plt.subplots_adjust(wspace=0.25); sv(f, "scatter")

# ---------------- Higher ----------------
def sector():
    f, ax = blank(1.7, 1.45)
    ax.add_patch(Circle((0, 0), 1, fill=False, ec=GR, lw=0.9, ls=(0, (3, 2))))
    ax.add_patch(Wedge((0, 0), 1, 20, 120, fc=LB, ec=INK, lw=1.2))
    th = np.radians(np.linspace(20, 120, 40)); ax.plot(np.cos(th), np.sin(th), color=OR, lw=2.6)
    ax.add_patch(Arc((0, 0), 0.4, 0.4, theta1=20, theta2=120, color=INK, lw=1)); tx(ax, 0.02, 0.24, "θ", 8, ha="center", fontweight="bold")
    tx(ax, 0.55, 0.05, "r", 8, style="italic"); tx(ax, 0.3, 1.08, "arc", 7.5, c=OR, fontweight="bold")
    tx(ax, 0, -0.55, "fraction = θ ÷ 360", 7, ha="center")
    ax.set_xlim(-1.15, 1.15); ax.set_ylim(-0.8, 1.25); sv(f, "sector")

def similar():
    f, ax = blank(2.9, 1.15)
    ax.add_patch(Rectangle((0, 0), 1, 0.7, fc=LB, ec=INK, lw=1.2)); ax.add_patch(Rectangle((1.8, 0), 2, 1.4, fc=LT, ec=INK, lw=1.2))
    tx(ax, 0.5, -0.08, "3 cm", 7, ha="center", va="top"); tx(ax, 2.8, -0.08, "6 cm", 7, ha="center", va="top")
    tx(ax, 0.5, 0.35, "10 cm²", 7, ha="center", va="center"); tx(ax, 2.8, 0.7, "40 cm²", 7, ha="center", va="center")
    A(ax, (1.1, 0.9), (1.7, 0.9), c=OR, lw=1.2); tx(ax, 1.4, 1.0, "k = 2", 7.5, c=OR, ha="center", fontweight="bold")
    tx(ax, 4.0, 1.1, "length × 2", 7, c=INK); tx(ax, 4.0, 0.7, "area × 2² = 4", 7, c=INK); tx(ax, 4.0, 0.3, "volume × 2³ = 8", 7, c=INK)
    ax.set_xlim(-0.1, 5.6); ax.set_ylim(-0.45, 1.5); sv(f, "similar")

def vt():
    f, ax = plt.subplots(figsize=(2.6, 1.5)); ax.axis("off"); ax.set_xlim(-0.3, 7.2); ax.set_ylim(-0.9, 4.3)
    A(ax, (0, 0), (7.0, 0), lw=0.9, ms=7); A(ax, (0, 0), (0, 4.1), lw=0.9, ms=7)
    tx(ax, 7.0, -0.15, "time", 7, ha="right", va="top"); tx(ax, 0.1, 4.05, "velocity", 7, va="top")
    pts = [(0, 0), (2, 3), (5, 3), (6.5, 0)]; ax.fill(*zip(*pts), fc=LT, ec="none"); ax.plot(*zip(*pts), color=INK, lw=1.6)
    tx(ax, 3.4, 1.3, "area = distance", 7.5, c=OR, ha="center", fontweight="bold")
    tx(ax, 0.25, 3.35, "gradient = acceleration", 6.8, c=BLU, ha="left")
    tx(ax, 6.0, 2.0, "slowing\ndown", 6.8, c=BLU)
    sv(f, "vt")

def vecadd():
    f, ax = plt.subplots(figsize=(2.1, 1.45)); ax.set_aspect("equal"); ax.axis("off")
    for x in range(0, 7): ax.axvline(x, color="#E7E5DE", lw=0.5, zorder=0)
    for y in range(0, 5): ax.axhline(y, color="#E7E5DE", lw=0.5, zorder=0)
    A(ax, (0.5, 0.5), (3.5, 1.5), c=BLU, lw=1.6); A(ax, (3.5, 1.5), (4.5, 3.5), c=GRN, lw=1.6); A(ax, (0.5, 0.5), (4.5, 3.5), c=OR, lw=1.6)
    tx(ax, 2.3, 0.6, "a", 9, c=BLU, fontweight="bold"); tx(ax, 4.2, 2.2, "b", 9, c=GRN, fontweight="bold"); tx(ax, 2.0, 2.5, "a + b", 9, c=OR, fontweight="bold")
    ax.set_xlim(0, 6.5); ax.set_ylim(0, 4); sv(f, "vecadd")

def cf_box():
    f, (ax, bx) = plt.subplots(2, 1, figsize=(2.7, 2.05), gridspec_kw=dict(height_ratios=[3, 1], hspace=0.08), sharex=True)
    xs = np.array([0, 10, 20, 30, 40, 50]); cf = np.array([0, 6, 22, 48, 72, 80])
    from scipy.interpolate import PchipInterpolator as PI
    g = PI(xs, cf); xx = np.linspace(0, 50, 200); ax.plot(xx, g(xx), color=INK, lw=1.5); ax.plot(xs[1:], cf[1:], "x", color=INK, ms=4)
    inv = lambda y: xx[np.argmin(abs(g(xx) - y))]
    for y, c, lab in [(20, BLU, "LQ"), (40, OR, "median"), (60, BLU, "UQ")]:
        x = inv(y); ax.plot([0, x, x], [y, y, 0], color=c, lw=0.9, ls=(0, (2, 1.5))); ax.text(-1, y, str(y), fontsize=6, ha="right", va="center", color=c)
        ax.text(x + 0.6, 3, lab, fontsize=6, color=c, rotation=90, va="bottom")
    ax.set_ylim(0, 85); ax.set_xlim(0, 52); ax.set_yticks([]); ax.tick_params(labelsize=6)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    ax.text(1, 80, "n = 80: quartiles at 20, 40, 60", fontsize=6.3, va="top")
    q1, q2, q3 = inv(20), inv(40), inv(60)
    bx.add_patch(Rectangle((q1, 0.3), q3 - q1, 0.4, fc=LB, ec=INK, lw=1)); bx.plot([q2, q2], [0.3, 0.7], color=OR, lw=1.6)
    bx.plot([3, q1], [0.5, 0.5], color=INK, lw=1); bx.plot([q3, 49], [0.5, 0.5], color=INK, lw=1); bx.plot([3, 3], [0.38, 0.62], color=INK, lw=1); bx.plot([49, 49], [0.38, 0.62], color=INK, lw=1)
    bx.set_ylim(0, 1); bx.axis("off")
    sv(f, "cf_box")

def neg_enl():
    f, ax = plt.subplots(figsize=(2.1, 1.75)); ax.set_aspect("equal"); ax.axis("off")
    for x in range(-5, 5): ax.axvline(x, color="#E7E5DE", lw=0.5, zorder=0)
    for y in range(-4, 4): ax.axhline(y, color="#E7E5DE", lw=0.5, zorder=0)
    C = np.array([0, 0]); T = [np.array(p) for p in [(1, 1), (2, 1), (1, 2.5)]]
    ax.add_patch(PG(T, closed=True, fc=LB, ec=INK, lw=1.3)); I = [C - 1.5 * (p - C) for p in T]
    ax.add_patch(PG(I, closed=True, fc=LT, ec=OR, lw=1.3))
    for p, q in zip(T, I): L(ax, p, q, c=GR, lw=0.7, ls=(0, (2, 1.5)))
    dot(ax, C); tx(ax, 0.15, -0.35, "centre", 6.5, va="top")
    tx(ax, 1.9, 2.3, "object", 7, c=BLU, fontweight="bold"); tx(ax, 0.3, -2.4, "image, SF −1.5:\nupside down,\nother side", 6.5, c=OR, va="top")
    ax.set_xlim(-4.7, 3.3); ax.set_ylim(-4.2, 3.0); sv(f, "neg_enl")

def hist():
    f, ax = plt.subplots(figsize=(2.6, 1.5))
    bars = [(0, 10, 1.2), (10, 15, 3.2), (15, 20, 2.6), (20, 40, 0.8)]
    for a, b, h in bars: ax.add_patch(Rectangle((a, 0), b - a, h, fc=LT if a == 10 else LB, ec=INK, lw=1))
    ax.set_xlim(0, 42); ax.set_ylim(0, 3.8); ax.tick_params(labelsize=6)
    ax.set_xticks([0, 10, 15, 20, 40]); ax.set_yticks([0, 1, 2, 3]); ax.set_ylabel("frequency\ndensity", fontsize=6.5); ax.set_xlabel("time (minutes)", fontsize=6.5, labelpad=1)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    ax.annotate("frequency = area\n= 5 × 3.2 = 16", (12.5, 2.0), (22, 2.9), fontsize=6.5, color=OR, fontweight="bold", arrowprops=dict(arrowstyle="-|>", color=OR, lw=0.9, mutation_scale=7))
    sv(f, "hist")

def abc():
    f, ax = blank(1.9, 1.35)
    Av, Bv, Cv = np.array([0, 0]), np.array([2.4, 0]), np.array([0.8, 1.35])
    ax.add_patch(PG([Av, Bv, Cv], closed=True, fc=LB, ec=INK, lw=1.3))
    for p, n, o in [(Av, "A", (-0.15, -0.05)), (Bv, "B", (0.12, -0.05)), (Cv, "C", (0, 0.13))]: tx(ax, *(p + o), n, 8.5, ha="center", va="center", fontweight="bold")
    for p, q, n, o in [(Bv, Cv, "a", (0.15, 0.08)), (Av, Cv, "b", (-0.18, 0.05)), (Av, Bv, "c", (0, -0.15))]:
        m = (p + q) / 2 + o; tx(ax, *m, n, 9, c=OR, ha="center", va="center", fontweight="bold", style="italic")
    tx(ax, 1.2, -0.5, "side a is opposite angle A", 6.8, ha="center", va="center")
    ax.set_xlim(-0.35, 2.75); ax.set_ylim(-0.7, 1.6); sv(f, "abc")

def cts():
    f, ax = plt.subplots(figsize=(1.9, 1.65)); ax.set_aspect("equal"); ax.axis("off")
    axes2(ax, (-1.5, 5.5), (-2.5, 5.5))
    xs = np.linspace(-0.6, 4.6, 200); ys = (xs - 2) ** 2 - 1; ax.plot(xs, np.where(ys < 5.4, ys, np.nan), color=INK, lw=1.6)
    dot(ax, (2, -1), OR, 4); tx(ax, 2.3, -1.6, "(2, −1)", 7, c=OR, fontweight="bold")
    tx(ax, 2.5, 4.5, "y = (x − 2)² − 1", 7, fontweight="bold")
    L(ax, (2, -2.3), (2, 5.3), c=GR, lw=0.8, ls=(0, (2, 1.5)))
    sv(f, "cts")

def perp():
    f, ax = plt.subplots(figsize=(1.8, 1.65)); ax.set_aspect("equal"); ax.axis("off")
    axes2(ax, (-2.5, 3.5), (-2.5, 3.5))
    xs = np.linspace(-1.6, 1.6, 10); ax.plot(xs, 2 * xs, color=BLU, lw=1.6); xs2 = np.linspace(-2.3, 3.3, 10); ax.plot(xs2, -0.5 * xs2, color=OR, lw=1.6)
    rangle(ax, (0, 0), (1, 2), (2, -1), 0.4)
    tx(ax, 1.75, 2.9, "m = 2", 7.5, c=BLU, fontweight="bold"); tx(ax, -2.4, 1.55, "m = −½", 7.5, c=OR, fontweight="bold")
    sv(f, "perp")

def expo():
    f, ax = plt.subplots(figsize=(1.8, 1.6)); ax.set_aspect("auto"); ax.axis("off")
    axes2(ax, (-2.4, 3.6), (-1.5, 13.5), grid=False)
    xs = np.linspace(-2.2, 2.45, 100); ax.plot(xs, 3 * 2 ** xs, color=INK, lw=1.6)
    dot(ax, (0, 3), OR, 4); tx(ax, 0.2, 2.2, "(0, a)", 7, c=OR, fontweight="bold", va="top")
    dot(ax, (2, 12), BLU, 4); tx(ax, 2.2, 11.5, "(2, 12)", 7, c=BLU, fontweight="bold")
    tx(ax, -2.2, 10.5, "y = 3 × 2ˣ", 7.5, fontweight="bold")
    sv(f, "expo")

def cuboid3d():
    f, ax = blank(2.0, 1.55)
    def iso(x, y, z): return np.array([x + 0.55 * y, z + 0.38 * y])
    V = {k: iso(*v) for k, v in dict(A=(0, 0, 0), B=(3, 0, 0), C=(3, 2, 0), D=(0, 2, 0), E=(0, 0, 1.6), F=(3, 0, 1.6), G=(3, 2, 1.6), H=(0, 2, 1.6)).items()}
    for p, q in ["AB", "BF", "FE", "EA", "BC", "CG", "GF", "EH", "HG"]: L(ax, V[p], V[q], lw=1.2)
    for p, q in ["AD", "DC", "DH"]: L(ax, V[p], V[q], lw=0.9, ls=(0, (2.5, 2)))
    L(ax, V["A"], V["C"], c=BLU, lw=1.5); L(ax, V["A"], V["G"], c=OR, lw=1.7)
    ax.add_patch(Arc(V["A"], 0.9, 0.9, theta1=np.degrees(np.arctan2(*(V["C"] - V["A"])[::-1])), theta2=np.degrees(np.arctan2(*(V["G"] - V["A"])[::-1])), color=OR, lw=1.2))
    tx(ax, V["A"][0] + 0.55, V["A"][1] + 0.12, "θ", 8, c=OR, fontweight="bold")
    tx(ax, 3.35, 0.15, "base diagonal", 6.5, c=BLU, ha="left", va="top"); tx(ax, 2.5, 2.45, "space diagonal", 6.5, c=OR, ha="center", va="bottom")
    ax.set_xlim(-0.2, 5.4); ax.set_ylim(-0.35, 2.85); sv(f, "cuboid3d")

def vpath():
    f, ax = blank(2.3, 1.55)
    O, Av, Bv = np.array([0, 0]), np.array([3.2, 0.2]), np.array([1.2, 2.2]); M = (Av + Bv) / 2
    def arr(p, q, c, lab, off, lw=1.5):
        A(ax, p, q, c=c, lw=lw); m = (p + q) / 2 + off; tx(ax, *m, lab, 8.5, c=c, fontweight="bold", ha="center", va="center")
    arr(O, Av, BLU, "a", (0, -0.25)); arr(O, Bv, BLU, "b", (-0.3, 0.05)); L(ax, Av, Bv, c=INK, lw=1.1)
    arr(O, M, OR, "", (0, 0)); dot(ax, M, OR); tx(ax, M[0] + 0.15, M[1] + 0.1, "M", 8.5, fontweight="bold")
    tx(ax, 1.55, 0.62, "OM", 7.5, c=OR, fontweight="bold", ha="center")
    for p, n, o in [(O, "O", (-0.2, -0.12)), (Av, "A", (0.2, -0.1)), (Bv, "B", (0, 0.22))]: tx(ax, *(p + np.array(o)), n, 8.5, fontweight="bold", ha="center", va="center")
    ax.set_xlim(-0.45, 4.4); ax.set_ylim(-0.5, 2.5); sv(f, "vpath")

def quadineq():
    f, ax = plt.subplots(figsize=(1.9, 1.6)); ax.set_aspect("auto"); ax.axis("off")
    axes2(ax, (-3.5, 4.5), (-7.5, 6.5), grid=False)
    xs = np.linspace(-3.1, 4.1, 200); ys = (xs + 2) * (xs - 3); ax.plot(xs, np.where(ys < 6.3, ys, np.nan), color=INK, lw=1.5)
    xb = np.linspace(-2, 3, 100); ax.fill_between(xb, (xb + 2) * (xb - 3), 0, color=BLU, alpha=0.25)
    L(ax, (-2, 0), (3, 0), c=BLU, lw=3)
    for x in (-2, 3): dot(ax, (x, 0), INK, 3)
    tx(ax, -2.15, 0.4, "−2", 7, ha="right"); tx(ax, 3.1, 0.4, "3", 7)
    tx(ax, 0.5, -3.0, "< 0", 7.5, c=BLU, ha="center", fontweight="bold")
    tx(ax, 1.0, 6.0, "y = (x + 2)(x − 3)", 6.8)
    tx(ax, 0.5, -8.3, "< 0: between, −2 < x < 3\n> 0: outside, x < −2 or x > 3", 6.6, ha="center", va="top")
    sv(f, "quadineq")

def region():
    f, ax = plt.subplots(figsize=(1.9, 1.75)); ax.set_aspect("equal"); ax.axis("off")
    axes2(ax, (-1.5, 4.5), (-1.5, 5.5))
    poly_ = [(0, 1), (2, 5), (4, 5)]  # region: y < 2x+1, y <= 5? keep simple: x>=0, y>=0? define triangle
    R = [(-0.5, 0), (2, 0), (2, 5)]
    ax.add_patch(PG(R, closed=True, fc=LT, ec="none"))
    xs = np.array([-0.9, 2.2]); ax.plot(xs, 2 * xs + 1, color=OR, lw=1.5, ls=(0, (3, 2)))
    L(ax, (2, -1.2), (2, 5.3), c=BLU, lw=1.5)
    tx(ax, 1.2, 1.3, "R", 10, fontweight="bold", ha="center", va="center")
    tx(ax, -1.4, -1.8, "y < 2x + 1: dashed (not included)\nx ≤ 2 and y ≥ 0: solid (included)", 6.3, va="top")
    tx(ax, 2.15, 3.0, "x = 2", 6.5, c=BLU); tx(ax, -0.2, 4.6, "y = 2x + 1", 6.5, c=OR, ha="right")
    sv(f, "region")

FIGS = [p_scale, numline, areas, circ_rd, coord, quads, lambda: quads("quads_d", True), ineq_nl, venn, dt, samp, poly, ftree, hcf, line, circ_parts, bearing, loci,
        tree, lambda: tree("tree_wr", True), plan, scatter, sector, similar, vt, vecadd, cf_box, neg_enl, hist, abc, cts, perp, expo, cuboid3d, vpath, quadineq, region]
if __name__ == "__main__":
    only = sys.argv[1:]
    for fn in FIGS:
        nm = getattr(fn, "__name__", "")
        if only and nm not in only and nm != "<lambda>": continue
        fn()
    print("ok")
