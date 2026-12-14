const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, PageBreak, AlignmentType, TabStopType,
  Table, TableRow, TableCell, WidthType, ShadingType, BorderStyle,
  Math: OMath, MathRun, MathFraction,
} = require("docx");

const FONT = "Arial";
const RIGHT = 9638; // A4 text width with 1" margins ≈ 9638 DXA

function pngSize(file) {
  const b = fs.readFileSync(file);
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
}
function img(file, widthPx) {
  const s = pngSize(file);
  return new Paragraph({
    alignment: AlignmentType.CENTER, spacing: { before: 120, after: 120 },
    children: [new ImageRun({ type: "png", data: fs.readFileSync(file),
      transformation: { width: widthPx, height: Math.round(widthPx * s.h / s.w) } })],
  });
}
const t = (text, o = {}) => new TextRun({ text, font: FONT, ...o });
const p = (children, o = {}) => new Paragraph({ children, spacing: { after: 120 }, ...o });
const blank = (n = 1) => Array.from({ length: n }, () => new Paragraph({ children: [] }));

function eqRun(file, h) {
  const z = pngSize(file);
  return new ImageRun({ type: "png", data: fs.readFileSync(file), transformation: { width: Math.round(h * z.w / z.h), height: h } });
}
function title(text) {
  return [
    new Paragraph({ spacing: { after: 120 }, children: [t(text, { bold: true, size: 36 })] }),
    new Paragraph({ spacing: { after: 240 }, children: [t("Name: ______________________________          Date: ______________", { size: 22 })] }),
  ];
}
function stem(n, runs) {
  return p([t(`${n}. `, { bold: true }), ...runs], { spacing: { before: 280, after: 120 }, keepNext: true });
}
function part(label, text, marks) {
  return new Paragraph({
    spacing: { before: 120, after: 120 }, keepNext: true,
    tabStops: [{ type: TabStopType.RIGHT, position: RIGHT }],
    children: [t(`${label}) `, { bold: true }), t(text), ...(marks ? [t(`\t[${marks} mark${marks > 1 ? "s" : ""}]`, { bold: true })] : [])],
  });
}
function marksLine(marks) {
  return new Paragraph({ alignment: AlignmentType.RIGHT, children: [t(`[${marks} marks]`, { bold: true })] });
}
function answerLine(label = "Answer") {
  return new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { before: 240, after: 240 },
    children: [t(`${label}  ________________________`)] });
}
const pageBreak = () => new Paragraph({ children: [new PageBreak()] });
function answersHeading(text) {
  return new Paragraph({ spacing: { after: 240 }, children: [t(text, { bold: true, size: 36 })] });
}
const frac = (n, d) => new MathFraction({ numerator: [new MathRun(n)], denominator: [new MathRun(d)] });
const math = (...kids) => new OMath({ children: kids });

// tables
const border = { style: BorderStyle.SINGLE, size: 6, color: "000000" };
const borders = { top: border, bottom: border, left: border, right: border };
function table(rows, widths) {
  const total = widths.reduce((a, b) => a + b, 0);
  return new Table({
    width: { size: total, type: WidthType.DXA }, columnWidths: widths,
    rows: rows.map((r, i) => new TableRow({ tableHeader: i === 0, children: r.map((c, j) => new TableCell({
      borders, width: { size: widths[j], type: WidthType.DXA },
      margins: { top: 80, bottom: 80, left: 120, right: 120 },
      shading: i === 0 ? { fill: "D9E2F3", type: ShadingType.CLEAR, color: "auto" } : undefined,
      children: [new Paragraph({ children: Array.isArray(c) ? c : [t(String(c), { bold: i === 0 })] })],
    })) })),
  });
}

function save(name, children) {
  const doc = new Document({
    styles: { default: { document: { run: { font: FONT, size: 24 } } } },
    sections: [{ properties: { page: { margin: { top: 1134, bottom: 1134, left: 1134, right: 1134 } } }, children }],
  });
  return Packer.toBuffer(doc).then(b => fs.writeFileSync(name, b));
}

const C = [
  [["A, B and C are points on a circle, centre O.", "PA and PB are tangents to the circle."], "Work out the size of angle x.", 3,
   "Angles OAP and OBP = 90° (a tangent meets a radius at 90°).  Angle AOB = 360 − 90 − 90 − 50 = 130° (angles in a quadrilateral add to 360°).  x = 130 ÷ 2 (angle at the centre is twice the angle at the circumference).", "x = 65°"],
  [["A, B and C are points on a circle, centre O.", "PA and PB are tangents to the circle."], "Work out the size of angle y.", 3,
   "Angle AOB = 2 × 58 = 116° (angle at the centre is twice the angle at the circumference).  Angles OAP and OBP = 90° (tangent meets radius).  y = 360 − 90 − 90 − 116 (angles in a quadrilateral).", "y = 64°"],
  [["A, B and C are points on a circle, centre O.", "Angle AOB = 124°"], "Work out the size of angle x.", 2,
   "x = 124 ÷ 2 (angle at the centre is twice the angle at the circumference).", "x = 62°"],
  [["A and B are points on a circle, centre O.", "PA and PB are tangents to the circle.", "Angle AOB = 140°"], "Work out the size of angle x.", 2,
   "Angles OAP and OBP = 90° (a tangent meets a radius at 90°).  x = 360 − 90 − 90 − 140 (angles in a quadrilateral add to 360°).", "x = 40°"],
  [["A, B and C are points on a circle, centre O.", "PA and PB are tangents to the circle.", "Angle ACB = x and angle APB = x + 30°"], "Work out the value of x.", 4,
   "Angle AOB = 2x (angle at the centre).  Angles OAP and OBP = 90° (tangent meets radius).  2x + 90 + 90 + x + 30 = 360, so 3x + 210 = 360, 3x = 150.  (Check: angle APB = 80°, angle AOB = 100°.)", "x = 50°"],
];
const w = [...title("Circle theorems: tangents and the angle at the centre")];
w.push(p([t("Useful facts: a tangent meets a radius at 90°.  Angles in a quadrilateral add up to 360°.  The angle at the centre is twice the angle at the circumference.", { italics: true })]));
C.forEach(([lines, ask, marks], i) => {

  w.push(stem(i + 1, [t(lines[0])]));
  lines.slice(1).forEach(l => w.push(new Paragraph({ indent: { left: 340 }, spacing: { after: 80 }, keepNext: true, children: [t(l)] })));
  const z = pngSize(`/home/claude/ws/eq/c${i + 1}.png`), k = 0.42;
  w.push(new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, children: [new ImageRun({ type: "png", data: fs.readFileSync(`/home/claude/ws/eq/c${i + 1}.png`), transformation: { width: Math.round(z.w * k), height: Math.round(z.h * k) } })] }));
  w.push(new Paragraph({ indent: { left: 340 }, keepNext: true, tabStops: [{ type: TabStopType.RIGHT, position: RIGHT }], children: [t(ask), t(`\t[${marks} marks]`, { bold: true })] }));
  w.push(...Array.from({ length: 3 }, () => new Paragraph({ keepNext: true, children: [] })));
  w.push(answerLine());
});
w.push(pageBreak(), answersHeading("Circle theorems: answers"));
w.push(table([["Q", "Working and reasons", "Answer"], ...C.map((q, i) => [i + 1, q[3], [t(q[4], { bold: true })]])], [700, 7238, 1700]));
w.push(p([t("Original exam question: angle AOB = 360 − 90 − 90 − 24 = 156°, so x = 78°.", { italics: true })], { spacing: { before: 240 } }));
save("10 Circle theorems.docx", w).then(() => console.log("ok"));
