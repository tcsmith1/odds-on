const pptxgen = require("pptxgenjs");
const fs = require("fs");
const { applyTheme } = require("/root/.claude/skills/synced/72267a8e-e5b4-4ca8-b510-92d3c6156447_574d94b6-1dd8-4627-8b2c-52426ca50f9d/pptx/scripts/apply_theme.js");
const D = JSON.parse(fs.readFileSync("/home/claude/examples/examples.json", "utf8"));
const TIER = process.argv[2] || "Higher";
const THEME = { name: "Odds On examples", headFontFace: "Calibri", bodyFontFace: "Calibri",
  colors: { dk1: "16181D", lt1: "FFFFFF", dk2: "2B2E35", lt2: "F3F1EB", accent1: "1B7A3A", accent2: "A6600A", accent3: "B3261E",
            accent4: "9A3412", accent5: "4A4E57", accent6: "E4E2DA", hlink: "2F5FB5", folHlink: "6A2C91" } };
const INK = "16181D", BODY = "2B2E35", MUTED = "4A4E57", RUST = "9A3412", SAND = "F3F1EB", LINE = "D5D2C6";
const LV = { Good: { c: "1B7A3A", t: "E7F3EB" }, Great: { c: "A6600A", t: "FBF0E0" }, Killer: { c: "B3261E", t: "FAE5E2" } };
const T = (s, text, o) => s.addText(text, Object.assign({ margin: 0, isTextBox: true, fontSize: 16, color: BODY, valign: "top" }, o));
function pill(s, text, x, y, w, h, fill, fs, color = "FFFFFF") {
  s.addShape("roundRect", { x, y, w, h, fill: { color: fill }, line: { color: fill }, rectRadius: Math.min(h / 2, 0.2) });
  T(s, text, { x, y, w, h, fontSize: fs, bold: true, color, align: "center", valign: "middle" });
}

for (const [num, tp] of Object.entries(D)) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.title = `${TIER} topic ${num}: ${tp.name}, lesson examples`;
  pres.defineSlideMaster({ title: "DARK", background: { color: INK },
    objects: [{ placeholder: { options: { name: "title", type: "title", x: 2.75, y: 1.55, w: 10.0, h: 1.9, fontSize: 54, bold: true, color: "FFFFFF", valign: "bottom", align: "left", margin: 0 }, text: "" } }] });
  pres.defineSlideMaster({ title: "EXAMPLE", background: { color: "FFFFFF" },
    objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.95, w: 12.1, h: 0.7, fontSize: 34, bold: true, color: INK, valign: "middle", align: "left", margin: 0 }, text: "" } },
      { text: { text: `${TIER} · Topic ${num} · ${tp.name}`, options: { x: 6.7, y: 0.4, w: 6.0, h: 0.4, fontSize: 13, color: MUTED, align: "right", valign: "middle", margin: 0 } } }] });
  pres.defineSlideMaster({ title: "ANSWERS", background: { color: "FFFFFF" },
    objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.35, w: 8.0, h: 0.75, fontSize: 36, bold: true, color: INK, valign: "middle", align: "left", margin: 0 }, text: "" } },
      { text: { text: `${TIER} · Topic ${num} · ${tp.name}`, options: { x: 6.7, y: 0.5, w: 6.0, h: 0.4, fontSize: 13, color: MUTED, align: "right", valign: "middle", margin: 0 } } }] });

  // ---- title slide
  let s = pres.addSlide({ masterName: "DARK" });
  s.addShape("ellipse", { x: 0.7, y: 1.75, w: 1.7, h: 1.7, fill: { color: RUST }, line: { color: RUST } });
  T(s, String(num), { x: 0.7, y: 1.75, w: 1.7, h: 1.7, fontSize: 66, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
  T(s, `${TIER} Top 30 · Topic ${num}`, { x: 2.75, y: 1.15, w: 10, h: 0.45, fontSize: 20, bold: true, color: "E0A27E" });
  s.addText(tp.name, { placeholder: "title" });
  T(s, [{ text: `Assessed on ${tp.papers} of the 45 ${TIER} papers`, options: { bold: true, color: "FFFFFF", breakLine: true } },
        { text: `It came up in ${tp.sittings} of the 15 exam sittings, June 2017 to June 2025.`, options: { color: "D5D2C6", fontSize: 20 } }],
    { x: 0.7, y: 4.05, w: 12, h: 1.0, fontSize: 28 });
  if (tp.p1) pill(s, "PAPER 1 ★★★★★", 0.7, 5.3, 2.6, 0.48, RUST, 16);
  ["Good", "Great", "Killer"].forEach((l, i) => pill(s, `2 ${l}`, (tp.p1 ? 3.55 : 0.7) + i * 1.45, 5.3, 1.3, 0.48, LV[l].c, 16));
  T(s, "6 examples, one per slide, then the answers", { x: (tp.p1 ? 3.55 : 0.7) + 4.5, y: 5.3, w: 5, h: 0.48, fontSize: 16, color: "D5D2C6", valign: "middle" });
  s.addNotes(`Topic ${num}, ${tp.name}. Lead skill on ${tp.papers}/45 ${TIER} papers (${tp.sittings}/15 sittings, 2017–2025). Two examples at each level of the worksheet: Good, Great, Killer. Answers are on the final slide.`);

  // ---- example slides
  tp.ex.forEach((e, i) => {
    const sl = pres.addSlide({ masterName: "EXAMPLE" });
    pill(sl, e.level, 0.6, 0.4, 1.25, 0.42, LV[e.level].c, 16);
    T(sl, `Example ${i + 1} of 6`, { x: 2.0, y: 0.4, w: 3.5, h: 0.42, fontSize: 16, bold: true, color: MUTED, valign: "middle" });
    sl.addText(e.skill, { placeholder: "title" });
    const hasT = !!e.table, fs = hasT ? 24 : 30;
    const tW = hasT ? [...Array(e.table[0].length).keys()].map(ci => Math.max(0.95, Math.max(...e.table.map(r => r[ci].length)) * 0.135 + 0.3)).reduce((a, b) => a + b, 0) : 0;
    const tw = hasT ? 12.73 - tW - 0.6 - 0.4 : 12.1;
    const paras = e.q.map((p, j) => ({ text: p, options: { breakLine: j < e.q.length - 1, paraSpaceAfter: 14 } }));
    T(sl, paras, { x: 0.6, y: 2.0, w: tw, h: 4.6, fontSize: fs, color: INK });
    if (hasT) {
      const nc = e.table[0].length;
      const colW = [...Array(nc).keys()].map(ci => Math.max(0.95, Math.max(...e.table.map(r => r[ci].length)) * 0.135 + 0.3));
      const tw2 = colW.reduce((a, b) => a + b, 0);
      const rows = e.table.map((r, ri) => r.map((c, ci) => ({ text: c, options: {
        bold: ri === 0 || ci === 0, fill: { color: (ri === 0 || ci === 0) ? SAND : "FFFFFF" }, color: INK, align: ci === 0 && colW[0] > 1.2 ? "left" : "center" } })));
      sl.addTable(rows, { x: 12.73 - tw2, y: 2.05, w: tw2, colW, rowH: e.table.length > 3 ? 0.62 : 0.7,
        fontSize: 20, fontFace: "Calibri", valign: "middle", border: { type: "solid", pt: 1, color: "9A9890" }, margin: [0.02, 0.08, 0.02, 0.1] });
      if (tw2 > 5.4) console.log("WIDE TABLE", num, i + 1, tw2);
    }
    T(sl, `Worksheet ${e.ws}`, { x: 0.6, y: 6.85, w: 6, h: 0.35, fontSize: 13, color: MUTED });
    sl.addNotes(`${e.level} example ${i + 1}: ${e.skill}. ${e.note} Prepares students for worksheet ${e.ws}. Answer: ${e.a.map(a => a.replace(/^!/, "").replace(/\$|\\dfrac\{(\d+)\}\{(\d+)\}|\\times/g, (m, p, q) => p ? `${p}/${q}` : m === "\\times" ? "×" : "")).join("; ")}.`);
  });

  // ---- answers slide
  s = pres.addSlide({ masterName: "ANSWERS" });
  s.addText("Answers", { placeholder: "title" });
  const cw = 3.95, gx = 0.18, ch = 2.72, gy = 0.2, x0 = 0.6, y0 = 1.35;
  tp.ex.forEach((e, i) => {
    const x = x0 + (i % 3) * (cw + gx), y = y0 + Math.floor(i / 3) * (ch + gy);
    s.addShape("roundRect", { x, y, w: cw, h: ch, fill: { color: LV[e.level].t }, line: { color: LV[e.level].t }, rectRadius: 0.1 });
    pill(s, e.level, x + 0.18, y + 0.16, 0.95, 0.32, LV[e.level].c, 12);
    T(s, `Example ${i + 1}`, { x: x + 1.25, y: y + 0.16, w: 2.5, h: 0.32, fontSize: 13, bold: true, color: MUTED, valign: "middle" });
    let yy = y + 0.62;
    e.al.forEach(l => {
      if (l.img) {
        const h = l.h / 200 * (18 / 30), w = l.w / 200 * (18 / 30);
        s.addImage({ path: "/home/claude/examples/" + l.img, x: x + 0.2, y: yy, w, h, altText: l.text.replace(/\$|\\dfrac|\\times/g, " ") });
        yy += h + 0.05;
      } else {
        const nl = Math.ceil(l.text.length / 44);
        if (nl > 1) console.log("WRAP", num, i + 1, l.text);
        T(s, l.text, { x: x + 0.2, y: yy, w: cw - 0.4, h: 0.3 * nl, fontSize: 15, bold: l.final, color: l.final ? LV[e.level].c : BODY, valign: "middle", fit: "none" });
        yy += 0.3 * nl + 0.06;
      }
    });
    if (yy > y + ch - 0.05) console.log("OVERFLOW", num, i + 1, (yy - y).toFixed(2));
  });
  s.addNotes(tp.ex.map((e, i) => `${i + 1} (${e.level}): ${e.note}`).join("  "));

  const out = `/home/claude/examples/${TIER}-${String(num).padStart(2, "0")}-${tp.name.replace(/&/g, "and").replace(/[^A-Za-z0-9]+/g, "-")}-examples.pptx`;
  pres.writeFile({ fileName: out }).then(() => applyTheme(out, THEME)).then(() => console.log("written", out));
}
