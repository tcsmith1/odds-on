"""2-up print PDF: one A4 landscape page per sheet. Two-page sheets side by side; one-page sheets printed twice (cut in half for two A5 copies)."""
import sys, json
from pypdf import PdfReader, PdfWriter, Transformation, PageObject
src, order_json, out, n_front = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
counts = json.load(open(order_json))   # list of page counts per sheet, in the worksheets PDF order (after the front pages)
r = PdfReader(src); w = PdfWriter()
W, H = 841.89, 595.28
def put(pages):
    pg = PageObject.create_blank_page(width=W, height=H)
    for k, p in enumerate(pages):
        sw, sh = float(p.mediabox.width), float(p.mediabox.height); s = min((W/2)/sw, H/sh)
        pg.merge_transformed_page(p, Transformation().scale(s).translate(k*W/2 + (W/2 - sw*s)/2, (H - sh*s)/2))
    w.add_page(pg)
i = 0
put([r.pages[0], r.pages[1]] if n_front == 2 else [r.pages[0], r.pages[0]]); i = n_front
for c in counts:
    ps = [r.pages[i+j] for j in range(c)]; i += c
    put(ps if c == 2 else [ps[0], ps[0]])
assert i == len(r.pages), (i, len(r.pages))
w.write(out); print(out, len(w.pages))
