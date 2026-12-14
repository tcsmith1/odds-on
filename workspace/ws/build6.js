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

const Q = [
  ["a, b and k", 3, "x²: k = 3.  x: a = 8.  Constant: b = −5.", "a = 8, b = −5, k = 3"],
  ["a and c", 3, "x²: k = 2.  x: a = k + 3 = 5.  Constant: c = 4k = 8.", "a = 5, c = 8"],
  ["a and b", 3, "x²: k = 6.  x: a = k − 1 = 5.  Constant: b = 3a = 15.", "a = 5, b = 15"],
  ["a, b and c", 3, "x²: a = 3.  x: b = 12.  Constant: c = a + b = 15.", "a = 3, b = 12, c = 15"],
  ["a and b", 3, "x²: k = 2.  x: a = k² − 1 = 3.  Constant: b = a − 7 = −4.", "a = 3, b = −4"],
  ["a, b and c", 3, "x³: k = 4.  x²: a = k + 1 = 5.  x: b = 2a = 10.  Constant: c = b − 3 = 7.", "a = 5, b = 10, c = 7"],
  ["a, b and c", 3, "x³: k = 6.  x²: a = k − 2 = 4.  x: b = a² + 2 = 18.  Constant: c = b ÷ 2 = 9.", "a = 4, b = 18, c = 9"],
  ["a, b and c", 4, "x³: k = 3.  x²: a = 1 − 2k = −5.  x: b = a² + k + 2 = 30.  Constant: c = −b ÷ 3 = −10.", "a = −5, b = 30, c = −10"],
  ["a, b and c", 4, "Expand the left: 2x³ + (a + 6)x² + (3a + 5)x + 15.  x²: a + 6 = 11 so a = 5.  x: b = 3a + 5 = 20.  Constant: c = 15.", "a = 5, b = 20, c = 15"],
  ["a, b and c", 4, "Expand the left: ax³ + (b − 2a)x² + (c − 2b)x − 2c.  x³: a = 3.  x²: b − 6 = −4 so b = 2.  x: c − 4 = −11 so c = −7.  Check: −2c = 14 ✓", "a = 3, b = 2, c = −7"],
];
function eqImg(file, h0, maxW) {
  const z = pngSize(file); let h = Math.round(h0 * z.h / 108); let w = Math.round(h0 * z.w / 108);
  if (w > maxW) { h = Math.round(h * maxW / w); w = maxW; }
  return new ImageRun({ type: "png", data: fs.readFileSync(file), transformation: { width: w, height: h } });
}
const w = [...title("Identities: equating coefficients")];
w.push(p([t("Compare the coefficients of each power of x on both sides, starting with the highest power.", { italics: true })]));
Q.forEach(([vars, marks], i) => {
  w.push(new Paragraph({ spacing: { before: 280, after: 120 }, keepNext: true, children: [t(`${i + 1}.`, { bold: true })] }));
  w.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 120 }, keepNext: true, children: [eqImg(`/home/claude/ws/eq/id${i + 1}.png`, 30, 600)] }));
  w.push(new Paragraph({ keepNext: true, tabStops: [{ type: TabStopType.RIGHT, position: RIGHT }],
    children: [t(`Work out the values of ${vars}.`), t(`\t[${marks} marks]`, { bold: true })] }));
  w.push(...Array.from({ length: 4 }, () => new Paragraph({ keepNext: true, children: [] })));
  w.push(answerLine());
});
w.push(pageBreak(), answersHeading("Identities: answers"));
w.push(table([["Q", "Working", "Answer"], ...Q.map((q, i) => [i + 1, q[2], [t(q[3], { bold: true })]])], [700, 6200, 2738]));
w.push(p([t("Original exam question: k = 5, a = 2 − k = −3, b = a² − 1 = 8, c = b ÷ 2 = 4.", { italics: true })], { spacing: { before: 240 } }));
save("6 Identities.docx", w).then(() => console.log("ok"));
