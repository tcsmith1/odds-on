# Odds On: handover

Handover from the claude.ai thread where the whole project was built (November–December 2026). Owner: Tom Smith (Mr Smith), maths teacher.

## 1. Package layout

| Folder | What it is |
|---|---|
| `CLAUDE.md` | Short rules file that Claude Code loads automatically |
| `HANDOVER.md` | This file |
| `NOTES.md` | Dated build log with hand-patch warnings. **Read the warnings before regenerating anything.** |
| `workspace/` | The full working directory (`/home/claude` in the original session): every generator, data file and intermediate output |
| `tmp_used/` | Files the scripts read from `/tmp/` (pitch stats, copy-check script, worksheet text, etc.) |
| `inputs/` | Tom's uploads: June 2026 papers (Foundation P1–P3, Higher P2), January 2027 Higher mock P1/P3, Sparx topic CSV, the Higher revision list CSV. **Teacher-only: never use them in student material.** |
| `tools/relink.sh` | Puts `workspace/` at `/home/claude` and `tmp_used/` back in `/tmp`, so the hard-coded paths work |

Finished deliverables (the packs, zips and decks) are in the separate `odds-on-deliverables.zip` (the `out/` and `share/` folders).

## 2. The analysis (data foundation)
- **90 papers** (45 Higher, 45 Foundation), 2,497 questions (1,222 H and 1,275 F) and 7,200 marks, all tagged by skill, checked against the mark schemes, and adjudicated.
- `kt/` holds the Higher key-topic coding and adjudication. Final per-series skill sets are in `kt/final2.py` (`FINAL[paper][series]`), with `kt/fine.F` and `kt/tags.SERIES`.
- `fd/` holds the Foundation equivalent. `FINAL` is built by exec'ing `fd/gen_f.py` up to `"STYLE="`.
- `pos/higher_rank.json` and `fpos/frank.json` hold the ranked worksheet lists (fields: sheet, lead, papers, sit, p1, new, rank, part). Parts are "Top 30", "Part 2" and "OUT". `pos/questions.json` and `fpos/fquestions.json` hold question-level data (sit, pos in paper, marks, sheets).
- `gmap/` is the grade map. `grades2.py` gives section grades; `qs.json` holds the worksheet question text; `testplan.json` holds the medal → worksheet sets. Sheet artifact `a9291639-15d4-4b63-9dec-e31f117102f6` is on claude.ai.
- `sell/` holds the June 2026 coverage analysis and `copycheck.py`. The paper text is in `sell/H1.txt` … `F3.txt` (June 2026, so teacher-only).
- `test26/`, `cov/` and `audit/` are scoring and coverage audits.

**Key stats** (used in the assembly):
- Higher Top 30 = 32 sheets (ties at No. 4 and No. 28). Every topic came up in at least 13 of the 15 series, and 21 came up in all 15.
- Foundation Top 30 = 31 sheets (tie at No. 30: Sequences and Fraction operations). Every topic came up in at least 14 of the 15 series, and 25 came up in all 15.
- Median marks per series:

| | Top 30 | Whole pack | Top 10 |
|---|---|---|---|
| Higher | 135 (range 118–154) | 209 (199–223) | about 50 |
| Foundation | 153 (135–178) | 210 (200–222) | about 75 |

- June 2026 grade boundaries:
  - Higher: 9 = 219, 8 = 192, 7 = 166, 6 = 131, 5 = 97, 4 = 63, 3 = 46.
  - Foundation: 5 = 187, 4 = 154, 3 = 115, 2 = 76, 1 = 38.
- Higher Gold 1–4 covers 44 worksheets, worth about 116 marks a series in the easier first two-thirds of each paper (a 5 needs 97). Foundation Bronze 1–3 covers 40 worksheets, worth about 138 marks (a 3 needs 115).
- Paper 1 regulars:
  - Higher: Probability 15/15; Surds 15/15; Laws of indices 14/15; Fraction arithmetic 14/15; Combining ratios 13/15 (missed P1 in Nov 2024 and June 2025); Negative/fractional indices 13/15. Exact trig values have only ever appeared on P1.
  - Foundation: Money, Decimals and Written methods 14/15; Negatives 13/15.
- Since the formula sheet arrived in June 2022, the sine rule, cosine rule or ½ab sin C has come up in 7 of 7 series.

## 3. The resources and their generators

| Resource | Folder | Notes |
|---|---|---|
| Higher worksheets (58) | `hw/` | `assemble.py` → `hw/project/*.html`; `render.py`. Many sheets are **hand-patched HTML**: see NOTES.md |
| Foundation worksheets (49) | `fw/` | `fassemble.py`, `render.py`. Same hand-patch warnings apply |
| Two-up print versions | `twoup.py` | Two A5 pages per A4 landscape sheet |
| Best of the rest | `best/` | `bgen.py` |
| Medal (diagnostic) tests | `tests/` | `buildall.py`, `testgen` |
| Graduation tests (7) | `grad/` | `gbuild.py`, one module per medal |
| Exam-style checks (108) | `ucheck/` | See §4 |
| Blurt sheets (16) | `blurt/` | `bl_all.py`, `hrest.py`, `upg_bl.py`/`upg_hr.py` (Elite-standard upgrades), `figs2.py`, `efigs.py`, `bbuild.py` (auto 4-page split) |
| Starters, Big 10 (teacher-only) | `starters/` | `bank.py`, `bankF.py`; every answer asserted |
| Lesson examples (Top 30) | `examples/` | Higher: `b1–b8.py`, `figs.py`, `hall.py`. Foundation: `fb1–fb8.py`, `ffigs.py`, `fhall.py`. `deck.js` builds both (242 and 250 slides) |
| Match mines and mini-blurts | `mm/` | `sel.py`, `cards.py`, `mmfigs.py`, `prep.py`, `decks.js` |
| Electronic trackers | `etrack/` | `build.py` (openpyxl) |
| After-Paper-1 lists (teacher-only) | `afterp1/` | Uses June 2026 P1 only |
| Assembly decks | `assembly/` | See §5 |
| Download page | `share/` | `make_index.py` → `index.html`; zips. Artifact slug `ca72aaf3-367d-4faf-b31d-f0cd6772875e` (claude.ai), last version 1797088792-9221 |
| Misc | `ws/`, `ws6/`, `trig/`, `jp/`, `poster/`, `rf/`, `fsx/` | Original worksheets (docx), earlier prototypes, the relative-frequency rebuild, F.S pills |

## 4. Exam-style checks (`ucheck/`)
- One check per worksheet: 58 Higher (`prob.py`, `c02`–`c58`) and 50 Foundation (`f01`–`f30`, `f30b`, `f31`–`f49`).
- Each is 10 questions worth 40 marks: Q1–3 Good, Q4–6 Great, Q7–10 Killer. The mark scheme is on the back.
- Scoring 36+ means the student can skip that worksheet for now. Under 36, the results box sends them to the right section.
- **Build:** `python3 build.py c41` writes `pdf/<Tier>-<NN>-<Name>-exam-style-check.pdf`. `check(Q, MS)` asserts the level order and that the marks total 40.
- **Helpers in `qh.py`:** `Q`, `part`, `whole`, `stem`, `T` (table), `img`, `fr` (stacked fraction), `rt` (root), `cv` (column vector), `rec` (recurring-decimal dots), `vec` (arrow over), `bv`, `fm` (function machine).
- **META options:**
  - `"part": "Part 2"` labels the header.
  - `"route"` overrides the results-box route, for two-part sheets (F35, F39).
  - `"calc"` sets calculator allowed or not.
- **Figures:** `ufigs.py` (original 60) and `nfigs.py` (new 48). Running `python3 nfigs.py` regenerates `fig/n*.png` and `fig/nf*.png`.
- **Copy check:** `tmp_used/cc_checks.py` compares every check question with the June 2026 text. On 14 December 2026 this led to rewriting c55 Q7, c31 Q5/Q7, c42 Q1, c44 Q3, f34 Q3 and the c46 data.
- Bundles go in `ucheck/out/`. The student bundle is staged in `/tmp/oddson/Odds On/` and zipped as `Odds-On-new-resources.zip` (blurts, checks and graduation tests per tier).

## 5. Assembly
- **Current deck:** `assembly/pitch3.js` = `p3_head.js` + `p3_body.js`, which builds `Odds-On-assembly.v3.pptx` (16 slides, 15–20 minutes, Tom's script in the speaker notes).
- **Running order:**
  1. We've cracked the code
  2. It started with one of you
  3. Can we do better?
  4. An AI analysed every paper
  5. Everyone else is guessing
  6. The Top 30 (Higher and Foundation side by side)
  7. Every. Single. Series.
  8. Paper 1 regulars
  9. Top 30 = more than half the marks
  10. Test first, then revise (the loop)
  11. Two routes (the shortcut vs the hard-core route)
  12. Everyone starts at Bronze or Gold
  13. Your teachers are in on this
  14. Nearly 100 hours
  15. We've done our bit
  16. The odds are on your side. Get involved. You've got this.
- **Guardrail:** the swagger is about the data and history, never about knowing the mock paper.
- **Earlier decks:** `pitch.js` (v2 sell, 21 slides) and `build.js` (detailed info deck, for Google Classroom).
- **Stats:** `tmp_used/pat.py` → `pat2.json`. Images are in `assembly/img/`.

## 6. Open items / ideas offered but not started
- Add the 48 new exam-style checks to the download page (`share/make_index.py`, then republish the artifact).
- A one-page student "What always comes up" sheet per tier.
- A formula sheet worksheet.
- Swap the Higher "Direct & inverse proportion" mini-blurt for the Foundation proportion card if a crossover version is wanted.
- Remove the duplicate "parallel vectors are multiples" fact (it's in both Diamond 2 and Elite).
- Tom's reminder for the June 2027 version: move recurring decimals to fractions to grade 6.

## 7. Claude.ai artifacts (not reachable from Claude Code)
- Download page: `ca72aaf3-367d-4faf-b31d-f0cd6772875e`
- Grade-map Sheet: `a9291639-15d4-4b63-9dec-e31f117102f6`

## 8. Dependencies outside this package
- **Anthropic pptx skill:** `scripts/apply_theme.js` and `scripts/office/validate.py`, `soffice.py`. The decks `require()` it from `/root/.claude/skills/synced/.../pptx/scripts/`. In Claude Code, install or point to the pptx skill, or drop the `applyTheme` call (colours then fall back to Office defaults).
- **Playwright Chromium:** the PDF builds use `channel="chrome"` in some scripts; install it with `playwright install chromium`.
- **Python packages:** `pip install pypdf playwright matplotlib sympy openpyxl python-pptx pillow`. **Node:** `npm i pptxgenjs`.
