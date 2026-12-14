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
pres.title = "Odds On: we've cracked the code";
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

// 1 ---------- hero
let s = slide("HERO", "We've cracked the code.",
  "Open with confidence. Pause after the title.\n\n" +
  "SAY: \"We've analysed every single AQA maths exam since this GCSE started in 2017, using AI. Every question. And we found something: the same topics come back, again and again. So we built your revision around them.\"\n\n" +
  "CAVEAT TO HAVE READY: 'Cracked the code' means we know what is most likely, not that we know the paper. Nobody does. That's what the rest of the talk shows.");
kicker(s, "ODDS ON  ·  GCSE MATHS  ·  AQA", GOLD, 1.2);
T(s, "Nine years of exams. The same topics, every time.", { x: 0.7, y: 4.1, w: 11.9, h: 0.7, fontSize: 30, color: PEACH });
T(s, "★★★★★", { x: 0.7, y: 5.4, w: 5, h: 0.8, fontSize: 40, color: GOLD, charSpacing: 4 });

// 2 ---------- the evidence
s = slide("DARK", "An AI analysed every AQA paper since 2017.",
  "SAY: \"I didn't do this by hand, and I want to be honest with you about that. I used an AI to go through every AQA maths paper since 2017: ninety papers, every June and November series, Higher and Foundation. That's two and a half thousand questions and seven thousand two hundred marks. Every question was tagged by topic and checked against the mark scheme, and then everything was counted.\"\n\n" +
  "\"Why trust it? Because a computer doesn't get tired at question two thousand, doesn't have favourite topics, and doesn't remember the one scary question from 2019 louder than the hundred easy ones. It just counts. Spotting patterns in a pile of data this big is exactly what AI is good at.\"\n\n" +
  "\"This isn't a teacher's hunch. It's not 'I reckon this will come up.' It's counting.\"\n\n" +
  "HONEST CAVEAT IF ASKED: AI can make mistakes too, which is why the tagging was checked against the mark schemes in a second pass, and the big patterns (the topics that come up every series) don't depend on any one tag being right.\n\n" +
  "DETAIL IF ASKED: 45 Higher + 45 Foundation papers, 15 series each (7 June and 8 November, 2017 to 2025; no June exams in 2020 or 2021). 1,222 Higher questions and 1,275 Foundation questions. A question that tests two topics counts for both.");
[["90", "exam papers"], ["2,497", "questions"], ["7,200", "marks"]].forEach(([big, lab], i) => {
  const x = 0.7 + i * 4.05;
  box(s, x, 1.9, 3.75, 3.3, CARD, "Evidence card " + (i + 1));
  T(s, big, { x: x + 0.35, y: 2.25, w: 3.1, h: 1.6, fontSize: 80, bold: true, color: GOLD });
  T(s, lab, { x: x + 0.35, y: 4.05, w: 3.1, h: 0.6, fontSize: 26, color: "FFFFFF" });
});
T(s, "Every question tagged and checked. No hunches. Just counting.", { x: 0.7, y: 5.8, w: 11.9, h: 0.6, fontSize: 26, bold: true, color: PEACH });

const HALL=[[1, "Probability essentials"], [2, "Combining & changing ratios"], [3, "Straight-line graphs: y = mx + c"], [4, "Percentages of amounts"], [4, "Expressing as a percentage & percentage change"], [6, "Units & conversions"], [7, "Solving linear equations"], [8, "Angle facts with reasons"], [10, "Laws of indices"], [11, "Fraction arithmetic"], [12, "Sharing in a ratio"], [13, "Recognising graph shapes"], [14, "Bounds & error intervals"], [15, "Venn diagrams & set notation"], [16, "Negative, zero & fractional indices"], [17, "Linear inequalities"], [18, "Pythagoras' theorem"], [19, "Circle theorems"], [20, "Functions"], [26, "Compound interest, growth & decay"], [29, "Surds"]];
const FALL=[[1, "Money & best buys"], [2, "Calculating with decimals"], [3, "Written methods"], [4, "Algebraic notation & simplifying"], [5, "Squares, cubes & roots"], [6, "Solving equations"], [7, "Probability"], [8, "Time & timetables"], [9, "Substitution"], [10, "Metric units"], [11, "Percentages of amounts"], [12, "Fractions of amounts"], [13, "Writing & simplifying ratios"], [14, "Negative numbers"], [15, "Place value & ordering"], [16, "Forming expressions & equations"], [17, "Area"], [18, "Angles"], [19, "Fractions, decimals & percentages"], [20, "Rounding, estimating & error intervals"], [21, "Proportion, recipes & exchange rates"], [25, "Equivalent & simplifying fractions"], [26, "Perimeter"], [28, "Percentage change"], [29, "Index laws"]];
const STRIP={"H": {"Probability essentials": "111111111111111", "Combining & changing ratios": "1111111111111oo", "Straight-line graphs: y = mx + c": "11oo11111111o1o", "Percentages of amounts": "1o1111oo11o111o", "Expressing as a percentage & percentage change": "1o1111oo11o111o", "Expanding brackets": ".o1ooo1111111o1", "Units & conversions": "1o1oooo1oooooo1", "Solving linear equations": "1o11111o1o1o111", "Angle facts with reasons": "o1o11o1oo1111o1", "Area & perimeter": "o11ooo111o111.1", "Laws of indices": "111111111111o11", "Fraction arithmetic": "1o1111111111111", "Sharing in a ratio": "o11o111oo111o11", "Recognising graph shapes": "o1o1ooo11111o11", "Bounds & error intervals": "oooooooooo1o11o", "Venn diagrams & set notation": "oo11o11o1111111", "Negative, zero & fractional indices": "1111111o1111o11", "Linear inequalities": "111oooo11111111", "Pythagoras' theorem": "oooo1oooooooooo", "Circle theorems": "11o11o1oo1o11o1", "Functions": "ooooooo1oo11o1o", "Trigonometry: SOH CAH TOA": "oo1o1o11o.o1ooo", "Volume & surface area": ".o1111oooo1oo1o", "Direct & inverse proportion": "o11oo11o.oooooo", "Algebraic proof": "o1oo1oooo.oo1o1", "Transformations": "1o.oo1o111o11.1", "Compound interest, growth & decay": "1oooooooooooooo", "Speed, density & pressure": "1oooooo1oo.ooo1", "Solving quadratic equations": ".1o1111.oooo1o1", "Factorising quadratics": ".1o1111.oooo1o1", "Surds": "111111111111111", "Standard form": "111o11o11o11o.1", "Sequences": "o11o111ooo.o.1o", "Algebraic fractions": ".oo1.1o11o1oo11", "Estimation": "o11111.1..o1111", "Identities & equivalence": ".o.o1o1111o111o", "Primes, prime factors, HCF & LCM": "1ooo.o11oo1oo.o", "Averages: lists, tables & grouped data": "11.ooooo.1ooooo", "Graph transformations": "o.1o1o111ooo.11", "FDP & recurring decimals": "oo1.1.1111o1.o.", "Simultaneous equations": "11111o11.11o1o1", "Tree diagrams": "1.oo11o11o.ooo1", "Circles, arcs & sectors": "111o111.o.1111o", "Counting outcomes (the product rule)": "o1oooooooo1oo.o", "Parallel & perpendicular lines": "11oo1ooooo..11o", "Completing the square": "o11.11ooo.1oo11", "Histograms": "oooooo1ooooo.oo", "Cumulative frequency & box plots": "111o1.o111oo.oo", "Reverse percentages": ".oo..oooooo1ooo", "Angles in polygons": ".1o11.ooooo1..o", "Rearranging formulae": "ooooooo1oo...o.", "Real-life & motion graphs": "o1o1.ooo1o..o.o", "Vectors": "o.1oo111.1oo1.1", "Similar shapes: length, area & volume": "11o1oo1o1..o.oo", "Properties of shapes": "oooo.1o11.o.11.", "Exact trig values": "1.1111.111111.1", "Congruent triangles": "1..1..oo1o1ooo.", "The sine rule": "o.1..o.1ooo.ooo", "The cosine rule": "oo..oo.o.oo..1o", "Area of a triangle: \u00bdab sin C": "oo.1o....o.o..."}, "F": {"Money & best buys": "111o11111111111", "Calculating with decimals": "1o1111111111111", "Written methods": "1111111111111o1", "Algebraic notation & simplifying": "11111111o111o1o", "Squares, cubes & roots": "1111o1ooo111111", "Solving equations": "11o1111o111o1o1", "Probability": "1111111111ooo11", "Time & timetables": "111o1o11o111o1o", "Substitution": "1o111o1o1o1o1o1", "Metric units": "o11ooo11o1oo1oo", "Percentages of amounts": "111111111oo111o", "Fractions of amounts": "o1111o1oo1111o1", "Writing & simplifying ratios": "1o11111111o1o11", "Negative numbers": "11111o111o11111", "Place value & ordering": "1o1oo111oo1111o", "Forming expressions & equations": "1ooo11111o1ooo1", "Area": "1o1ooo1o111o1o1", "Angles": "o1o111o11o1ooo1", "Fractions, decimals & percentages": "111oo11oo11111o", "Rounding, estimating & error intervals": "11oo11o11ooo1o1", "Proportion, recipes & exchange rates": "1oo1o1o11oo1oo1", "Averages & range": "o11o1o111.11111", "Sharing in a ratio": "11.1o11oo11oo1o", "Factors, multiples & primes": "11o11ooooo1o.11", "Equivalent & simplifying fractions": "1o1oo1111o11111", "Perimeter": "111oo11o1o11ooo", "Coordinates & midpoints": ".11o1o11ooo111o", "Percentage change": "1oo11oooo11oo1o", "Index laws": "111111o11111o1o", "Sequences": "o1oo.11o1ooo1o1", "Fraction operations": "1111.oo11111111", "Scale drawings & maps": "o11o1ooooo.o.1o", "Order of operations": "1111oo1o1111.o1", "Straight-line graphs": "..1oo.11oo.1o1o", "Listing outcomes": "o1o1oooo1.oo11o", "Expanding & factorising": "oo11.oo1o.11oo1", "Algebraic reasoning (show that)": ".1111o.o.1oo11o", "Speed, density & pressure": "1oo1ooo1oo1oo1.", "Real-life graphs": "o1.11oo11oo1oo1", "Charts, tables & pie charts": ".o.1111ooo11o1o", "2D shapes, circles & symmetry": "1oo11o.1o1o1.o.", "Relative frequency": ".o1o1o.oooooooo", "Volume": "oo1.1oooooooo1.", "Standard form": "111o11111o.1o.1", "Rearranging formulae": "ooo.1o1o.oooooo", "Venn diagrams": ".oo1o.1o11o1.oo", "Frequency trees": "1o.1o.ooooooo11", "Trigonometry (SOH CAH TOA)": "o..ooo11o1ooooo", "Function machines": "oo.oo.o.oo.oo1o", "Inequalities": "o11oo.o1.1o.1.."}};

const HP1=["Probability essentials","Surds","Laws of indices","Fraction arithmetic","Combining & changing ratios","Negative, zero & fractional indices","Exact trig values"];
const FP1=["Money & best buys","Calculating with decimals","Written methods","Negative numbers","Algebraic notation & simplifying","Probability","Percentages of amounts","Writing & simplifying ratios","Index laws","Fraction operations"];
const SER = ["J17","N17","J18","N18","J19","N19","N20","N21","J22","N22","J23","N23","J24","N24","J25"];
function strips(s, rows, tier, x0, y0, rowH, nameW, fs) {
  const dx = 0.42, sx = x0 + nameW;
  SER.forEach((lab, i) => T(s, lab, { x: sx + i * dx - 0.1, y: y0 - 0.38, w: 0.62, h: 0.3, fontSize: 11, color: MUTED, align: "center" }));
  rows.forEach(([name, tierKey], r) => {
    const st = STRIP[tierKey || tier][name], y = y0 + r * rowH;
    const p1 = [...st].filter(c => c === "1").length, any = [...st].filter(c => c !== ".").length;
    T(s, name.replace(" essentials", ""), { x: x0, y: y, w: nameW - 0.15, h: rowH * 0.8, fontSize: fs, bold: true, color: INK, valign: "middle" });
    [...st].forEach((c, i) => {
      const cx = sx + i * dx, d = 0.27, cy = y + (rowH * 0.8 - d) / 2;
      if (c === "1") s.addShape(pres.shapes.OVAL, { x: cx, y: cy, w: d, h: d, fill: { color: RUST }, line: { color: RUST }, objectName: `${name} ${SER[i]} P1` });
      else if (c === "o") s.addShape(pres.shapes.OVAL, { x: cx, y: cy, w: d, h: d, fill: { color: "FFFFFF" }, line: { color: RUST, width: 1.5 }, objectName: `${name} ${SER[i]} P2/3` });
      else s.addShape(pres.shapes.OVAL, { x: cx + 0.08, y: cy + 0.08, w: 0.11, h: 0.11, fill: { color: PALE }, line: { color: PALE }, objectName: `${name} ${SER[i]} none` });
    });
    T(s, `${p1}/15`, { x: sx + 15 * dx + 0.05, y: y, w: 0.8, h: rowH * 0.8, fontSize: fs, bold: true, color: RUST, valign: "middle" });
  });
}
function legend(s, y) {
  s.addShape(pres.shapes.OVAL, { x: 0.7, y: y + 0.07, w: 0.22, h: 0.22, fill: { color: RUST }, line: { color: RUST }, objectName: "Legend P1" });
  T(s, "on Paper 1", { x: 1.0, y, w: 1.6, h: 0.36, fontSize: 14, color: INK, valign: "middle" });
  s.addShape(pres.shapes.OVAL, { x: 2.7, y: y + 0.07, w: 0.22, h: 0.22, fill: { color: "FFFFFF" }, line: { color: RUST, width: 1.5 }, objectName: "Legend P23" });
  T(s, "on Paper 2 or 3 instead", { x: 3.0, y, w: 2.6, h: 0.36, fontSize: 14, color: INK, valign: "middle" });
  s.addShape(pres.shapes.OVAL, { x: 5.75, y: y + 0.13, w: 0.11, h: 0.11, fill: { color: PALE }, line: { color: PALE }, objectName: "Legend none" });
  T(s, "not in that series", { x: 5.95, y, w: 2.4, h: 0.36, fontSize: 14, color: INK, valign: "middle" });
  T(s, "J = June, N = November", { x: 8.5, y, w: 4, h: 0.36, fontSize: 14, color: MUTED, valign: "middle", align: "right" });
}

// 3 ---------- every series
s = slide("LIGHT", "Some topics come up every single series.",
  "SAY: \"A 'series' is one exam sitting: all three papers, in June or November. We've got fifteen of them. On Higher, twenty-one topics have come up in every one of those fifteen series. On Foundation, twenty-five. Not most years. Every single time.\"\n\n" +
  "CAVEAT: \"How they ask can change: they combine topics, or hide one inside a bigger question. But the topic turns up.\"\n\n" +
  "DETAIL: 15 series = June 2017, 2018, 2019, 2022, 2023, 2024, 2025 and November 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024 (no June exams in 2020 or 2021). 'Came up' = the topic was the main skill in at least one question part on Paper 1, 2 or 3. The next two slides list them.");
[["HIGHER", "21", "topics came up in all 15 series", RUST], ["FOUNDATION", "25", "topics came up in all 15 series", NAVY]].forEach(([tier, big, lab, col], i) => {
  const x = 0.7 + i * 6.1;
  box(s, x, 1.85, 5.8, 4.45, SAND, tier + " card");
  T(s, tier, { x: x + 0.45, y: 2.15, w: 5, h: 0.4, fontSize: 16, bold: true, color: col, charSpacing: 3 });
  T(s, big, { x: x + 0.45, y: 2.55, w: 5, h: 1.9, fontSize: 120, bold: true, color: col });
  T(s, lab, { x: x + 0.45, y: 4.6, w: 4.9, h: 0.6, fontSize: 26, color: INK });
  T(s, "That's 100% of series since 2017.", { x: x + 0.45, y: 5.35, w: 4.9, h: 0.5, fontSize: 18, color: MUTED });
});
T(s, "A series = all three papers in one June or November sitting. 15 series, 2017 to 2025.", { x: 0.7, y: 6.6, w: 11.9, h: 0.4, fontSize: 16, italic: true, color: MUTED });

function topicGrid(tier, list, col, notes) {
  const s = slide("LIGHT", `${tier}: in every series since 2017`, notes);
  const cols = 3, rows = Math.ceil(list.length / cols), rh = Math.min(0.56, 4.9 / rows);
  list.forEach((t, i) => {
    const c = Math.floor(i / rows), r = i % rows, x = 0.7 + c * 4.05, y = 1.75 + r * rh;
    const [rk, name] = t;
    box(s, x, y, 3.8, rh - 0.08, SAND, `${tier} topic ${rk}`);
    T(s, String(rk), { x: x + 0.12, y: y, w: 0.5, h: rh - 0.08, fontSize: rows > 7 ? 15 : 17, bold: true, color: col, align: "center", valign: "middle" });
    T(s, name.replace(" essentials", ""), { x: x + 0.65, y: y, w: 3.1, h: rh - 0.08, fontSize: rows > 7 ? 14 : 16, bold: true, color: INK, valign: "middle" });
  });
  T(s, "Number = the topic's Top 30 worksheet number. Each came up on at least one paper in all 15 series.", { x: 0.7, y: 6.75, w: 11.9, h: 0.4, fontSize: 16, italic: true, color: col });
  return s;
}
topicGrid("Higher", HALL, RUST,
  "SAY: \"Here they are for Higher. Every one of these has been on at least one of the three papers in every series since 2017. If you sit a full set of papers, history says you'll see all of these.\"\n\n" +
  "These are the Top 30 worksheet names, so students can match them to their pack. Worksheets: ranks 1 to 4 and 6 to 20, plus 26 (compound interest) and 29 (surds), Top 30.\n\n" +
  "CAVEAT: past pattern, not a promise; and a topic can be one part of a larger question.");
topicGrid("Foundation", FALL, NAVY,
  "SAY: \"And for Foundation: twenty-five topics, every series since 2017.\"\n\n" +
  "These are worksheet names from the Foundation Top 30 (ranks 1 to 21, 25, 26, 28 and 29).\n\n" +
  "CAVEAT: past pattern, not a promise; and a topic can be one part of a larger question.");

// Paper 1 strips
s = slide("LIGHT", "Higher Paper 1: the non-calculator regulars",
  "SAY: \"Paper 1 is the non-calculator paper, and it's the first one you sit. Probability and surds have been on Paper 1 in all fifteen series. Laws of indices and fraction arithmetic: fourteen out of fifteen, and the one time they missed Paper 1 they were on Paper 2 or 3 instead. Exact trig values have only ever been on Paper 1: if they come up, it's the non-calculator paper.\"\n\n" +
  "HONEST NOTE: combining ratios was on Paper 1 in 13 series but moved to Paper 2 or 3 in the last two (November 2024 and June 2025). It still came up every series.\n\n" +
  "Each dot is one series, oldest on the left. Solid = on Paper 1. Ring = not on Paper 1, but on Paper 2 or 3. Small grey = not in that series at all.");
strips(s, HP1.map(n => [n]), "H", 0.7, 2.05, 0.6, 4.1, 17);
legend(s, 6.6);
s = slide("LIGHT", "Foundation Paper 1: the non-calculator regulars",
  "SAY: \"Foundation Paper 1. Money, decimals and written methods: fourteen out of fifteen. Negative numbers: thirteen. Six more topics: twelve out of fifteen. And look at the rings: when a topic missed Paper 1, it nearly always turned up on Paper 2 or 3 instead.\"\n\n" +
  "Each dot is one series, oldest on the left. Solid = on Paper 1. Ring = not on Paper 1, but on Paper 2 or 3. Small grey = not in that series at all (fraction operations missed June 2019 entirely).");
strips(s, FP1.map(n => [n]), "F", 0.7, 1.95, 0.46, 4.1, 15);
legend(s, 6.75);

// not on P1
s = slide("LIGHT", "Not on Paper 1? It turns up on Paper 2 or 3.",
  "SAY: \"Some topics are calculator topics. Pythagoras has only been on Paper 1 once, but it's been in every single series, on Paper 2 or 3. Same for compound interest. So when you finish Paper 1 and think 'that topic didn't come up', it's not gone. It's coming.\"\n\n" +
  "This is the logic behind the after-Paper-1 lists: check what Paper 1 had, then prioritise what's left.\n\n" +
  "All six topics here came up in all 15 series.");
T(s, "HIGHER", { x: 0.7, y: 1.55, w: 4, h: 0.35, fontSize: 14, bold: true, color: RUST, charSpacing: 3 });
strips(s, [["Pythagoras' theorem"], ["Compound interest, growth & decay"], ["Bounds & error intervals"]], "H", 0.7, 2.3, 0.55, 4.1, 16);
T(s, "FOUNDATION", { x: 0.7, y: 4.0, w: 4, h: 0.35, fontSize: 14, bold: true, color: NAVY, charSpacing: 3 });
strips(s, [["Metric units"], ["Percentage change"], ["Proportion, recipes & exchange rates"]], "F", 0.7, 4.75, 0.55, 4.1, 16);
legend(s, 6.6);

// formula sheet trig
s = slide("DARK", "Higher: sine rule, cosine rule or area. Every series.",
  "SAY: \"Since June 2022, you get a formula sheet in the exam, and the sine rule, cosine rule and the area formula, half ab sin C, are on it. Since then, at least one of the three has come up in every single series. Seven out of seven. And it's not just recent: before the formula sheet, it was seven out of eight. The only miss in nine years was November 2020.\"\n\n" +
  "\"So the formula is given to you. Your job is knowing which one to use and when.\" (Worksheets 56 to 58, and the Diamond 1 blurt.)\n\n" +
  "DETAIL by series (paper in brackets):\n" +
  "June 2022: sine rule (P3). Nov 2022: sine and cosine rules (P2), area (P3). June 2023: sine and cosine rules (P3). Nov 2023: area (P3). June 2024: sine rule (P3). Nov 2024: sine rule (P3), cosine rule (P1, non-calculator). June 2025: sine rule (P2 and P3), cosine rule (P2).\n" +
  "Before: June 2017 all three (P2); Nov 2017 cosine (P3), area (P2); June 2018 sine (P1); Nov 2018 area (P1); June 2019 cosine (P3), area (P2); Nov 2019 sine and cosine (P3); Nov 2020 none; Nov 2021 sine (P1), cosine (P2).\n" +
  "Formula sheet: Ofqual requires one in GCSE maths exams from summer 2022 for the rest of the current specification.");
kicker(s, "SINCE THE FORMULA SHEET ARRIVED IN JUNE 2022", GOLD, 0.3);
const FS = [["June 2022", "Sine rule"], ["Nov 2022", "Sine, cosine, area"], ["June 2023", "Sine, cosine"], ["Nov 2023", "Area"], ["June 2024", "Sine rule"], ["Nov 2024", "Sine, cosine"], ["June 2025", "Sine, cosine"]];
FS.forEach(([ser, what], i) => {
  const x = 0.7 + i * 1.73;
  box(s, x, 1.9, 1.58, 2.6, CARD, "Series " + ser);
  s.addShape(pres.shapes.OVAL, { x: x + 0.49, y: 2.1, w: 0.6, h: 0.6, fill: { color: GOLD }, line: { color: GOLD }, objectName: "Tick " + ser });
  T(s, "✓", { x: x + 0.49, y: 2.1, w: 0.6, h: 0.6, fontSize: 24, bold: true, color: INK, align: "center", valign: "middle" });
  T(s, ser, { x: x + 0.1, y: 2.9, w: 1.38, h: 0.45, fontSize: 17, bold: true, color: "FFFFFF", align: "center" });
  T(s, what, { x: x + 0.1, y: 3.4, w: 1.38, h: 0.9, fontSize: 14, color: PALE, align: "center" });
});
T(s, "7 out of 7", { x: 0.7, y: 4.85, w: 6, h: 1.0, fontSize: 60, bold: true, color: GOLD });
T(s, "And 7 out of 8 before that. The only miss since 2017: November 2020.", { x: 0.7, y: 5.95, w: 11.9, h: 0.5, fontSize: 22, color: PEACH });

// 6 ---------- marks
s = slide("LIGHT", "That's where the marks are.",
  "SAY: \"And they're not small topics. In a typical sitting, the Top 30 are worth about 135 marks on Higher. Last summer a grade 6 needed 131. On Foundation, the Top 30 are worth about 153 marks. Last summer a grade 4 needed 154. The Top 10 alone are about a third of a Foundation exam.\"\n\n" +
  "CAVEATS (say, briefly):\n" +
  "• Those are the marks available on those topics, not marks you'll automatically get. You still have to get them right.\n" +
  "• 'Typical' = the median sitting. Range: Higher Top 30, 118 to 154 marks; Foundation, 135 to 178.\n" +
  "• Marks counted only where the topic is the main skill in the question, so this is the cautious figure.\n\n" +
  "Boundaries are AQA's June 2026 subject boundaries out of 240. Higher: 4 = 63, 5 = 97, 6 = 131, 7 = 166, 9 = 219. Foundation: 4 = 154, 5 = 187.");
[["HIGHER", RUST, "135", "marks from the Top 30, out of 240", "Grade 6 last summer: 131", "Top 10 alone: about 50 marks"],
 ["FOUNDATION", NAVY, "153", "marks from the Top 30, out of 240", "Grade 4 last summer: 154", "Top 10 alone: about 75 marks, a third of the exam"]].forEach(([tier, col, big, lab, bd, t10], i) => {
  const x = 0.7 + i * 6.1;
  box(s, x, 1.75, 5.8, 4.85, SAND, tier + " marks card");
  T(s, tier, { x: x + 0.45, y: 2.0, w: 5, h: 0.4, fontSize: 16, bold: true, color: col, charSpacing: 3 });
  T(s, big, { x: x + 0.45, y: 2.4, w: 5, h: 1.7, fontSize: 104, bold: true, color: col });
  T(s, lab, { x: x + 0.45, y: 4.1, w: 4.9, h: 0.5, fontSize: 22, color: INK });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 0.45, y: 4.8, w: 4.9, h: 0.65, fill: { color: col }, line: { color: col }, rectRadius: 0.1, objectName: tier + " boundary pill" });
  T(s, bd, { x: x + 0.45, y: 4.8, w: 4.9, h: 0.65, fontSize: 22, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
  T(s, t10, { x: x + 0.45, y: 5.7, w: 4.9, h: 0.6, fontSize: 18, color: MUTED });
});
T(s, "In a typical sitting.", { x: 0.7, y: 6.8, w: 11.9, h: 0.4, fontSize: 16, italic: true, color: MUTED });

// 6b ---------- whole pack
s = slide("LIGHT", "For the hardest workers: finish the whole pack.",
  "SAY: \"The Top 30 gets you a long way. But for those of you who want to go all the way: if you work through every worksheet in the pack, the Top 30 and the other key topics, that's about 209 marks in a typical Higher series. Last summer, a grade 8 needed 192. Even in the worst series since 2017, the pack covered 199 marks. On Foundation, the whole pack covers about 210 marks. A grade 5, the top grade on Foundation, needed 187.\"\n\n" +
  "CAVEATS (say briefly):\n" +
  "• These are the marks available on those topics, not marks you'll automatically get. You still have to get them right under exam conditions.\n" +
  "• The last bit (about 30 marks on Higher, about 25 on Foundation) is the rest of the spec: topics that come up now and then. That's what the Best of the rest blurt sheets are for.\n" +
  "• 'Typical' = the median series. Marks counted only where the topic is the main skill in the question.\n\n" +
  "DETAIL: Higher: Top 30 = 135 marks (range 118 to 154). Whole pack (worksheets 1 to 58) = 209 (199 to 223). Foundation: Top 30 = 153 (135 to 178). Whole pack (worksheets 1 to 49) = 210 (200 to 222).\n" +
  "June 2026 boundaries out of 240. Higher: 7 = 166, 8 = 192, 9 = 219. Foundation: 4 = 154, 5 = 187.");
function packCard(x, tier, col, t30, all, bounds, low, note) {
  box(s, x, 1.7, 5.8, 5.0, SAND, tier + " pack card");
  T(s, tier, { x: x + 0.4, y: 1.95, w: 5, h: 0.4, fontSize: 16, bold: true, color: col, charSpacing: 3 });
  T(s, String(all), { x: x + 0.4, y: 2.3, w: 2.6, h: 1.5, fontSize: 96, bold: true, color: col });
  T(s, "marks from the whole pack, out of 240", { x: x + 2.85, y: 2.75, w: 2.7, h: 0.9, fontSize: 18, color: INK, valign: "middle" });
  // bar
  const bx = x + 0.4, bw = 5.0, by = 4.3, bh = 0.5, sc = bw / 240;
  s.addShape(pres.shapes.RECTANGLE, { x: bx, y: by, w: bw, h: bh, fill: { color: "FFFFFF" }, line: { color: PALE, width: 1 }, objectName: tier + " bar 240" });
  s.addShape(pres.shapes.RECTANGLE, { x: bx, y: by, w: t30 * sc, h: bh, fill: { color: col }, line: { color: col }, objectName: tier + " bar Top 30" });
  s.addShape(pres.shapes.RECTANGLE, { x: bx + t30 * sc, y: by, w: (all - t30) * sc, h: bh, fill: { color: col, transparency: 55 }, line: { color: col, transparency: 55 }, objectName: tier + " bar other key topics" });
  T(s, "Top 30: " + t30, { x: bx + 0.1, y: by, w: t30 * sc - 0.1, h: bh, fontSize: 14, bold: true, color: "FFFFFF", valign: "middle" });
  T(s, "+" + (all - t30), { x: bx + t30 * sc + 0.13, y: by, w: 0.5, h: bh, fontSize: 14, bold: true, color: INK, valign: "middle" });
  bounds.forEach(([g, m], i) => {
    const gx = bx + m * sc;
    s.addShape(pres.shapes.LINE, { x: gx, y: by - 0.15, w: 0, h: bh + 0.3, line: { color: INK, width: 2, dashType: "dash" }, objectName: tier + " boundary " + g });
    T(s, `${g}: ${m}`, { x: gx - 0.8, y: i === 0 ? by - 0.5 : by + bh + 0.17, w: 1.6, h: 0.32, fontSize: 13, bold: true, color: INK, align: "center" });
  });
  T(s, note, { x: x + 0.4, y: 5.45, w: 5.0, h: 0.5, fontSize: 18, bold: true, color: col });
  T(s, `Even the lowest series since 2017: ${low} marks.`, { x: x + 0.4, y: 5.95, w: 5.0, h: 0.45, fontSize: 16, color: MUTED });
}
packCard(0.7, "HIGHER", RUST, 135, 209, [["Grade 8", 192], ["Grade 9", 219]], 199, "Grade 8 last summer: 192");
packCard(6.8, "FOUNDATION", NAVY, 153, 210, [["Grade 4", 154], ["Grade 5", 187]], 200, "Grade 5 last summer: 187");
T(s, "In a typical series. Dashed lines: last summer's grade boundaries.", { x: 0.7, y: 6.85, w: 11.9, h: 0.4, fontSize: 15, italic: true, color: MUTED });

// 7 ---------- rules
s = slide("DARK", "The rules are on our side.",
  "SAY: \"Could they just change it all one year? No. The exam board isn't allowed to. The rules fix how much of each paper is algebra, number, geometry and so on. Every paper is built over eighteen months by a committee, and the first thing they do is look at the last papers. And if a paper ever is harder, the grade boundaries come down for everyone.\"\n\n" +
  "CAVEAT: The weightings are approximate and across the tier, and boards are also meant to avoid being too predictable. So the questions change: contexts, wording, combinations. The core topics don't disappear.\n\n" +
  "DETAIL: AQA 8300 spec weightings, Higher: Number 15%, Algebra 30%, Ratio 20%, Geometry 20%, Probability and statistics 15%. Foundation: Number 25%, Algebra 20%, Ratio 25%, Geometry 15%, Probability and statistics 15%. Ofqual Condition G1: content must come from the specification at a level of demand consistent with previous assessments. AQA: paper writing starts more than 18 months ahead; the chair and chief examiner review how each question in the previous series performed. Ofqual: if a paper is harder, the grade boundaries are lower.");
[["The mix is fixed", "Algebra is about 30% of every Higher exam. Number and ratio are half of Foundation. The big topics can't vanish."],
 ["Built on last year", "Each paper takes 18 months and a committee. It starts by reviewing the previous papers."],
 ["Harder paper? Lower boundaries.", "If a paper is tougher, the grades move down for everyone. You can't be caught out by an unlucky year."]].forEach(([h, d], i) => {
  const x = 0.7 + i * 4.05;
  box(s, x, 1.85, 3.75, 4.5, CARD, "Rule " + (i + 1));
  T(s, String(i + 1), { x: x + 0.35, y: 2.1, w: 1, h: 0.9, fontSize: 56, bold: true, color: GOLD });
  T(s, h, { x: x + 0.35, y: 3.1, w: 3.1, h: 1.0, fontSize: 26, bold: true, color: "FFFFFF" });
  T(s, d, { x: x + 0.35, y: 4.2, w: 3.1, h: 2.0, fontSize: 18, color: PALE });
});

// 8 ---------- the edge
s = slide("HERO", "Everyone sits the same paper.",
  "SAY slowly: \"Every student in the country sits the same paper. Most of them revise everything equally, or whatever they feel like that evening. You won't. You'll revise what's coming, in the order it's most likely to come. That's the advantage.\"\n\n" +
  "No caveat needed here: this is the motivational beat.");
T(s, "Not everyone revises for it.", { x: 0.7, y: 4.3, w: 11.9, h: 1.0, fontSize: 52, bold: true, color: GOLD });
T(s, "Most students revise everything equally. You'll revise what's most likely to come up, first.", { x: 0.7, y: 5.6, w: 11, h: 1.0, fontSize: 24, color: PALE });

// 9 ---------- showcase
const IMG = "/home/claude/assembly/img/", A4 = 1288 / 910;
function fan(s, files, x0, y0, h, step, rots) {
  files.forEach(([f, alt], i) => {
    const w = h / A4, x = x0 + i * step, y = y0 + (i === 1 ? -0.15 : 0.1);
    s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, rotate: rots[i], fill: { color: "FFFFFF" }, line: { color: "D8D5CC", width: 0.75 },
      shadow: { type: "outer", color: "000000", opacity: 0.35, blur: 10, offset: 4, angle: 90 }, objectName: "Page shadow " + (i + 1) });
    s.addImage({ path: IMG + f, x, y, w, h, rotate: rots[i], altText: alt });
  });
}
function showcase(kick, title, lines, files, notes) {
  const s = slide("DARK", title, notes);
  kicker(s, kick, GOLD, 0.3);
  lines.forEach(([h, d], i) => {
    const y = 1.9 + i * 1.6;
    s.addShape(pres.shapes.OVAL, { x: 0.7, y: y + 0.05, w: 0.6, h: 0.6, fill: { color: RUST }, line: { color: RUST }, objectName: kick + " number " + (i + 1) });
    T(s, String(i + 1), { x: 0.7, y: y + 0.05, w: 0.6, h: 0.6, fontSize: 22, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
    T(s, h, { x: 1.55, y: y, w: 4.3, h: 0.5, fontSize: 24, bold: true, color: "FFFFFF" });
    T(s, d, { x: 1.55, y: y + 0.55, w: 4.3, h: 0.95, fontSize: 17, color: PALE });
  });
  fan(s, files, 6.3, 1.75, 4.85, 1.68, [-5, 0, 5]);
  return s;
}
showcase("WHAT'S IN THE PACK · 1 OF 3", "The worksheets",
  [["Every topic, ranked", "Worksheet 1 is the topic that comes up most. Start at the top."],
   ["Good, Great, Killer", "Start at Killer. Can do it? Topic done. Stuck? Drop down a level."],
   ["Your grade, your list", "The 'Where do I start?' page shows which worksheets your target grade needs."]],
  [["contents-01.png", "Pack contents page"], ["ws-03.png", "Worksheet 1, Probability essentials"], ["guide-02.png", "The Where do I start? page"]],
  "SAY: \"This is the heart of it. Every topic has a worksheet, and they're in order: worksheet 1 is the topic that comes up most often. Every worksheet climbs from Good to Great to Killer. Start at the Killer questions: if you can do them, you can do the topic. And there's a page that tells you exactly which worksheets your target grade needs.\"\n\n" +
  "Also in the pack: Sparx codes on every sheet, answers on separate pages, and the Paper 1 and calculator key-topic lists.");
// 9a ---------- Higher Top 30 deep dive
{
  const TOP30 = [[1, "Probability", 15], [2, "Combining & changing ratios", 15], [3, "Straight-line graphs: y = mx + c", 15], [4, "Percentages of amounts", 15], [4, "Expressing as a % & percentage change", 15], [5, "Expanding brackets", 14], [6, "Units & conversions", 15], [7, "Solving linear equations", 15], [8, "Angle facts with reasons", 15], [9, "Area & perimeter", 14], [10, "Laws of indices", 15], [11, "Fraction arithmetic", 15], [12, "Sharing in a ratio", 15], [13, "Recognising graph shapes", 15], [14, "Bounds & error intervals", 15], [15, "Venn diagrams & set notation", 15], [16, "Negative, zero & fractional indices", 15], [17, "Linear inequalities", 15], [18, "Pythagoras' theorem", 15], [19, "Circle theorems", 15], [20, "Functions", 15], [21, "Trigonometry: SOH CAH TOA", 14], [22, "Volume & surface area", 14], [23, "Direct & inverse proportion", 14], [24, "Algebraic proof", 14], [25, "Transformations", 13], [26, "Compound interest, growth & decay", 15], [27, "Speed, density & pressure", 14], [28, "Solving quadratic equations", 13], [28, "Factorising quadratics", 13], [29, "Surds", 15], [30, "Standard form", 14]];
  const s = slide("DARK", "Higher Top 30: train for the biggest topics",
    "SAY: \"This is the big one. Thirty worksheets, ranked by how often they've come up since 2017. Number 1 is the topic that comes up most. Every single one of them has come up in at least 13 of the last 15 series, and 21 of them came up in every one. Together they're worth about 135 marks in a typical series. More than half the exam. A grade 6 last summer was 131.\"\n\n" +
    "\"So instead of revising everything a little, you train hard on the topics that matter most, in the order they matter.\"\n\n" +
    "CAVEATS: 135 is the marks available, not marks you automatically get. Past patterns, not promises: how a topic is asked changes from year to year.\n\n" +
    "DETAIL: 32 worksheets, because two pairs tie (No. 4: both percentages sheets; No. 28: solving and factorising quadratics). Top 30 marks per series ranged from 118 to 154. Gold dot = came up in all 15 series; the number on the right of each topic = series it appeared in, out of 15.");
  kicker(s, "THE HEART OF THE PACK", GOLD, 0.3);
  const half = Math.ceil(TOP30.length / 2), rh = 0.305;
  TOP30.forEach(([rk, name, n], i) => {
    const c = i < half ? 0 : 1, r = i % half, x = 0.7 + c * 4.3, y = 1.65 + r * rh;
    T(s, String(rk), { x, y, w: 0.45, h: rh, fontSize: 13, bold: true, color: GOLD, align: "right", valign: "middle" });
    T(s, name, { x: x + 0.6, y, w: 3.0, h: rh, fontSize: 13, color: "FFFFFF", valign: "middle", fit: "shrink" });
    if (n === 15) s.addShape(pres.shapes.OVAL, { x: x + 3.62, y: y + 0.09, w: 0.13, h: 0.13, fill: { color: GOLD }, line: { color: GOLD }, objectName: "All 15 " + name });
    T(s, n + "/15", { x: x + 3.78, y, w: 0.5, h: rh, fontSize: 10, color: PALE, valign: "middle" });
  });
  const px = 9.45;
  [["135", "marks in a typical series: more than half the exam"], ["13+", "out of 15 series: the least any of them has come up"], ["21", "of them came up in every single series"]].forEach(([big, lab], i) => {
    const y = 1.6 + i * 1.65;
    box(s, px, y, 3.2, 1.45, CARD, "Top 30 stat " + (i + 1));
    T(s, big, { x: px + 0.25, y: y + 0.12, w: 2.9, h: 0.75, fontSize: 44, bold: true, color: i === 0 ? GOLD : "FFFFFF" });
    T(s, lab, { x: px + 0.25, y: y + 0.85, w: 2.8, h: 0.5, fontSize: 13, color: PALE });
  });
  s.addShape(pres.shapes.OVAL, { x: 0.75, y: 6.68, w: 0.13, h: 0.13, fill: { color: GOLD }, line: { color: GOLD }, objectName: "Legend all 15" });
  T(s, "came up in all 15 series since 2017", { x: 0.95, y: 6.6, w: 5, h: 0.3, fontSize: 13, color: PALE, valign: "middle" });
}

// 9b ---------- Foundation Top 30 deep dive
{
  const TOP30 = [[1, "Money & best buys", 15], [2, "Calculating with decimals", 15], [3, "Written methods", 15], [4, "Algebraic notation & simplifying", 15], [5, "Squares, cubes & roots", 15], [6, "Solving equations", 15], [7, "Probability", 15], [8, "Time & timetables", 15], [9, "Substitution", 15], [10, "Metric units", 15], [11, "Percentages of amounts", 15], [12, "Fractions of amounts", 15], [13, "Writing & simplifying ratios", 15], [14, "Negative numbers", 15], [15, "Place value & ordering", 15], [16, "Forming expressions & equations", 15], [17, "Area", 15], [18, "Angles", 15], [19, "Fractions, decimals & percentages", 15], [20, "Rounding, estimating & error intervals", 15], [21, "Proportion, recipes & exchange rates", 15], [22, "Averages & range", 14], [23, "Sharing in a ratio", 14], [24, "Factors, multiples & primes", 14], [25, "Equivalent & simplifying fractions", 15], [26, "Perimeter", 15], [27, "Coordinates & midpoints", 14], [28, "Percentage change", 15], [29, "Index laws", 15], [30, "Sequences", 14], [30, "Fraction operations", 14]];
  const s = slide("DARK", "Foundation Top 30: train for the biggest topics",
    "SAY: \"And Foundation. Thirty-one worksheets, ranked by how often they've come up since 2017. Every single one has come up in at least 14 of the last 15 series, and 25 of them came up in every one. Together they're worth about 153 marks in a typical series: nearly two-thirds of the exam. A grade 4 last summer needed 154. The Top 30 on its own gets you to the door of a grade 4.\"\n\n" +
    "\"Train on these, in order, and you're revising for the exam you'll actually sit.\"\n\n" +
    "CAVEATS: 153 is the marks available, not marks you automatically get. Past patterns, not promises.\n\n" +
    "DETAIL: 31 worksheets because of a tie in the ranking. Top 30 marks per series ranged from 135 to 178. Gold dot = came up in all 15 series; the number beside each topic = series it appeared in, out of 15.");
  kicker(s, "THE HEART OF THE PACK", GOLD, 0.3);
  const half = Math.ceil(TOP30.length / 2), rh = 0.305;
  TOP30.forEach(([rk, name, n], i) => {
    const c = i < half ? 0 : 1, r = i % half, x = 0.7 + c * 4.3, y = 1.65 + r * rh;
    T(s, String(rk), { x, y, w: 0.45, h: rh, fontSize: 13, bold: true, color: GOLD, align: "right", valign: "middle" });
    T(s, name, { x: x + 0.6, y, w: 3.0, h: rh, fontSize: 13, color: "FFFFFF", valign: "middle", fit: "shrink" });
    if (n === 15) s.addShape(pres.shapes.OVAL, { x: x + 3.62, y: y + 0.09, w: 0.13, h: 0.13, fill: { color: GOLD }, line: { color: GOLD }, objectName: "All 15 " + name });
    T(s, n + "/15", { x: x + 3.78, y, w: 0.5, h: rh, fontSize: 10, color: PALE, valign: "middle" });
  });
  const px = 9.45;
  [["153", "marks in a typical series: nearly two-thirds of the exam"], ["14+", "out of 15 series: the least any of them has come up"], ["25", "of them came up in every single series"]].forEach(([big, lab], i) => {
    const y = 1.6 + i * 1.65;
    box(s, px, y, 3.2, 1.45, CARD, "Foundation Top 30 stat " + (i + 1));
    T(s, big, { x: px + 0.25, y: y + 0.12, w: 2.9, h: 0.75, fontSize: 44, bold: true, color: i === 0 ? GOLD : "FFFFFF" });
    T(s, lab, { x: px + 0.25, y: y + 0.85, w: 2.8, h: 0.5, fontSize: 13, color: PALE });
  });
  s.addShape(pres.shapes.OVAL, { x: 0.75, y: 6.68, w: 0.13, h: 0.13, fill: { color: GOLD }, line: { color: GOLD }, objectName: "Legend all 15" });
  T(s, "came up in all 15 series since 2017", { x: 0.95, y: 6.6, w: 5, h: 0.3, fontSize: 13, color: PALE, valign: "middle" });
}

showcase("WHAT'S IN THE PACK · 2 OF 3", "Find your gaps",
  [["Medal tests", "One test tells you where to start on every worksheet it covers."],
   ["Exam-style checks", "10 exam questions on one topic. 36 out of 40? Skip that worksheet."],
   ["Trackers", "On paper or in Google Sheets. Watch the red turn green."]],
  [["test-1.png", "Gold 1 medal test, first page"], ["chk-1.png", "Exam-style check, first page"], ["tracker-1.png", "The paper revision tracker"]],
  "SAY: \"You don't need to do every question on every sheet. The medal tests find your gaps: mark it, and the back page tells you where to start on each worksheet. Think you already know a topic? Prove it with its exam-style check: 36 out of 40 and you can skip that worksheet. And the tracker shows your progress, on paper or in Google Sheets.\"\n\n" +
  "Higher starts at Gold 1. Foundation starts at Bronze 1.");
showcase("WHAT'S IN THE PACK · 3 OF 3", "Lock it in, then prove it",
  [["Blurt sheets", "Key facts and diagrams. Write them from memory, check, repeat."],
   ["Graduation tests", "80 marks, topics not named, just like the real exam. 67+ and you move up a medal."],
   ["Then: past papers", "Pass Elite or Foundation Gold and you're ready for full exam papers."]],
  [["blurt-1.png", "Blurt sheet, prompts"], ["blurt-2.png", "Blurt sheet, answers with diagrams"], ["grad-01.png", "Graduation test, first page"]],
  "SAY: \"Some marks are just about remembering: angle facts, circle theorems, exact trig values. Blurt sheets make them stick: write everything you remember, check it in a different colour, repeat until you can do the whole sheet. When you've finished a medal, the graduation test proves it. Eighty marks, and the topics aren't named, just like the real exam. 67 or more and you move up. Elite uses bands: 62 or more is grade 9 territory.\"\n\n" +
  "Diamond: move on at 60/80. The mark scheme names the worksheet for every question.");

// 9z ---------- everyone starts at the bottom
{
  const MED = { Bronze: "A0612E", Silver: "6B7380", Gold: "A77B06", Platinum: "3E7C86", Diamond: "2F5FB5", Elite: "6A2C91" };
  const s = slide("LIGHT", "Everyone starts at the bottom of the ladder.",
    "SAY: \"Everyone starts at the bottom. Foundation: Bronze 1. Higher: Gold 1. Yes, even if you're aiming for a grade 9. Two reasons.\"\n\n" +
    "\"One: the bottom medals cover the topics that come up most. Worksheet 1, worksheet 2, the Top 30. That's where the marks are, in every series.\"\n\n" +
    "\"Two: they cover those topics at the level that's easiest to learn: the Good and Great parts of the worksheets. Those are the quickest marks you'll ever pick up.\"\n\n" +
    "\"If you already know it, you'll find out fast. The medal test tells you to skip anything you've got, so strong students fly through and move up. Nobody wastes time.\"\n\n" +
    "DETAIL: Higher Gold 1 to 4 cover the core of the Top 30 and other key topics up to about grade 5. Foundation Bronze 1 to 3 cover the core up to about grade 3. Harder parts of the same worksheets (Killer) come in later medals.");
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
  T(s, "Why? Because the bottom medals are", { x: 7.45, y: 1.55, w: 5.2, h: 0.4, fontSize: 18, bold: true, color: INK });
  [["Most likely to come up", "They cover the Top 30: the topics that turn up in almost every series. That's where the marks are."],
   ["Easiest to learn", "They cover those topics at the Good and Great level: the quickest marks you'll ever pick up."]].forEach(([h, d], i) => {
    const y = 2.1 + i * 1.95;
    box(s, 7.45, y, 5.2, 1.75, SAND, "Reason " + (i + 1));
    s.addShape(pres.shapes.OVAL, { x: 7.7, y: y + 0.25, w: 0.6, h: 0.6, fill: { color: RUST }, line: { color: RUST }, objectName: "Reason number " + (i + 1) });
    T(s, String.fromCharCode(97 + i), { x: 7.7, y: y + 0.25, w: 0.6, h: 0.6, fontSize: 22, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
    T(s, h, { x: 8.5, y: y + 0.22, w: 4.0, h: 0.5, fontSize: 22, bold: true, color: INK });
    T(s, d, { x: 8.5, y: y + 0.75, w: 4.0, h: 0.9, fontSize: 15, color: BODY });
  });
  box(s, 7.45, 6.0, 5.2, 0.95, INK, "Already know it");
  T(s, "Already know it? The medal test tells you to skip it, and you move up fast.", { x: 7.7, y: 6.0, w: 4.8, h: 0.95, fontSize: 15, bold: true, color: "FFFFFF", valign: "middle" });
}

// 10 ---------- plan
s = slide("DARK", "Test. Target. Track. Graduate.",
  "SAY: \"The routine is simple. Take a medal test. It tells you which topics to target, and where on each worksheet to start. Track your progress. When you've got that medal sorted, take the graduation test and move up. Higher starts at Gold, Foundation starts at Bronze.\"\n\n" +
  "First step this week: open the pack on Classroom and take your first medal test.");
[["Test", "Take your medal test."], ["Target", "Work on the topics it points to."], ["Track", "Colour your tracker."], ["Graduate", "Pass, and climb to the next medal."]].forEach(([h, d], i) => {
  const x = 0.7 + i * 3.05;
  box(s, x, 1.95, 2.8, 3.6, CARD, "Step " + h);
  s.addShape(pres.shapes.OVAL, { x: x + 0.3, y: 2.25, w: 0.8, h: 0.8, fill: { color: i === 3 ? GOLD : RUST }, line: { color: i === 3 ? GOLD : RUST }, objectName: "Step number " + (i + 1) });
  T(s, String(i + 1), { x: x + 0.3, y: 2.25, w: 0.8, h: 0.8, fontSize: 28, bold: true, color: i === 3 ? INK : "FFFFFF", align: "center", valign: "middle" });
  T(s, h, { x: x + 0.3, y: 3.35, w: 2.3, h: 0.7, fontSize: 32, bold: true, color: "FFFFFF" });
  T(s, d, { x: x + 0.3, y: 4.15, w: 2.3, h: 1.1, fontSize: 19, color: PALE });
});
T(s, "Start this week: Higher at Gold 1, Foundation at Bronze 1.", { x: 0.7, y: 6.1, w: 11.9, h: 0.5, fontSize: 24, bold: true, color: PEACH });

// 11 ---------- close
s = slide("HERO", "The odds are on your side.",
  "SAY: \"The odds are on your side. Now it's up to you to use them.\" Then: questions, and point to Google Classroom for the full guide.");
T(s, "Now use them.", { x: 0.7, y: 4.0, w: 11.9, h: 1.0, fontSize: 52, bold: true, color: GOLD });
T(s, "★★★★★", { x: 0.7, y: 5.4, w: 5, h: 0.8, fontSize: 40, color: GOLD, charSpacing: 4 });

(async () => {
  await pres.writeFile({ fileName: "/home/claude/assembly/Odds-On-assembly-pitch.pptx" });
  await applyTheme("/home/claude/assembly/Odds-On-assembly-pitch.pptx", THEME);
  console.log("ok");
})();
