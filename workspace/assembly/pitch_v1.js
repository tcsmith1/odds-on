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
  "SAY: \"We've looked at every single AQA maths exam since this GCSE started in 2017. Every question. And we found something: the same topics come back, again and again. So we built your revision around them.\"\n\n" +
  "CAVEAT TO HAVE READY: 'Cracked the code' means we know what is most likely, not that we know the paper. Nobody does. That's what the rest of the talk shows.");
kicker(s, "ODDS ON  ·  GCSE MATHS  ·  AQA", GOLD, 1.2);
T(s, "Nine years of exams. The same topics, every time.", { x: 0.7, y: 4.1, w: 11.9, h: 0.7, fontSize: 30, color: PEACH });
T(s, "★★★★★", { x: 0.7, y: 5.4, w: 5, h: 0.8, fontSize: 40, color: GOLD, charSpacing: 4 });

// 2 ---------- the evidence
s = slide("DARK", "We read every AQA paper since 2017.",
  "SAY: \"Ninety papers. Every June and every November, Higher and Foundation. That's two and a half thousand questions and seven thousand two hundred marks. Every question was read, tagged by topic, double-checked against the paper, and counted.\"\n\n" +
  "\"This isn't a teacher's hunch. It's not 'I reckon this will come up.' It's counting.\"\n\n" +
  "DETAIL IF ASKED: 45 Higher + 45 Foundation papers, 15 sittings each (9 June, 6 November, 2017 to 2025). 1,222 Higher questions and 1,275 Foundation questions. A question that tests two topics counts for both.");
[["90", "exam papers"], ["2,497", "questions"], ["7,200", "marks"]].forEach(([big, lab], i) => {
  const x = 0.7 + i * 4.05;
  box(s, x, 1.9, 3.75, 3.3, CARD, "Evidence card " + (i + 1));
  T(s, big, { x: x + 0.35, y: 2.25, w: 3.1, h: 1.6, fontSize: 80, bold: true, color: GOLD });
  T(s, lab, { x: x + 0.35, y: 4.05, w: 3.1, h: 0.6, fontSize: 26, color: "FFFFFF" });
});
T(s, "Every question tagged by topic. Then we counted.", { x: 0.7, y: 5.8, w: 11.9, h: 0.6, fontSize: 26, bold: true, color: PEACH });

// 3 ---------- same topics every time
s = slide("LIGHT", "The same topics come back. Every single time.",
  "SAY: \"Here's what we found. On Higher, the six five-star topics have come up in every sitting since 2017. Fifteen out of fifteen. Not most years. Every year. On Foundation, all ten of the Top 10 have come up in every sitting. Fifteen out of fifteen.\"\n\n" +
  "CAVEAT (say it, then move on): \"Of course, how they ask can change. They can combine topics, or hide one inside another question. But the facts are the facts: the topics turn up.\"\n\n" +
  "DETAIL: Higher five-star topics are probability, combining ratios, index laws, negative and fractional indices, surds, fraction arithmetic. A 'sitting' is all three papers in one series.");
[["HIGHER", "15/15", "sittings had every one of the six ★★★★★ topics", RUST],
 ["FOUNDATION", "15/15", "sittings had every one of the Top 10 topics", NAVY]].forEach(([tier, big, lab, col], i) => {
  const x = 0.7 + i * 6.1;
  box(s, x, 1.85, 5.8, 4.6, SAND, tier + " card");
  T(s, tier, { x: x + 0.45, y: 2.15, w: 5, h: 0.4, fontSize: 16, bold: true, color: col, charSpacing: 3 });
  T(s, big, { x: x + 0.45, y: 2.6, w: 5, h: 1.9, fontSize: 110, bold: true, color: col });
  T(s, lab, { x: x + 0.45, y: 4.65, w: 4.9, h: 1.2, fontSize: 24, color: INK });
});
T(s, "Every June and November, 2017 to 2025.", { x: 0.7, y: 6.7, w: 11.9, h: 0.4, fontSize: 16, italic: true, color: MUTED });

// 4/5 ---------- the odds
function odds(tier, col, tiles, notes) {
  const s = slide("DARK", "Will they be in your mocks?", notes);
  kicker(s, tier + "  ·  BASED ON EVERY SITTING SINCE 2017", col === RUST ? GOLD : "9CC3E8", 0.3);
  tiles.forEach(([big, head, sub], i) => {
    const x = 0.7 + i * 4.05;
    box(s, x, 1.85, 3.75, 4.3, CARD, tier + " odds " + (i + 1));
    T(s, big, { x: x + 0.35, y: 2.15, w: 3.1, h: 1.5, fontSize: 84, bold: true, color: i === 0 ? GOLD : "FFFFFF" });
    T(s, head, { x: x + 0.35, y: 3.85, w: 3.1, h: 0.9, fontSize: 24, bold: true, color: PEACH });
    T(s, sub, { x: x + 0.35, y: 4.8, w: 3.1, h: 1.2, fontSize: 17, color: PALE });
  });
  T(s, "History is the best guide we have, and it points one way.", { x: 0.7, y: 6.5, w: 11.9, h: 0.5, fontSize: 22, bold: true, color: "FFFFFF" });
  return s;
}
odds("HIGHER", RUST, [
  ["100%", "★★★★★ topics", "All six came up in all 15 sittings."],
  ["100%", "Top 10", "At least 9 of the 10 came up in every sitting. Each one: 14 or 15 out of 15."],
  ["87%+", "Every Top 30 topic", "Each one came up in at least 13 of the 15 sittings."]],
  "SAY: \"So, will these topics be in your mocks in January? History says yes. The five-star topics: a hundred per cent. Every sitting since 2017. The Top 10: there have always been at least nine of them in a sitting. Every single topic in the Top 30 has come up at least thirteen times out of fifteen.\"\n\n" +
  "CAVEATS TO MENTION IN YOUR OWN WORDS:\n" +
  "• These are past rates, not promises. 100% so far is still 'so far'.\n" +
  "• A topic might be one part of a bigger question, or worth only a mark or two in a given year.\n" +
  "• The mocks are three papers, like a real sitting, so these rates are the right comparison.\n\n" +
  "DETAIL: Top 10 = worksheets 1 to 10 (11 sheets: percentages and percentage change tie at No. 4). All ten together appeared in 13 of 15 sittings. Top 30: all of them together in 8 of 15 sittings; in a typical sitting every one appears.");
odds("FOUNDATION", NAVY, [
  ["100%", "Top 10", "All ten came up in all 15 sittings."],
  ["93%", "★★★★★ topics", "All seven together in 14 of 15 sittings. Six of them in every one."],
  ["93%+", "Every Top 30 topic", "Each one came up in at least 14 of the 15 sittings."]],
  "SAY: \"Foundation: the Top 10, all ten of them, have come up in every sitting since 2017. A hundred per cent. The seven five-star topics: all seven together in fourteen of fifteen sittings. And every topic in the Top 30 has come up at least fourteen times out of fifteen.\"\n\n" +
  "CAVEATS TO MENTION IN YOUR OWN WORDS:\n" +
  "• These are past rates, not promises.\n" +
  "• A topic might be a small part of a question in a given year.\n\n" +
  "DETAIL: Foundation five-star (Paper 1 list) = written methods, decimals, negative numbers, laws of indices, simplifying ratios, money problems, fraction operations. Fraction operations missed one sitting; the other six were in all 15. Top 30: all 31 sheets together in 10 of 15 sittings, never fewer than 29.");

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

// 9 ---------- kit
s = slide("LIGHT", "Everything you need. Already on Classroom.",
  "SAY: \"All of this is built and waiting for you on Google Classroom. Worksheets for every Top 30 topic, short tests that tell you where to start, exam-style checks, blurt sheets, graduation tests for each medal, and a tracker. There's a full guide on Classroom: sit down with it this week.\"\n\n" +
  "Point them to the detailed 'how to use it' slides, posted on Google Classroom after the assembly.");
const kit = [["Top 30 worksheets", "Good, Great, Killer on every topic"], ["Medal tests", "Tell you where to start"], ["Exam-style checks", "Is a topic really secure?"],
  ["Blurt sheets", "The key facts, from memory"], ["Graduation tests", "Earn your next medal"], ["Key-topic lists", "Paper 1 priorities first"],
  ["Trackers", "Paper or Google Sheets"], ["Big 10 starters", "Every lesson, every topic"], ["Best of the rest", "Cover the less common topics"]];
kit.forEach(([h, d], i) => {
  const c = i % 3, r = Math.floor(i / 3), x = 0.7 + c * 4.05, y = 1.75 + r * 1.65;
  box(s, x, y, 3.75, 1.4, SAND, "Kit " + h);
  T(s, h, { x: x + 0.3, y: y + 0.25, w: 3.2, h: 0.5, fontSize: 22, bold: true, color: INK });
  T(s, d, { x: x + 0.3, y: y + 0.8, w: 3.2, h: 0.45, fontSize: 16, color: MUTED });
});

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
