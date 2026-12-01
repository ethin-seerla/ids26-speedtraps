# IDS 2026 Assignment Part I: Speed Traps in Aachen

Our group's work on the IDS assignment. **Due 02.12.2026, 23:59 CET.**

## What's here
- `ids26-assignment-p1.pdf`: the task sheet
- `notebook-student.ipynb`: our notebook. Q1-Q5 are done and include outputs.
- `helpers.py`, `data/`: given by the course (don't edit)
- `figures/`: all figures produced by the notebook (SVG + PDF)
- `tools/`: small scripts to edit, run and preview the notebook from the command line
- `report-q5-and-summary.md`: report text waiting to be pasted into the Doc (delete it afterwards)
- `CLAUDE.md`: full hand-over notes. Status, key results, conventions and the to-do list are all in there.
  Claude Code reads this file automatically.

## The report
The report is a Claude Doc: https://claude.ai/artifact/RrzYwwkzszwWNqjuXB9ubd. Ask the owner to share it with you.

## Getting started
```sh
python -m pip install uv
python -m uv sync
python -m uv run --with jupyter jupyter lab
```

## Still to do
1. Share the report Doc with the whole group - it could not be opened from Saketh's account
2. Paste the text of `report-q5-and-summary.md` (executive summary, Question 5, conclusion) into the Doc and
   upload `figures_png/fig-5a-null.png` as Figure 22 and `figures_png/fig-5-extra-lags.png` as Figure 23
3. Add the **third group member's** name and matriculation number to the title page (Ethin Seerla 489919 and
   Saketh Reddy Kokkonda 489115 are already in `report-q5-and-summary.md`), then export the report to PDF and
   submit it together with the notebook
