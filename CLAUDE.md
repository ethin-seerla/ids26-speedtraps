# IDS 2026 Assignment Part I: Speed Traps in Aachen

Group assignment for *Introduction to Data Science* (RWTH Aachen, Chair of Process and Data Science).
The task sheet is `ids26-assignment-p1.pdf`. **Read it before changing anything.** It defines every subpart,
the grading rules and the reporting rules.

**Deadline: 02.12.2026, 23:59 CET.** Deliverables: a PDF report (max. 20 pages, all group members on the title
page) and the completed `notebook-student.ipynb` with outputs kept.

## Status (updated on 01.12.2026)

| Part | Notebook | Report |
|---|---|---|
| Q1 Exploration | done + 2 extras | done (Figs 1-5, Tables 1-3) |
| Q2 Clustering | done + hotspot map extra | done (Figs 6-9, Table 4) |
| Q3 Correlation | done + lucrative-streets extra + street map extra | done (Figs 10-15, Tables 5-6) |
| Q4 Prediction | done + risk-map / ranking extra | done (Figs 16-21, Tables 7-10) |
| Q5 Permutation test (bonus, 5 pts) | done + per-lag extra | drafted, **not yet pasted into the Doc** |
| Executive summary, conclusion | n/a | drafted, **not yet pasted into the Doc** |
| Names + matriculation numbers on title page | n/a | 2 of 3 known, **third member still missing** |

**The report Doc could not be opened from Saketh's account on 01.12.2026** ("not shared with you"). The owner
has to share https://claude.ai/artifact/RrzYwwkzszwWNqjuXB9ubd before the remaining text can be written into it.
Until then the finished text lives in `report-q5-and-summary.md` in the project root: the title page,
executive summary, the whole Question 5 section (5(a), the per-lag extra, 5(b)) and the conclusion, in the
report's conventions, ready to paste. It also names which PNG belongs to Figure 22 and Figure 23.

Group members so far: Ethin Seerla (489919) and Saketh Reddy Kokkonda (489115). It is a **three-person group**,
so the third name and matriculation number still have to be added to the title page.

An independent review of Q1-Q4 was done on 30.11. Its fixes are applied in both the notebook and the report:
everything rounded to 2 decimals in the report, every figure and table referenced in the text, the calibration
paragraph corrected, causal wording softened, and the missing (i)/(ii) labels added. The notebook still prints
4 decimals in some tables, which is fine there. **Keep the report at 2 decimals.**

## The report

The report is written as a **Claude Doc**: https://claude.ai/artifact/RrzYwwkzszwWNqjuXB9ubd
(title "Is Aachen Speed-Trapping for Profit?"). The owner must share it with the teammate before it can be
opened. Read and edit it with the Claude Docs tools. The figures in it are PNGs rendered from `figures/*.pdf`
(`tools/render_png.py`) and uploaded as images.

Report conventions (keep them consistent):
- Headings `## Question N - ...`, then `### N(x) ...` per subpart, in the sheet's order. Each section opens with
  a one- or two-sentence answer.
- Every figure: image, then an italic caption `*Figure N: ...*`. Every table: an italic `*Table N: ...*` caption
  below it. Number everything consecutively and refer to it in the text. Next free numbers: **Figure 22, Table 11**.
- At most two decimal digits in the text. Use units and percentages with a space ("42.12 %").
- Story framing: a friend wants to write to the Aachener Zeitung that "the city places traps to earn money".
  We check that claim honestly. Extras are labelled "Additional analysis".
- Write plainly and concisely. The sheet gives approximate sentence counts per answer. Respect them.

## Key findings so far (use them for the summary and conclusion)

- Q1: 2564 deployments. Only 9.71 % are on weekends. Violations are strongly right-skewed (median 24, mean 35.71).
  Busy roads catch more speeders in absolute numbers, but the *share* of speeders falls from 7.25 % (low traffic)
  to 3.42 % (high traffic).
- Q2: our middle nodes match the fallback file exactly. Elbow and silhouette show no natural k. Our k = 8 regions
  are identical to `streets_to_regions_k8.csv` (adjusted Rand index 1.00). Traps concentrate on a few arterial roads
  (Krefelder Straße 172 deployments; the top 10 streets have 33.50 % of all deployments).
- Q3: Spearman rho(deployments, violations per deployment) = 0.43, CI [0.25, 0.57] (≥3 deployments). It drops to
  0.22 (p = 0.06) for ≥10. With vehicles per deployment rho = 0.46; with the violation rate rho = -0.08, CI
  [-0.27, 0.12]. So traps follow the **traffic, not the speeding**. The 10 most-used streets yield only 41.16 per
  deployment (average 35.71), while the 10 highest-yield streets yield 87.42 but get only 10.88 % of deployments.
  The data cannot separate a money motive from a safety motive.
- Q4: all 9 features match `fallback_regression_k8.csv` exactly. The models beat the baselines on log-loss
  (LR 0.6048 vs. recent frequency 0.6350), but **not on day AUC** (about 0.71 for all). They learn *how many*
  regions get a trap (weekday), not *which*. Odds ratios: weekend 0.44, logit_freq +1 SD 1.43, **a trap 1-3 days
  ago raises the odds slightly (1.18-1.24) at region level**. In the ablation, group C improves log-loss most
  (0.5938) and group B improves day AUC most (0.7179, within noise of about 0.014).
- Q5: **H0 is rejected.** Test statistic = mean shared streets over the 3592 pairs of measured days 1-7 days
  apart. Observed 0.3563 vs. null mean 0.3845 (sd 0.0071); not one of the 5000 stratified permutations
  (47 strata = month x weekend/working day, SEED 0) got that low, so p = 0.0002 = 1/5001 and z = -3.96.
  Effect size observed / null mean = 0.93, i.e. **7.31 % fewer shared streets than chance allows** - significant
  but small. Per lag (the extra): 0.74x at lag 1, 0.87x at 2, 0.84x at 3, then back inside the null range from
  lag 4 on. Speed trick used in the code: `shared = A @ A.T` once, then every permutation is just
  `shared[p[a], p[b]].mean()`.
- Q5(b): at region level the city keeps working an area for a few days (Q4 odds ratios 1.18-1.24 for 1-3 days
  ago), while at street level the *same street* is avoided in exactly those 1-3 days. Compatible: the city moves
  between nearby streets inside one region, which is also why Q4's day AUC never beat the recency baseline.

## Running the notebook

- Use `uv` (installed with pip): `python -m uv sync`, then `python -m uv run --with jupyter jupyter lab`.
  On macOS `uv` is usually a standalone binary, so `python -m uv` fails there - drop the `python -m ` prefix
  in every command below, including the ones inside `tools/run.sh`.
  The environment needs Python 3.13 and pandas 3. `uv` downloads both.
- Windows: if numpy fails with "An Application Control policy has blocked this file", Smart App Control is
  blocking unsigned DLLs. Either turn it off (this cannot be undone without a Windows reset) or use the RWTH
  JupyterHub.
- Headless workflow used so far (Git Bash, from the project root):
  - `sh tools/run.sh cells.py <cell_ids>` writes cells into the notebook (format in `tools/setcells.py`),
    executes the whole notebook (about 1 minute), prints the outputs of the given cells and renders
    `figures_png/`.
  - `sh tools/run.sh - <cell_ids>` only re-runs the notebook.
  - **Always look at the rendered PNGs** after changing a figure: check for clipped or overlapping labels and a
    takeaway that matches the numbers.

## Notebook conventions

- `helpers.py` and the data files are given by the instructors. **Never edit them.** `DATA_DIR` is `data/`.
- Use `SEED = 0` wherever randomness is involved. Keep the scaffold's cell ids, headers and given code. Fill the
  `...`/`TODO` parts.
- Figure style: call `header(ax, title, takeaway)` (defined in cell `style01`) for a bold left title plus a grey
  one-line takeaway, then `save_and_show("<q>-<name>")`, which writes `figures/fig-<name>.svg/.pdf`. Colours:
  `BLUE` for data, `ACCENT` (orange) only for the point the figure makes, `INK_2` for grey annotations. Axes always
  labelled with units.
- The takeaway line must be **true for the data**. Several were corrected after the numbers came in.
- Comment the code. The notebook must run top to bottom in the provided environment. **Do not clear outputs**
  before submission.
- Variables reused later: `streets_obs`, `spearman`, `boot_spearman` (Q3); `train`, `test`, `predictions`,
  `logistic`, `mlp`, `nb`, `rolling_freq`, `base_frames`, `group_frames` (Q4); `VEH_CMAP`, `REGION_COLORS`.

## Before submission

- Fill in the third group member on the report's title page (the other two are in `report-q5-and-summary.md`).
- Paste the executive summary, Question 5 and the conclusion from `report-q5-and-summary.md` into the Doc and
  upload `figures_png/fig-5a-null.png` (Figure 22) and `figures_png/fig-5-extra-lags.png` (Figure 23).
- Delete `report-q5-and-summary.md` once its text is in the Doc; it is a staging file, not a deliverable.
- Export the Claude Doc as a PDF (check it is at most 20 pages and every figure is readable).
- Restart and run the whole notebook once more. Keep the outputs.
- Submit only the notebook and the PDF. Do not re-upload the data. Remove `notebook-student.backup.ipynb` if it
  still exists.

## AI use

AI use is allowed, but the course may invite the group to present its work, and the concepts can appear in the
exam. When helping, **explain the reasoning** (what a Spearman rho, a bootstrap interval, leakage, day AUC, an
odds ratio or a permutation test means) so the student can defend every number.
