# Nepal remittances and capital accumulation

Preliminary annual analysis, 1993–2023. Inputs retain 1991–2023 for growth and lags.

Install with Python 3.13: `python -m pip install -r requirements.txt`, then launch `jupyter lab` from this folder. Dependencies are pinned to the tested versions.

All source notebooks are in `src/`. Run each from a fresh kernel, in this order:

1. **src/data_extraction.ipynb** — official downloads, unchanged snapshots, source observations and provenance.
2. **src/data_cleaning.ipynb** — source cross-checks, missing years, units and lags; saves `data/processed/annual_nepal_data.csv`.
3. **src/preliminary_analysis.ipynb** — reads that CSV only; statistics, models and up to five PNGs.

For command-line execution, run `jupyter nbconvert --to notebook --execute --inplace src/<notebook-name>` for each file in that order. Notebooks work from the repository root or `src/`. Verified downloads are reused. Set `NEPAL_OFFLINE=1` to require cached inputs.

Sources: WDI API (official CSV fallback), FRED/PWT 11.0, then NRB annual, monthly and historical spreadsheets. PDFs are reference fallbacks. `data/source_manifest.csv` records URLs, retrieval/copy times, checksums and source IDs. Credit extracts retain original labels and cells. `data/nrb_credit_classification_audit.csv` records the category decisions.

**Completed:** WDI/capital extraction, 33-row master grid, descriptive analysis and Models 1–2 (30 observations each). **Partial:** NRB credit extraction. **Blocked:** a consistent manufacturing-credit definition, Model 3 and PNG 04. Four analytical PNGs are produced. Stationarity, first-difference sensitivity, HAC and the final audit stay inside the analysis notebook.

Keep results exploratory: timing conventions, changing remittance reporting, trends and the small sample limit interpretation. GDP growth is saved but excluded from baseline models. The main paper is untouched.
