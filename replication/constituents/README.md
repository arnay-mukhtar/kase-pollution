# Constituent-level evidence (Section 5.9, Table 9)

Added in version 3 of this deposit (December 2026) for the revised manuscript.

## Pre-specification

`ANALYSIS_PLAN.md` records the plan for this extension, written on 3 December 2026 after the
data were downloaded and checked for coverage and before any constituent return was regressed
on pollution or the instruments. It has three dated parts, kept unedited:

1. **Plan.** Tests T1–T4. T2 (domestic-only minus foreign-listed stocks) and T3 (Almaty minus
   London prices of the same firm) are primary.
2. **Addendum.** Written after the first results and before running anything further. Tests
   A1–A3 (reversal, heating season, Brent, trading volume, London timing) are exploratory and
   labelled as such in the paper.
3. **Amendment.** Two index members (Kaspi.kz and Air Astana) had been omitted from the plan by
   oversight; they were added to T1, T2 and A2 as specified before any estimate involving them
   was run.

## Data (not redistributed)

All inputs below come from Investing.com, whose terms do not permit redistribution. To rebuild,
download each daily history as CSV (default Investing.com format: `Date, Price, Open, High, Low,
Vol., Change %`, dates as MM/DD/YYYY) covering **1 April 2020 to 2 December 2026**, and save it
in `raw/` under the name shown.

| File in `raw/` | Series | Venue, currency |
|---|---|---|
| `kzap_share.csv` | Kazatomprom ordinary shares (KZAP) | KASE, KZT |
| `hsbk_share.csv` | Halyk Bank ordinary shares (HSBK) | KASE, KZT |
| `kegc_share.csv` | KEGOC (KEGC) | KASE, KZT |
| `kzto_share.csv` | KazTransOil (KZTO) | KASE, KZT |
| `kcel_share.csv` | Kcell (KCEL) | KASE, KZT |
| `kztk_share.csv` | Kazakhtelecom ordinary shares (KZTK) | KASE, KZT |
| `kztk_pref.csv` | Kazakhtelecom preferred shares (KZTKp), robustness only | KASE, KZT |
| `ccbn_share.csv` | Bank CenterCredit (CCBN) | KASE, KZT |
| `kmgz_share.csv` | KazMunayGas (KMGZ), from its December 2022 IPO | KASE, KZT |
| `kspi_share.csv` | Kaspi.kz (KSPI) | KASE, KZT |
| `aira_share.csv` | Air Astana (AIRA), from its February 2024 IPO | KASE, KZT |
| `kzap_drc_A.csv` | Kazatomprom GDR | London, USD |
| `hsbk_drc_A.csv` | Halyk Bank GDR | London, USD |
| `kzap_drc_B.csv` | Kazatomprom receipts, robustness only | KASE, USD |
| `hsbk_drc_B.csv` | Halyk Bank receipts, robustness only | KASE, USD |
| `usdkzt.csv` | USD/KZT exchange rate | — |
| `brent.csv` | Brent crude oil futures | — |

The estimation sample is the paper's 1,042 trading days, read from `../panel_cds.csv`.

## Run order

From this folder:

```bash
python build.py       # stock returns, groups D and F, T2 and T3 -> stock_panel.csv
python build2.py      # cumulative returns, volume, Brent, London midday proxy, heating season -> stock_panel2.csv
python vol_groups.py  # group-level volume z-scores
python run_all.py     # every estimate in Section 5.9 and Table 9
```

`run_all.py` prints the results; its output is saved here as `results_final.txt`, and a rebuild
from the files above reproduces it exactly. `est.py`, `est2.py` and `est3.py` are the scripts
that produced the first-round (T1–T3) and addendum (A1–A3) results in the order recorded in
the plan; their estimates are all contained in `run_all.py`. `ivx.py` holds the estimator
shared by all of them, which imports `../sensitivity/iv.py`.

Requires numpy, pandas and scipy.
