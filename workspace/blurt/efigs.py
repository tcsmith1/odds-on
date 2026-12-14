import sys; sys.path.insert(0, "/home/claude/blurt")
from bfigs import *
GR = "#9A9890"

def grid_ax(ax, xl, yl):
    ax.set_aspect("equal"); ax.set_xlim(*xl); ax.set_ylim(*yl)
    for s in ax.spines.values(): s.set_visible(False)
    ax.set_xticks([]); ax.set_yticks([])
    for x in range(int(np.ceil(xl[0])), int(np.floor(xl[1])) + 1): ax.axvline(x, color="#E7E5DE", lw=0.5, zorder=0)
    for y in range(int(np.ceil(yl[0])), int(np.floor(yl[1])) + 1): ax.axhline(y, color="#E7E5DE", lw=0.5, zorder=0)
    ax.annotate("", (xl[1], 0), (xl[0], 0), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, mutation_scale=7))
    ax.annotate("", (0, yl[1]), (0, yl[0]), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, mutation_scale=7))
    ax.text(xl[1], -0.25, "x", fontsize=7, ha="right", va="top", style="italic"); ax.text(0.15, yl[1], "y", fontsize=7, va="top", style="italic")

def trans():
    f, axs = plt.subplots(1, 4, figsize=(6.8, 1.95))
    fx = lambda x: (x - 1) ** 2 - 2
    xs = np.linspace(-5, 5, 400)
    cases = [("y = f(x) + 3", "up 3", lambda x: fx(x) + 3, (1, 1)),
             ("y = f(x + 3)", "left 3 (opposite)", lambda x: fx(x + 3), (-2, -2)),
             ("y = −f(x)", "reflect in the x-axis", lambda x: -fx(x), (1, 2)),
             ("y = f(−x)", "reflect in the y-axis", lambda x: fx(-x), (-1, -2))]
    for ax, (t, c, g, tp) in zip(axs, cases):
        grid_ax(ax, (-4.4, 4.4), (-3.4, 3.8))
        def draw(fn, **k):
            y = fn(xs); y = np.where((y > 3.8) | (y < -3.4), np.nan, y); ax.plot(xs, y, **k)
        draw(fx, color=GR, lw=1.2, ls=(0, (3, 2)))
        draw(g, color=OR, lw=1.8)
        ax.plot(1, -2, "o", color=GR, ms=3); ax.plot(*tp, "o", color=OR, ms=3.5)
        ax.text(tp[0] + 0.3, tp[1] + (-0.75 if tp[1] < 0 else 0.3), f"({tp[0]}, {tp[1]})".replace("-", "−"), fontsize=6.5, color=OR, fontweight="bold", bbox=dict(fc="white", ec="none", pad=0.4), zorder=5)
        ax.set_title(t, fontsize=8.5, color=INK, fontweight="bold", pad=2)
        ax.text(0, -3.6, c, ha="center", va="top", fontsize=7.8, color=INK)
    pass  # f.text(0.5, -0.06, "Dashed: y = f(x), turning point (1, −2).   Orange: the transformed graph.", ha="center", fontsize=7.5, color=MUTED if "MUTED" in globals() else "#4A4E57")
    sv(f, "e_trans")

def tangent():
    f, ax = plt.subplots(figsize=(2.3, 2.3))
    grid_ax(ax, (-5.8, 7.4), (-5.8, 7.4))
    ax.add_patch(matplotlib.patches.Circle((0, 0), 5, fill=False, ec=INK, lw=1.3))
    ax.plot([0, 3], [0, 4], color=BLU, lw=1.8); ax.plot(0, 0, "o", color=INK, ms=2.5)
    xs = np.linspace(-0.6, 7.2, 10); ax.plot(xs, -0.75 * xs + 6.25, color=OR, lw=1.8)
    ax.plot(3, 4, "o", color=INK, ms=3); ax.text(2.6, 3.55, "P(3, 4)", fontsize=9.5, fontweight="bold", ha="right")
    u = np.array([3, 4]) / 5; v = np.array([4, -3]) / 5; P0 = np.array([3, 4]); s = 0.6
    sq = [P0 - s * u, P0 - s * u + s * v, P0 + s * v]; ax.plot(*zip(*sq), color=INK, lw=0.8)
    ax.text(-5.6, -6.3, "radius: " + r"$m = \frac{4}{3}$", fontsize=10, color=BLU, va="top")
    ax.text(1.4, -6.3, "tangent: " + r"$m = -\frac{3}{4}$", fontsize=10, color=OR, va="top")
    sv(f, "e_tan")

def vec():
    f, ax = plt.subplots(figsize=(2.4, 1.75)); ax.set_aspect("equal"); ax.axis("off")
    O, A, B = np.array([0, 0]), np.array([3.2, 0.2]), np.array([1.2, 2.2])
    def arr(p, q, c, lab, off, lw=1.6):
        ax.annotate("", q, p, arrowprops=dict(arrowstyle="-|>", color=c, lw=lw, mutation_scale=10, shrinkA=0, shrinkB=0))
        m = (p + q) / 2 + off; ax.text(*m, lab, fontsize=9, color=c, fontweight="bold", ha="center", va="center")
    arr(O, A, BLU, "a", (0, -0.28)); arr(O, B, BLU, "b", (-0.3, 0.05)); arr(A, B, OR, "−a + b", (0.75, 0.25))
    for p, n, o in [(O, "O", (-0.2, -0.15)), (A, "A", (0.2, -0.1)), (B, "B", (0, 0.25))]: ax.text(*(p + np.array(o)), n, fontsize=9, fontweight="bold", ha="center", va="center")
    ax.set_xlim(-0.5, 4.4); ax.set_ylim(-0.55, 2.6)
    sv(f, "e_vec")

def curve():
    f, axs = plt.subplots(1, 2, figsize=(4.4, 1.75))
    g = lambda x: 0.25 * x ** 2 + 0.5
    xs = np.linspace(0, 4.2, 200)
    for ax, t in zip(axs, ["Gradient: draw a tangent", "Area: split into trapezia"]):
        ax.plot(xs, g(xs), color=INK, lw=1.6); ax.set_xlim(-0.3, 4.6); ax.set_ylim(-0.3, 5.3); ax.axis("off")
        ax.annotate("", (4.6, 0), (-0.3, 0), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.8, mutation_scale=6))
        ax.annotate("", (0, 5.3), (0, -0.3), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.8, mutation_scale=6))
        ax.text(2.2, -0.45, t, ha="center", va="top", fontsize=8)
    ax = axs[0]; x0 = 2.5; m = 0.5 * x0; tx = np.linspace(0.9, 4.1, 5); ax.plot(tx, g(x0) + m * (tx - x0), color=OR, lw=1.5)
    ax.plot(x0, g(x0), "o", color=OR, ms=3)
    a, b = 1.5, 3.7; ya, yb = g(x0) + m * (a - x0), g(x0) + m * (b - x0)
    ax.plot([a, b, b], [ya, ya, yb], color=BLU, lw=1, ls=(0, (2, 1.5)))
    ax.text((a + b) / 2, ya - 0.15, "run", fontsize=7, color=BLU, ha="center", va="top"); ax.text(b + 0.1, (ya + yb) / 2, "rise", fontsize=7, color=BLU, va="center")
    ax = axs[1]
    for x1 in (0, 1, 2, 3, 4)[:-1]:
        x2 = x1 + 1; ax.add_patch(matplotlib.patches.Polygon([(x1, 0), (x1, g(x1)), (x2, g(x2)), (x2, 0)], closed=True, fc="#FDEDE7", ec=OR, lw=1))
    ax.plot(xs, g(xs), color=INK, lw=1.6)
    sv(f, "e_curve")

for fn in (trans, tangent, vec, curve): fn()
print("ok")
