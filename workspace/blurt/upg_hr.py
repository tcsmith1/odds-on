# Upgrades to Higher Best of the rest. Executed at the end of hrest.py.
F_ = "file:///home/claude/blurt/fig/"
def _img(n, w="100%"): return f'<img src="{F_}{n}.png" style="width:{w};display:block;margin:2px auto 4px">'
def _up(title, image=None, add=()):
    for i, it in enumerate(ITEMS):
        if it[0] == title:
            aa = it[2]
            if add:
                extra = "".join(f"<li>{x}</li>" for x in add); j = aa.rfind("</ul>"); aa = aa[:j] + extra + aa[j:]
            if image: aa = image + aa
            ITEMS[i] = (it[0], it[1], aa) + tuple(it[3:]); return
    raise KeyError(title)
_up("Bearings", _img("bearing", "55%"))
_up("Loci and constructions", _img("loci", "100%"))
_up("Iteration", add=["Eg x³ + x − 5 = 0: x = 1 gives −3, x = 2 gives 5. Sign change, so a root lies between 1 and 2."])
_up("Quadratic inequalities", _img("quadineq", "46%"))
_up("Parts of a circle", _img("circ_parts", "55%"))
_up("Graphical inequalities", _img("region", "46%"))
_up("Scatter graphs and time series", _img("scatter", "92%"))
_up("Plans, elevations and scale drawings", _img("plan", "100%"))
