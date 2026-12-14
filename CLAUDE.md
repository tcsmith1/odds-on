# Odds On: AQA GCSE Maths revision packs (Mr Smith / Tom)

Read `HANDOVER.md` before doing anything substantial. `NOTES.md` is the running build log; append to it after every change.

## What this is
Revision resources for AQA 8300 GCSE Maths, Higher and Foundation, built from all 15 exam series 2017–2025
(June 2017, 2018, 2019, 2022, 2023, 2024, 2025 and November 2017–2024; no June exams in 2020/2021; in the data, J20/J21 mean November 2020/2021).
Topics are ranked by how often they come up. The "Top 30" is the core sell. Brand: **Odds On**, catchphrase "The odds are on your side".

## Golden rules (non-negotiable)
1. **June 2026 papers are the students' January 2027 mocks.** Never reuse June 2026 questions in student material: similar *style* is fine, but the same wording, numbers or context is NOT. Run the copy check (`workspace/sell/copycheck.py`, or `tmp_used/cc_checks.py` for exam checks) before shipping any new questions. Students must never see what's on June 2026 Paper 1.
2. Teacher-only material stays out of student packs: starters, the after-Paper-1 lists (`afterp1/`), anything built from the mock papers (`inputs/`).
3. Quality first. Be honest with Tom about quality and errors. Every answer is computed or asserted in code (the `assert` lines in each generator), never typed from memory.

## House style
- Stacked fractions (`fr()` in `ucheck/qh.py`), never ÷, inside equations and surds (÷ is fine in plain arithmetic).
- Correct AQA notation: no n() set notation; column vectors use `cv()` (with brackets), never `fr()`; vector magnitude is NOT on the spec.
- Generous answer space, diagrams wherever they help.
- An "H" badge marks Higher-only topics in mixed-tier resources. Include plenty of crossover topics.
- Blurt sheets: key knowledge only, nothing that's on the formula sheet, and each fact once per tier.
- Worksheet sections are Good / Great / Killer. Medals: Foundation Bronze → Silver → Gold; Higher Gold → Platinum → Diamond → Elite. Everyone starts at Bronze 1 (F) or Gold 1 (H).
- Tom's voice for student-facing text: direct, confident, motivational ("revise what you revise well", "You've got this", "Get involved").

## Paths
Scripts hard-code `/home/claude/...`. Run `bash tools/relink.sh` once (it symlinks `workspace/` to `/home/claude`), or search-replace the paths.
Some scripts also read files from `/tmp/` (copies are in `tmp_used/`; `tools/relink.sh` restores them).

## Toolchain
Python 3 (pypdf, playwright with Chromium, matplotlib, sympy, openpyxl, python-pptx), Node (pptxgenjs), LibreOffice (for PPTX→PDF checks), poppler (pdftoppm).
Fonts: Space Grotesk (woff2 in `workspace/kt/pdf/node_modules/@fontsource/space-grotesk`), Inter, Carlito.
PowerPoint decks call `apply_theme.js` and `validate.py` from Anthropic's **pptx skill**; see HANDOVER.md §8.

## Workflow habits that worked
Build → render pages to PNG contact sheets → look at them → fix → rebuild. Check for overflow, collisions and missing answer lines.
Keep `_v1` backups before big edits. Never regenerate HTML that was hand-patched (see NOTES.md warnings).

## Not in git
- `inputs/`, the June 2026 paper text in `workspace/sell/` (`H1–3`, `F1–3`, `*c.txt`, `copy_hits.json`) and `workspace/jp/` are teacher-only mock material and are gitignored. Upload them to the session (into the same paths) before running the copy check.
- Built outputs (`*.pdf`, `*.pptx`, `*.zip`) are gitignored: rebuild them with the generators. The finished packs live in `odds-on-deliverables.zip`, kept outside the repo.
- `node_modules/` is gitignored: run `npm ci` in `workspace/kt/pdf` to restore the Space Grotesk font.

## Agent skills

### Issue tracker

Issues are tracked in GitHub Issues on `tcsmith1/odds-on`, using the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Uses the five default triage labels: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `CONTEXT.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.
