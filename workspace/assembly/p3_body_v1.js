
// ===================== Odds On assembly v3: Tom's voice, Higher + Foundation side by side =====================
const SHORT = {
  "Expressing as a percentage & percentage change": "Percentage change (H)", "Negative, zero & fractional indices": "Negative & fractional indices",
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
let s = slide("HERO", "Odds On",
  "SAY: \"Right. I've got about fifteen minutes, and I want to use them to tell you about something I've been working on for the last month. I think it changes how you revise for your mocks.\"\n\n" +
  "\"Two questions every one of you has asked at some point: what do I revise? And how do I revise? We've answered both.\"");
kicker(s, "GCSE MATHS  ·  YOUR MOCKS", GOLD, 1.2);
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
  "\"So this isn't me saying 'I reckon this'll come up.' It's counting.\"\n\n" +
  "IF ASKED: AI can make mistakes too, so the tagging was checked against the mark schemes in a second pass. The big patterns (topics that come up every series) don't depend on any one tag.\n\n" +
  "DETAIL: 45 Higher + 45 Foundation papers, 15 series (7 June, 8 November, 2017 to 2025; no June exams in 2020 or 2021). 1,222 Higher and 1,275 Foundation questions.");
[["90", "exam papers"], ["2,497", "questions"], ["7,200", "marks"]].forEach(([big, lab], i) => {
  const x = 0.7 + i * 4.05;
  box(s, x, 1.9, 3.75, 3.3, CARD, "Evidence card " + (i + 1));
  T(s, big, { x: x + 0.35, y: 2.25, w: 3.1, h: 1.6, fontSize: 80, bold: true, color: GOLD });
  T(s, lab, { x: x + 0.35, y: 4.05, w: 3.1, h: 0.6, fontSize: 26, color: "FFFFFF" });
});
T(s, "No hunches. No favourite topics. Just counting.", { x: 0.7, y: 5.8, w: 11.9, h: 0.6, fontSize: 28, bold: true, color: PEACH });

// 5 ---------- no more guessing
s = slide("LIGHT", "No more guessing.",
  "SAY: \"Here's why this matters. Every year, students try to guess what's coming up in the mocks.\"\n\n" +
  "\"Some guess wrong. They revise hard, but they revise the wrong things, and they get a mock result that doesn't reflect how hard they've worked or how good they actually are. That's not fair.\"\n\n" +
  "\"Some guess right, and they get a mock result that's higher than where they really are. That feels great in January, but it doesn't help you in June.\"\n\n" +
  "\"This year, nobody has to guess. Everyone puts their time into the right topics, and your mock result shows what you can really do.\"");
kicker(s, "WHAT HAPPENS EVERY YEAR", RUST, 0.3);
[["Guessed wrong", "Revised hard, revised the wrong things. A mock grade that doesn't reflect the work, or the ability.", "Not fair.", SAND, INK, RUST],
 ["Guessed right", "A mock grade that's higher than where you really are. Feels great in January. Doesn't help in June.", "Not useful.", SAND, INK, RUST],
 ["This year", "Nobody guesses. Everyone puts their time into the right topics.", "A mock that shows what you can really do.", INK, "FFFFFF", GOLD]].forEach(([h, d, end, fill, tc, ec], i) => {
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

// 6 ---------- every series, split
s = slide("LIGHT", "Some topics come up every single series.",
  "SAY: \"A 'series' is one exam sitting: all three papers, in June or November. Since 2017 there have been fifteen. On Higher, twenty-one topics have come up in every single one. On Foundation, twenty-five. Not most years. Every time.\"\n\n" +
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
s = slide("LIGHT", "Paper 1 (non-calculator): the regulars",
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
s = slide("LIGHT", "The Top 30 is where the marks are.",
  "SAY: \"And these aren't small topics. In a typical series, the Top 30 are worth about 135 marks on Higher. Last summer a grade 6 needed 131. On Foundation, the Top 30 are worth about 153 marks. A grade 4 needed 154.\"\n\n" +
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

// 9 ---------- the loop
s = slide("LIGHT", "How it works: your revision loop",
  "SAY: \"So that's what to revise. Here's how. Every medal works the same way.\"\n\n" +
  "\"One: blurt sheet. The key facts for your medal. Read it, cover it, write down everything you remember, check it in a different colour. Repeat until you can do the whole sheet.\"\n\n" +
  "\"Two: medal test. It finds your gaps, and the back page tells you where to start on every worksheet. You don't do questions you can already do.\"\n\n" +
  "\"Three: worksheets. Every one goes Good, Great, Killer. Start where the test tells you.\"\n\n" +
  "\"Four: track it. Red, amber, green. Go back to the questions you got wrong a few days later. That's when it sticks.\"\n\n" +
  "\"Five: exam-style checks. Ten real-style questions on one topic, forty marks. Thirty-six or more and that topic's done.\"\n\n" +
  "\"Six: graduation test. Eighty marks, and the topics aren't named, just like the real exam. Pass it, climb a medal, and go round again.\"\n\n" +
  "DETAIL: graduation pass mark 67/80 (60 for Diamond); Elite uses bands, 62+ is grade 9 territory, then full past papers.");
const STEPS = [["blurt-1.png", "Blurt sheet", "Key facts. Write them from memory, check, repeat."],
  ["test-1.png", "Medal test", "Finds your gaps. Tells you where to start."],
  ["ws-03.png", "Worksheets", "Good, Great, Killer. Start where the test says."],
  ["tracker-1.png", "Track it", "Red, amber, green. Redo wrong ones days later."],
  ["chk-1.png", "Exam-style check", "40 marks on one topic. 36+? Done."],
  ["grad-01.png", "Graduation test", "80 marks, no topic names. Pass and climb."]];
const CELL = [[0, 0], [1, 0], [2, 0], [2, 1], [1, 1], [0, 1]];
STEPS.forEach(([img, h, d], i) => {
  const [c, r] = CELL[i], x = 0.6 + c * 4.2, y = 1.6 + r * 2.75, w = 3.85, hh = 2.45;
  box(s, x, y, w, hh, SAND, "Step " + (i + 1));
  s.addShape(pres.shapes.RECTANGLE, { x: x + 0.2, y: y + 0.2, w: 1.45, h: 2.05, fill: { color: "FFFFFF" }, line: { color: "D8D5CC", width: 0.75 }, objectName: "Step page frame " + (i + 1) });
  s.addImage({ path: IMG + img, x: x + 0.2, y: y + 0.2, w: 1.45, h: 2.05, altText: h + " page" });
  s.addShape(pres.shapes.OVAL, { x: x + 1.85, y: y + 0.25, w: 0.5, h: 0.5, fill: { color: RUST }, line: { color: RUST }, objectName: "Step number " + (i + 1) });
  T(s, String(i + 1), { x: x + 1.85, y: y + 0.25, w: 0.5, h: 0.5, fontSize: 18, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
  T(s, h, { x: x + 1.85, y: y + 0.85, w: 1.9, h: 0.6, fontSize: 18, bold: true, color: INK, fit: "shrink" });
  T(s, d, { x: x + 1.85, y: y + 1.45, w: 1.9, h: 0.9, fontSize: 14, color: BODY });
});
// arrows
[[4.47, 2.6, "→"], [8.67, 2.6, "→"], [8.67, 5.35, "←"], [4.47, 5.35, "←"]].forEach(([x, y, a], i) =>
  T(s, a, { x: x - 0.02, y, w: 0.4, h: 0.4, fontSize: 22, bold: true, color: RUST, align: "center", valign: "middle" }));
T(s, "↓", { x: 10.35, y: 4.03, w: 0.4, h: 0.35, fontSize: 20, bold: true, color: RUST, align: "center", valign: "middle" });
T(s, "↑  next medal: go round again", { x: 0.75, y: 4.03, w: 4, h: 0.35, fontSize: 14, bold: true, color: RUST, valign: "middle" });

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
