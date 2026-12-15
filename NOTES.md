## 2026-12-08 rebuild notes
- Grade map: /home/claude/gmap/grades2.py (section grades + question tags). Sheet artifact a9291639-15d4-4b63-9dec-e31f117102f6.
- Lists: gmap/lists.py; guide pages: gmap/guidepage.py (spliced into hw/project/guide.dc.html, fw/project/guide.dc.html).
- Worksheet badges: gmap/tag.py (idempotent; data-gtag/data-gsec), F.S pills: fsx/fs.py.
- Relative frequency swaps were made IN THE HTML ONLY (gmap/swapq.py): h-relfreq Q16, Q18, Q28 (+answers); f-prob-p2 Q40, Q42 (+answers). Regenerating those sheets from s_*.py would undo them.
- User reminder: for June 2027 version, move recurring decimals to fractions to grade 6.
- h-proportion Q9, Q10 swapped in HTML (worded problems, no ∝)
## 2026-12-09
- HTML-only edits (do NOT regenerate these from s_*.py): h-relfreq + p2 rebuilt by /home/claude/rf/build.py (tables, Great continues on p2, Killer reworded, Q20 coin). Copy fixes vs June 2026: h-ratioshare Q27 (prize Ava/Ben/Cara), h-measures Q36 (rice UK/Canada), same on fw f-ratioshare-p2, f-speed-p2 + answers.
- Star sheets: header kicker nowrap.
- June 2026 coverage analysis: /home/claude/sell/
## 2026-12-11
- Section badges are floors: gmap/tag.py secbadge -> Higher "Grade 6+/7+/8+ section", Foundation "Grade 4+ section" (5 stays). WARNING: tag.py strips the 4 Higher-page question chips on f-averages-p2, f-pctamt-p2, f-pctchange-p2, f-ratioshare-p2 (not in its map) - restore those files after running it.
- Rebuild: hw/render.py / fw/render.py with the worksheets set from sets29.json / fsets.json, then twoup.py (counts from sheet pages, n_front 2), copy to share/files, patch zips, make_index, publish.
- Lesson examples: /home/claude/examples (b1-b8.py data, figs.py, hall.py -> higher.json, deck.js Higher).
## 2026-12-12
- Vector magnitude is NOT on the GCSE spec (G25). Removed from: Higher Gold 4 diagnostic Q9(b) (HTML-patched H-g5-4-p3 + ms1, tg5d.py source updated), Diamond graduation test Q3(b), Diamond 2 blurt. Download page republished (version 1797088792-9221); Higher zips patched.
- Column vectors use cv() (qh.py) with brackets, never fr().

## 2026-12-13
- Foundation Top 30 lesson examples: fb1-fb8.py (asserts), ffigs.py, fhall.py -> foundation.json + foundation_names.json; deck.js Foundation (31 topics, key 31 = Fraction operations labelled 30). deck.js now supports label and variable contents rows (backup deck_v1.js). 250 slides.
- Blurt sheets: figs2.py diagrams, upg_bl.py/upg_hr.py upgrades exec at end of bl_all.py/hrest.py; bbuild.py auto 4-page split with roomy answers (backup bbuild_v1.py).
- Assembly pitch: assembly/pitch.js (21 slides).
- Match mines + mini blurts: /home/claude/mm (sel.py mini-blurt picks, cards.py renders blurt cards, mmfigs.py diagrams, prep.py -> data.json, decks.js builds both). 30 each; H badge = Higher only (MM 11 H, MB 7 H).

## 2026-12-14 exam-style checks for every worksheet
- 48 new checks: Higher Part 2 c31–c58, Foundation f30b (Fraction operations) + f31–f49. Files ucheck/c*.py, f*.py; figures ucheck/nfigs.py (fig/n*.png, nf*.png).
- build.py: META "part" label (Top 30 / Part 2), META "route" for two-part worksheets (F35, F39), auto blank after trailing answer labels. All 108 rebuilt.
- June 2026 copy check (/tmp/cc_checks.py vs sell/*.txt): rewrote c55 Q7 (was word-for-word H1 Q19), c31 Q5/Q7, c42 Q1, c44 Q3, f34 Q3, c46 data (80 -> 120 students).
- Outputs: out/Higher|Foundation-exam-style-checks-ALL.pdf + zips; Odds-On-new-resources.zip rebuilt. Assembly v3 status note updated.

## 2026-12-15 exam question index (student-facing)
- workspace/qindex: every question on all 90 papers (15 series) tagged with the pack resource that revises it. T9 = worksheet No. 9 (Rank), B.O.R H2 = Best of the rest sheet H2, "—" = not in the pack.
- Pipeline: auto.py (draft codes from pos/classify.py and fpos/fclassify.py) -> fix_H.txt / fix_F.txt (hand review of every line; about 500 corrections) -> apply.py H|F -> tags_H.txt / tags_F.txt -> build.py [pdf] -> project/<Tier>-exam-question-index.html, pdf/ (PDF needs google-chrome; gitignored).
- Foundation No. 30 is a tie: tags use T30s (Sequences) and T30f (Fraction operations); both print as T30 with the name.
- Tags are whole questions from the one-line topic in pos/ and fpos/, not checked against the papers themselves. No paper wording is printed.
- 6 Higher and 8 Foundation questions have no perfect match: they get the closest worksheet and a footnote (see below).
- 2026-12-15 (Tom's feedback): no more "Not in the pack". The 14 unmatched questions get the closest worksheet plus a numbered footnote (notes_H.txt / notes_F.txt) with an honest note, shown at the foot of that series page. The key page now explains why T1 (Higher) / T7 (Foundation) is not on every paper: the Ranking's "prob" skill also counts tree diagrams, Venn diagrams, relative frequency and frequency trees (kt/final_fine.py line 23), but the index sends each question to its most specific worksheet.
