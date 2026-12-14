OR = "#C2410C"; BL = "#1E5A9E"; INK = "#16181D"
def exact_svg(w=340):
    xs = [130, 170, 210, 250, 290]; angs = ["0°", "30°", "45°", "60°", "90°"]
    s = [f'<svg viewBox="0 0 330 200" width="{w}" xmlns="http://www.w3.org/2000/svg" font-family="Inter, Arial, sans-serif">']
    for x, a in zip(xs, angs): s.append(f'<text x="{x}" y="20" text-anchor="middle" font-size="14" font-weight="600" fill="{INK}">{a}</text>')
    s.append(f'<path d="M62 108 L72 101 L88 160 L104 34 L312 34" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
    for i, (lab, col, nums, y) in enumerate([("sin", OR, [0, 1, 2, 3, 4], 76), ("cos", BL, [4, 3, 2, 1, 0], 128)]):
        s.append(f'<rect x="6" y="{y-19}" width="44" height="26" rx="6" fill="{col}"/><text x="28" y="{y}" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">{lab}</text>')
        for x, n in zip(xs, nums): s.append(f'<text x="{x}" y="{y+2}" text-anchor="middle" font-size="25" font-weight="600" fill="{col}">{n}</text>')
    s.append(f'<line x1="58" y1="172" x2="312" y2="172" stroke="{INK}" stroke-width="2.2"/><text x="185" y="196" text-anchor="middle" font-size="20" font-weight="600" fill="{INK}">2</text></svg>')
    return "".join(s)
