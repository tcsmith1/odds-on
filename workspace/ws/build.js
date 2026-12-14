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

// ---------- Worksheet 1: Venn ----------
const venn = [
  ["A school year has 60 students. 24 play a musical instrument. 1/3 of the students who play an instrument sing in the choir. 25% of the students who do ", "not", " play an instrument sing in the choir.",
   "ξ = students in the year     A = plays an instrument     B = sings in the choir",
   "A student is chosen at random. Work out the probability that they sing in the choir."],
  ["A gym has 90 members. 40 members swim. 3/5 of the members who swim also run. 20% of the members who do ", "not", " swim run.",
   "ξ = gym members     A = swims     B = runs",
   "A member is chosen at random. Work out the probability that they run. Give your answer in its simplest form."],
  ["A survey asks 120 students about their pets. 45 students have a dog. 2/5 of the students who have a dog also have a cat. 40% of the students who do ", "not", " have a dog have a cat.",
   "ξ = students surveyed     A = has a dog     B = has a cat",
   "A student is chosen at random. Work out the probability that they have a cat but not a dog."],
  ["A restaurant serves 84 customers one evening. 36 customers order a starter. 3/4 of the customers who order a starter also order a dessert. 25% of the customers who do ", "not", " order a starter order a dessert.",
   "ξ = customers     A = orders a starter     B = orders a dessert",
   "A customer who ordered a dessert is chosen at random. Work out the probability that they also ordered a starter."],
  ["A street has 150 households. 60 households have a garden. 5/6 of the households with a garden have a pet. 40% of the households ", "without", " a garden have a pet.",
   "ξ = households     A = has a garden     B = has a pet",
   "A household is chosen at random. Work out the probability that it has neither a garden nor a pet. Give your answer in its simplest form."],
];
const w1 = [...title("Venn diagrams")];
venn.forEach(([a, b, c, sets, qb], i) => {
  const n = i + 1;
  if (i === 2 || i === 4) w1.push(pageBreak());
  w1.push(stem(n, [t(a), t(b, { bold: true }), t(c)]));
  w1.push(p([t(sets)]));
  w1.push(part(`${n}a`, "Complete the Venn diagram.", 3));
  w1.push(img("/home/claude/ws/venn_blank.png", 400));
  w1.push(part(`${n}b`, qb, 2));
  w1.push(answerLine());
});
w1.push(pageBreak(), answersHeading("Venn diagrams: answers"));
const vb = ["17/60", "34/90 = 17/45", "30/120 = 1/4", "27/39 = 9/13", "54/150 = 9/25"];
venn.forEach((_, i) => {
  if (i === 3) w1.push(pageBreak());
  w1.push(p([t(`${i + 1}a)`, { bold: true })], { keepNext: true }));
  w1.push(img(`/home/claude/ws/venn_ans${i + 1}.png`, 260));
  w1.push(p([t(`${i + 1}b) `, { bold: true }), t(vb[i])], { spacing: { after: 240 } }));
});

// ---------- Worksheet 2: Bounds ----------
const bounds = [
  ["The attendance at a football match is 6300 people to the nearest 100.", "attendance", 6250, 6349],
  ["A concert sold 2400 tickets to the nearest 100.", "number of tickets sold", 2350, 2449],
  ["A school has 750 students to the nearest 10.", "number of students", 745, 754],
  ["The crowd at a stadium is 52 000 people to the nearest 1000.", "crowd size", "51 500", "52 499"],
  ["A car park has 380 cars in it to the nearest 10.", "number of cars", 375, 384],
  ["A town has a population of 45 000 to the nearest 1000.", "population", "44 500", "45 499"],
  ["A jar holds 1200 sweets to the nearest 50.", "number of sweets", 1175, 1224],
  ["90 000 people ran a marathon, to the nearest 10 000.", "number of runners", "85 000", "94 999"],
  ["A festival had 3000 visitors to the nearest 100.", "number of visitors", 2950, 3049],
  ["A cinema sold 640 tickets to the nearest 20.", "number of tickets sold", 630, 649],
];
const w2 = [...title("Upper and lower bounds")];
bounds.forEach(([s, noun], i) => {
  const n = i + 1;
  if (i === 5) w2.push(pageBreak());
  w2.push(stem(n, [t(s)]));
  w2.push(part(`${n}a`, `Write down the minimum possible ${noun}.`, 1));
  w2.push(answerLine());
  w2.push(part(`${n}b`, `Write down the maximum possible ${noun}.`, 1));
  w2.push(answerLine());
});
w2.push(stem("Challenge", [t("A pencil is 8.4 cm long to 1 decimal place. Write down the error interval for its length, l. Why is this different from the questions above?")]));
w2.push(...blank(3));
w2.push(pageBreak(), answersHeading("Upper and lower bounds: answers"));
w2.push(table([["Question", "a) Minimum", "b) Maximum"], ...bounds.map((b, i) => [i + 1, b[2], b[3]])], [2400, 3600, 3600]));
w2.push(p([t("Challenge: ", { bold: true }), t("8.35 ≤ l < 8.45. Length is continuous, so the upper bound is 8.45 itself, with a strict inequality. People and tickets are whole numbers, so the maximum is the largest whole number that still rounds correctly.")], { spacing: { before: 240 } }));

// ---------- Worksheet 3: Rearranging ----------
const rearr = [
  [["2x + 5", "x"], ["5", "y − 2"]],
  [["x + 6", "x"], ["6", "y − 1"]],
  [["4x − 3", "x"], ["3", "4 − y"]],
  [["6 − x", "x"], ["6", "y + 1"]],
  [["5x + 2", "2x"], ["2", "2y − 5"]],
  [["5 − 2x", "3x"], ["5", "3y + 2"]],
  [["x + 5", "x − 1"], ["y + 5", "y − 1"]],
  [["3x + 1", "x − 2"], ["2y + 1", "y − 3"]],
  [["2x − 7", "x + 4"], ["4y + 7", "2 − y"]],
  [["4x + 3", "2x − 1"], ["y + 3", "2y − 4"]],
];
const w3 = [...title("Rearranging formulae")];
w3.push(p([t("Rearrange each formula to make x the subject.", { italics: true })]));
rearr.forEach(([[n, d]], i) => {
  w3.push(new Paragraph({ spacing: { before: 280, after: 120 }, keepNext: true,
    tabStops: [{ type: TabStopType.RIGHT, position: RIGHT }],
    keepNext: true, children: [t(`${i + 1}. `, { bold: true }), t("Rearrange the formula to make x the subject."), t("\t[4 marks]", { bold: true })] }));
  w3.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 120 }, children: [eqRun(`/home/claude/ws/eq/q${i + 1}.png`, 56)], keepNext: true }));
  w3.push(...Array.from({ length: 3 }, () => new Paragraph({ keepNext: true, children: [] })));
  w3.push(answerLine());
});
w3.push(pageBreak(), answersHeading("Rearranging formulae: answers"));
rearr.forEach(([[n, d], [an, ad]], i) => {
  w3.push(new Paragraph({ spacing: { before: 160, after: 160 }, children: [
    t(`${i + 1}.    `, { bold: true }), eqRun(`/home/claude/ws/eq/q${i + 1}.png`, 50), t("        →        "), eqRun(`/home/claude/ws/eq/a${i + 1}.png`, 50) ] }));
});
w3.push(p([t("Questions 3 and 9 can also be written with a negative: x = −3/(y − 4) and x = −(4y + 7)/(y − 2).", { italics: true })], { spacing: { before: 240 } }));
w3.push(p([t("Method: multiply both sides by the denominator, expand, collect the x terms on one side, factorise out x, then divide.", { italics: true })]));

// ---------- Worksheet 4: Consecutive integers ----------
const cons = [
  ["7k + 5", "2k² + 2", "7k + 5"],
  ["8k + 4", "3k² + 2", "8k + 4"],
  ["13k + 1", "2k² + 8", "13k + 1"],
  ["3k² + 1", "5k + 4", "3k² + 1"],
  ["5k − 2", "k² + 3", "5k − 2", "k is greater than 1."],
];
const w4 = [...title("Consecutive integers")];
cons.forEach(([a, b, s, extra], i) => {
  if (i === 3) w4.push(pageBreak());
  w4.push(stem(i + 1, [t(`${a}   and   ${b}   are consecutive integers.`)]));
  w4.push(p([t(`${s}   is the smaller integer.${extra ? " " + extra : ""}`)]));
  w4.push(p([t("Work out the value of the "), t("next", { bold: true }), t(" consecutive integer.")]));
  w4.push(marksLine(5));
  w4.push(...blank(8));
  w4.push(answerLine());
});
w4.push(pageBreak(), answersHeading("Consecutive integers: answers"));
w4.push(table([
  ["Q", "Equation", "Solve", "Valid k", "Integers", "Next"],
  [1, "2k² − 7k − 4 = 0", "(2k + 1)(k − 4) = 0\nk = 4 or −1/2", "4", "33, 34", "35"],
  [2, "3k² − 8k − 3 = 0", "(3k + 1)(k − 3) = 0\nk = 3 or −1/3", "3", "28, 29", "30"],
  [3, "2k² − 13k + 6 = 0", "(2k − 1)(k − 6) = 0\nk = 6 or 1/2", "6", "79, 80", "81"],
  [4, "3k² − 5k − 2 = 0", "(3k + 1)(k − 2) = 0\nk = 2 or −1/3", "2", "13, 14", "15"],
  [5, "k² − 5k + 4 = 0", "(k − 1)(k − 4) = 0\nk = 1 or 4", "4 (k > 1)", "18, 19", "20"],
].map((r, i) => r.map(c => {
  const lines = String(c).split("\n");
  return lines.flatMap((l, j) => j ? [new TextRun({ break: 1 }), t(l, { bold: i === 0 })] : [t(l, { bold: i === 0 || (i > 0 && r.indexOf(c) === 5) })]);
})), [600, 2200, 2700, 1300, 1500, 1300]));
w4.push(p([t("The fractional value of k is rejected because it does not give integers (e.g. Q1: k = −1/2 gives 7k + 5 = 1.5). In Q5 both values are whole numbers, so the condition k > 1 decides.")], { spacing: { before: 240 } }));
w4.push(p([t("Method: larger = smaller + 1, rearrange to = 0, factorise, reject the invalid k, substitute, add 1.", { italics: true })]));

Promise.all([
  save("1 Venn diagrams.docx", w1),
  save("2 Upper and lower bounds.docx", w2),
  save("3 Rearranging formulae.docx", w3),
  save("4 Consecutive integers.docx", w4),
]).then(() => console.log("done"));
