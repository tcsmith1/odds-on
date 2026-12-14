import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
INK="#16181D"; AC="#1E4E7C"
def trig(name, fn, lab, ylim):
    f, ax = plt.subplots(figsize=(2.6, 1.55), dpi=200)
    x = np.linspace(0, 360, 721)
    y = fn(np.radians(x))
    if name == "tan": y = np.where(np.abs(np.cos(np.radians(x))) < 0.06, np.nan, y)
    ax.plot(x, y, color=AC, lw=1.8)
    ax.axhline(0, color=INK, lw=0.8); ax.set_xlim(0, 365); ax.set_ylim(*ylim)
    ax.set_xticks([90, 180, 270, 360]); ax.set_xticklabels(["90°", "180°", "270°", "360°"], fontsize=6.5)
    if name != "tan": ax.set_yticks([-1, 1]); ax.set_yticklabels(["−1", "1"], fontsize=6.5)
    else:
        ax.set_yticks([]); [ax.axvline(v, color=INK, lw=0.7, ls="--") for v in (90, 270)]
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_position("zero"); ax.tick_params(length=2, pad=1)
    ax.set_title(lab, fontsize=8, loc="left", pad=2)
    f.tight_layout(pad=0.2); f.savefig(f"fig/{name}.png"); plt.close(f)
trig("sin", np.sin, "y = sin x", (-1.25, 1.25)); trig("cos", np.cos, "y = cos x", (-1.25, 1.25)); trig("tan", np.tan, "y = tan x", (-4, 4))

def sincos():
    f, ax = plt.subplots(figsize=(3.0, 1.9), dpi=220)
    x = np.linspace(0, 360, 721)
    ax.plot(x, np.sin(np.radians(x)), color=AC, lw=1.8, label="sin x"); ax.plot(x, np.cos(np.radians(x)), color="#B45309", lw=1.8, ls="--", label="cos x")
    ax.axhline(0, color=INK, lw=0.8); ax.set_xlim(0, 365); ax.set_ylim(-1.3, 1.45)
    ax.set_xticks([90, 180, 270, 360]); ax.set_xticklabels(["90°", "180°", "270°", "360°"], fontsize=8); ax.set_yticks([-1, 1]); ax.set_yticklabels(["−1", "1"], fontsize=8)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_position("zero"); ax.tick_params(length=2, pad=1); ax.legend(fontsize=7.5, frameon=False, loc="upper right", ncol=2, handlelength=1.6)
    f.tight_layout(pad=0.2); f.savefig("fig/sincos.png"); plt.close(f)
def tan2():
    f, ax = plt.subplots(figsize=(2.0, 1.9), dpi=220)
    x = np.linspace(0, 360, 1441); y = np.tan(np.radians(x)); y = np.where(np.abs(np.cos(np.radians(x))) < 0.08, np.nan, y)
    ax.plot(x, y, color=AC, lw=1.8); ax.axhline(0, color=INK, lw=0.8); ax.set_xlim(0, 365); ax.set_ylim(-4, 4)
    [ax.axvline(v, color=INK, lw=0.7, ls="--") for v in (90, 270)]
    ax.set_xticks([90, 180, 270, 360]); ax.set_xticklabels(["90°", "180°", "270°", "360°"], fontsize=8); ax.set_yticks([])
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_position("zero"); ax.tick_params(length=2, pad=1); ax.set_title("tan x", fontsize=8.5, loc="left", pad=1)
    f.tight_layout(pad=0.2); f.savefig("fig/tan2.png"); plt.close(f)
sincos(); tan2()
