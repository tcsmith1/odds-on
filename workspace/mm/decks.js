const pptxgen = require("pptxgenjs");
const fs = require("fs");
const { applyTheme } = require("/root/.claude/skills/synced/72267a8e-e5b4-4ca8-b510-92d3c6156447_574d94b6-1dd8-4627-8b2c-52426ca50f9d/pptx/scripts/apply_theme.js");
const D = JSON.parse(fs.readFileSync("/home/claude/mm/data.json", "utf8"));
const THEME = { name: "Odds On activities", headFontFace: "Calibri", bodyFontFace: "Calibri",
  colors: { dk1: "16181D", lt1: "FFFFFF", dk2: "2B2E35", lt2: "F3F1EB", accent1: "9A3412", accent2: "1F4E8C", accent3: "1B7A3A",
            accent4: "A6600A", accent5: "4A4E57", accent6: "E4E2DA", hlink: "9A3412", folHlink: "9A3412" } };
const INK = "16181D", BODY = "2B2E35", MUTED = "4A4E57", RUST = "9A3412", SAND = "F3F1EB", NAVY = "1F4E8C", PEACH = "E0A27E", PALE = "D5D2C6", GREEN = "1B7A3A";
const T = (s, text, o) => s.addText(text, Object.assign({ margin: 0, isTextBox: true, fontSize: 16, color: BODY, valign: "top" }, o));
function pill(s, text, x, y, w, h, fill, fs, color = "FFFFFF") {
  s.addShape("roundRect", { x, y, w, h, fill: { color: fill }, line: { color: fill }, rectRadius: Math.min(h / 2, 0.2) });
  T(s, text, { x, y, w, h, fontSize: fs, bold: true, color, align: "center", valign: "middle" });
}
const hBadge = (s, x, y, sz = 0.42) => pill(s, "H", x, y, sz, sz, NAVY, sz > 0.35 ? 16 : 11);
const back = s => T(s, [{ text: "◂ Contents", options: { hyperlink: { slide: 2, tooltip: "Back to the contents" } } }],
  { x: 11.2, y: 6.95, w: 1.55, h: 0.32, fontSize: 13, bold: true, color: RUST, align: "right", valign: "middle" });
function fitImg(s, path, w0, h0, x, y, maxW, maxH, alt) {
  let w = maxW, h = w * h0 / w0; if (h > maxH) { h = maxH; w = h * w0 / h0; }
  s.addImage({ path, x: x + (maxW - w) / 2, y, w, h, altText: alt });
}
function deck(kind) {
  const pres = new pptxgen(); pres.layout = "LAYOUT_WIDE"; pres.author = "Mr Smith";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.defineSlideMaster({ title: "DARK", background: { color: INK }, objects: [] });
  pres.defineSlideMaster({ title: "PLAIN", background: { color: "FFFFFF" },
    objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.3, w: 9.6, h: 0.7, fontSize: 30, bold: true, color: INK, valign: "middle", align: "left", margin: 0 }, text: "" } }] });
  const items = kind === "mm" ? D.mm : D.mb;
  const NAME = kind === "mm" ? "Match mine" : "Mini blurt";
  pres.title = `Odds On: ${NAME}s`;
  const per = kind === "mm" ? 1 : 3, first = {}; items.forEach((it, i) => first[it.n] = 3 + i * per);

  // ---- title / how it works
  let s = pres.addSlide({ masterName: "DARK" });
  T(s, "Odds On", { x: 0.7, y: 0.6, w: 6, h: 0.5, fontSize: 22, bold: true, color: PEACH });
  T(s, `${NAME}s`, { x: 0.7, y: 1.1, w: 12, h: 1.2, fontSize: 60, bold: true, color: "FFFFFF", valign: "bottom" });
  const steps = kind === "mm"
    ? [["1", "Pairs", "Partner A faces the board. Partner B sits with their back to it, with a whiteboard."],
       ["2", "Describe", "A describes the diagram. No pointing, no showing, no drawing in the air: words only."],
       ["3", "Draw", "B draws exactly what they hear. B can ask questions."],
       ["4", "Compare", "B turns round. What matches? What's missing? Swap roles for the next one."]]
    : [["1", "Study", "Read the slide for about 60 seconds. Look for the key words and the diagram."],
       ["2", "Hide", "The next slide hides it. Pens down until it's gone."],
       ["3", "Write", "On your own, write and draw everything you remember on your whiteboard."],
       ["4", "Check", "The answer comes back. Tick what you got; add what you missed in a different colour."]];
  steps.forEach(([n, h, d], i) => {
    const x = 0.7 + i * 3.05;
    s.addShape("roundRect", { x, y: 2.75, w: 2.85, h: 3.0, fill: { color: "23262D" }, line: { color: "23262D" }, rectRadius: 0.14 });
    s.addShape("ellipse", { x: x + 0.25, y: 3.0, w: 0.62, h: 0.62, fill: { color: RUST }, line: { color: RUST } });
    T(s, n, { x: x + 0.25, y: 3.0, w: 0.62, h: 0.62, fontSize: 22, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
    T(s, h, { x: x + 0.25, y: 3.8, w: 2.4, h: 0.5, fontSize: 24, bold: true, color: "FFFFFF" });
    T(s, d, { x: x + 0.25, y: 4.35, w: 2.4, h: 1.3, fontSize: 15, color: PALE });
  });
  hBadge(s, 0.7, 6.25, 0.38);
  T(s, "= Higher only. Everything else works for both tiers.", { x: 1.2, y: 6.25, w: 7, h: 0.38, fontSize: 16, color: PALE, valign: "middle" });
  T(s, [{ text: "Contents ▸", options: { hyperlink: { slide: 2 } } }], { x: 10.6, y: 6.25, w: 2.0, h: 0.38, fontSize: 18, bold: true, color: PEACH, align: "right", valign: "middle" });
  s.addNotes(kind === "mm"
    ? "Match mine. Partner A describes the diagram; partner B, facing away, draws it. Swap roles each time. The speaker notes on every slide list the words a good description uses: read them out afterwards, or give them to A as a hint. H = Higher only."
    : "Mini blurt. Students study the slide for about 60 seconds, the next slide hides it, and they write everything they remember on mini whiteboards, alone. Then reveal the answer and check in a different colour. H = Higher only.");

  // ---- contents
  s = pres.addSlide({ masterName: "PLAIN" });
  s.addText("Contents", { placeholder: "title" });
  T(s, "Click a topic to jump to it", { x: 7.0, y: 0.45, w: 5.7, h: 0.4, fontSize: 14, color: MUTED, align: "right", valign: "middle" });
  const rowsN = 10, cw = 4.0, rh = 0.53;
  items.forEach((it, i) => {
    const x = 0.6 + Math.floor(i / rowsN) * (cw + 0.12), y = 1.25 + (i % rowsN) * rh;
    s.addShape("roundRect", { x, y, w: cw, h: rh - 0.08, fill: { color: SAND }, line: { color: SAND }, rectRadius: 0.06 });
    s.addShape("ellipse", { x: x + 0.08, y: y + 0.04, w: 0.37, h: 0.37, fill: { color: INK }, line: { color: INK } });
    T(s, String(it.n), { x: x + 0.08, y: y + 0.04, w: 0.37, h: 0.37, fontSize: 13, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
    T(s, [{ text: it.title, options: { hyperlink: { slide: first[it.n], tooltip: it.title } } }],
      { x: x + 0.55, y, w: cw - 1.05, h: rh - 0.08, fontSize: it.title.length > 34 ? 11.5 : 13, bold: true, color: INK, valign: "middle" });
    if (it.H) hBadge(s, x + cw - 0.43, y + 0.065, 0.32);
  });
  hBadge(s, 0.6, 6.68, 0.3);
  T(s, "Higher only. Everything else works for Foundation and Higher.", { x: 1.0, y: 6.68, w: 8, h: 0.3, fontSize: 12, color: MUTED, valign: "middle" });
  s.addNotes(`${items.filter(x => !x.H).length} work for both tiers; ${items.filter(x => x.H).length} are Higher only (H).`);

  // ---- items
  const head = (sl, it, tag, tagCol) => {
    pill(sl, tag, 0.6, 0.38, 1.6, 0.42, tagCol, 15);
    T(sl, it.title, { x: 2.45, y: 0.3, w: 9.6, h: 0.6, fontSize: it.title.length > 40 ? 24 : 28, bold: true, color: INK, valign: "middle" });
    T(sl, `${NAME} ${it.n}`, { x: 0.6, y: 0.9, w: 3, h: 0.3, fontSize: 12, color: MUTED });
    if (it.H) hBadge(sl, 12.25, 0.38, 0.42);
    back(sl);
  };
  for (const it of items) {
    if (kind === "mm") {
      s = pres.addSlide({ masterName: "PLAIN" }); head(s, it, "Describe it", RUST);
      fitImg(s, it.file, it.w, it.h, 0.6, 1.35, 12.1, 5.35, it.title);
      T(s, "A: describe it in words. B: draw it. No pointing.", { x: 0.6, y: 6.95, w: 8, h: 0.32, fontSize: 13, color: MUTED, valign: "middle" });
      s.addNotes(`Match mine ${it.n}: ${it.title}${it.H ? " (Higher only)" : ""}. A good description includes: ${it.note}`);
    } else {
      s = pres.addSlide({ masterName: "PLAIN" }); head(s, it, "1. Study", NAVY);
      fitImg(s, it.card, it.w, it.h, 0.6, 1.4, 12.1, 5.3, `${it.title}: key facts`);
      T(s, "Study it for about 60 seconds. Then it disappears.", { x: 0.6, y: 6.95, w: 8, h: 0.32, fontSize: 13, color: MUTED, valign: "middle" });
      s.addNotes(`Mini blurt ${it.n}: ${it.title}${it.H ? " (Higher only)" : ""}. From the ${it.sheet}. Give about 60 seconds, then move on.`);

      s = pres.addSlide({ masterName: "DARK" });
      pill(s, "2. Write it", 0.6, 0.38, 1.8, 0.42, RUST, 15);
      if (it.H) hBadge(s, 12.25, 0.38, 0.42);
      T(s, it.title, { x: 0.7, y: 1.6, w: 12, h: 1.2, fontSize: 48, bold: true, color: "FFFFFF", valign: "bottom" });
      T(s, it.prompt.map((r, k) => ({ text: r.t, options: r.sup ? { superscript: true } : {} })),
        { x: 0.7, y: 3.05, w: 11.8, h: 1.4, fontSize: 24, color: PEACH });
      T(s, "From memory, on your own: write and draw everything you can.", { x: 0.7, y: 5.2, w: 11.8, h: 0.6, fontSize: 22, bold: true, color: "FFFFFF" });
      s.addNotes(`Mini blurt ${it.n}: hidden. Give 2 to 3 minutes. The prompt is the same question as on the blurt sheet.`);

      s = pres.addSlide({ masterName: "PLAIN" }); head(s, it, "3. Check", GREEN);
      fitImg(s, it.card, it.w, it.h, 0.6, 1.4, 12.1, 5.3, `${it.title}: key facts`);
      T(s, "Tick what you got. Add what you missed in a different colour.", { x: 0.6, y: 6.95, w: 9, h: 0.32, fontSize: 13, color: MUTED, valign: "middle" });
      s.addNotes(`Mini blurt ${it.n}: check. The full version is on the ${it.sheet}.`);
    }
  }
  const out = `/home/claude/mm/Odds-On-${NAME.replace(" ", "-")}s.pptx`;
  return pres.writeFile({ fileName: out }).then(() => applyTheme(out, THEME)).then(() => console.log("written", out, pres.slides.length));
}
deck("mm").then(() => deck("mb"));
