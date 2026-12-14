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

const A = [
  "x = 0.444…   10x = 4.444…   9x = 4   x = 4/9",
  "x = 2.666…   10x = 26.666…   9x = 24   x = 24/9 = 8/3",
  "x = 0.7272…   100x = 72.7272…   99x = 72   x = 72/99 = 8/11",
  "x = 0.1515…   100x = 15.1515…   99x = 15   x = 15/99 = 5/33",
  "x = 3.6868…   100x = 368.6868…   99x = 365   x = 365/99",
  "x = 0.723723…   1000x = 723.723723…   999x = 723   x = 723/999 = 241/333",
  "x = 0.8333…   10x = 8.333…   100x = 83.333…   90x = 75   x = 75/90 = 5/6",
  "x = 1.3666…   10x = 13.666…   100x = 136.666…   90x = 123   x = 123/90 = 41/30",
  "x = 0.21818…   10x = 2.1818…   1000x = 218.1818…   990x = 216   x = 216/990 = 12/55",
  "x = 2.04545…   10x = 20.4545…   1000x = 2045.4545…   990x = 2025   x = 2025/990 = 45/22",
];
function eqImg(file, scale) {
  const z = pngSize(file);
  return new ImageRun({ type: "png", data: fs.readFileSync(file), transformation: { width: Math.round(z.w * scale), height: Math.round(z.h * scale) } });
}
const ruled = () => new Paragraph({ spacing: { before: 360, after: 0 }, keepNext: true, tabStops: [{ type: TabStopType.RIGHT, position: RIGHT, leader: "underscore" }], children: [t("\t", { color: "808080" })] });
const w = [...title("Recurring decimals: algebraic proof")];
w.push(p([t("Let x equal the decimal, multiply by 10, 100 or 1000 so the recurring parts line up, subtract, then solve for x.", { italics: true })]));
for (let i = 0; i < 10; i++) {
  w.push(new Paragraph({ spacing: { before: 280, after: 60 }, keepNext: true, children: [t(`${i + 1}. `, { bold: true }), t("Prove algebraically that")] }));
  w.push(new Paragraph({ indent: { left: 567 }, keepNext: true, tabStops: [{ type: TabStopType.RIGHT, position: RIGHT }],
    children: [eqImg(`/home/claude/ws/eq/rd${i + 1}.png`, 0.24), t("\t[3 marks]", { bold: true })] }));
  for (let j = 0; j < 4; j++) w.push(ruled());
  w.push(new Paragraph({ children: [] }));
}
w.push(pageBreak(), answersHeading("Recurring decimals: answers"));
w.push(table([["Q", "Proof"], ...A.map((a, i) => [i + 1, a])], [700, 8938]));
w.push(p([t("Original exam question: x = 1.0272…, 10x = 10.2727…, 1000x = 1027.2727…, 990x = 1017, x = 1017/990 = 113/110.", { italics: true })], { spacing: { before: 240 } }));
save("7 Recurring decimals.docx", w).then(() => console.log("ok"));
