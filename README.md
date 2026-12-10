
<div align="center">

# Remittance Dependence, Capital Accumulation and Structural Transformation in Nepal

### Preliminary Empirical Research

**Development Economics | Master of Finance**

Peking University HSBC Business School (PHBS)

**Sajag Silwal**

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat-square&logo=jupyter&logoColor=white)
![Research](https://img.shields.io/badge/Research-Development_Economics-005A9C?style=flat-square)
![Data](https://img.shields.io/badge/Period-1993–2023-228B22?style=flat-square)
![Status](https://img.shields.io/badge/Status-Preliminary-orange?style=flat-square)

</div>

---

## 1. Research Overview

Nepal has experienced a substantial increase in remittance inflows over the past three decades. However, the expansion of household income and financial resources has not necessarily translated into comparable industrial development.

This research investigates the relationship between remittance dependence, physical capital accumulation and manufacturing performance, with particular attention to the sectoral allocation of financial resources.

| Research Information | Details |
|---|---|
| Research area | Development Economics |
| Country | Nepal |
| Study period | 1993–2023 |
| Data frequency | Annual |
| Methodology | Descriptive analysis and OLS regression |
| Programming language | Python |
| Research environment | Jupyter Notebook |
| Research status | Preliminary analysis |

### Research Question

> To what extent are remittance inflows associated with capital accumulation in Nepal, and does the allocation of capital help explain the country's limited industrial development?

---

## 2. Conceptual Framework

The research examines three interconnected economic relationships:

```mermaid
flowchart TD
    A[Remittance Inflows] --> B[Household Income and Savings]
    B --> C[Investment and Financial Intermediation]
    B --> D[Consumption and Imports]
    C --> E[Physical Capital Accumulation]
    C --> F[Sectoral Credit Allocation]
    E --> G[Manufacturing Development]
    F --> G
```

The conceptual framework distinguishes aggregate capital accumulation from the sectoral allocation of financial resources.

These relationships represent proposed economic mechanisms rather than established causal effects.

---

## 3. Data Sources

The project prioritizes official, publicly accessible datasets obtained directly from APIs, CSV files and Excel workbooks.

PDF extraction is used only when comparable historical observations cannot be obtained from structured sources.

### 3.1 World Bank — World Development Indicators

[Official World Bank Database](https://data.worldbank.org/country/nepal) | [World Bank API Documentation](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation)

| Dataset | Indicator Code | Unit | Source |
|---|---|---|---|
| Personal remittances received | `BX.TRF.PWKR.DT.GD.ZS` | % of GDP | [View Data](https://data.worldbank.org/indicator/BX.TRF.PWKR.DT.GD.ZS?locations=NP) |
| Gross fixed capital formation | `NE.GDI.FTOT.ZS` | % of GDP | [View Data](https://data.worldbank.org/indicator/NE.GDI.FTOT.ZS?locations=NP) |
| Manufacturing value added | `NV.IND.MANF.ZS` | % of GDP | [View Data](https://data.worldbank.org/indicator/NV.IND.MANF.ZS?locations=NP) |
| Real manufacturing growth | `NV.IND.MANF.KD.ZG` | Annual % | [View Data](https://data.worldbank.org/indicator/NV.IND.MANF.KD.ZG?locations=NP) |
| Real GDP growth | `NY.GDP.MKTP.KD.ZG` | Annual % | [View Data](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG?locations=NP) |

#### Direct API Access

- [Remittance Data — JSON](https://api.worldbank.org/v2/country/NPL/indicator/BX.TRF.PWKR.DT.GD.ZS?date=1991:2023&format=json&per_page=100)
- [Fixed Capital Formation — JSON](https://api.worldbank.org/v2/country/NPL/indicator/NE.GDI.FTOT.ZS?date=1991:2023&format=json&per_page=100)
- [Manufacturing Value Added — JSON](https://api.worldbank.org/v2/country/NPL/indicator/NV.IND.MANF.ZS?date=1991:2023&format=json&per_page=100)
- [Real Manufacturing Growth — JSON](https://api.worldbank.org/v2/country/NPL/indicator/NV.IND.MANF.KD.ZG?date=1991:2023&format=json&per_page=100)
- [GDP Growth — JSON](https://api.worldbank.org/v2/country/NPL/indicator/NY.GDP.MKTP.KD.ZG?date=1991:2023&format=json&per_page=100)

GDP growth is retained as an optional robustness variable and is excluded from the baseline specifications.

### 3.2 Penn World Table 11.0 / FRED

Real physical capital stock is obtained from Penn World Table 11.0 through the Federal Reserve Economic Data (FRED) database.

| Attribute | Details |
|---|---|
| Dataset | Capital Stock at Constant National Prices for Nepal |
| PWT variable | `rnna` |
| FRED series | `RKNANPNPA666NRUG` |
| Unit | Millions of 2021 US dollars |
| Frequency | Annual |
| Research variable | Real physical capital stock |

**Source links:**

- [Penn World Table — Official Database](https://www.rug.nl/ggdc/productivity/pwt/)
- [FRED — Nepal Capital Stock](https://fred.stlouisfed.org/series/RKNANPNPA666NRUG)
- [Download Capital Stock CSV](https://fred.stlouisfed.org/graph/fredgraph.csv?id=RKNANPNPA666NRUG)

### 3.3 Nepal Rastra Bank — Financial Sector Statistics

Nepal Rastra Bank provides the sectoral lending data required to examine the allocation of credit across economic activities.

| Dataset | Format | Source |
|---|---|---|
| Annual sector-wise BFI credit | Excel | [Download XLSX](https://www.nrb.org.np/contents/uploads/2026/09/Loan-to-the-BFIs-Sectorwise.xlsx) |
| Monthly sector-wise BFI credit | Excel | [Download XLSX](https://www.nrb.org.np/contents/uploads/2026/09/Loans-of-the-BFIs-Sectorwise-DDD.xlsx) |
| Financial sector database | Database | [Access Database](https://www.nrb.org.np/database-on-nepalese-economy/financial-sector/) |
| Banking and Financial Statistics | Historical publications | [Access Archive](https://www.nrb.org.np/category/banking-and-financial-statistics/) |
| Monthly BFI statistics | Historical publications | [Access Archive](https://www.nrb.org.np/category/monthly-statistics/?department=bfr) |

The research requires two comparable credit series:

- Outstanding manufacturing-sector credit.
- Total outstanding bank credit.

Both series must have consistent institutional coverage, reporting dates and classification definitions.

Manufacturing credit is used as a proxy for sectoral financial allocation rather than a direct measure of sectoral physical capital.

### 3.4 Supplementary Data Sources

| Institution | Publication | Access |
|---|---|---|
| National Statistics Office, Nepal | Nepal Statistical Yearbook 2023 | [Download PDF](https://giwmscdntwo.gov.np/media/pdf_upload/Nepal%20Statistical%20Year%20book%202023_e3ovoqz.pdf) |
| International Monetary Fund | Nepal Country Report No. 24/225 — Private Sector Credit | [Download Report](https://www.imf.org/-/media/files/publications/cr/2024/english/1nplea2024001-print-pdf.pdf) |
| World Bank | Nepal Country Economic Memorandum 2025 | [Access Publication](https://www.worldbank.org/en/country/nepal/publication/unlocking-nepal-s-growth-potential) |

Supplementary publications support historical verification, classification reconciliation and economic interpretation.

They are not automatically treated as regression datasets.

---

## 4. Research Variables

### Core Variables

| Symbol | Variable | Measurement |
|---|---|---|
| $R_t$ | Remittance dependence | Remittances as % of GDP |
| $I_t$ | Gross fixed capital formation | % of GDP |
| $K_t$ | Real physical capital stock | Million 2021 USD |
| $gK_t$ | Real capital stock growth | Annual % |
| $M_t$ | Manufacturing value added | % of GDP |
| $gM_t$ | Real manufacturing growth | Annual % |
| $CM_t$ | Manufacturing credit share | % of comparable total credit |

### Derived Variables

**Real capital stock growth**

$$
gK_t = 100 \times \left(\frac{K_t}{K_{t-1}}-1\right)
$$

**Manufacturing credit share**

$$
CM_t = 100 \times
\frac{\text{Manufacturing Credit}_t}
{\text{Total Outstanding Credit}_t}
$$

Lagged variables are constructed using consecutive annual observations.

Missing observations are preserved rather than interpolated or replaced with artificial values.

---

## 5. Theoretical Foundation

The research draws on the neoclassical capital accumulation framework.

### Aggregate Production Function

$$
Y_t = A_tK_t^{\alpha}L_t^{1-\alpha},
\qquad 0 < \alpha < 1
$$

### Capital Accumulation

$$
K_{t+1}=(1-\delta)K_t+I_t^{real}
$$

$$
\Delta K_{t+1}=I_t^{real}-\delta K_t
$$

Where:

| Symbol | Definition |
|---|---|
| $Y_t$ | Real aggregate output |
| $A_t$ | Total factor productivity |
| $K_t$ | Physical capital stock |
| $L_t$ | Labour input |
| $\alpha$ | Output elasticity of capital |
| $\delta$ | Depreciation rate |
| $I_t^{real}$ | Gross real fixed investment |

The theoretical investment flow $I_t^{real}$ is distinct from the empirical investment-to-GDP ratio.

---

## 6. Empirical Methodology

Three baseline Ordinary Least Squares (OLS) specifications are proposed.

### Model 1 — Remittances and Capital Accumulation

$$
gK_t=\beta_0+\beta_1R_{t-1}+\varepsilon_t
$$

Examines the association between remittance dependence and subsequent real capital stock growth.

**Hypothesis:** $\beta_1 > 0$

### Model 2 — Capital Accumulation and Manufacturing Growth

$$
gM_t=\alpha_0+\alpha_1gK_{t-1}+\alpha_2R_{t-1}+u_t
$$

Examines whether aggregate capital accumulation is associated with subsequent manufacturing growth, controlling for lagged remittance dependence.

**Hypothesis:** $\alpha_1 > 0$

### Model 3 — Credit Allocation and Manufacturing Growth

$$
gM_t=\theta_0+\theta_1gK_{t-1}+\theta_2CM_{t-1}+\nu_t
$$

Examines whether manufacturing-oriented credit allocation is associated with subsequent manufacturing growth, conditional on aggregate capital accumulation.

**Hypothesis:** $\theta_2 > 0$

Model 3 is conditional on the availability of a consistently defined manufacturing credit series.

---

## 7. Research Workflow

```mermaid
flowchart LR
    A[Official Data Sources] --> B[Data Extraction]
    B --> C[Raw and Extracted Data]
    C --> D[Data Cleaning and Validation]
    D --> E[Analytical Dataset]
    E --> F[Preliminary Analysis]
    F --> G[Figures and Regression Results]
```

| Stage | Notebook | Responsibility |
|---|---|---|
| 01 | [Data Extraction](src/data_extraction.ipynb) | Official downloads, extraction and provenance |
| 02 | [Data Cleaning](src/data_cleaning.ipynb) | Validation, transformations and annual alignment |
| 03 | [Preliminary Analysis](src/preliminary_analysis.ipynb) | Statistics, figures, regressions and diagnostics |

Each notebook has a separate responsibility and should be executed sequentially.

---

## 8. Repository Structure

```text
nepal-remittance-capital-accumulation/
│
├── src/
│   ├── data_extraction.ipynb
│   ├── data_cleaning.ipynb
│   └── preliminary_analysis.ipynb
│
├── data/
│   ├── raw/
│   │   ├── world_bank/
│   │   ├── fred_pwt/
│   │   └── nrb/
│   │
│   ├── extracted/
│   │   ├── world_bank.csv
│   │   ├── capital_stock.csv
│   │   └── nrb_sectoral_credit.csv
│   │
│   ├── processed/
│   │   └── annual_nepal_data.csv
│   │
│   ├── source_manifest.csv
│   └── nrb_credit_classification_audit.csv
│
├── outputs/
│   ├── 01_descriptive_statistics.png
│   ├── 02_remittances_and_investment.png
│   ├── 03_capital_and_manufacturing.png
│   ├── 04_manufacturing_credit_share.png
│   └── 05_regression_results.png
│
├── requirements.txt
├── .gitignore
└── README.md
```

`04_manufacturing_credit_share.png` is generated only when consistent manufacturing credit data become available.

---

## 9. Preliminary Research Outputs

### 9.1 Descriptive Statistics

<div align="center">

<img src="outputs/01_descriptive_statistics.png" width="90%" alt="Descriptive statistics">

</div>

Summary statistics for the available analytical variables, including observation counts, means, standard deviations, minimum and maximum values.

### 9.2 Remittances and Fixed Capital Formation

<div align="center">

<img src="outputs/02_remittances_and_investment.png" width="90%" alt="Remittances and investment in Nepal">

</div>

Historical trends in remittance dependence and gross fixed capital formation as shares of GDP.

### 9.3 Capital Accumulation and Manufacturing Development

<div align="center">

<img src="outputs/03_capital_and_manufacturing.png" width="90%" alt="Capital accumulation and manufacturing development">

</div>

Comparison of real capital stock growth, real manufacturing growth and manufacturing value added as a share of GDP.

### 9.4 Manufacturing Credit Allocation

Pending the reconciliation of Nepal Rastra Bank's historical manufacturing credit classifications.

The corresponding figure will be generated once a comparable manufacturing credit series has been validated.

### 9.5 Preliminary Regression Results

<div align="center">

<img src="outputs/05_regression_results.png" width="95%" alt="Preliminary OLS regression results">

</div>

The regression table reports estimated coefficients, confidence intervals, p-values, sample sizes and model fit statistics.

---

## 10. Preliminary Findings

The initial baseline estimates use 30 annual observations covering 1994–2023.

| Relationship | Coefficient | p-value | Preliminary Finding |
|---|---:|---:|---|
| Remittances → Capital growth | 0.018 | 0.390 | Positive, statistically insignificant |
| Capital growth → Manufacturing growth | 0.360 | 0.730 | Positive, statistically insignificant |
| Remittances → Manufacturing growth | -0.072 | 0.515 | Negative, statistically insignificant |
| Manufacturing credit → Manufacturing growth | — | — | Pending |

These results are exploratory and do not establish causal relationships.

The first two models exhibit weak explanatory power, while stationarity concerns, reporting changes and the limited annual sample constrain statistical inference.

Model 3 remains dependent on the availability of comparable manufacturing credit data.

---

## 11. Statistical Diagnostics

The preliminary analysis includes, where appropriate:

- Augmented Dickey–Fuller (ADF) stationarity tests.
- KPSS stationarity tests.
- Breusch–Godfrey serial correlation tests.
- Breusch–Pagan heteroskedasticity tests.
- Newey–West HAC standard errors.
- Remittance-change sensitivity analysis.
- Sensitivity to historical remittance reporting changes.

Detailed diagnostic results and methodological explanations are retained within the analysis notebook.

---

## 12. Project Status

| Component | Status |
|---|---|
| World Bank data extraction | Completed |
| FRED/PWT data extraction | Completed |
| NRB data extraction | Partial |
| Data provenance | Implemented |
| Data cleaning and preparation | Completed for available series |
| Descriptive statistics | Completed |
| Model 1 | Estimated |
| Model 2 | Estimated |
| Model 3 | Blocked — credit classification |
| Statistical diagnostics | Implemented |
| Preliminary figures | Four available |
| Research proposal | In progress |

**Current priority:** Establish a defensible and historically comparable manufacturing credit series.

---

## 13. Installation and Execution

### Prerequisites

- Python 3.13
- Jupyter Notebook or JupyterLab
- Internet access for initial dataset acquisition

### Clone the Repository

```bash
git clone https://github.com/sajagsilwal123/nepal-remittance-capital-accumulation.git

cd nepal-remittance-capital-accumulation
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

Activate on macOS or Linux:

```bash
source .venv/bin/activate
```

Activate on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Launch JupyterLab

```bash
jupyter lab
```

### Execution Order

Run the following notebooks from fresh kernels:

1. `src/data_extraction.ipynb`
2. `src/data_cleaning.ipynb`
3. `src/preliminary_analysis.ipynb`

Alternatively, execute the notebooks from the command line:

```bash
jupyter nbconvert --to notebook --execute --inplace src/data_extraction.ipynb

jupyter nbconvert --to notebook --execute --inplace src/data_cleaning.ipynb

jupyter nbconvert --to notebook --execute --inplace src/preliminary_analysis.ipynb
```

### Offline Execution

Previously verified source files can be reused by setting:

```bash
export NEPAL_OFFLINE=1
```

On Windows PowerShell:

```powershell
$env:NEPAL_OFFLINE = "1"
```

Offline execution requires the necessary source files to already exist locally.

---

## 14. Data Quality and Reproducibility

The research workflow follows the following principles:

- Prioritize official APIs, CSV files and Excel datasets.
- Preserve original source files.
- Maintain source URLs, retrieval dates and checksums.
- Retain original NRB classifications and source cell references.
- Validate measurement units and annual reporting periods.
- Document missing observations and classification changes.
- Calculate growth rates and lags using consecutive years.
- Avoid fabricated, interpolated or artificially completed observations.
- Maintain a separate validated analytical dataset.
- Ensure reproducible notebook execution.

Data provenance is documented in:

[`data/source_manifest.csv`](data/source_manifest.csv)

NRB classification decisions are documented in:

[`data/nrb_credit_classification_audit.csv`](data/nrb_credit_classification_audit.csv)

---

## 15. Research Limitations

- The annual analytical sample is relatively small.
- Historical remittance reporting methodologies may differ.
- Fiscal-year and calendar-year alignment requires careful interpretation.
- Manufacturing credit classifications may vary across reporting periods.
- Sectoral credit is an imperfect proxy for physical capital allocation.
- Nonstationarity and omitted variables may affect the estimated relationships.
- Preliminary OLS estimates identify conditional associations rather than causal effects.

---

## 16. Selected Literature

| Author | Publication | Year |
|---|---|---:|
| Robert Solow | A Contribution to the Theory of Economic Growth | 1956 |
| Dani Rodrik | Premature Deindustrialization | 2016 |
| S. K. Chaudhary | Remittances, Economic Growth and Investment Nexus: Evidence from Nepal | 2022 |
| B. J. K. Chand | Impact of Remittances on Economic Structural Change in Nepal | 2024 |
| Frank Westermann | Linkages between Sectoral Output Growth and Financial Development in Nepal | 2012 |
| International Monetary Fund | Private Sector Credit in Nepal: Transitioning to a Sustainable Growth Path | 2024 |
| World Bank | Nepal Country Economic Memorandum | 2025 |

---

## 17. Author

**Sajag Silwal**

Master of Finance  
Peking University HSBC Business School (PHBS)

[GitHub Profile](https://github.com/sajagsilwal123)

---

<div align="center">

**Development Economics — Preliminary Research Project**

Peking University HSBC Business School

*Data-driven research. Transparent methodology. Reproducible analysis.*

</div>
