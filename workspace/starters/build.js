const pptxgen = require("pptxgenjs");
const fs = require("fs");
const sizeOf = (p) => { const b = fs.readFileSync(p); return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) }; };
const { applyTheme } = require("/root/.claude/skills/synced/72267a8e-e5b4-4ca8-b510-92d3c6156447_574d94b6-1dd8-4627-8b2c-52426ca50f9d/pptx/scripts/apply_theme.js");
const CFG = { data: process.argv[2] || "starters.json", out: process.argv[3] || "Big-10-starters.pptx", tier: process.argv[4] || "Higher" };
const D = JSON.parse(fs.readFileSync(CFG.data, "utf8"));

const THEME = { name: "Starters", headFontFace: "Calibri", bodyFontFace: "Calibri",
  colors: { dk1: "16181D", lt1: "FFFFFF", dk2: "2B2E35", lt2: "F3F1EB", accent1: "1B7A3A", accent2: "A6600A", accent3: "B3261E",
            accent4: "9A3412", accent5: "4A4E57", accent6: "E4E2DA", hlink: "2F5FB5", folHlink: "6A2C91" } };
const LV = { Good: { c: "1B7A3A", t: "E7F3EB" }, Great: { c: "A6600A", t: "FBF0E0" }, Killer: { c: "B3261E", t: "FAE5E2" } };
const W = 13.333, H = 7.5;

// markup ^{..} -> runs
function runs(s, base) {
  s = s.replace(/\([^()]{1,10}\)/g, m => m.replace(/ /g, "\u00A0"));
  const out = []; const re = /\^\{([^}]*)\}/g; let i = 0, m;
  while ((m = re.exec(s))) {
    if (m.index > i) out.push({ text: s.slice(i, m.index), options: { ...base } });
    out.push({ text: m[1], options: { ...base, superscript: true } }); i = re.lastIndex;
  }
  if (i < s.length) out.push({ text: s.slice(i), options: { ...base } });
  return out;
}

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Big 10 starters";
const C = pres.SchemeColor;

pres.defineSlideMaster({ title: "DARK", background: { color: "16181D" },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.7, y: 1.6, w: 11.9, h: 1.3, fontSize: 44, bold: true, color: "FFFFFF", valign: "bottom", align: "left", margin: 0 }, text: "" } }] });
pres.defineSlideMaster({ title: "STARTER", background: { color: "FFFFFF" },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.4, y: 0.25, w: 6.5, h: 0.7, fontSize: 36, bold: true, color: "16181D", valign: "middle", align: "left", margin: 0 }, text: "" } }] });

const P1 = CFG.tier === "Higher" ? { set: [1, 2, 10, 11, 16, 29], min: 13 } : { set: [1, 2, 3, 13, 14, 29, 30], min: 12 };
const RUST = "9A3412", P1TXT = "PAPER 1 ★★★★★";
// ---------- title slide
pres.addSection({ title: "Introduction" });
let s = pres.addSlide({ masterName: "DARK", sectionTitle: "Introduction" });
s.addText("Big 10 starters", { placeholder: "title" });
s.addText(`AQA GCSE Maths ${CFG.tier} · 12 starters · 12 questions each · the Top 8 + key Paper 1 topics ${D.topics.slice(8).map(t => t[0]).join(", ").replace(/, (\d+)$/, " & $1")}`, { x: 0.7, y: 3.0, w: 11.9, h: 0.5, fontSize: 18, color: "D5D2C6", margin: 0, isTextBox: true });
let y0 = 4.0;
[["Good", "the core skill"], ["Great", "a step up"], ["Killer", "exam-style stretch"]].forEach(([l, d], i) => {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.7 + i * 3.1, y: y0, w: 1.1, h: 0.42, fill: { color: LV[l].c }, rectRadius: 0.21, line: { color: LV[l].c } });
  s.addText(l, { x: 0.7 + i * 3.1, y: y0, w: 1.1, h: 0.42, fontSize: 15, bold: true, color: "FFFFFF", align: "center", valign: "middle", margin: 0, isTextBox: true });
  s.addText(d, { x: 1.9 + i * 3.1, y: y0, w: 1.8, h: 0.42, fontSize: 15, color: "FFFFFF", valign: "middle", margin: 0, isTextBox: true });
});
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.7, y: 4.72, w: 1.75, h: 0.34, fill: { color: RUST }, line: { color: RUST }, rectRadius: 0.06 });
s.addText(P1TXT, { x: 0.7, y: 4.72, w: 1.75, h: 0.34, fontSize: 12, bold: true, color: "FFFFFF", align: "center", valign: "middle", margin: 0, isTextBox: true, charSpacing: 0.5 });
s.addText(`Paper 1 priority, as in the revision pack: the topic was on the non-calculator paper in at least ${P1.min} of the 15 sittings (2017–2025). Its cards carry this tab.`, { x: 2.6, y: 4.72, w: 10.0, h: 0.34, fontSize: 15, color: "FFFFFF", valign: "middle", margin: 0, isTextBox: true });
s.addText("Every starter has 4 Good, 4 Great and 4 Killer questions, and the Killer questions move to different topics each time. The topics stay in the same place in the grid, so students can see their progress on the record sheet.", { x: 0.7, y: 5.35, w: 11.9, h: 0.9, fontSize: 15, color: "D5D2C6", margin: 0, isTextBox: true, valign: "top" });

// ---------- record sheet
pres.addSection({ title: "Record sheet" });
s = pres.addSlide({ masterName: "STARTER", sectionTitle: "Record sheet" });
s.addText("My starter record", { placeholder: "title" });
s.addText("Name ______________________", { x: 7.2, y: 0.38, w: 5.7, h: 0.45, fontSize: 16, color: "2B2E35", align: "right", margin: 0, isTextBox: true });
const nS = D.starters.length;
const hdr = [{ text: "Topic", options: { bold: true, fill: { color: "F3F1EB" }, color: "16181D", align: "left" } }, { text: "Paper 1", options: { bold: true, fill: { color: "F3F1EB" }, color: RUST, align: "center" } }]
  .concat(D.starters.map((_, i) => ({ text: `S${i + 1}`, options: { bold: true, fill: { color: "F3F1EB" }, color: "16181D", align: "center" } })));
const rows = [hdr];
D.topics.forEach(([t, name], ti) => {
  const r = [{ text: `${t}  ${name}`, options: { bold: false, color: "16181D", align: "left" } }, { text: P1.set.includes(t) ? "★★★★★" : "", options: { bold: true, color: RUST, fontSize: 10, align: "center" } }];
  D.starters.forEach((st) => { const l = st[ti].level; r.push({ text: l === "Great" ? "Gr" : l[0], options: { color: LV[l].c, fill: { color: LV[l].t }, align: "center", bold: true, fontSize: 10 } }); });
  rows.push(r);
});
rows.push([{ text: "Score out of 12", options: { bold: true, fill: { color: "F3F1EB" }, color: "16181D" } }, { text: "", options: { fill: { color: "F3F1EB" } } }].concat(D.starters.map(() => ({ text: "", options: { fill: { color: "FFFFFF" } } }))));
s.addTable(rows, { x: 0.4, y: 1.15, w: 12.53, colW: [3.3, 1.05].concat(Array(nS).fill((12.53 - 4.35) / nS)), rowH: 0.36, fontSize: 13, border: { type: "solid", pt: 0.75, color: "C9C6BB" }, valign: "middle", margin: 0.05 });
s.addText([{ text: "How to use it: ", options: { bold: true } }, { text: "tick or cross each box after the answers. The letter shows the level you met that topic at: " },
  { text: "G", options: { bold: true, color: LV.Good.c } }, { text: " Good, " }, { text: "Gr", options: { bold: true, color: LV.Great.c } }, { text: " Great, " }, { text: "K", options: { bold: true, color: LV.Killer.c } }, { text: " Killer. A cross on a Killer is fine: a tick next time is progress. " }, { text: "★★★★★", options: { bold: true, color: RUST } }, { text: " in the Paper 1 column marks a non-calculator priority topic." }],
  { x: 0.4, y: 6.6, w: 12.53, h: 0.55, fontSize: 14, color: "2B2E35", margin: 0, isTextBox: true, valign: "top" });

// ---------- starters
const gx = 0.4, gy = 1.15, gw = 12.533, gh = 6.05, gap = 0.18;
const cw = (gw - 3 * gap) / 4, ch = (gh - 2 * gap) / 3;
function cardFrame(sl, c, i, x, y) {
  sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: cw, h: ch, fill: { color: LV[c.level].t }, line: { color: LV[c.level].t }, rectRadius: 0.08, objectName: `card ${i + 1}` });
  sl.addShape(pres.shapes.OVAL, { x: x + 0.12, y: y + 0.1, w: 0.34, h: 0.34, fill: { color: "16181D" }, line: { color: "16181D" } });
  sl.addText(String(i + 1), { x: x + 0.12, y: y + 0.1, w: 0.34, h: 0.34, fontSize: 13, bold: true, color: "FFFFFF", align: "center", valign: "middle", margin: 0, isTextBox: true });
  sl.addText(c.name, { x: x + 0.52, y: y + 0.1, w: cw - 1.5, h: 0.34, fontSize: 11, color: "4A4E57", valign: "middle", margin: 0, isTextBox: true });
  sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + cw - 0.92, y: y + 0.12, w: 0.8, h: 0.3, fill: { color: LV[c.level].c }, line: { color: LV[c.level].c }, rectRadius: 0.15 });
  if (P1.set.includes(c.topic)) {
    sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 0.55, y: y - 0.1, w: 1.18, h: 0.2, fill: { color: RUST }, line: { color: RUST }, rectRadius: 0.05, objectName: `Paper 1 badge ${i + 1}` });
    sl.addText(P1TXT, { x: x + 0.55, y: y - 0.1, w: 1.18, h: 0.2, fontSize: 8, bold: true, color: "FFFFFF", align: "center", valign: "middle", margin: 0, isTextBox: true });
  }
  sl.addText(c.level, { x: x + cw - 0.92, y: y + 0.12, w: 0.8, h: 0.3, fontSize: 11, bold: true, color: "FFFFFF", align: "center", valign: "middle", margin: 0, isTextBox: true });
}
D.starters.forEach((st, si) => {
  const sec = `Starter ${si + 1}`; pres.addSection({ title: sec });
  const q = pres.addSlide({ masterName: "STARTER", sectionTitle: sec });
  q.addText(`Starter ${si + 1}`, { placeholder: "title" });
  q.addText("12 questions · 10 minutes · show your working", { x: 7.0, y: 0.38, w: 5.93, h: 0.45, fontSize: 16, color: "4A4E57", align: "right", margin: 0, isTextBox: true });
  const a = pres.addSlide({ masterName: "STARTER", sectionTitle: sec });
  a.addText(`Starter ${si + 1}: answers`, { placeholder: "title" });
  a.addText("Tick or cross each one on your record sheet", { x: 7.0, y: 0.38, w: 5.93, h: 0.45, fontSize: 16, color: "4A4E57", align: "right", margin: 0, isTextBox: true });
  const notes = [];
  st.forEach((c, i) => {
    const x = gx + (i % 4) * (cw + gap), y = gy + Math.floor(i / 4) * (ch + gap);
    // question card
    cardFrame(q, c, i, x, y);
    const len = c.q.length;
    const fsz = len > 125 ? 14 : len > 80 ? 15 : 16;
    if (c.img) {
      const p = `img/${c.img}.png`, d = sizeOf(p);
      q.addText(runs(c.q, { fontSize: 16, color: "16181D" }), { x: x + 0.15, y: y + 0.52, w: cw * 0.36, h: ch - 0.62, margin: 0, isTextBox: true, valign: "top" });
      const maxW = cw * 0.6, maxH = ch - 0.56; let ih = maxH, iw = ih * d.w / d.h; if (iw > maxW) { iw = maxW; ih = iw * d.h / d.w; }
      q.addImage({ path: p, x: x + cw - 0.1 - iw, y: y + 0.5 + (maxH - ih) / 2, w: iw, h: ih, altText: `Diagram for question ${i + 1}` });
    } else if (c.table) {
      q.addText(runs(c.q, { fontSize: 14, color: "16181D" }), { x: x + 0.15, y: y + 0.5, w: cw - 0.3, h: 0.5, margin: 0, isTextBox: true, valign: "top" });
      q.addTable(c.table.map(r => r.map((v, j) => ({ text: v, options: { bold: j === 0, align: j === 0 ? "left" : "center", fill: { color: "FFFFFF" } } }))),
        { x: x + 0.15, y: y + 1.02, w: cw - 0.3, colW: [0.93, (cw - 1.23) / 3, (cw - 1.23) / 3, (cw - 1.23) / 3], rowH: 0.24, fontSize: 12, color: "16181D", border: { type: "solid", pt: 0.75, color: "4A4E57" }, margin: 0.02, valign: "middle" });
    } else if (c.mimg) {
      q.addText(runs(c.q, { fontSize: 16, color: "16181D" }), { x: x + 0.15, y: y + 0.52, w: cw - 0.3, h: 0.35, margin: 0, isTextBox: true, valign: "top" });
      const d = sizeOf(c.mimg); let iw = d.w / 200 * 0.75, ih = d.h / 200 * 0.75; const mw = cw - 0.3, mh = ch - 1.0;
      if (iw > mw) { ih *= mw / iw; iw = mw; } if (ih > mh) { iw *= mh / ih; ih = mh; }
      q.addImage({ path: c.mimg, x: x + 0.15, y: y + 0.92, w: iw, h: ih, altText: c.m });
    } else {
      q.addText(runs(c.q, { fontSize: fsz, color: "16181D" }), { x: x + 0.15, y: y + 0.52, w: cw - 0.3, h: ch - 0.62, margin: 0, isTextBox: true, valign: "top", paraSpaceAfter: 0 });
    }
    // answer card
    cardFrame(a, c, i, x, y);
    const qshort = c.img ? c.q + " (diagram)" : c.table ? c.q + " (timetable)" : c.q;
    a.addText(runs(qshort, { fontSize: qshort.length > 120 ? 10 : 11, color: "4A4E57" }), { x: x + 0.15, y: y + 0.5, w: cw - 0.3, h: c.mimg ? 0.22 : 0.8, margin: 0, isTextBox: true, valign: "top" });
    if (c.mimg) { const d = sizeOf(c.mimg); let ih = Math.min(0.36, d.h / 200 * 0.4), iw = ih * d.w / d.h; a.addImage({ path: c.mimg, x: x + 0.15, y: y + 0.74, w: iw, h: ih, altText: c.m }); }
    let wh = c.w ? 0.34 : 0; const bottom = y + ch - 0.1;
    if (c.aimg) {
      const d = sizeOf(c.aimg); let ih = Math.min(d.h / 200 * 0.7, 0.66), iw = ih * d.w / d.h;
      a.addImage({ path: c.aimg, x: x + 0.15, y: bottom - ih, w: iw, h: ih, altText: c.a });
      if (c.w) { a.addText(runs(c.w, { fontSize: 12, color: "2B2E35" }), { x: x + 0.27 + iw, y: bottom - ih, w: cw - 0.42 - iw, h: ih, margin: 0, isTextBox: true, valign: "bottom" }); wh = 0; }
    } else {
      a.addText(runs(c.a, { fontSize: 20, bold: true, color: LV[c.level].c }), { x: x + 0.15, y: y + 1.2, w: cw - 0.3, h: bottom - wh - (y + 1.2), margin: 0, isTextBox: true, valign: "bottom" });
    }
    if (c.w && wh) a.addText(runs(c.w, { fontSize: 12, color: "2B2E35" }), { x: x + 0.15, y: bottom - wh, w: cw - 0.3, h: wh, margin: 0, isTextBox: true, valign: "top" });
    notes.push(`${i + 1}. ${c.name} (${c.level}): ${c.a.replace(/\^\{([^}]*)\}/g, "^$1")}`);
  });
  q.addNotes("Answers: " + notes.join(" | "));
});

pres.writeFile({ fileName: CFG.out }).then(async () => { await applyTheme(CFG.out, THEME); console.log("written"); });
