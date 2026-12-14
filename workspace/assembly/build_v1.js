const pptxgen = require("pptxgenjs");
const { applyTheme } = require("/root/.claude/skills/synced/72267a8e-e5b4-4ca8-b510-92d3c6156447_574d94b6-1dd8-4627-8b2c-52426ca50f9d/pptx/scripts/apply_theme.js");

const THEME = { name: "Odds On", headFontFace: "Calibri", bodyFontFace: "Calibri",
  colors: { dk1: "16181D", lt1: "FFFFFF", dk2: "2B2E35", lt2: "F3F1EB", accent1: "9A3412", accent2: "1B7A3A", accent3: "A6600A",
            accent4: "B3261E", accent5: "4A4E57", accent6: "E4E2DA", hlink: "2F5FB5", folHlink: "6A2C91" } };
const INK = "16181D", BODY = "2B2E35", MUTED = "4A4E57", RUST = "9A3412", SAND = "F3F1EB", LINE = "D5D2C6";
const GOOD = "1B7A3A", GREAT = "A6600A", KILL = "B3261E";
const MED = { Bronze: "A0612E", Silver: "6B7380", Gold: "A77B06", Platinum: "3E7C86", Diamond: "2F5FB5", Elite: "6A2C91" };
const IMG = "/home/claude/assembly/img/";
const A4 = 1286 / 910; // page image h/w

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Odds On: how to use your GCSE Maths revision resources";
pres.author = "Mr Smith";

pres.defineSlideMaster({ title: "DARK", background: { color: INK },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.7, y: 1.5, w: 11.9, h: 1.6, fontSize: 60, bold: true, color: "FFFFFF", valign: "bottom", align: "left", margin: 0 }, text: "" } }] });
pres.defineSlideMaster({ title: "CONTENT", background: { color: "FFFFFF" },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.35, w: 12.1, h: 0.85, fontSize: 36, bold: true, color: INK, valign: "middle", align: "left", margin: 0 }, text: "" } }],
  slideNumber: { x: 12.3, y: 7.0, w: 0.6, h: 0.3, fontSize: 10, color: MUTED, align: "right" } });

const T = (s, text, o) => s.addText(text, Object.assign({ margin: 0, isTextBox: true, fontSize: 16, color: BODY, valign: "top" }, o));
function page(s, file, x, y, h, name) {
  const w = h / A4;
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: "FFFFFF" }, line: { color: LINE, width: 0.75 }, shadow: { type: "outer", color: "000000", opacity: 0.18, blur: 8, offset: 3, angle: 90 } });
  s.addImage({ path: IMG + file, x, y, w, h, altText: name });
  return w;
}
// bullet list: items = [ [bold lead, rest], ... ]
function points(s, items, x, y, w, h, fs = 18) {
  const arr = [];
  items.forEach((it, i) => {
    const last = i === items.length - 1;
    if (Array.isArray(it)) {
      arr.push({ text: it[0], options: { bold: true, color: INK, bullet: { indent: 18 }, breakLine: false } });
      arr.push({ text: it[1], options: { color: BODY, breakLine: !last } });
    } else arr.push({ text: it, options: { color: BODY, bullet: { indent: 18 }, breakLine: !last } });
  });
  s.addText(arr, { x, y, w, h, fontSize: fs, margin: 0, isTextBox: true, valign: "top", paraSpaceAfter: 10 });
}
function pill(s, text, x, y, w, h, fill, fs = 14, color = "FFFFFF") {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: fill }, line: { color: fill }, rectRadius: Math.min(h / 2, 0.2) });
  T(s, text, { x, y, w, h, fontSize: fs, bold: true, color, align: "center", valign: "middle" });
}
function content(title, notes) {
  const s = pres.addSlide({ masterName: "CONTENT" });
  s.addText(title, { placeholder: "title" });
  if (notes) s.addNotes(notes);
  return s;
}
function stars(s, n, x, y, fs, col = RUST) { T(s, "★".repeat(n), { x, y, w: 6, h: fs / 50, fontSize: fs, color: col, charSpacing: 2 }); }

// 1 ---------- title
let s = pres.addSlide({ masterName: "DARK" });
s.addText("Odds On", { placeholder: "title" });
T(s, "Revise what is most likely to come up", { x: 0.7, y: 3.2, w: 11.9, h: 0.7, fontSize: 30, color: "F1C9B5" });
T(s, "AQA GCSE Maths · Higher and Foundation · how to use your revision resources", { x: 0.7, y: 4.0, w: 11.9, h: 0.5, fontSize: 20, color: "D5D2C6" });
stars(s, 5, 0.7, 5.3, 40, "E0A27E");
s.addNotes("Today: what the Odds On resources are, where the data comes from, and exactly how to use them. Everything is on Google Classroom already.");

// 2 ---------- big idea
s = content("The big idea: some topics come up almost every time",
  "We looked at every past paper since the current GCSE began. Some skills turn up on nearly every paper. Probability was on all 45 Higher papers. If a topic comes up that often, it should be near the top of your revision. That is what Odds On does: it puts the most likely topics first.");
[["90", "past papers", "45 Higher and 45 Foundation"], ["15", "exam sittings", "every June and November, 2017 to 2025"], ["45/45", "had probability", "Higher papers: the most common skill of all"]].forEach(([big, lab, sub], i) => {
  const x = 0.6 + i * 4.15;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.55, w: 3.85, h: 2.55, fill: { color: SAND }, line: { color: SAND }, rectRadius: 0.12 });
  T(s, big, { x: x + 0.3, y: 1.75, w: 3.3, h: 1.1, fontSize: 60, bold: true, color: RUST });
  T(s, lab, { x: x + 0.3, y: 2.9, w: 3.3, h: 0.45, fontSize: 20, bold: true, color: INK });
  T(s, sub, { x: x + 0.3, y: 3.4, w: 3.3, h: 0.5, fontSize: 15, color: MUTED });
});
points(s, [["Revise in order of likelihood. ", "The topics that come up most are first, so every hour of revision counts for more."],
  ["A guide, not a guarantee. ", "Any topic on the specification can still come up. Odds On puts the odds on your side."]], 0.6, 4.55, 12.1, 2.2, 20);

// 3 ---------- data
s = content("Where the data comes from",
  "No guesswork and no one's opinion: every question on every paper was read and tagged with the skills it tests. Then we counted. A question that tests two skills counts for both. Only real AQA papers were used.");
const steps = [["Collect", "Every AQA Higher and Foundation paper: June and November, 2017 to 2025. That's 15 sittings of 3 papers each."],
  ["Tag", "Every question was read separately at least twice and tagged by the skills it tests. Any disagreements were checked against the paper itself."],
  ["Count", "For each skill: how many of the papers it appeared on, and on which paper (Paper 1, 2 or 3)."],
  ["Rank", "Skills and worksheets are put in order, with the most often tested first. That order is your revision order."]];
steps.forEach(([h, d], i) => {
  const x = 0.6 + i * 3.1;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.6, w: 2.85, h: 4.3, fill: { color: i === 3 ? "FDEDE7" : SAND }, line: { color: i === 3 ? "FDEDE7" : SAND }, rectRadius: 0.12 });
  s.addShape(pres.shapes.OVAL, { x: x + 0.25, y: 1.85, w: 0.65, h: 0.65, fill: { color: i === 3 ? RUST : INK }, line: { color: i === 3 ? RUST : INK } });
  T(s, String(i + 1), { x: x + 0.25, y: 1.85, w: 0.65, h: 0.65, fontSize: 24, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
  T(s, h, { x: x + 0.25, y: 2.75, w: 2.4, h: 0.55, fontSize: 26, bold: true, color: i === 3 ? RUST : INK });
  T(s, d, { x: x + 0.25, y: 3.4, w: 2.4, h: 2.4, fontSize: 16 });
  if (i < 3) T(s, "→", { x: x + 2.83, y: 3.4, w: 0.3, h: 0.5, fontSize: 22, bold: true, color: MUTED, align: "center" });
});
T(s, "A question that tests two skills counts for both. Only real AQA exam papers were used.", { x: 0.6, y: 6.2, w: 12.1, h: 0.4, fontSize: 16, italic: true, color: MUTED });

// 4 ---------- ranking chart
s = content("How the Top 30 were ranked",
  "Each worksheet is ranked by its lead skill: the skill on it that appeared on the most papers. Ties are broken by how many sittings it appeared in. The charts show the top 8 in each tier. Worksheet 1 is always the safest bet. Part 2 is the next set of topics that still come up a lot.");
const chartOpt = (title, col) => ({ barDir: "bar", showTitle: true, title, titleFontSize: 16, titleColor: INK, titleFontFace: "+mn-lt",
  chartColors: [col], catAxisOrientation: "maxMin", catAxisLabelFontSize: 12, catAxisLabelColor: BODY, catAxisLabelFontFace: "+mn-lt",
  valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" }, valAxisMaxVal: 45, valAxisMinVal: 0,
  showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 12, dataLabelColor: INK, dataLabelFontFace: "+mn-lt", dataLabelFormatCode: '0"/45"',
  showLegend: false, barGapWidthPct: 45 });
s.addChart(pres.charts.BAR, [{ name: "Papers", labels: ["1 Probability", "2 Combining ratios", "3 y = mx + c", "4 Percentages", "5 Expanding brackets", "6 Units", "7 Linear equations", "8 Angle facts"], values: [45, 37, 36, 36, 32, 30, 30, 30] }],
  Object.assign({ x: 0.5, y: 1.4, w: 6.1, h: 4.2, objectName: "Higher top 8 chart" }, chartOpt("Higher: papers each lead skill was on (out of 45)", "9A3412")));
s.addChart(pres.charts.BAR, [{ name: "Papers", labels: ["1 Money & best buys", "2 Decimals", "3 Written methods", "4 Algebraic notation", "5 Squares, cubes, roots", "6 Solving equations", "7 Probability", "8 Time & timetables"], values: [42, 41, 39, 37, 36, 36, 34, 34] }],
  Object.assign({ x: 6.8, y: 1.4, w: 6.1, h: 4.2, objectName: "Foundation top 8 chart" }, chartOpt("Foundation: papers each lead skill was on (out of 45)", "1E4E7C")));
points(s, [["Lead skill: ", "each worksheet is ranked by the skill on it that came up on the most papers."],
  ["Part 2: ", "the other key topics that still come up regularly. Do these once the Top 30 are going well."]], 0.6, 5.85, 12.1, 1.2, 17);

// 5 ---------- pack overview
s = content("What's in your Odds On pack",
  "Here is everything in the pack. You don't need to use it all at once: the next slides show how the pieces fit together.");
const cards = [["Top 30 worksheets", "Plus Part 2 and the answers. Every sheet has Good, Great and Killer questions.", RUST],
  ["Where do I start?", "Lists of topics for your target grade, in the order to revise them.", INK],
  ["Diagnostic medal tests", "Short tests that tell you where to start on each worksheet.", MED.Gold],
  ["Revision tracker", "A paper copy, plus an electronic version for Google Sheets.", GOOD],
  ["Key-topic lists", "Every skill ranked, plus one list for Paper 1 and one for the calculator papers.", "1E4E7C"],
  ["Best of the rest", "Extra topics for when you want even more.", MED.Elite]];
cards.forEach(([h, d, col], i) => {
  const x = 0.6 + (i % 3) * 4.15, y = 1.55 + Math.floor(i / 3) * 2.75;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.85, h: 2.45, fill: { color: SAND }, line: { color: SAND }, rectRadius: 0.12 });
  s.addShape(pres.shapes.OVAL, { x: x + 0.3, y: y + 0.3, w: 0.55, h: 0.55, fill: { color: col }, line: { color: col } });
  T(s, String(i + 1), { x: x + 0.3, y: y + 0.3, w: 0.55, h: 0.55, fontSize: 20, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
  T(s, h, { x: x + 1.0, y: y + 0.3, w: 2.7, h: 0.55, fontSize: 21, bold: true, color: INK, valign: "middle" });
  T(s, d, { x: x + 0.3, y: y + 1.05, w: 3.3, h: 1.3, fontSize: 16 });
});

// 6 ---------- worksheet
s = content("Inside a worksheet",
  "Every worksheet climbs from Good to Great to Killer. Start at the Killer questions: if you can do them, you can do the topic, so mark it green and move on. Stuck? Drop down to Great, then Good. The Sparx codes are there if you want more practice on a skill. Answers are on separate pages.");
let w = page(s, "ws-03.png", 8.35, 1.3, 5.75, "Worksheet 1, Probability essentials");
points(s, [["Good, Great, Killer: ", "every sheet starts with the core skill, then a step up, then exam-style stretch questions."],
  ["Start at Killer. ", "If you can do them, the topic is done. Stuck? Drop down to Great, then Good."],
  ["Sparx codes ", "are on every sheet, so you can get extra practice on that skill."],
  ["Grade badges ", "mark the harder questions. If one is above your target grade, you can skip it for now."],
  ["PAPER 1 ★★★★★ ", "marks the topics most likely to come up on the non-calculator paper. Do these first."]], 0.6, 1.5, 7.3, 5.4, 18);

// 7 ---------- where do I start
s = content("Where do I start? Revising for your target grade",
  "Near the front of the pack is a page that lists topics by grade. Find your target grade and work down that list from the top: the topics are in order of how often they come up. You don't need everything. Each grade's list carried more marks than that grade needed in every past sitting, even the least lucky one.");
page(s, "guide-02.png", 8.35, 1.3, 5.75, "The Where do I start? page");
points(s, [["Find your target grade ", "and work down its list from the top. The most common topics come first."],
  ["You don't need everything. ", "In every past sitting, the topics on each grade's list were worth more marks than that grade needed."],
  ["Brackets such as (Good and Great) ", "show the parts of a worksheet you need for that grade. The rest comes later."],
  ["★★★★★ Paper 1 priority sheets ", "come first, before anything else."]], 0.6, 1.5, 7.3, 5.4, 19);

// 8 ---------- medal ladder
s = content("Diagnostic tests: the medal ladder",
  "The diagnostic tests are a ladder of medals. Higher starts at Gold 1, Foundation starts at Bronze 1. Each test covers a chunk of the worksheets, so you don't do one giant test. Work up the ladder: when you have the worksheets from one medal under control, move to the next.");
function ladder(x, label, rungs) {
  T(s, label, { x, y: 1.45, w: 5.9, h: 0.5, fontSize: 24, bold: true, color: INK });
  rungs.forEach(([m, sub, g], i) => {
    const y = 2.1 + i * 1.12, col = MED[m.split(" ")[0]];
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 5.9, h: 0.92, fill: { color: SAND }, line: { color: SAND }, rectRadius: 0.1 });
    pill(s, m, x + 0.2, y + 0.18, 2.1, 0.56, col, 17);
    T(s, sub, { x: x + 2.55, y: y + 0.1, w: 2.3, h: 0.72, fontSize: 15, valign: "middle" });
    T(s, g, { x: x + 4.8, y: y + 0.1, w: 0.95, h: 0.72, fontSize: 15, bold: true, color: col, align: "right", valign: "middle" });
  });
}
ladder(0.6, "Higher", [["Gold 1–4", "the core: sheets 1 to 54", "grade 5"], ["Platinum", "new topics and harder parts", "grade 6"], ["Diamond 1–2", "circle theorems, surds and more", "grade 7"], ["Elite", "the hardest parts", "grade 8–9"]]);
ladder(6.85, "Foundation", [["Bronze 1–3", "the core: sheets 1 to 48", "grade 3"], ["Silver 1–2", "the next step up", "grade 4"], ["Gold", "the top end of Foundation", "grade 5"]]);
T(s, "Every test is out of 80 marks. Start at the bottom of your ladder and climb.", { x: 6.85, y: 5.6, w: 5.9, h: 0.9, fontSize: 17, italic: true, color: MUTED });

// 9 ---------- how a test works
s = content("How a medal test works",
  "Do the test like a mini exam. Every question shows its topic number, so after marking you know exactly which worksheet it links to. On the back page, circle where to start on each worksheet. Full marks: skip that worksheet for now. Lost marks at Killer: start at Killer, and so on. Lost Good marks? That's fine: everyone starts somewhere. The test only checks a few questions per topic, so it's a quick guide, not a verdict.");
page(s, "test-1.png", 7.15, 1.3, 5.3, "Gold 1 test, first page");
page(s, "testback-8.png", 9.35, 1.75, 5.3, "Gold 1 results tracker, back page");
points(s, [["Do it like a mini exam. ", "80 marks. Every question shows its topic (worksheet) number."],
  ["Mark it ", "using the mark scheme."],
  ["Fill in the back page. ", "For each worksheet, circle where to start: Skip, Killer, Great or Good."],
  ["Full marks? ", "Skip that worksheet for now. Lost some? Start at the first level where you dropped marks."],
  ["Grey boxes ", "belong to a later medal. Stop before them for now."]], 0.6, 1.5, 6.3, 5.4, 18);

// 10 ---------- the loop
s = content("Your revision loop",
  "This is the routine. Test, then work on the worksheets the test points you to, starting at the right level. Colour your tracker. Go back to the questions you got wrong a few days later, because that is when it sticks. Then take the next medal test.");
const loop = [["Take a medal test", INK], ["Start each worksheet at the level it tells you", RUST], ["Colour your tracker: red, amber, green", GOOD], ["Redo wrong questions a few days later", GREAT], ["Climb to the next medal", MED.Diamond]];
const cx = 6.67, cy = 4.15, R = 2.15;
loop.forEach(([t, col], i) => {
  const a = -Math.PI / 2 + i * 2 * Math.PI / loop.length, bx = cx + R * Math.cos(a) * 1.45 - 1.6, by = cy + R * Math.sin(a) - 0.5;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: bx, y: by, w: 3.2, h: 1.0, fill: { color: col }, line: { color: col }, rectRadius: 0.14 });
  T(s, `${i + 1}  ${t}`, { x: bx + 0.15, y: by, w: 2.9, h: 1.0, fontSize: 16, bold: true, color: "FFFFFF", valign: "middle", align: "center" });
});
s.addShape(pres.shapes.OVAL, { x: cx - 1.05, y: cy - 1.05, w: 2.1, h: 2.1, fill: { color: SAND }, line: { color: LINE, width: 1 } });
T(s, "↻\nrepeat", { x: cx - 1.05, y: cy - 0.75, w: 2.1, h: 1.5, fontSize: 22, bold: true, color: MUTED, align: "center", valign: "middle" });

// 11 ---------- tracker
s = content("Tracking your progress",
  "The tracker is how you, and I, can see progress. On paper: colour each level green, amber or red, and write down the questions to go back to. The electronic version works in Google Sheets: pick red, amber or green from a drop-down, type your medal test marks into the test tabs, and the 'start at' column fills itself in. Choose the medal you're aiming for and anything beyond it greys out. There's also a Starters tab for the starters we do in lessons.");
page(s, "tracker-1.png", 8.35, 1.3, 5.75, "The paper revision tracker");
T(s, "On paper", { x: 0.6, y: 1.45, w: 7.3, h: 0.45, fontSize: 21, bold: true, color: RUST });
points(s, [["Colour each level: ", "green means I can do it all, amber means some, red means not yet."], ["Write down ", "the questions to go back to."]], 0.6, 1.95, 7.3, 1.6, 17);
T(s, "In Google Sheets", { x: 0.6, y: 3.6, w: 7.3, h: 0.45, fontSize: 21, bold: true, color: RUST });
points(s, [["Open it in Google Sheets ", "(or Excel) and save your own copy."],
  ["Type your medal test marks ", "into the test tabs, and the 'start at' column fills itself in."],
  ["Pick red, amber or green ", "from the drop-downs, and set the medal you're aiming for."],
  ["Starters tab: ", "record your ticks from the starters we do in lessons."]], 0.6, 4.1, 7.3, 2.9, 17);

// 12 ---------- revision lists
s = content("Revision lists: which topics for which paper",
  "There are three key-topic lists. Every skill ranked uses all three papers. The Paper 1 list is for the non-calculator paper; the calculator list covers Papers 2 and 3. Strategy: Paper 1 comes first, so focus on the Paper 1 list now. But don't totally neglect the calculator list: work through just its five-star topics. After Paper 1, I'll make a new revision list for the calculator papers, based on the key content that has not been assessed yet.");
page(s, "p1list-1.png", 8.95, 1.3, 4.0, "Paper 1 key topics list");
page(s, "calclist-1.png", 10.15, 2.45, 4.0, "Calculator papers key topics list");
points(s, [["Every skill, ranked: ", "all three papers together."],
  ["Paper 1 (non-calculator) ", "and Papers 2 and 3 (calculator): ★★★★★ means the most likely to come up."],
  ["Each skill ", "shows its Sparx codes and the worksheet number."]], 0.6, 1.45, 8.0, 2.1, 17);
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 3.65, w: 8.05, h: 3.3, fill: { color: "FDEDE7" }, line: { color: RUST, width: 1.5 }, rectRadius: 0.12 });
T(s, "Strategy for the mocks", { x: 0.9, y: 3.85, w: 7.5, h: 0.45, fontSize: 20, bold: true, color: RUST });
s.addText([
  { text: "Paper 1 comes first, ", options: { bold: true, color: INK } }, { text: "so focus on the Paper 1 list now.", options: { breakLine: true } },
  { text: "Don't totally neglect the calculator list. ", options: { bold: true, color: INK } }, { text: "Just work through its ★★★★★ topics for now.", options: { breakLine: true } },
  { text: "After Paper 1, ", options: { bold: true, color: INK } }, { text: "I'll make a new revision list for Papers 2 and 3, based on the key content that hasn't been assessed yet." }],
  { x: 0.9, y: 4.4, w: 7.5, h: 2.4, fontSize: 18, color: BODY, margin: 0, isTextBox: true, valign: "top", paraSpaceAfter: 10 });

// 13 ---------- starters
s = content("Starters in lessons",
  "In lessons we'll do Big 10 starters: 12 questions in 10 minutes, one on each of the most important topics. Each starter has Good, Great and Killer questions, and the Killer questions move around. Record your ticks on the record sheet, or in the Starters tab of the electronic tracker, so you can see each topic improve.");
[["12", "questions in 10 minutes"], ["4 · 4 · 4", "Good, Great and Killer"], ["12", "starters: watch each topic improve"]].forEach(([b, l], i) => {
  const x = 0.6 + i * 4.15;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.6, w: 3.85, h: 2.2, fill: { color: SAND }, line: { color: SAND }, rectRadius: 0.12 });
  T(s, b, { x: x + 0.3, y: 1.8, w: 3.3, h: 1.0, fontSize: 48, bold: true, color: [GOOD, GREAT, KILL][i] });
  T(s, l, { x: x + 0.3, y: 2.85, w: 3.3, h: 0.8, fontSize: 18, bold: true, color: INK });
});
points(s, [["One question per key topic, ", "always in the same place, so your record sheet shows your progress topic by topic."],
  ["A ✗ on a Killer is fine. ", "A ✓ next time is progress."],
  ["Record it ", "on the paper record sheet, or in the Starters tab of your electronic tracker."]], 0.6, 4.25, 12.1, 2.7, 19);

// 14 ---------- plan
s = content("Your plan for this week",
  "Simple plan: open the pack, read the Where do I start? page, do your first medal test, mark it, and start the worksheets it points you to, Paper 1 priority topics first. Keep the tracker up to date.");
const plan = [["Open your pack", "It's on Google Classroom. Download the Higher or Foundation folder."], ["Read Where do I start?", "Find your target grade and its list."],
  ["Take your first medal test", "Higher: Gold 1. Foundation: Bronze 1."], ["Mark it and fill in the back page", "This tells you where to start on each worksheet."],
  ["Work through the worksheets", "★★★★★ Paper 1 topics first. Start at Killer, then drop down if you need to."], ["Track it", "Colour the tracker, then redo wrong questions a few days later."]];
plan.forEach(([h, d], i) => {
  const x = 0.6 + (i % 2) * 6.2, y = 1.5 + Math.floor(i / 2) * 1.8;
  s.addShape(pres.shapes.OVAL, { x, y: y + 0.1, w: 0.75, h: 0.75, fill: { color: i === 4 ? RUST : INK }, line: { color: i === 4 ? RUST : INK } });
  T(s, String(i + 1), { x, y: y + 0.1, w: 0.75, h: 0.75, fontSize: 26, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
  T(s, h, { x: x + 1.0, y, w: 4.9, h: 0.5, fontSize: 21, bold: true, color: INK });
  T(s, d, { x: x + 1.0, y: y + 0.55, w: 4.9, h: 0.95, fontSize: 16 });
});

// 15 ---------- close
s = pres.addSlide({ masterName: "DARK" });
s.addText("Put the odds on your side", { placeholder: "title" });
T(s, "Most likely topics first. Test, then target, then track.", { x: 0.7, y: 3.25, w: 11.9, h: 0.6, fontSize: 26, color: "F1C9B5" });
T(s, "It's a guide, not a guarantee: any topic can still come up. When the Top 30 are going well, Part 2 and Best of the rest are there for you.", { x: 0.7, y: 4.1, w: 11.0, h: 1.0, fontSize: 19, color: "D5D2C6" });
stars(s, 5, 0.7, 5.5, 40, "E0A27E");
s.addNotes("Questions? Everything is on Google Classroom. Start this week: Where do I start? page, then your first medal test.");

(async () => {
  const out = "/home/claude/assembly/Odds-On-assembly.pptx";
  await pres.writeFile({ fileName: out });
  await applyTheme(out, THEME);
  console.log("written");
})();
