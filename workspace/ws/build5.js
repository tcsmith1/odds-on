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
  ["In a garden", ["the area of the lawn is ", "18", " m", "2"], ["the area of the patio is ", "7.5", " m", "2"], "Express the area of the patio as a fraction of the area of the lawn.", "7.5/18 = 75/180", "5/12"],
  ["In a flat", ["the floor area of the bedroom is ", "14", " m", "2"], ["the floor area of the bathroom is ", "5.6", " m", "2"], "Express the area of the bedroom as a fraction of the area of the bathroom.", "14/5.6 = 140/56", "5/2"],
  ["In a craft box", ["a red ribbon is ", "2.4", " m long", ""], ["a blue ribbon is ", "3.6", " m long", ""], "Express the length of the red ribbon as a fraction of the length of the blue ribbon.", "2.4/3.6 = 24/36", "2/3"],
  ["In a shopping bag", ["the potatoes weigh ", "3.5", " kg", ""], ["the carrots weigh ", "1.5", " kg", ""], "Express the mass of the potatoes as a fraction of the mass of the carrots.", "3.5/1.5 = 35/15", "7/3"],
  ["At a vet's", ["a dog weighs ", "12.5", " kg", ""], ["a cat weighs ", "4.5", " kg", ""], "Express the mass of the cat as a fraction of the mass of the dog.", "4.5/12.5 = 45/125", "9/25"],
  ["In a school", ["the floor area of a classroom is ", "52", " m", "2"], ["the floor area of an office is ", "19.5", " m", "2"], "Express the area of the classroom as a fraction of the area of the office.", "52/19.5 = 520/195", "8/3"],
  ["On Saturday", ["Tom ran ", "4.8", " km", ""], ["Amy ran ", "6.4", " km", ""], "Express the distance Tom ran as a fraction of the distance Amy ran.", "4.8/6.4 = 48/64", "3/4"],
  ["In a shed", ["a water tank holds ", "22.5", " litres", ""], ["a bucket holds ", "10.5", " litres", ""], "Express the capacity of the tank as a fraction of the capacity of the bucket.", "22.5/10.5 = 225/105", "15/7"],
  ["In a workshop", ["a plank of wood is ", "2.1", " m long", ""], ["a shelf cut from it is ", "0.84", " m long", ""], "Express the length of the shelf as a fraction of the length of the plank.", "0.84/2.1 = 84/210", "2/5"],
  ["In a house", ["the floor area of the living room is ", "30", " m", "2"], ["the floor area of the hallway is ", "8.4", " m", "2"], "Express the area of the living room as a fraction of the area of the hallway.", "30/8.4 = 300/84", "25/7"],
];
const sq = (n, u, sup) => [t(n), t(u), ...(sup ? [t(sup, { superScript: true })] : [])];
const order = q => q[3].includes("of the patio") || q[3].includes("of the red") || q[3].includes("of the potatoes") || q[3].includes("of the cat") || q[3].includes("distance Tom") || q[3].includes("of the tank") || q[3].includes("of the shelf") || q[3].includes("of the bedroom") || q[3].includes("of the classroom") || q[3].includes("of the living") ;
const w = [...title("Writing one amount as a fraction of another")];
w.push(p([t("Give each answer as a fraction in its simplest form.", { italics: true })]));
Q.forEach((q, i) => {
  const [, l1, l2] = q;
  // first amount in the answer is the numerator: work out which line it is
  const first = ["7.5","14","2.4","3.5","4.5","52","4.8","22.5","0.84","30"][i];
  const [top, bot] = l1[1] === first ? [l1, l2] : [l2, l1];
  w.push(new Paragraph({ spacing: { before: 280, after: 120 }, keepNext: true,
    tabStops: [{ type: TabStopType.RIGHT, position: RIGHT }],
    children: [t(`${i + 1}. `, { bold: true }), t("Express "), ...sq(top[1], top[2].replace(" long", ""), top[3]), t(" as a fraction of "), ...sq(bot[1], bot[2].replace(" long", ""), bot[3]), t("."), t("\t[3 marks]", { bold: true })] }));
  w.push(...Array.from({ length: 3 }, () => new Paragraph({ keepNext: true, children: [] })));
  w.push(answerLine());
});
w.push(pageBreak(), answersHeading("Writing one amount as a fraction of another: answers"));
w.push(table([["Q", "Set up and remove decimals", "Simplest form"], ...Q.map((q, i) => [i + 1, q[4], [t(q[5], { bold: true })]])], [1000, 5000, 3000]));
w.push(p([t("Original exam question: 26/16.4 = 260/164 = 65/41.", { italics: true })], { spacing: { before: 240 } }));
save("5 Fractions of amounts.docx", w).then(() => console.log("ok"));
