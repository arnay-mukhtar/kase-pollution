# Sensitivity to the exclusion restriction (Section 5.8, Figure 6)

Added in version 3 of this deposit (December 2026) for the revised manuscript.

| File | What it does |
|---|---|
| `iv.py` | Self-contained numpy implementation of the paper's 2SLS estimator (controls, Bartlett HAC with the Newey–West automatic bandwidth on summed scores). Reproduces the headline estimate, −0.0826 (SE 0.0832), from `../panel_cds.csv`. Imported by the other scripts. |
| `chr_final.py` | Conley, Hansen and Rossi (2012) union-of-confidence-intervals and local-to-zero bounds. Reports how large a direct effect of each instrument on returns, in basis points per residual standard deviation, would overturn each conclusion. Writes `chr_out.json`. |
| `fig6.py` | Reads `chr_out.json` and draws Figure 6 (`fig6_sensitivity.pdf`). |

Run from this folder:

```bash
python chr_final.py
python fig6.py
```

Requires numpy, pandas, scipy and matplotlib. No third-party data are needed.
