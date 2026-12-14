const pptxgen = require("pptxgenjs");
const { applyTheme } = require("/root/.claude/skills/synced/72267a8e-e5b4-4ca8-b510-92d3c6156447_574d94b6-1dd8-4627-8b2c-52426ca50f9d/pptx/scripts/apply_theme.js");

const THEME = { name: "Odds On", headFontFace: "Calibri", bodyFontFace: "Calibri",
  colors: { dk1: "16181D", lt1: "FFFFFF", dk2: "2B2E35", lt2: "F3F1EB", accent1: "9A3412", accent2: "1B7A3A", accent3: "A6600A",
            accent4: "B3261E", accent5: "4A4E57", accent6: "E4E2DA", hlink: "2F5FB5", folHlink: "6A2C91" } };
const INK = "16181D", BODY = "2B2E35", MUTED = "4A4E57", RUST = "9A3412", SAND = "F3F1EB";
const PEACH = "F1C9B5", GOLD = "E0A27E", PALE = "D5D2C6", CARD = "23262D", NAVY = "1E4E7C";

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Odds On: the assembly";
pres.author = "Mr Smith";

pres.defineSlideMaster({ title: "DARK", background: { color: INK },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.7, y: 0.5, w: 11.9, h: 1.0, fontSize: 40, bold: true, color: "FFFFFF", valign: "middle", align: "left", margin: 0 }, text: "" } }] });
pres.defineSlideMaster({ title: "LIGHT", background: { color: "FFFFFF" },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.7, y: 0.5, w: 11.9, h: 1.0, fontSize: 40, bold: true, color: INK, valign: "middle", align: "left", margin: 0 }, text: "" } }] });
pres.defineSlideMaster({ title: "HERO", background: { color: INK },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.7, y: 1.7, w: 11.9, h: 2.2, fontSize: 72, bold: true, color: "FFFFFF", valign: "bottom", align: "left", margin: 0 }, text: "" } }] });

const T = (s, text, o) => s.addText(text, Object.assign({ margin: 0, isTextBox: true, fontSize: 18, color: BODY, valign: "top" }, o));
const box = (s, x, y, w, h, fill, name) => s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: fill }, line: { color: fill }, rectRadius: 0.14, objectName: name });
function slide(master, title, notes) {
  const s = pres.addSlide({ masterName: master });
  if (title) s.addText(title, { placeholder: "title" });
  s.addNotes(notes);
  return s;
}
const kicker = (s, text, col = GOLD, y = 0.3) => T(s, text, { x: 0.7, y, w: 11.9, h: 0.35, fontSize: 14, bold: true, color: col, charSpacing: 3 });
const HALL=[[1, "Probability essentials"], [2, "Combining & changing ratios"], [3, "Straight-line graphs: y = mx + c"], [4, "Percentages of amounts"], [4, "Expressing as a percentage & percentage change"], [6, "Units & conversions"], [7, "Solving linear equations"], [8, "Angle facts with reasons"], [10, "Laws of indices"], [11, "Fraction arithmetic"], [12, "Sharing in a ratio"], [13, "Recognising graph shapes"], [14, "Bounds & error intervals"], [15, "Venn diagrams & set notation"], [16, "Negative, zero & fractional indices"], [17, "Linear inequalities"], [18, "Pythagoras' theorem"], [19, "Circle theorems"], [20, "Functions"], [26, "Compound interest, growth & decay"], [29, "Surds"]];
const FALL=[[1, "Money & best buys"], [2, "Calculating with decimals"], [3, "Written methods"], [4, "Algebraic notation & simplifying"], [5, "Squares, cubes & roots"], [6, "Solving equations"], [7, "Probability"], [8, "Time & timetables"], [9, "Substitution"], [10, "Metric units"], [11, "Percentages of amounts"], [12, "Fractions of amounts"], [13, "Writing & simplifying ratios"], [14, "Negative numbers"], [15, "Place value & ordering"], [16, "Forming expressions & equations"], [17, "Area"], [18, "Angles"], [19, "Fractions, decimals & percentages"], [20, "Rounding, estimating & error intervals"], [21, "Proportion, recipes & exchange rates"], [25, "Equivalent & simplifying fractions"], [26, "Perimeter"], [28, "Percentage change"], [29, "Index laws"]];
const STRIP={"H": {"Probability essentials": "111111111111111", "Combining & changing ratios": "1111111111111oo", "Straight-line graphs: y = mx + c": "11oo11111111o1o", "Percentages of amounts": "1o1111oo11o111o", "Expressing as a percentage & percentage change": "1o1111oo11o111o", "Expanding brackets": ".o1ooo1111111o1", "Units & conversions": "1o1oooo1oooooo1", "Solving linear equations": "1o11111o1o1o111", "Angle facts with reasons": "o1o11o1oo1111o1", "Area & perimeter": "o11ooo111o111.1", "Laws of indices": "111111111111o11", "Fraction arithmetic": "1o1111111111111", "Sharing in a ratio": "o11o111oo111o11", "Recognising graph shapes": "o1o1ooo11111o11", "Bounds & error intervals": "oooooooooo1o11o", "Venn diagrams & set notation": "oo11o11o1111111", "Negative, zero & fractional indices": "1111111o1111o11", "Linear inequalities": "111oooo11111111", "Pythagoras' theorem": "oooo1oooooooooo", "Circle theorems": "11o11o1oo1o11o1", "Functions": "ooooooo1oo11o1o", "Trigonometry: SOH CAH TOA": "oo1o1o11o.o1ooo", "Volume & surface area": ".o1111oooo1oo1o", "Direct & inverse proportion": "o11oo11o.oooooo", "Algebraic proof": "o1oo1oooo.oo1o1", "Transformations": "1o.oo1o111o11.1", "Compound interest, growth & decay": "1oooooooooooooo", "Speed, density & pressure": "1oooooo1oo.ooo1", "Solving quadratic equations": ".1o1111.oooo1o1", "Factorising quadratics": ".1o1111.oooo1o1", "Surds": "111111111111111", "Standard form": "111o11o11o11o.1", "Sequences": "o11o111ooo.o.1o", "Algebraic fractions": ".oo1.1o11o1oo11", "Estimation": "o11111.1..o1111", "Identities & equivalence": ".o.o1o1111o111o", "Primes, prime factors, HCF & LCM": "1ooo.o11oo1oo.o", "Averages: lists, tables & grouped data": "11.ooooo.1ooooo", "Graph transformations": "o.1o1o111ooo.11", "FDP & recurring decimals": "oo1.1.1111o1.o.", "Simultaneous equations": "11111o11.11o1o1", "Tree diagrams": "1.oo11o11o.ooo1", "Circles, arcs & sectors": "111o111.o.1111o", "Counting outcomes (the product rule)": "o1oooooooo1oo.o", "Parallel & perpendicular lines": "11oo1ooooo..11o", "Completing the square": "o11.11ooo.1oo11", "Histograms": "oooooo1ooooo.oo", "Cumulative frequency & box plots": "111o1.o111oo.oo", "Reverse percentages": ".oo..oooooo1ooo", "Angles in polygons": ".1o11.ooooo1..o", "Rearranging formulae": "ooooooo1oo...o.", "Real-life & motion graphs": "o1o1.ooo1o..o.o", "Vectors": "o.1oo111.1oo1.1", "Similar shapes: length, area & volume": "11o1oo1o1..o.oo", "Properties of shapes": "oooo.1o11.o.11.", "Exact trig values": "1.1111.111111.1", "Congruent triangles": "1..1..oo1o1ooo.", "The sine rule": "o.1..o.1ooo.ooo", "The cosine rule": "oo..oo.o.oo..1o", "Area of a triangle: \u00bdab sin C": "oo.1o....o.o..."}, "F": {"Money & best buys": "111o11111111111", "Calculating with decimals": "1o1111111111111", "Written methods": "1111111111111o1", "Algebraic notation & simplifying": "11111111o111o1o", "Squares, cubes & roots": "1111o1ooo111111", "Solving equations": "11o1111o111o1o1", "Probability": "1111111111ooo11", "Time & timetables": "111o1o11o111o1o", "Substitution": "1o111o1o1o1o1o1", "Metric units": "o11ooo11o1oo1oo", "Percentages of amounts": "111111111oo111o", "Fractions of amounts": "o1111o1oo1111o1", "Writing & simplifying ratios": "1o11111111o1o11", "Negative numbers": "11111o111o11111", "Place value & ordering": "1o1oo111oo1111o", "Forming expressions & equations": "1ooo11111o1ooo1", "Area": "1o1ooo1o111o1o1", "Angles": "o1o111o11o1ooo1", "Fractions, decimals & percentages": "111oo11oo11111o", "Rounding, estimating & error intervals": "11oo11o11ooo1o1", "Proportion, recipes & exchange rates": "1oo1o1o11oo1oo1", "Averages & range": "o11o1o111.11111", "Sharing in a ratio": "11.1o11oo11oo1o", "Factors, multiples & primes": "11o11ooooo1o.11", "Equivalent & simplifying fractions": "1o1oo1111o11111", "Perimeter": "111oo11o1o11ooo", "Coordinates & midpoints": ".11o1o11ooo111o", "Percentage change": "1oo11oooo11oo1o", "Index laws": "111111o11111o1o", "Sequences": "o1oo.11o1ooo1o1", "Fraction operations": "1111.oo11111111", "Scale drawings & maps": "o11o1ooooo.o.1o", "Order of operations": "1111oo1o1111.o1", "Straight-line graphs": "..1oo.11oo.1o1o", "Listing outcomes": "o1o1oooo1.oo11o", "Expanding & factorising": "oo11.oo1o.11oo1", "Algebraic reasoning (show that)": ".1111o.o.1oo11o", "Speed, density & pressure": "1oo1ooo1oo1oo1.", "Real-life graphs": "o1.11oo11oo1oo1", "Charts, tables & pie charts": ".o.1111ooo11o1o", "2D shapes, circles & symmetry": "1oo11o.1o1o1.o.", "Relative frequency": ".o1o1o.oooooooo", "Volume": "oo1.1oooooooo1.", "Standard form": "111o11111o.1o.1", "Rearranging formulae": "ooo.1o1o.oooooo", "Venn diagrams": ".oo1o.1o11o1.oo", "Frequency trees": "1o.1o.ooooooo11", "Trigonometry (SOH CAH TOA)": "o..ooo11o1ooooo", "Function machines": "oo.oo.o.oo.oo1o", "Inequalities": "o11oo.o1.1o.1.."}};

const HP1=["Probability essentials","Surds","Laws of indices","Fraction arithmetic","Combining & changing ratios","Negative, zero & fractional indices","Exact trig values"];
const FP1=["Money & best buys","Calculating with decimals","Written methods","Negative numbers","Algebraic notation & simplifying","Probability","Percentages of amounts","Writing & simplifying ratios","Index laws","Fraction operations"];
const SER = ["J17","N17","J18","N18","J19","N19","N20","N21","J22","N22","J23","N23","J24","N24","J25"];
const IMG = "/home/claude/assembly/img/", A4 = 1288 / 910;
function fan(s, files, x0, y0, h, step, rots) {
  files.forEach(([f, alt], i) => {
    const w = h / A4, x = x0 + i * step, y = y0 + (i === 1 ? -0.15 : 0.1);
    s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, rotate: rots[i], fill: { color: "FFFFFF" }, line: { color: "D8D5CC", width: 0.75 },
      shadow: { type: "outer", color: "000000", opacity: 0.35, blur: 10, offset: 4, angle: 90 }, objectName: "Page shadow " + (i + 1) });
    s.addImage({ path: IMG + f, x, y, w, h, rotate: rots[i], altText: alt });
  });
}

// ===================== Odds On assembly v3: Tom's voice, Higher + Foundation side by side =====================
const SHORT = {
  "Expressing as a percentage & percentage change": "Percentage change (H)", "Expressing as a % & percentage change": "Percentage change", "Trigonometry: SOH CAH TOA": "SOH CAH TOA", "Negative, zero & fractional indices": "Negative & fractional indices",
  "Compound interest, growth & decay": "Compound interest", "Straight-line graphs: y = mx + c": "Straight-line graphs",
  "Rounding, estimating & error intervals": "Rounding & error intervals", "Proportion, recipes & exchange rates": "Proportion & recipes",
  "Fractions, decimals & percentages": "Fractions, decimals & %", "Algebraic notation & simplifying": "Algebraic notation",
  "Forming expressions & equations": "Forming expressions", "Equivalent & simplifying fractions": "Equivalent fractions",
  "Venn diagrams & set notation": "Venn diagrams", "Combining & changing ratios": "Combining ratios",
  "Writing & simplifying ratios": "Simplifying ratios", "Calculating with decimals": "Decimals", "Recognising graph shapes": "Graph shapes",
  "Angle facts with reasons": "Angle facts", "Probability essentials": "Probability", "Percentages of amounts": "Percentages of amounts",
};
const sh = n => (SHORT[n] || n).replace(" (H)", "");

// 1 ---------- title
let s = slide("HERO", "We've cracked the code.",
  "SAY: \"Right. I've got about fifteen minutes, and I want to use them to tell you about something I've been working on for the last month. I think it changes how you revise for your mocks.\"\n\n" +
  "\"Two questions every one of you has asked at some point: what do I revise? And how do I revise? We've cracked both.\"");
kicker(s, "ODDS ON  ·  GCSE MATHS  ·  YOUR MOCKS", GOLD, 1.2);
T(s, "What to revise. How to revise. Sorted.", { x: 0.7, y: 4.1, w: 11.9, h: 0.7, fontSize: 32, color: PEACH });
T(s, "★★★★★", { x: 0.7, y: 5.4, w: 5, h: 0.8, fontSize: 40, color: GOLD, charSpacing: 4 });

// 2 ---------- origin
s = slide("DARK", "It started with one of you.",
  "SAY: \"This all started with someone in this room. They came to me and asked for a five-star revision list for the mocks.\"\n\n" +
  "\"Now, I made you one for your Year 10 mocks, and that was easy. It didn't need to be perfect. You'd only covered half the course, and I wrote the test, so I knew exactly what was on it.\"\n\n" +
  "\"This time is different. These mocks are the whole course, and I want you to prepare for them exactly the way you'll prepare for the real thing in the summer. So this list had to be right.\"\n\n" +
  "(Edit the quote on the slide to match what the student actually said, or remove the speech marks if you'd rather paraphrase.)");
box(s, 0.7, 1.75, 11.9, 1.55, CARD, "Student question");
T(s, "“Can you make us a 5-star revision list for the mocks?”", { x: 1.1, y: 1.75, w: 11.1, h: 1.55, fontSize: 32, bold: true, italic: true, color: PEACH, valign: "middle" });
[["YEAR 10 MOCKS", "Easy.", "Half the course. I wrote the test. It didn't need to be perfect.", PALE, CARD],
 ["THESE MOCKS", "It had to be right.", "The whole course. Prepared for exactly like the real exams in the summer.", INK, GOLD]].forEach(([k, h, d, txt, fill], i) => {
  const x = 0.7 + i * 6.1;
  box(s, x, 3.65, 5.8, 3.0, fill, k);
  T(s, k, { x: x + 0.4, y: 3.95, w: 5, h: 0.4, fontSize: 15, bold: true, color: i ? INK : GOLD, charSpacing: 3 });
  T(s, h, { x: x + 0.4, y: 4.4, w: 5, h: 0.8, fontSize: 36, bold: true, color: i ? INK : "FFFFFF" });
  T(s, d, { x: x + 0.4, y: 5.3, w: 5.0, h: 1.1, fontSize: 20, color: txt });
});

// 3 ---------- can we do better
s = slide("LIGHT", "Then I thought: can we do better?",
  "SAY: \"So I made the list. Then I looked at it and thought: can we do better than this? Do we really need just five categories? A five-star topic and another five-star topic aren't equally important. Can we split them up, work out what matters most, and rank everything?\"\n\n" +
  "\"So that's what we did. Every topic on the course, ranked, from the one that comes up most to the one that comes up least. Fifty-eight on Higher, forty-nine on Foundation.\"");
box(s, 0.7, 1.75, 4.6, 5.0, SAND, "Five star list");
T(s, "A 5-STAR LIST", { x: 1.05, y: 1.95, w: 4, h: 0.4, fontSize: 15, bold: true, color: MUTED, charSpacing: 3 });
for (let i = 0; i < 5; i++) {
  const y = 2.5 + i * 0.7;
  T(s, "★".repeat(5 - i), { x: 1.05, y, w: 1.6, h: 0.6, fontSize: 20, color: GOLD, valign: "middle" });
  for (let j = 0; j < 4; j++) s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 2.75 + j * 0.6, y: y + 0.14, w: 0.5, h: 0.32, fill: { color: PALE }, line: { color: PALE }, rectRadius: 0.08, objectName: `Bucket ${i} chip ${j}` });
}
T(s, "Lots of topics in each box. Which first?", { x: 1.05, y: 6.15, w: 4.1, h: 0.45, fontSize: 16, italic: true, color: MUTED });
T(s, "→", { x: 5.4, y: 3.6, w: 1.0, h: 1.0, fontSize: 60, bold: true, color: RUST, align: "center", valign: "middle" });
box(s, 6.5, 1.75, 6.1, 5.0, INK, "Ranked list");
T(s, "EVERY TOPIC, RANKED", { x: 6.9, y: 1.95, w: 5, h: 0.4, fontSize: 15, bold: true, color: GOLD, charSpacing: 3 });
[["1", "Probability"], ["2", "Combining ratios"], ["3", "Straight-line graphs"], ["4", "Percentages"], ["5", "Expanding brackets"]].forEach(([n, t], i) => {
  const y = 2.5 + i * 0.6;
  T(s, n, { x: 6.9, y, w: 0.6, h: 0.5, fontSize: 24, bold: true, color: GOLD, align: "right", valign: "middle" });
  T(s, t, { x: 7.75, y, w: 4.5, h: 0.5, fontSize: 22, color: "FFFFFF", valign: "middle" });
});
T(s, "⋮", { x: 6.9, y: 5.5, w: 0.6, h: 0.4, fontSize: 22, color: PALE, align: "right", valign: "middle" });
T(s, "58 Higher  ·  49 Foundation", { x: 7.75, y: 5.95, w: 4.6, h: 0.5, fontSize: 22, bold: true, color: PEACH, valign: "middle" });

// 4 ---------- the AI
s = slide("DARK", "So an AI analysed every AQA paper since 2017.",
  "SAY: \"I want to be honest with you: I didn't do this by hand. I used AI to go through every AQA maths paper since 2017. Ninety papers. Every June, every November, Higher and Foundation. Two and a half thousand questions, seven thousand two hundred marks. Every question tagged by topic, checked against the mark scheme, and counted.\"\n\n" +
  "\"Why should you trust it? Because AI is better than teachers at this. It doesn't get tired at question two thousand. It doesn't have favourite topics. It doesn't remember the one scary question from 2019 louder than the hundred easy ones. It just counts.\"\n\n" +
  "\"So this isn't me saying 'I reckon this'll come up.' It's counting. Honestly, this is the closest thing to cheating that's allowed. But it isn't cheating. It's just the data.\"\n\n" +
  "GUARDRAIL: keep the swagger about the data and history ('every series since 2017'), never about the mock paper itself. Nobody built this from the mock.\n\n" +
  "IF ASKED: AI can make mistakes too, so the tagging was checked against the mark schemes in a second pass. The big patterns (topics that come up every series) don't depend on any one tag.\n\n" +
  "DETAIL: 45 Higher + 45 Foundation papers, 15 series (7 June, 8 November, 2017 to 2025; no June exams in 2020 or 2021). 1,222 Higher and 1,275 Foundation questions.");
[["90", "exam papers"], ["2,497", "questions"], ["7,200", "marks"]].forEach(([big, lab], i) => {
  const x = 0.7 + i * 4.05;
  box(s, x, 1.9, 3.75, 3.3, CARD, "Evidence card " + (i + 1));
  T(s, big, { x: x + 0.35, y: 2.25, w: 3.1, h: 1.6, fontSize: 80, bold: true, color: GOLD });
  T(s, lab, { x: x + 0.35, y: 4.05, w: 3.1, h: 0.6, fontSize: 26, color: "FFFFFF" });
});
T(s, "Feels like cheating. It's just the data.", { x: 0.7, y: 5.75, w: 11.9, h: 0.7, fontSize: 34, bold: true, color: PEACH });

// 5 ---------- no more guessing
s = slide("LIGHT", "Everyone else is guessing. You're not.",
  "SAY: \"Here's why this matters. Every year, students try to guess what's coming up in the mocks.\"\n\n" +
  "\"Some guess wrong. They revise hard, but they revise the wrong things, and they get a mock result that doesn't reflect how hard they've worked or how good they actually are. That's not fair.\"\n\n" +
  "\"Some guess right, and they get a mock result that's higher than where they really are. That feels great in January, but it doesn't help you in June.\"\n\n" +
  "\"You don't have to guess. Everyone else is revising on a hunch. You're revising on nine years of data. Your time goes into the right topics, and your mock shows what you can really do.\"");
kicker(s, "WHAT HAPPENS EVERY YEAR", RUST, 0.3);
[["Guessed wrong", "Revised hard, revised the wrong things. A mock grade that doesn't reflect the work, or the ability.", "Not fair.", SAND, INK, RUST],
 ["Guessed right", "A mock grade that's higher than where you really are. Feels great in January. Doesn't help in June.", "Not useful.", SAND, INK, RUST],
 ["You", "No guessing. Nine years of data. Your time goes into the right topics.", "A mock that shows what you can really do.", INK, "FFFFFF", GOLD]].forEach(([h, d, end, fill, tc, ec], i) => {
  const x = 0.7 + i * 4.05;
  box(s, x, 1.75, 3.75, 4.9, fill, h);
  T(s, h, { x: x + 0.35, y: 2.05, w: 3.1, h: 0.7, fontSize: 30, bold: true, color: tc });
  T(s, d, { x: x + 0.35, y: 2.95, w: 3.1, h: 2.2, fontSize: 19, color: i === 2 ? PALE : BODY });
  T(s, end, { x: x + 0.35, y: 5.3, w: 3.1, h: 1.1, fontSize: 22, bold: true, color: ec });
});

// helper: tier half-card
function half(s, i, tier, col) {
  const x = i ? 6.78 : 0.55;
  box(s, x, 1.6, 6.0, 5.2, SAND, tier + " half");
  T(s, tier, { x: x + 0.35, y: 1.8, w: 5, h: 0.4, fontSize: 16, bold: true, color: col, charSpacing: 3 });
  return x;
}


// 5b ---------- the Top 30, side by side
{
  const HT = [[1, "Probability", 15], [2, "Combining & changing ratios", 15], [3, "Straight-line graphs: y = mx + c", 15], [4, "Percentages of amounts", 15], [4, "Expressing as a % & percentage change", 15], [5, "Expanding brackets", 14], [6, "Units & conversions", 15], [7, "Solving linear equations", 15], [8, "Angle facts with reasons", 15], [9, "Area & perimeter", 14], [10, "Laws of indices", 15], [11, "Fraction arithmetic", 15], [12, "Sharing in a ratio", 15], [13, "Recognising graph shapes", 15], [14, "Bounds & error intervals", 15], [15, "Venn diagrams & set notation", 15], [16, "Negative, zero & fractional indices", 15], [17, "Linear inequalities", 15], [18, "Pythagoras' theorem", 15], [19, "Circle theorems", 15], [20, "Functions", 15], [21, "Trigonometry: SOH CAH TOA", 14], [22, "Volume & surface area", 14], [23, "Direct & inverse proportion", 14], [24, "Algebraic proof", 14], [25, "Transformations", 13], [26, "Compound interest, growth & decay", 15], [27, "Speed, density & pressure", 14], [28, "Solving quadratic equations", 13], [28, "Factorising quadratics", 13], [29, "Surds", 15], [30, "Standard form", 14]];
  const FT = [[1, "Money & best buys", 15], [2, "Calculating with decimals", 15], [3, "Written methods", 15], [4, "Algebraic notation & simplifying", 15], [5, "Squares, cubes & roots", 15], [6, "Solving equations", 15], [7, "Probability", 15], [8, "Time & timetables", 15], [9, "Substitution", 15], [10, "Metric units", 15], [11, "Percentages of amounts", 15], [12, "Fractions of amounts", 15], [13, "Writing & simplifying ratios", 15], [14, "Negative numbers", 15], [15, "Place value & ordering", 15], [16, "Forming expressions & equations", 15], [17, "Area", 15], [18, "Angles", 15], [19, "Fractions, decimals & percentages", 15], [20, "Rounding, estimating & error intervals", 15], [21, "Proportion, recipes & exchange rates", 15], [22, "Averages & range", 14], [23, "Sharing in a ratio", 14], [24, "Factors, multiples & primes", 14], [25, "Equivalent & simplifying fractions", 15], [26, "Perimeter", 15], [27, "Coordinates & midpoints", 14], [28, "Percentage change", 15], [29, "Index laws", 15], [30, "Sequences", 14], [30, "Fraction operations", 14]];
  s = slide("LIGHT", "The Top 30: what you revise first",
    "SAY: \"Here it is. This is the Top 30. Every topic on the course, ranked by how often it has come up since 2017, and these are the thirty that come up the most. Higher on the left, Foundation on the right. Number 1 is the topic that comes up most often: probability on Higher, money on Foundation.\"\n\n" +
    "\"Every one of these has its own worksheet in your pack, in this order. When I say 'the Top 30' for the rest of this assembly, this is what I mean. Find your tier. These are your topics.\"\n\n" +
    "\"A dot means it has come up in every single series since 2017. Look how many dots there are.\"\n\n" +
    "DETAIL: Higher has 32 sheets because of two ties (No. 4: two percentages sheets; No. 28: solving and factorising quadratics). Foundation has 31 (tie at No. 30: sequences and fraction operations). Every Higher topic here has come up in at least 13 of 15 series; every Foundation topic in at least 14.");
  [["HIGHER", HT, RUST], ["FOUNDATION", FT, NAVY]].forEach(([tier, list, col], i) => {
    const x = half(s, i, tier, col);
    T(s, "dot = came up in all 15 series", { x: x + 2.6, y: 1.8, w: 3.1, h: 0.4, fontSize: 12, italic: true, color: MUTED, align: "right", valign: "middle" });
    const rows = 16, rh = 4.4 / rows;
    list.forEach(([rk, name, n], j) => {
      const c = Math.floor(j / rows), r = j % rows, cx = x + 0.3 + c * 2.85, y = 2.3 + r * rh;
      T(s, String(rk), { x: cx, y, w: 0.38, h: rh, fontSize: 12, bold: true, color: col, align: "right", valign: "middle" });
      T(s, sh(name), { x: cx + 0.47, y, w: 2.1, h: rh, fontSize: 12, color: INK, valign: "middle", fit: "shrink" });
      if (n === 15) s.addShape(pres.shapes.OVAL, { x: cx + 2.6, y: y + rh / 2 - 0.05, w: 0.1, h: 0.1, fill: { color: col }, line: { color: col }, objectName: `${tier} all 15 ${name}` });
    });
  });
}

// 6 ---------- every series, split
s = slide("LIGHT", "Every. Single. Series.",
  "SAY: \"Some topics come up every single time. A 'series' is one exam sitting: all three papers, in June or November. Since 2017 there have been fifteen. On Higher, twenty-one topics have come up in every single one. On Foundation, twenty-five. Not most years. Every time.\"\n\n" +
  "\"The number next to each one is its worksheet number in your pack. Worksheet 1 is the topic that comes up most.\"\n\n" +
  "CAVEAT: \"How they ask can change. They combine topics, or hide one inside a bigger question. But the topic turns up.\"\n\n" +
  "DETAIL: 15 series = June 2017, 2018, 2019, 2022, 2023, 2024, 2025 and November 2017 to 2024 (no June exams in 2020 or 2021). 'Came up' = the main skill in at least one question part on Paper 1, 2 or 3. On Higher, worksheet 4 is two sheets (both percentages).");
[["HIGHER", HALL, RUST, "21"], ["FOUNDATION", FALL, NAVY, "25"]].forEach(([tier, list, col, big], i) => {
  const x = half(s, i, tier, col);
  T(s, big, { x: x + 0.35, y: 2.15, w: 1.6, h: 0.95, fontSize: 64, bold: true, color: col, valign: "middle" });
  T(s, "topics in all 15 series since 2017", { x: x + 1.95, y: 2.15, w: 3.8, h: 0.95, fontSize: 20, color: INK, valign: "middle" });
  const rows = Math.ceil(list.length / 2), rh = 3.5 / 13;
  list.forEach(([rk, name], j) => {
    const c = Math.floor(j / rows), r = j % rows, cx = x + 0.35 + c * 2.85, y = 3.25 + r * rh;
    T(s, String(rk), { x: cx, y, w: 0.4, h: rh, fontSize: 13, bold: true, color: col, align: "right", valign: "middle" });
    T(s, sh(name), { x: cx + 0.5, y, w: 2.3, h: rh, fontSize: 13, color: INK, valign: "middle", fit: "shrink" });
  });
});

// 7 ---------- Paper 1, split
function strip2(s, names, tier, x0, y0, rowH, col) {
  const nameW = 1.95, dx = 0.21, d = 0.16, sx = x0 + nameW;
  T(s, "2017  →  2025", { x: sx - 0.05, y: y0 - 0.42, w: 15 * dx, h: 0.3, fontSize: 12, color: MUTED, align: "center" });
  names.forEach((name, r) => {
    const st = STRIP[tier][name], y = y0 + r * rowH;
    const p1 = [...st].filter(c => c === "1").length;
    T(s, sh(name), { x: x0, y, w: nameW - 0.1, h: rowH, fontSize: 14, bold: true, color: INK, valign: "middle", fit: "shrink" });
    [...st].forEach((c, i) => {
      const cx = sx + i * dx, cy = y + (rowH - d) / 2;
      if (c === "1") s.addShape(pres.shapes.OVAL, { x: cx, y: cy, w: d, h: d, fill: { color: col }, line: { color: col }, objectName: `${tier} ${name} ${SER[i]} P1` });
      else if (c === "o") s.addShape(pres.shapes.OVAL, { x: cx, y: cy, w: d, h: d, fill: { color: "FFFFFF" }, line: { color: col, width: 1.25 }, objectName: `${tier} ${name} ${SER[i]} P2/3` });
      else s.addShape(pres.shapes.OVAL, { x: cx + 0.05, y: cy + 0.05, w: 0.07, h: 0.07, fill: { color: PALE }, line: { color: PALE }, objectName: `${tier} ${name} ${SER[i]} none` });
    });
    T(s, `${p1}/15`, { x: sx + 15 * dx + 0.05, y, w: 0.6, h: rowH, fontSize: 14, bold: true, color: col, valign: "middle" });
  });
}
s = slide("LIGHT", "Paper 1: the same faces, every time",
  "SAY: \"Paper 1 is the non-calculator paper, and it's the first one you sit. Each dot is one exam series, oldest on the left. Solid dot: it was on Paper 1.\"\n\n" +
  "\"Higher: probability and surds have been on Paper 1 in all fifteen series. Indices and fractions, fourteen out of fifteen. Exact trig values have only ever been on Paper 1.\"\n\n" +
  "\"Foundation: money, decimals and written methods, fourteen out of fifteen. Negative numbers, thirteen.\"\n\n" +
  "\"And look at the rings. A ring means it wasn't on Paper 1 that time, but it turned up on Paper 2 or 3 instead. If something doesn't come up on Paper 1, it hasn't gone away. It's coming.\"\n\n" +
  "HONEST NOTE: combining ratios was on Higher Paper 1 in 13 series but moved to Paper 2 or 3 in the last two (Nov 2024, June 2025). Fraction operations (Foundation) missed June 2019 completely: that's the small grey dot.");
[["HIGHER", HP1, "H", RUST, 0.52], ["FOUNDATION", FP1, "F", NAVY, 0.37]].forEach(([tier, list, k, col, rh], i) => {
  const x = half(s, i, tier, col);
  strip2(s, list, k, x + 0.25, 2.75, rh, col);
});
// legend
s.addShape(pres.shapes.OVAL, { x: 0.75, y: 6.98, w: 0.2, h: 0.2, fill: { color: INK }, line: { color: INK }, objectName: "Legend P1" });
T(s, "on Paper 1", { x: 1.03, y: 6.9, w: 1.5, h: 0.36, fontSize: 14, color: INK, valign: "middle" });
s.addShape(pres.shapes.OVAL, { x: 2.6, y: 6.98, w: 0.2, h: 0.2, fill: { color: "FFFFFF" }, line: { color: INK, width: 1.25 }, objectName: "Legend P23" });
T(s, "missed Paper 1, but on Paper 2 or 3", { x: 2.88, y: 6.9, w: 4, h: 0.36, fontSize: 14, color: INK, valign: "middle" });
T(s, "Missed Paper 1? It turned up later.", { x: 7.0, y: 6.9, w: 5.6, h: 0.36, fontSize: 16, bold: true, color: RUST, valign: "middle", align: "right" });

// 8 ---------- marks, split
s = slide("LIGHT", "The Top 30: more than half the marks.",
  "SAY: \"Thirty topics. More than half the marks in the exam. Higher: 135 out of 240. Foundation: 153, nearly two-thirds. These aren't small topics. In a typical series, the Top 30 are worth about 135 marks on Higher. Last summer a grade 6 needed 131. On Foundation, the Top 30 are worth about 153 marks. A grade 4 needed 154.\"\n\n" +
  "\"And for the hardest workers: if you go through the whole pack, every worksheet, that's about 209 marks on Higher, where a grade 8 needed 192. On Foundation it's about 210, and a grade 5, the top grade, needed 187.\"\n\n" +
  "CAVEATS (say briefly): \"These are the marks available on those topics, not marks you automatically get. You've still got to get them right.\"\n\n" +
  "DETAIL: 'Typical' = median series. Ranges: Higher Top 30 118 to 154, whole pack 199 to 223; Foundation Top 30 135 to 178, whole pack 200 to 222. Marks counted only where the topic is the main skill in the question (the cautious figure). Boundaries: AQA June 2026, out of 240.");
[["HIGHER", RUST, "135", "Grade 6 last summer: 131", "Whole pack: about 209. Grade 8 needed 192."],
 ["FOUNDATION", NAVY, "153", "Grade 4 last summer: 154", "Whole pack: about 210. Grade 5 needed 187."]].forEach(([tier, col, big, bd, all], i) => {
  const x = half(s, i, tier, col);
  T(s, big, { x: x + 0.35, y: 2.2, w: 5, h: 1.6, fontSize: 104, bold: true, color: col });
  T(s, "marks from the Top 30, out of 240", { x: x + 0.35, y: 3.85, w: 5.3, h: 0.5, fontSize: 22, color: INK });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 0.35, y: 4.55, w: 5.3, h: 0.65, fill: { color: col }, line: { color: col }, rectRadius: 0.1, objectName: tier + " boundary pill" });
  T(s, bd, { x: x + 0.35, y: 4.55, w: 5.3, h: 0.65, fontSize: 22, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
  T(s, "FOR THE HARDEST WORKERS", { x: x + 0.35, y: 5.5, w: 5.3, h: 0.35, fontSize: 13, bold: true, color: MUTED, charSpacing: 2 });
  T(s, all, { x: x + 0.35, y: 5.85, w: 5.3, h: 0.7, fontSize: 18, bold: true, color: INK });
});
T(s, "In a typical series. Grade boundaries from last summer.", { x: 0.7, y: 6.95, w: 11.9, h: 0.35, fontSize: 14, italic: true, color: MUTED });

// 9 ---------- the loop (test first)
s = slide("LIGHT", "How it works: test first, then revise",
  "SAY: \"So that's what to revise. Here's how. And the order matters: you test first, then you revise.\"\n\n" +
  "\"One: medal test. Do it cold, before you've looked at anything. If you blurt a sheet and then do the test ten minutes later, all you're testing is your short-term memory. We want to know what's actually stuck. The back page tells you where to start on every worksheet, so you never waste time on questions you can already do.\"\n\n" +
  "\"Two: blurt sheet. The key facts for your medal. Read it, cover it, write down everything you remember, check it in a different colour. Repeat until you can do the whole sheet.\"\n\n" +
  "\"Three: worksheets. Good, Great, Killer. Start where the test told you.\"\n\n" +
  "\"Four: track it. Red, amber, green. Go back to the questions you got wrong a few days later. That's when it sticks.\"\n\n" +
  "\"Five: exam-style checks. Forty marks on one topic. Thirty-six or more and it's done.\"\n\n" +
  "\"Six: graduation test. Eighty marks, no topic names, just like the real exam. Pass it, climb a medal, and go round again.\"\n\n" +
  "DETAIL: graduation pass mark 67/80 (60 for Diamond); Elite uses bands, 62+ is grade 9 territory, then full past papers.");
const STEPS = [["test-1.png", "Medal test", "Do it cold, before you revise. Finds your gaps."],
  ["blurt-1.png", "Blurt sheet", "Key facts. Write them from memory, check, repeat."],
  ["ws-03.png", "Worksheets", "Good, Great, Killer. Start where the test says."],
  ["tracker-1.png", "Track it", "Red, amber, green. Redo wrong ones days later."],
  ["chk-1.png", "Exam-style check", "40 marks on one topic. 36+? Done."],
  ["grad-01.png", "Graduation test", "80 marks, no topic names. Pass and climb."]];
const CELL = [[0, 0], [1, 0], [2, 0], [2, 1], [1, 1], [0, 1]];
STEPS.forEach(([img, h, d], i) => {
  const [c, r] = CELL[i], x = 0.6 + c * 4.2, y = 1.6 + r * 2.75, w = 3.85, hh = 2.45;
  box(s, x, y, w, hh, i === 0 ? INK : SAND, "Step " + (i + 1));
  s.addShape(pres.shapes.RECTANGLE, { x: x + 0.2, y: y + 0.2, w: 1.45, h: 2.05, fill: { color: "FFFFFF" }, line: { color: "D8D5CC", width: 0.75 }, objectName: "Step page frame " + (i + 1) });
  s.addImage({ path: IMG + img, x: x + 0.2, y: y + 0.2, w: 1.45, h: 2.05, altText: h + " page" });
  s.addShape(pres.shapes.OVAL, { x: x + 1.85, y: y + 0.25, w: 0.5, h: 0.5, fill: { color: i === 0 ? GOLD : RUST }, line: { color: i === 0 ? GOLD : RUST }, objectName: "Step number " + (i + 1) });
  T(s, String(i + 1), { x: x + 1.85, y: y + 0.25, w: 0.5, h: 0.5, fontSize: 18, bold: true, color: i === 0 ? INK : "FFFFFF", align: "center", valign: "middle" });
  T(s, h, { x: x + 1.85, y: y + 0.85, w: 1.9, h: 0.6, fontSize: 18, bold: true, color: i === 0 ? "FFFFFF" : INK, fit: "shrink" });
  T(s, d, { x: x + 1.85, y: y + 1.45, w: 1.9, h: 0.9, fontSize: 14, color: i === 0 ? PALE : BODY });
});
[[4.47, 2.6, "→"], [8.67, 2.6, "→"], [8.67, 5.35, "←"], [4.47, 5.35, "←"]].forEach(([x, y, a]) =>
  T(s, a, { x: x - 0.02, y, w: 0.4, h: 0.4, fontSize: 22, bold: true, color: RUST, align: "center", valign: "middle" }));
T(s, "↓", { x: 10.35, y: 4.03, w: 0.4, h: 0.35, fontSize: 20, bold: true, color: RUST, align: "center", valign: "middle" });
T(s, "↑  next medal: go round again", { x: 0.75, y: 4.03, w: 4, h: 0.35, fontSize: 14, bold: true, color: RUST, valign: "middle" });

// 9b ---------- two routes
s = slide("LIGHT", "Two routes. You choose.",
  "SAY: \"There are two ways through this pack.\"\n\n" +
  "\"The shortcut: medal tests. One test covers a whole medal, so it's the quickest way to find your gaps. Most of you will use this, and it works.\"\n\n" +
  "\"But each topic only gets a few questions on a medal test. You can get them all right on a good day and still have gaps. Ten out of ten can be luck. Forty out of forty isn't.\"\n\n" +
  "\"So for the most thorough of you, there's the hard-core route. Skip the medal tests. Do an exam-style check on every topic: Top 30 first, then the rest. Forty marks each, getting harder as they go. Under 36? Revise that topic: blurt it, or do the worksheet from the section the results box tells you. Then go straight to the graduation tests.\"\n\n" +
  "\"It's longer than the shortcut. It's quicker than doing every worksheet. And it's the most reliable way there is to know you've actually got it.\"\n\n" +
  "DETAIL: each check is 10 questions, 40 marks, about 40 to 50 minutes. Whole route: around 30 to 50 hours depending on tier. Foundation checks are pitched at grades 4 and 5, so the hard-core route suits Higher, and Foundation students aiming for a 4 or 5.\n" +
  "Every worksheet in both packs has its own exam-style check: 58 on Higher, 50 on Foundation.");
function route(x, fill, kick, kcol, head, hcol, steps, scol, meters, dcol) {
  box(s, x, 1.6, 5.85, 4.55, fill, kick);
  T(s, kick, { x: x + 0.4, y: 1.85, w: 5, h: 0.4, fontSize: 15, bold: true, color: kcol, charSpacing: 3 });
  T(s, head, { x: x + 0.4, y: 2.25, w: 5.1, h: 0.65, fontSize: 28, bold: true, color: hcol });
  steps.forEach((t, i) => {
    const y = 3.05 + i * 0.62;
    s.addShape(pres.shapes.OVAL, { x: x + 0.4, y: y + 0.08, w: 0.38, h: 0.38, fill: { color: kcol }, line: { color: kcol }, objectName: `${kick} step ${i + 1}` });
    T(s, String(i + 1), { x: x + 0.4, y: y + 0.08, w: 0.38, h: 0.38, fontSize: 14, bold: true, color: fill === INK ? INK : "FFFFFF", align: "center", valign: "middle" });
    T(s, t, { x: x + 0.95, y, w: 4.7, h: 0.55, fontSize: 17, color: scol, valign: "middle" });
  });
  meters.forEach(([lab, n], i) => {
    const y = 5.05 + i * 0.45;
    T(s, lab, { x: x + 0.4, y, w: 1.8, h: 0.4, fontSize: 15, bold: true, color: hcol, valign: "middle" });
    for (let k = 0; k < 3; k++) s.addShape(pres.shapes.OVAL, { x: x + 2.2 + k * 0.4, y: y + 0.09, w: 0.24, h: 0.24, fill: { color: k < n ? kcol : fill }, line: { color: kcol, width: 1.25 }, objectName: `${kick} ${lab} ${k}` });
  });
}
route(0.7, SAND, "THE SHORTCUT", RUST, "Medal tests", INK,
  ["Medal test: finds your gaps fast", "Revise what it flags", "Graduation test"], BODY, [["Speed", 3], ["Thoroughness", 2]]);
route(6.75, INK, "THE HARD-CORE ROUTE", GOLD, "An exam check on every topic", "FFFFFF",
  ["Exam-style check: every topic, Top 30 first", "Under 36? Revise that topic", "Graduation test"], PALE, [["Speed", 2], ["Thoroughness", 3]]);
T(s, "10/10 can be luck. 40/40 isn't.", { x: 0.7, y: 6.35, w: 11.9, h: 0.7, fontSize: 32, bold: true, color: RUST });

// 10 ---------- start at the bottom
{
  const MED = { Bronze: "A0612E", Silver: "6B7380", Gold: "A77B06", Platinum: "3E7C86", Diamond: "2F5FB5", Elite: "6A2C91" };
  s = slide("LIGHT", "Everyone starts at Bronze or Gold.",
    "SAY: \"Everyone starts at the bottom. Foundation: Bronze 1. Higher: Gold 1. Yes, even if you're aiming for a grade 9. Three reasons.\"\n\n" +
    "\"One: these are the topics that come up the most.\"\n\n" +
    "\"Two: they're the easiest to revise. The Good and Great levels of the worksheets. The quickest marks you'll ever pick up.\"\n\n" +
    "\"Three, and this is the big one: there's loads in there. If you knew everything in Gold perfectly, you'd almost certainly get higher than a 5. If you knew everything in Bronze perfectly, you'd almost certainly get higher than a 3. We've put extra topics in on purpose, to give you wiggle room. Room for the odd mistake, the odd bad question, the odd off day.\"\n\n" +
    "\"And if you already know it? The medal test tells you to skip it, and you move up fast. Nobody wastes time.\"\n\n" +
    "DETAIL (how the 20-mark figure was worked out): Higher Gold 1 to 4 cover 44 worksheets. Questions on those topics are worth about 170 marks a series. Counting only the first two-thirds of each paper, where the easier questions are, it's about 116 marks (104 to 129 across all 15 series). A grade 5 needed 97. Foundation Bronze 1 to 3 cover 40 worksheets: about 186 marks a series; first two-thirds only, about 138 (125 to 150). A grade 3 needed 115. These are marks available, not marks you automatically get.");
  function ladder(x, tier, rungs, col) {
    T(s, tier, { x, y: 1.55, w: 3.0, h: 0.4, fontSize: 16, bold: true, color: col, charSpacing: 3 });
    const n = rungs.length, top = 2.1, bot = 6.35, gap = 0.12, hgt = (bot - top - gap * (n - 1)) / n;
    rungs.forEach(([m, sub], i) => {
      const y = bot - (i + 1) * hgt - i * gap, c = MED[m.split(" ")[0]], start = i === 0;
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.0, h: hgt, fill: { color: start ? c : SAND }, line: { color: c, width: start ? 0 : 1.5 }, rectRadius: 0.1, objectName: `${tier} ${m}` });
      T(s, m, { x: x + 0.2, y, w: 2.6, h: hgt * 0.6, fontSize: 20, bold: true, color: start ? "FFFFFF" : c, valign: "bottom" });
      T(s, sub, { x: x + 0.2, y: y + hgt * 0.58, w: 2.6, h: hgt * 0.4, fontSize: 13, color: start ? "FFFFFF" : MUTED, valign: "top" });
    });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 0.55, y: 6.5, w: 1.9, h: 0.45, fill: { color: INK }, line: { color: INK }, rectRadius: 0.22, objectName: tier + " start here" });
    T(s, "▲ START HERE", { x: x + 0.55, y: 6.5, w: 1.9, h: 0.45, fontSize: 14, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
  }
  ladder(0.7, "FOUNDATION", [["Bronze 1–3", "the core, up to grade 3"], ["Silver 1–2", "up to grade 4"], ["Gold", "up to grade 5"]], NAVY);
  ladder(3.95, "HIGHER", [["Gold 1–4", "the core, up to grade 5"], ["Platinum", "grade 6"], ["Diamond 1–2", "grade 7"], ["Elite", "grades 8 and 9"]], RUST);
  [["They come up the most", "The topics that turn up in almost every series.", SAND, INK, BODY],
   ["They're the easiest to revise", "The Good and Great levels: the quickest marks there are.", SAND, INK, BODY],
   ["There's loads in them", "Know it all perfectly and you'd clear a 5 (Higher) or a 3 (Foundation) with about 20 marks to spare. Room for mistakes.", INK, "FFFFFF", PALE]].forEach(([h, d, fill, hc, dc], i) => {
    const y = 1.6 + i * 1.8, hh = i === 2 ? 1.75 : 1.6;
    box(s, 7.45, y, 5.2, hh, fill, "Reason " + (i + 1));
    s.addShape(pres.shapes.OVAL, { x: 7.7, y: y + 0.22, w: 0.55, h: 0.55, fill: { color: i === 2 ? GOLD : RUST }, line: { color: i === 2 ? GOLD : RUST }, objectName: "Reason number " + (i + 1) });
    T(s, String(i + 1), { x: 7.7, y: y + 0.22, w: 0.55, h: 0.55, fontSize: 20, bold: true, color: i === 2 ? INK : "FFFFFF", align: "center", valign: "middle" });
    T(s, h, { x: 8.45, y: y + 0.2, w: 4.05, h: 0.55, fontSize: 21, bold: true, color: hc, valign: "middle" });
    T(s, d, { x: 8.45, y: y + 0.8, w: 4.05, h: hh - 0.9, fontSize: 15, color: dc });
  });
}

// 11 ---------- teachers
s = slide("DARK", "Your teachers are in on this.",
  "SAY: \"This isn't a pack we've handed you and walked away from. I've made resources for your teachers too. Starters. Lesson examples for every Top 30 topic. Match mines and mini-blurts. Print-friendly worksheets. I've basically planned their lessons for them, so your lessons are built around the same pack you're revising from. Every lesson is more exposure to the topics that matter.\"\n\n" +
  "\"And I'm not saying that so you think I've done a lot. I'm saying it because of what it means: your teachers are going to be using this in every lesson. Not because they've been told to. Because they believe in it. If your teachers are using it, that should tell you something.\"");
kicker(s, "YOUR LESSONS ARE BUILT ON THE SAME PACK", GOLD, 0.3);
function tile(file, label, x, y, w, h, bg = "FFFFFF") {
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: bg }, line: { color: bg === "FFFFFF" ? "D8D5CC" : bg, width: 0.75 },
    shadow: { type: "outer", color: "000000", opacity: 0.35, blur: 8, offset: 3, angle: 90 }, objectName: label + " frame" });
  s.addImage({ path: IMG + file, x, y, w, h, altText: label + " example" });
  T(s, label, { x, y: y + h + 0.08, w, h: 0.35, fontSize: 17, bold: true, color: "FFFFFF" });
}
const TW = 3.85, TH = TW * 750 / 1334;
tile("t-starter.png", "Starters", 0.7, 1.65, TW, TH);
tile("t-example.png", "Lesson examples", 4.75, 1.65, TW, TH, "1A1A1A");
tile("t-matchmine.png", "Match mines", 8.8, 1.65, TW, TH);
tile("t-miniblurt.png", "Mini-blurts", 0.7, 4.4, TW, TH);
tile("t-print.png", "Print-friendly worksheets", 4.75, 4.4, TH * 1287 / 910, TH);
box(s, 8.8, 4.4, TW, TH + 0.43, CARD, "Belief card");
T(s, "If your teachers are using it every lesson, they believe in it.", { x: 9.1, y: 4.4, w: TW - 0.6, h: TH + 0.43, fontSize: 21, bold: true, color: GOLD, valign: "middle" });

// 12 ---------- 100 hours
s = slide("HERO", "Nearly 100 hours.",
  "SAY, slowly: \"I honestly think I've spent nearly a hundred hours on this over the past month.\"\n\n" +
  "\"I'm not saying that for affirmation. I'm saying it because I want you to believe in this. It's not a resource that's been cobbled together on a whim in a rush before Christmas. I believe in this resource. Your teachers do too.\"\n\n" +
  "(pause)\n\n\"Please trust us. Revise.\"");
kicker(s, "THE PAST MONTH", GOLD, 1.2);
T(s, "Not cobbled together on a whim before Christmas.", { x: 0.7, y: 4.1, w: 11.9, h: 0.6, fontSize: 28, color: PEACH });
T(s, "I believe in this. Your teachers do too.", { x: 0.7, y: 4.85, w: 11.9, h: 0.7, fontSize: 32, bold: true, color: "FFFFFF" });
T(s, "Please trust us. Revise.", { x: 0.7, y: 5.8, w: 11.9, h: 0.9, fontSize: 44, bold: true, color: GOLD });

// 13 ---------- our side / your side
s = slide("LIGHT", "We've done our bit. Now yours.",
  "SAY: \"So here's the deal. We've solved the two big problems: what to revise, and how to revise. That's our side.\"\n\n" +
  "\"Your side: revise what you revise well. Don't be happy with nine out of ten on a diagnostic test. Don't be happy with thirty out of forty on an exam-style check. Be thorough. Especially on your Top 10 and Top 20. Those are the topics that come up every time, so they need to be perfect, not nearly.\"");
box(s, 0.7, 1.75, 5.0, 5.0, INK, "Our side");
T(s, "OUR SIDE", { x: 1.1, y: 2.05, w: 4, h: 0.4, fontSize: 16, bold: true, color: GOLD, charSpacing: 3 });
T(s, "What to revise.", { x: 1.1, y: 2.75, w: 4.3, h: 0.7, fontSize: 32, bold: true, color: "FFFFFF" });
T(s, "How to revise.", { x: 1.1, y: 3.5, w: 4.3, h: 0.7, fontSize: 32, bold: true, color: "FFFFFF" });
T(s, "✓ Solved.", { x: 1.1, y: 5.3, w: 4.3, h: 0.8, fontSize: 36, bold: true, color: GOLD });
box(s, 6.0, 1.75, 6.6, 5.0, SAND, "Your side");
T(s, "YOUR SIDE", { x: 6.4, y: 2.05, w: 4, h: 0.4, fontSize: 16, bold: true, color: RUST, charSpacing: 3 });
T(s, "Revise what you revise well.", { x: 6.4, y: 2.55, w: 5.9, h: 0.8, fontSize: 32, bold: true, color: INK });
[["9/10", "on a diagnostic test?", "Not done yet."], ["30/40", "on an exam-style check?", "Not done yet."], ["Top 10, Top 20", "", "Make them perfect, not nearly."]].forEach(([b, m, e], i) => {
  const y = 3.6 + i * 0.95;
  box(s, 6.4, y, 5.8, 0.8, "FFFFFF", "Your side point " + (i + 1));
  T(s, [{ text: b + " ", options: { bold: true, color: RUST } }, { text: m ? m + " " : "", options: { color: BODY } }, { text: e, options: { bold: true, color: INK } }],
    { x: 6.6, y, w: 5.5, h: 0.8, fontSize: 20, valign: "middle" });
});

// 14 ---------- close
s = slide("HERO", "The odds are on your side.",
  "SAY: \"The odds are on your side.\" (pause) \"Get involved.\"\n\n" +
  "\"You've got this.\"\n\n" +
  "Then: where to find it. Everything's on Google Classroom, including the longer slides that go through every resource in detail.");
kicker(s, "ODDS ON  ·  GCSE MATHS", GOLD, 1.2);
T(s, "Get involved.", { x: 0.7, y: 4.15, w: 11.9, h: 1.2, fontSize: 64, bold: true, color: GOLD });
T(s, "You've got this.", { x: 0.7, y: 5.6, w: 11.9, h: 0.7, fontSize: 30, color: PEACH });

(async () => {
  const f = "/home/claude/assembly/Odds-On-assembly.v3.pptx";
  await pres.writeFile({ fileName: f });
  await applyTheme(f, THEME);
  console.log("ok");
})();
