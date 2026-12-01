# Draft text for the report (Claude Doc)

The report Doc <https://claude.ai/artifact/RrzYwwkzszwWNqjuXB9ubd> could not be opened from this machine —
it has not been shared with this account. The three missing pieces are drafted below in the report's own
conventions (headings, `*Figure N: ...*` / `*Table N: ...*` captions, two decimals, units with a space) and
can be pasted straight in. Numbering continues from the existing report: **Figures 22-23, Table 11**.

Figures to upload (render with `tools/render_png.py`, the PNGs are in `figures_png/`):

| Report number | File |
|---|---|
| Figure 22 | `figures_png/fig-5a-null.png` |
| Figure 23 | `figures_png/fig-5-extra-lags.png` |

---

## Title page

*(the group is three people; the third member's name and matriculation number are still missing - fill in the
`TODO` row before exporting the PDF)*

**Is Aachen Speed-Trapping for Profit?**

Introduction to Data Science, winter term 2026/27
Chair of Process and Data Science, RWTH Aachen University
Assignment Part I - submitted 02.12.2026

| Name | Matriculation number |
|---|---|
| Ethin Seerla | 489919 |
| Saketh Reddy Kokkonda | 489115 |
| **TODO: third group member** | **TODO** |

---

## Executive summary

*(goes on the page after the title page, before Question 1)*

A friend of ours wants to write to the *Aachener Zeitung* that the city of Aachen places its speed traps where
they earn the most money. This report checks that claim against five seasons of deployment data: 2564 trap
deployments on 160 streets over 606 measured days.

The claim does not survive the data. Traps follow **traffic**, not speeding. Across streets with at least three
deployments, the number of deployments correlates with the violations a deployment catches (Spearman's
rho = 0.43, 95 % bootstrap interval [0.25, 0.57]), but that correlation disappears once we divide by the number
of cars: the correlation with the *share* of speeding drivers is rho = -0.08, CI [-0.27, 0.12]. The city simply
measures where many cars drive. If money were the objective, the city is leaving it on the table: the ten
most-used streets yield 41.16 violations per deployment, barely above the overall average of 35.71, while the ten
highest-yield streets yield 87.42 and receive only 10.88 % of all deployments.

A second argument points the same way. The share of speeding drivers *falls* with traffic volume, from 7.25 %
on low-traffic deployments to 3.42 % on high-traffic ones, so the busiest streets are the least profitable per
car. And 90.29 % of all deployments fall on working days, when commuter traffic - not revenue - is at its peak.

What the data do show is a clear placement *routine*. A prediction model built on recency and location learns
reliably **how many** regions get a trap on a given day (test log-loss 0.6048 against 0.6827 for a constant
rate), but barely **which** ones (day AUC 0.71, no better than a simple recency baseline). A permutation test
(Question 5) confirms the routine at street level: a street measured today is 7.31 % less likely than chance to
be measured again within the next week (p = 0.0002), and the effect is concentrated in the following 1-3 days.

We therefore cannot support our friend's letter. The data are consistent with a safety- or traffic-driven
schedule and give no evidence of a profit motive - though they cannot *prove* the absence of one either, since
traffic volume and revenue potential are correlated and we observe neither the city's intentions nor its
internal rules.

---

## Question 5 - Permutation Test (Bonus)

### 5(a) Implementing the permutation test

We reject the null hypothesis: measured days that lie 1-7 days apart share **fewer** streets than the null
distribution allows (observed 0.36 against 0.38 shared streets per day pair, p = 0.0002, effect size 0.93).
Recency therefore does play a statistically significant role in trap placement.

**Method.** We build a 0/1 matrix of 606 measured days by 160 streets: entry (d, s) is 1 if street s carried at
least one trap on day d. The test statistic is the **mean number of shared streets over all pairs of measured
days that are 1 to 7 calendar days apart** (3592 such pairs). A small value means the city tends to avoid
streets it has just measured.

The null hypothesis says that the street set of a day is an exchangeable draw from a street-frequency
distribution that drifts only slowly, and that it does not depend on the preceding days. We therefore do not
shuffle over the whole time range, which would destroy the drift and make almost any dataset look significant.
Instead we permute **within strata**: a stratum is one calendar month restricted to either working days or
weekend days, which gives 47 strata. Within a stratum, each date receives the street set of another day from the
same stratum. Any slow change in which streets are popular, and the difference between working days and
weekends, is thereby held fixed and cannot be mistaken for a recency effect.

We draw 5000 such permutations (seed 0) and recompute the statistic for each. The one-sided p-value for
"fewer shared streets than under the null hypothesis" is

```latex
p = \frac{\#\{\text{permutations} \le \text{observed}\} + 1}{N_{\text{perm}} + 1}
```

The added 1 in numerator and denominator keeps the p-value strictly positive: with 5000 permutations we can
never claim more evidence than 1 / 5001.

**Result.** The observed statistic is 0.36 shared streets per day pair. The null distribution is centred at 0.38
with a standard deviation of 0.01 and a 95 % range of [0.37, 0.40]. **Not one** of the 5000 permutations reached
a value as low as the observed one, so p = 0.0002 - the smallest value 5000 permutations can produce. (We give
the p-value with four decimals; two decimals would round it to 0.00 and hide its meaning.) The observed value
lies 3.96 standard deviations below the mean of the null distribution. Figure 22 shows the null distribution with
the observed value marked.

![Figure 22](figures_png/fig-5a-null.png)

*Figure 22: Null distribution of the mean number of shared streets per pair of measured days 1-7 days apart,
over 5000 stratified permutations (blue). The observed value (orange) lies below every permutation
(p = 0.0002) and 7.31 % below the mean of the null distribution (dotted).*

**Effect size.** The observed value relative to the mean of the null distribution is 0.93, that is
**7.31 % fewer shared streets than chance allows**. The effect is clearly significant but small: a measured
street is somewhat less likely to be measured again within the week, not systematically excluded. Significance
and size are separate questions here - with 3592 day pairs and 5000 permutations, even a 7 % shift is far
outside the null range.

#### 5(a) - Additional analysis: how long is a street avoided?

The test pools the lags 1 to 7. Repeating it for each lag separately, with the same stratified permutation
scheme, shows how long the avoidance lasts (Table 11 and Figure 23).

| Lag (days) | Day pairs | Observed | Mean under H0 | Observed / H0 | p-value |
|---|---|---|---|---|---|
| 1 | 551 | 0.29 | 0.39 | 0.74 | 0.0002 |
| 2 | 514 | 0.32 | 0.37 | 0.87 | 0.0214 |
| 3 | 508 | 0.31 | 0.37 | 0.84 | 0.0052 |
| 4 | 503 | 0.33 | 0.37 | 0.91 | 0.0728 |
| 5 | 501 | 0.40 | 0.37 | 1.07 | 0.8820 |
| 6 | 506 | 0.42 | 0.40 | 1.06 | 0.8522 |
| 7 | 509 | 0.43 | 0.43 | 1.00 | 0.5051 |

*Table 11: The permutation test run separately for each lag. Only the lags 1 to 3 fall significantly below the
null distribution; from a lag of 4 days on, the observed value is back inside it.*

![Figure 23](figures_png/fig-5-extra-lags.png)

*Figure 23: Observed mean number of shared streets per day pair by lag (orange), against the mean and the 95 %
range of the null distribution (blue). The avoidance is strongest on the following day (0.74 times the chance
level) and has disappeared by a lag of 4 days.*

The avoidance is therefore short-lived. On the following measured day a street is 26 % less likely than chance
to carry a trap again; at lags of 2 and 3 days the gap is about 13 % to 16 %, and from a lag of 4 days on the
observed value lies inside the null range. At lags 5 to 7 the observed value is marginally *above* the null mean
(1.07, 1.06 and 1.00), but none of these is significant, so we read nothing into it. The null mean itself rises
towards a lag of 7 days because days exactly a week apart share the same weekday and hence the same stratum
type, which the permutation correctly preserves.

### 5(b) Relation to Question 4

The two questions look at different levels and, taken together, describe the same routine. In Question 4 a trap
in a region 1 to 3 days ago *raised* the odds of a trap in that same region (odds ratios 1.18, 1.18 and 1.24),
whereas Question 5 shows that the same *street* is measured again less often than chance in exactly those 1 to 3
days (0.74, 0.87 and 0.84 times the chance level). This is not a contradiction: the city appears to keep working
an area for a few days while moving between neighbouring streets within it, so recency is attractive at region
level and repulsive at street level. That also explains the weakest result of Question 4 - the models reached a
day AUC of only about 0.71, no better than the recency baseline, meaning they learned *how many* regions get a
trap on a given day but hardly *which* ones. A within-region shuffle of this kind is invisible to a region-level
model by construction, and Question 5 is what makes it visible.

---

## Conclusion

*(goes after Question 5, before any appendix)*

Our friend's letter would not stand up. Across 2564 deployments on 160 streets we find no evidence that Aachen
places its speed traps to maximise revenue, and several findings that point the other way.

The strongest argument is the one from Question 3. The number of deployments on a street correlates with the
number of violations it yields (rho = 0.43, CI [0.25, 0.57]), which at first glance supports the claim. But the
same traps correlate just as strongly with the number of *vehicles* (rho = 0.46, CI [0.28, 0.62]) and not at all
with the share of drivers who actually speed (rho = -0.08, CI [-0.27, 0.12]). Traps follow traffic. Where a
revenue-maximising city would go - the high-yield streets with 87.42 violations per deployment - Aachen sends
only 10.88 % of its deployments, while the ten most-used streets return a nearly average 41.16.

Questions 4 and 5 describe *how* the traps are placed rather than *why*. Placement is partly routine: weekday
and recent frequency predict the daily volume of deployments well (log-loss 0.6048 against 0.6827 for a constant
rate, and a weekend odds ratio of 0.44), but the choice of region stays close to a simple recency baseline
(day AUC 0.71). At street level the permutation test of Question 5 shows a significant but small tendency to
avoid just-measured streets (7.31 % below chance, p = 0.0002), concentrated in the following 1 to 3 days. The
picture that emerges is an operational rotation across busy arterial roads - Krefelder Straße alone accounts for
172 deployments, and the ten busiest streets for 33.50 % of all of them - not a hunt for the most lucrative spots.

Two limits should be stated plainly. First, everything here is association, not causation: traffic volume and
revenue potential are correlated, so a schedule built purely on traffic and a schedule built purely on expected
income would look similar in this dataset, and no analysis of deployment records alone can separate them.
Second, we observe outcomes, not intentions - the data contain no budget targets, no internal guidelines and no
record of why any single trap was placed. What we can say is that the specific claim our friend wants to publish
is not supported by the data, and that the pattern we do see is at least as consistent with a traffic-safety
schedule as with a financial one.
