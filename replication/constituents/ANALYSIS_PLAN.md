# Constituent-level extension: analysis plan
Written 3 Dec 2026, 02:25 UK, after the data were downloaded and checked for coverage,
and before any stock-level return was regressed on pollution or the instruments.
The index-level results were known when this was written (the paper's main estimate).

## Data
- KASE ordinary shares (Investing.com, daily close, KZT): KZAP, HSBK, KEGC, KZTO, KCEL,
  KZTK, CCBN; KMGZ from its IPO (9 Dec 2022).
- London GDRs (USD): KAPq (Kazatomprom), HSBKq (Halyk). USD/KZT daily.
- Extras, robustness only: KZAPd, HSBKd (KASE USD receipts, thin before 2022/2024), KZTK_p.
- Sample: the paper's 1,042 trading days (panel_cds.csv). Stock return on day t =
  100 x log(P_t / P_prev), P_prev = the stock's previous recorded close; set missing if the
  gap exceeds 7 calendar days or the stock did not trade on t (no row).

## Specification (identical to the paper)
2SLS of return on log PM2.5, instruments log BLH, u, v, pressure; controls temperature,
precipitation, wind speed, cloud, radiation, month/day-of-week/year FE, lockdown, unrest
indicators; HAC Bartlett with automatic bandwidth. Bound = (|b| + 1.645 SE) x ln 2.

## Tests
T1 (descriptive) Each stock separately.
T2 (primary) Investor exposure. Group F = stocks with an active London listing on day t:
   KZAP, HSBK throughout; KCEL until its LSE delisting on 14 Jun 2021. Group D = all other
   stocks on day t (KASE-only, domestic-retail-heavy: KEGC, KZTO from People's IPO; KZTK,
   CCBN; KCEL from 14 Jun 2021; KMGZ from Dec 2022). Equal-weighted group returns over
   stocks available that day. Outcome = r_D - r_F. Mood-through-local-investors predicts a
   negative coefficient. Report estimate, SE, TOST bound.
T3 (primary) Within-firm, Almaty vs London. For KZAP and HSBK:
   d_t = r_KASE(KZT) - [r_London(USD) + r_USDKZT]; outcome = mean over the two firms
   available that day. Local-investor mood predicts a negative coefficient. Known issue:
   London closes after KASE (asynchronous closes), which adds noise but is unrelated to the
   instruments. Robustness: each firm separately; KASE USD receipts (KZAPd/HSBKd) vs London.
T4 (diagnostic) Commodity channel for oil equities: reduced form of KZTO and KMGZ returns on
   the four instruments (joint test), same controls.

All results are reported whatever they show. T2 and T3 are primary; everything else is
secondary. No outcome, sample or specification changes after seeing results without
disclosure.

---
# Addendum (written 3 Dec 2026, 02:35 UK, after seeing T1-T4, before running anything below)
Results seen so far: T2 and T3 null and imprecise; KEGC tight null; KZTO borderline negative
(p = 0.050, Holm 0.40) with instruments jointly predicting KZTO in the reduced form.
Everything below is exploratory and will be labelled as added after the first results.

A1 Diagnosing KZTO (also reported for every stock, for comparability)
 (a) Reversal. Outcome = cumulative log return from close t-1 to close t+k, k = 0..5, over
     the stock's own consecutive trading days; same IV spec, instrumented log PM2.5 on day t.
     Mood predicts the k = 0 effect shrinks toward zero as k grows; a fundamental (energy)
     effect predicts it persists.
 (b) Season. Reduced form of returns on the four instruments, joint Wald test, in the
     heating season (15 Oct - 15 Apr, Almaty's municipal heating period) and outside it.
     An energy-demand channel can only operate in the heating season.
 (c) Brent. Main spec plus same-day and next-day Brent log returns as controls (Brent
     settles after KASE closes). Days without a Brent quote dropped; N reported.
A2 Trading volume. Outcome = log of daily share volume (zero or missing volume dropped),
   same IV spec plus five lags of the outcome. Per stock, and for the group-level outcome
   = mean across group-D stocks of within-stock z-scored log volume (and D minus F).
   No sign is predicted: avoidance lowers volume, attention or mood could raise it.
A3 London timing. KASE closes at 11:00-12:00 UTC, London at 15:30-16:30 UTC. Replace the
   London close with sqrt(Open x Close), a proxy for the London price around 12:00 UTC,
   and re-estimate T3 and its per-firm versions. Report residual SD of the outcome to show
   whether noise falls.

---
# Amendment (3 Dec 2026, 03:00 UK)
While drafting I checked KASE's published index list and found the index has ten members,
not eight: Kaspi.kz (KSPI) and Air Astana (AIRA, IPO Feb 2024) were missing from the plan by
my oversight. Both will be added to T1, T2 and A2 exactly as specified above, before any
estimate involving them is run. Group F (foreign listing on day t): KSPI throughout (London
GDR to Jan 2024, then Nasdaq ADS); AIRA from its Feb 2024 IPO (London GDR). The paper will
describe the set as the index's ten members, and disclose this amendment. T3 stays
KZAP + HSBK, as specified.
