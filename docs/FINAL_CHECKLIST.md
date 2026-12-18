# Final verification checklist

**Freeze date:** 12 December 2026  
**Study period:** 1993–2023, annual

## Data and figure

- [x] Verified the four WDI series used in `outputs/06_remittance_trend.png`: remittances in current US dollars (`BX.TRF.PWKR.CD.DT`), remittances as a share of GDP (`BX.TRF.PWKR.DT.GD.ZS`), gross fixed capital formation in current US dollars (`NE.GDI.FTOT.CD`) and as a share of GDP (`NE.GDI.FTOT.ZS`). All have 31 aligned observations and no missing study years or duplicate years. The gross fixed capital formation GDP-share series matches every observation in the official WDI CSV archive; the remittance GDP-share series matches a fresh official WDI API response and the retained extract. Both monetary extracts match their official WDI source files.
- [x] Fixed-capital-formation current-dollar API requests returned HTTP 502, so its observation values and metadata were checked against the official WDI indicator CSV archive. The original archive, definition metadata, vintage, URL and checksums are registered in `data/source_manifest.csv`. WDI vintage: 11 November 2026. The data use Nepal's annual fiscal-year labels; values in current dollars are nominal.
- [x] Endpoint values match the validated data. In 1993/2023, remittances were US$0.055/10.764 billion and 1.50/26.22% of GDP; fixed capital formation was US$0.777/10.094 billion and 21.22/24.59% of GDP. Manufacturing value added changed from 8.32% to 4.54% of GDP. The labels are generated from the data. The current-dollar values and GDP shares imply the same annual GDP denominator to floating-point precision.
- [x] The figure has two panels, consistent series colors and line styles, a white background, 300 DPI, shared ticks at 1993, 1998, 2003, 2008, 2013, 2018 and 2023, and padded endpoints. The dotted 2002 line is identified as a reporting concern rather than a confirmed break. BPM6 reporting from 2005 and the original unusual remittance source footnote are documented. No causal or fund-allocation claim is inferred.
- [x] Inspected all historical chart axes. Figures 03 and 06 show the 1993 and 2023 endpoints. Figure 04 uses the same year ticks and padding and states that Production-credit observations begin in 2011; earlier credit years remain missing. The duplicate percentage-only investment figure was removed from the output and proposal folders. Five PNG outputs remain.
- [x] The source manifest contains the three new fixed-capital-formation source and extract records; the prior 71 records are preserved. `DATA_SOURCES.md`, the source manifest, notebook and both LaTeX documents use the same indicators, dates and endpoint values.

## Execution and documents

- [x] Executed `src/data_extraction.ipynb`, `src/data_cleaning.ipynb` and `src/preliminary_analysis.ipynb` from fresh kernels using retained source CSVs. No HTTP requests were made during these runs.
- [x] Compared Model 1, Model 2, Model 3 and Model 3A coefficients, standard errors, confidence intervals, p-values, fit statistics and samples with the previous verified results. All match. The eight existing statistical output tables also match; the processed analytical dataset and regression specifications are unchanged.
- [x] Compiled `main.tex` and `preliminary_analysis.tex` successfully with Tectonic. The final TeX passes report no unresolved references, overfull boxes or underfull boxes.
- [x] Visually inspected all seven pages of each final PDF at 110 DPI. Figure 1 is on proposal page 2 in Section 1, after the motivation and before Literature Review. The proposal has six pages of main text and one references page; the supplementary analysis has seven pages. Figures and captions are legible at their printed size.
- [x] `ruff check src` and `ruff format --check src` pass.

## Frozen deliverables

- Main proposal: `main.pdf` (six pages plus references).
- Preliminary analysis: `preliminary_analysis.pdf`.
- Combined figure: `outputs/06_remittance_trend.png`.
- Supporting research source, data and extraction documentation: `DATA_SOURCES.md` and `data/source_manifest.csv`.
