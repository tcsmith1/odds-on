const pptxgen = require("pptxgenjs");
const fs = require("fs");
const { applyTheme } = require("/root/.claude/skills/synced/72267a8e-e5b4-4ca8-b510-92d3c6156447_574d94b6-1dd8-4627-8b2c-52426ca50f9d/pptx/scripts/apply_theme.js");
const TIER = process.argv[2] || "Higher";
const D = JSON.parse(fs.readFileSync(`/home/claude/examples/${TIER.toLowerCase()}.json`, "utf8"));
const NAMES = JSON.parse(fs.readFileSync(`/home/claude/examples/${TIER.toLowerCase()}_names.json`, "utf8")); // {num: [name, papers, p1]}
const OUT = `/home/claude/examples/${TIER}-Top-30-lesson-examples.pptx`;
const THEME = { name: "Odds On examples", headFontFace: "Calibri", bodyFontFace: "Calibri",
  colors: { dk1: "16181D", lt1: "FFFFFF", dk2: "2B2E35", lt2: "F3F1EB", accent1: "1B7A3A", accent2: "A6600A", accent3: "B3261E",
            accent4: "9A3412", accent5: "4A4E57", accent6: "E4E2DA", hlink: "9A3412", folHlink: "9A3412" } };
const INK = "16181D", BODY = "2B2E35", MUTED = "4A4E57", RUST = "9A3412", SAND = "F3F1EB", LINE = "D5D2C6";
const LV = { Good: { c: "1B7A3A", t: "E7F3EB" }, Great: { c: "A6600A", t: "FBF0E0" }, Killer: { c: "B3261E", t: "FAE5E2" } };
const T = (s, text, o) => s.addText(text, Object.assign({ margin: 0, isTextBox: true, fontSize: 16, color: BODY, valign: "top" }, o));
function pill(s, text, x, y, w, h, fill, fs, color = "FFFFFF") {
  s.addShape("roundRect", { x, y, w, h, fill: { color: fill }, line: { color: fill }, rectRadius: Math.min(h / 2, 0.2) });
  T(s, text, { x, y, w, h, fontSize: fs, bold: true, color, align: "center", valign: "middle" });
}
const back = (s, dark) => T(s, [{ text: "◂ Contents", options: { hyperlink: { slide: 2, tooltip: "Back to the contents" } } }],
  { x: dark ? 0.7 : 11.45, y: dark ? 0.45 : 6.88, w: 1.3, h: 0.32, fontSize: 13, bold: true, color: dark ? "E0A27E" : RUST, align: dark ? "left" : "right", valign: "middle" });
const nums = Object.keys(D).map(Number).sort((a, b) => a - b);
const coverSlide = {}; nums.forEach((n, i) => coverSlide[n] = 3 + i * 8);

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = `${TIER} Top 30 lesson examples`;
pres.author = "Mr Smith";
pres.defineSlideMaster({ title: "DARK", background: { color: INK },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: 2.75, y: 1.55, w: 10.0, h: 1.9, fontSize: 54, bold: true, color: "FFFFFF", valign: "bottom", align: "left", margin: 0 }, text: "" } }] });
pres.defineSlideMaster({ title: "PLAIN", background: { color: "FFFFFF" },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.95, w: 12.1, h: 0.7, fontSize: 34, bold: true, color: INK, valign: "middle", align: "left", margin: 0 }, text: "" } }] });
pres.defineSlideMaster({ title: "TOP", background: { color: "FFFFFF" },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.35, w: 8.0, h: 0.75, fontSize: 36, bold: true, color: INK, valign: "middle", align: "left", margin: 0 }, text: "" } }] });

// ---- deck title
let s = pres.addSlide({ masterName: "DARK" });
T(s, "Odds On", { x: 0.7, y: 1.0, w: 10, h: 0.5, fontSize: 22, bold: true, color: "E0A27E" });
T(s, `${TIER} Top 30: lesson examples`, { x: 0.7, y: 1.6, w: 12, h: 1.8, fontSize: 54, bold: true, color: "FFFFFF", valign: "bottom" });
T(s, "For each worksheet: 2 Good, 2 Great and 2 Killer examples, one per slide, then the answers.", { x: 0.7, y: 3.65, w: 11.5, h: 0.9, fontSize: 22, color: "D5D2C6" });
["Good", "Great", "Killer"].forEach((l, i) => pill(s, l, 0.7 + i * 1.55, 4.85, 1.35, 0.48, LV[l].c, 17));
T(s, [{ text: "Go to the contents ▸", options: { hyperlink: { slide: 2 } } }], { x: 0.7, y: 5.75, w: 4, h: 0.45, fontSize: 18, bold: true, color: "E0A27E" });
s.addNotes("Click a topic on the contents page to jump to its examples. Every topic slide has a Contents link to come back.");

// ---- contents
s = pres.addSlide({ masterName: "TOP" });
s.addText("Contents", { placeholder: "title" });
T(s, "Click a topic to jump to its examples", { x: 6.7, y: 0.5, w: 6.0, h: 0.4, fontSize: 14, color: MUTED, align: "right", valign: "middle" });
const NN = Object.keys(NAMES).length, cols = 3, rowsN = Math.ceil(NN / 3), cw = 4.0, gx = 0.12, rh = Math.min(0.555, 5.55 / rowsN), y0 = 1.3;
Object.keys(NAMES).map(Number).sort((a, b) => a - b).forEach((n, i) => {
  const [name, papers, p1, lbl] = NAMES[n], built = n in coverSlide;
  const x = 0.6 + Math.floor(i / rowsN) * (cw + gx), y = y0 + (i % rowsN) * rh;
  s.addShape("roundRect", { x, y, w: cw, h: rh - 0.08, fill: { color: built ? SAND : "FAFAF7" }, line: { color: built ? SAND : "ECEAE3" }, rectRadius: 0.06 });
  s.addShape("ellipse", { x: x + 0.08, y: y + 0.045, w: 0.38, h: 0.38, fill: { color: built ? (p1 ? RUST : INK) : "BDBAB0" }, line: { color: built ? (p1 ? RUST : INK) : "BDBAB0" } });
  T(s, String(lbl || n), { x: x + 0.08, y: y + 0.045, w: 0.38, h: 0.38, fontSize: 13, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
  T(s, built ? [{ text: name, options: { hyperlink: { slide: coverSlide[n], tooltip: `Go to topic ${n}` } } }] : name,
    { x: x + 0.56, y, w: cw - 1.3, h: rh - 0.08, fontSize: name.length > 30 ? 12 : 14, bold: built, color: built ? INK : "9A9890", valign: "middle" });
  T(s, `${papers}/45`, { x: x + cw - 0.72, y, w: 0.62, h: rh - 0.08, fontSize: 12, color: built ? MUTED : "B5B2A8", align: "right", valign: "middle" });
});
pill(s, "", 0.6, 6.95, 0.3, 0.3, RUST, 10);
T(s, "Rust number = PAPER 1 ★★★★★ priority topic.  n/45 = papers the topic's lead skill was on, 2017–2025.", { x: 1.0, y: 6.95, w: 11.5, h: 0.3, fontSize: 12, color: MUTED, valign: "middle" });

// ---- topics
for (const num of nums) {
  const tp = D[num];
  const L = tp.label || String(num);
  const head = `${TIER} · Topic ${L} · ${tp.name}`;
  s = pres.addSlide({ masterName: "DARK", sectionTitle: undefined });
  back(s, true);
  s.addShape("ellipse", { x: 0.7, y: 1.75, w: 1.7, h: 1.7, fill: { color: RUST }, line: { color: RUST } });
  T(s, L, { x: 0.7, y: 1.75, w: 1.7, h: 1.7, fontSize: 66, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
  T(s, `${TIER} Top 30 · Topic ${L}`, { x: 2.75, y: 1.15, w: 10, h: 0.45, fontSize: 20, bold: true, color: "E0A27E" });
  s.addText(tp.name, { placeholder: "title", fontSize: tp.name.length > 32 ? 42 : 54 });
  T(s, [{ text: `Assessed on ${tp.papers} of the 45 ${TIER} papers`, options: { bold: true, color: "FFFFFF", breakLine: true } },
        { text: `It came up in ${tp.sittings} of the 15 exam sittings, June 2017 to June 2025.`, options: { color: "D5D2C6", fontSize: 20 } }],
    { x: 0.7, y: 4.05, w: 12, h: 1.0, fontSize: 28 });
  if (tp.p1) pill(s, "PAPER 1 ★★★★★", 0.7, 5.3, 2.6, 0.48, RUST, 16);
  const lx = tp.p1 ? 3.55 : 0.7;
  ["Good", "Great", "Killer"].forEach((l, i) => pill(s, `2 ${l}`, lx + i * 1.45, 5.3, 1.3, 0.48, LV[l].c, 16));
  T(s, "6 examples, one per slide, then the answers", { x: lx + 4.5, y: 5.3, w: 5, h: 0.48, fontSize: 16, color: "D5D2C6", valign: "middle" });
  s.addNotes(`Topic ${L}, ${tp.name}. Lead skill on ${tp.papers}/45 ${TIER} papers (${tp.sittings}/15 sittings, 2017–2025). Two examples at each level of the worksheet. Answers on the final slide of the topic.`);

  tp.ex.forEach((e, i) => {
    const sl = pres.addSlide({ masterName: "PLAIN" });
    pill(sl, e.level, 0.6, 0.4, 1.25, 0.42, LV[e.level].c, 16);
    T(sl, `Example ${i + 1} of 6`, { x: 2.0, y: 0.4, w: 3.5, h: 0.42, fontSize: 16, bold: true, color: MUTED, valign: "middle" });
    T(sl, head, { x: 5.7, y: 0.4, w: 7.0, h: 0.42, fontSize: 13, color: MUTED, align: "right", valign: "middle" });
    sl.addText(e.skill, { placeholder: "title" });
    // visual on the right
    let vw = 0;
    if (e.table) {
      const nc = e.table[0].length;
      const colW = [...Array(nc).keys()].map(ci => Math.max(0.95, Math.max(...e.table.map(r => r[ci].length)) * 0.135 + 0.3));
      vw = colW.reduce((a, b) => a + b, 0);
      const rows = e.table.map((r, ri) => r.map((c, ci) => ({ text: c, options: {
        bold: ri === 0 || ci === 0, fill: { color: (ri === 0 || ci === 0) ? SAND : "FFFFFF" }, color: INK, align: ci === 0 && colW[0] > 1.2 ? "left" : "center" } })));
      sl.addTable(rows, { x: 12.73 - vw, y: 2.05, w: vw, colW, rowH: e.table.length > 3 ? 0.62 : 0.7,
        fontSize: 20, fontFace: "Calibri", valign: "middle", border: { type: "solid", pt: 1, color: "9A9890" }, margin: [0.02, 0.08, 0.02, 0.1] });
    } else if (e.fig) {
      const [pw, ph] = e.figwh; let h = Math.min(4.75, e.figh || 4.75), w = h * pw / ph;
      if (w > 5.6) { w = 5.6; h = w * ph / pw; }
      vw = w;
      sl.addImage({ path: `/home/claude/examples/fig/${e.fig}.png`, x: 12.73 - w, y: 1.95, w, h, altText: e.alt || e.skill });
    }
    const fs = vw ? 24 : 30, tw = vw ? 12.73 - vw - 1.0 : 12.1;
    let yy = 2.0;
    e.ql.forEach(q => {
      if (q.img) {
        const qs = (fs / 30) * (/\^\{.?\\frac/.test(q.text) ? 1.35 : 1.08), h = q.h / 200 * qs, w = q.w / 200 * qs;
        sl.addImage({ path: "/home/claude/examples/" + q.img, x: 0.6, y: yy, w, h, altText: q.text.replace(/\$|\\dfrac|\\times/g, " ") });
        if (w > tw + 0.05) console.log("Q IMG WIDE", num, i + 1);
        yy += h + 0.2;
      } else {
        const cpl = tw * 72 / (fs * 0.40), nl = Math.max(1, Math.ceil(q.text.length / cpl)), h = nl * fs * 1.22 / 72;
        T(sl, q.text, { x: 0.6, y: yy, w: tw, h, fontSize: fs, color: INK, fit: "none" });
        yy += h + 0.2;
      }
    });
    if (yy > 6.7) console.log("Q TALL", num, i + 1, yy.toFixed(2));
    T(sl, `Worksheet ${e.ws}`, { x: 0.6, y: 6.88, w: 8, h: 0.32, fontSize: 13, color: MUTED, valign: "middle" });
    back(sl, false);
    const plain = t => t.replace(/^!/, "").replace(/\$/g, "").replace(/\\dfrac\{([^{}]*)\}\{([^{}]*)\}/g, "($1)/($2)").replace(/\\times/g, "×");
    sl.addNotes(`${e.level} example ${i + 1}: ${e.skill}. ${e.note} Prepares students for worksheet ${e.ws}. Answer: ${e.a.map(plain).join("; ")}.`);
  });

  s = pres.addSlide({ masterName: "TOP" });
  s.addText("Answers", { placeholder: "title" });
  T(s, head, { x: 5.7, y: 0.5, w: 7.0, h: 0.4, fontSize: 13, color: MUTED, align: "right", valign: "middle" });
  const cw2 = 3.95, gx2 = 0.18, ch = 2.62, gy = 0.18, ay0 = 1.3;
  tp.ex.forEach((e, i) => {
    const x = 0.6 + (i % 3) * (cw2 + gx2), y = ay0 + Math.floor(i / 3) * (ch + gy);
    s.addShape("roundRect", { x, y, w: cw2, h: ch, fill: { color: LV[e.level].t }, line: { color: LV[e.level].t }, rectRadius: 0.1 });
    pill(s, e.level, x + 0.18, y + 0.14, 0.95, 0.32, LV[e.level].c, 12);
    T(s, `Example ${i + 1}`, { x: x + 1.25, y: y + 0.14, w: 2.5, h: 0.32, fontSize: 13, bold: true, color: MUTED, valign: "middle" });
    let yy = y + 0.58;
    const avail = ch - 0.62;
    const need = sc => e.al.reduce((t, l) => t + (l.img ? l.h / 200 * sc + 0.05 : 0.29 * Math.ceil(l.text.length / 41) + 0.05), 0);
    let sc = 17 / 30;
    while (need(sc) > avail && sc > 14 / 30) sc -= 0.01;
    e.al.forEach(l => {
      if (l.img) {
        const h = l.h / 200 * sc, w = l.w / 200 * sc;
        s.addImage({ path: "/home/claude/examples/" + l.img, x: x + 0.2, y: yy, w, h, altText: l.text.replace(/\$|\\dfrac|\\times/g, " ") });
        if (w > cw2 - 0.3) console.log("A IMG WIDE", num, i + 1);
        yy += h + 0.05;
      } else {
        const nl = Math.ceil(l.text.length / 41);
        if (nl > 1) console.log("WRAP", num, i + 1, l.text);
        T(s, l.text, { x: x + 0.2, y: yy, w: cw2 - 0.4, h: 0.29 * nl, fontSize: 15, bold: l.final, color: l.final ? LV[e.level].c : BODY, valign: "middle", fit: "none" });
        yy += 0.29 * nl + 0.05;
      }
    });
    if (yy > y + ch - 0.04) console.log("A OVERFLOW", num, i + 1, (yy - y).toFixed(2));
  });
  back(s, false);
  s.addNotes(tp.ex.map((e, i) => `${i + 1} (${e.level}): ${e.note}`).join("  "));
}
pres.writeFile({ fileName: OUT }).then(() => applyTheme(OUT, THEME)).then(() => console.log("written", OUT, pres.slides.length, "slides"));
