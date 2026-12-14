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
  return new ImageRun({ type: "png", data: fs.readFileSync(file), transformation: { width: Math.round(z.w * k), height: Math.round(z.h * k) } });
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

const money = v => "£" + (v / 100).toFixed(2);
const pl = (n, s, p) => `${n} ${n === 1 ? s : p}`;
const SIM = [
  ["pen", "pens", "ruler", "rulers", 45, 80, [2, 1], [3, 1]],
  ["apple", "apples", "banana", "bananas", 35, 20, [3, 2], [5, 2]],
  ["adult ticket", "adult tickets", "child ticket", "child tickets", 1250, 800, [2, 3], [1, 2]],
  ["burger", "burgers", "portion of fries", "portions of fries", 320, 140, [3, 2], [2, 1]],
  ["notebook", "notebooks", "pencil", "pencils", 225, 60, [4, 5], [3, 2]],
  ["sandwich", "sandwiches", "drink", "drinks", 280, 115, [5, 4], [3, 5]],
  ["cupcake", "cupcakes", "cookie", "cookies", 175, 90, [6, 4], [4, 5]],
  ["chair", "chairs", "table", "tables", 2400, 6500, [6, 2], [4, 3]],
  ["doughnut", "doughnuts", "coffee", "coffees", 85, 240, [7, 3], [4, 5]],
  ["plant pot", "plant pots", "bag of compost", "bags of compost", 360, 475, [5, 3], [3, 4]],
];
const w = [...title("Simultaneous equations in context")];
w.push(p([t("Write two equations, make the coefficients of one letter match, then add or subtract to eliminate it.", { italics: true })]));
const ans = [];
SIM.forEach(([s1, p1, s2, p2, x, y, [a, b], [c, d]], i) => {
  const L = (m, n) => `${pl(m, s1, p1)} and ${pl(n, s2, p2)} cost ${money(m * x + n * y)}`;
  w.push(stem(i + 1, [t(L(a, b))]));
  w.push(new Paragraph({ indent: { left: 340 }, spacing: { after: 120 }, keepNext: true, children: [t(L(c, d))] }));
  w.push(new Paragraph({ indent: { left: 340 }, keepNext: true, tabStops: [{ type: TabStopType.RIGHT, position: RIGHT }],
    children: [t(`Work out the cost of ${/^[aeiou]/.test(s1) ? 'an' : 'a'} ${s1} and the cost of ${/^[aeiou]/.test(s2) ? 'an' : 'a'} ${s2}.`), t("\t[4 marks]", { bold: true })] }));
  w.push(...Array.from({ length: 5 }, () => new Paragraph({ keepNext: true, children: [] })));
  w.push(new Paragraph({ alignment: AlignmentType.RIGHT, keepNext: true, spacing: { before: 120, after: 120 }, children: [t(`${s1[0].toUpperCase() + s1.slice(1)}  £ ____________`)] }));
  w.push(new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { after: 240 }, children: [t(`${s2[0].toUpperCase() + s2.slice(1)}  £ ____________`)] }));
  ans.push([i + 1, `${a}x + ${b}y = ${((a * x + b * y) / 100).toFixed(2)}\n${c}x + ${d}y = ${((c * x + d * y) / 100).toFixed(2)}`, [t(`${s1}: ${money(x)}`, { bold: true }), new TextRun({ break: 1 }), t(`${s2}: ${money(y)}`, { bold: true })]]);
});
w.push(pageBreak(), answersHeading("Simultaneous equations: answers"));
w.push(table([["Q", "Equations (x = first item, y = second item, in £)", "Answer"],
  ...ans.map(([q, e, r]) => [q, e.split("\n").flatMap((l, j) => j ? [new TextRun({ break: 1 }), t(l)] : [t(l)]), r])], [700, 5200, 3738]));
w.push(p([t("Original exam question: muffin £1.30, coffee £1.50.", { italics: true })], { spacing: { before: 240 } }));

// ---------- Sectors ----------
const SEC = [
  [6, 60, "arc", "2π cm", "60/360 × 2 × π × 6 = 2π"],
  [10, 72, "arc", "4π cm", "72/360 × 2 × π × 10 = 4π"],
  [12, 150, "arc", "10π cm", "150/360 × 2 × π × 12 = 10π"],
  [8, 135, "arc", "6π cm", "135/360 × 2 × π × 8 = 6π"],
  [15, 48, "arc", "4π cm", "48/360 × 2 × π × 15 = 4π"],
  [9, 40, "perimπ", "2π + 18 cm", "Arc = 40/360 × 2 × π × 9 = 2π.  Perimeter = 2π + 9 + 9"],
  [12, 90, "perimπ", "6π + 24 cm", "Arc = 90/360 × 2 × π × 12 = 6π.  Perimeter = 6π + 12 + 12"],
  [5, 216, "perimπ", "6π + 10 cm", "Arc = 216/360 × 2 × π × 5 = 6π.  Perimeter = 6π + 5 + 5"],
  [14, 45, "perim1", "39.0 cm", "Arc = 45/360 × 2 × π × 14 = 10.995…  Perimeter = 10.995… + 28 = 38.995…"],
  ["7.5", 120, "perim1", "30.7 cm", "Arc = 120/360 × 2 × π × 7.5 = 15.707…  Perimeter = 15.707… + 15 = 30.707…"],
];
const s = [...title("Sectors: arc length and perimeter")];
s.push(p([t("Arc length = (angle ÷ 360) × 2πr.   Perimeter of a sector = arc length + r + r.", { italics: true })]));
SEC.forEach(([r, a, kind], i) => {
  if (i === 5) s.push(new Paragraph({ spacing: { before: 360, after: 120 }, keepNext: true, children: [t("Perimeter of a sector", { bold: true, size: 28 })] }));
  s.push(stem(i + 1, [t(`A sector has radius ${r} cm and angle ${a}°`)]));
  const z = pngSize(`/home/claude/ws/eq/sec${i + 1}.png`); const k = 0.42;
  s.push(new Paragraph({ indent: { left: 340 }, keepNext: true, children: [new ImageRun({ type: "png", data: fs.readFileSync(`/home/claude/ws/eq/sec${i + 1}.png`), transformation: { width: Math.round(z.w * k), height: Math.round(z.h * k) } })] }));
  const lines = kind === "arc" ? ["Work out the length of the arc.", "Give your answer in terms of π"]
    : kind === "perimπ" ? ["Work out the perimeter of the sector.", "Give your answer in terms of π"]
    : ["Work out the perimeter of the sector.", "Give your answer to 1 decimal place."];
  s.push(new Paragraph({ indent: { left: 340 }, keepNext: true, children: [t(lines[0])] }));
  s.push(new Paragraph({ indent: { left: 340 }, keepNext: true, tabStops: [{ type: TabStopType.RIGHT, position: RIGHT }], children: [t(lines[1]), t("\t[3 marks]", { bold: true })] }));
  s.push(...Array.from({ length: 2 }, () => new Paragraph({ keepNext: true, children: [] })));
  s.push(answerLine());
});
s.push(pageBreak(), answersHeading("Sectors: answers"));
s.push(table([["Q", "Working", "Answer"], ...SEC.map((q, i) => [i + 1, q[4], [t(q[3], { bold: true })]])], [700, 6438, 2500]));
s.push(p([t("Original exam question: 80/360 × 2 × π × 9 = 4π cm.", { italics: true })], { spacing: { before: 240 } }));

Promise.all([save("8 Simultaneous equations.docx", w), save("9 Sectors.docx", s)]).then(() => console.log("ok"));
