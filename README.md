
<div align="center">

# Remittance Dependence, Capital Accumulation and Structural Transformation in Nepal

**Development Economics | Empirical Research**

Peking University HSBC Business School (PHBS)

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat-square&logo=jupyter&logoColor=white)
![Research](https://img.shields.io/badge/Research-Development_Economics-003B70?style=flat-square)
![Data](https://img.shields.io/badge/Data-1993--2023-228B22?style=flat-square)

</div>

---

## Overview

This repository contains a reproducible empirical research workflow examining the relationship between remittance dependence, physical capital accumulation and structural transformation in Nepal.

The project uses historical macroeconomic and financial sector data obtained from official institutions, with Python-based data extraction, validation and econometric analysis.

| Attribute | Details |
|---|---|
| Research area | Development Economics |
| Country | Nepal |
| Study period | 1993–2023 |
| Data frequency | Annual |
| Language | Python |
| Environment | Jupyter Notebook |

## Data Sources

All primary datasets are obtained from official, publicly accessible sources through APIs, structured datasets and statistical publications.

### World Bank — World Development Indicators

[Official Database](https://data.worldbank.org/country/nepal) · [API Documentation](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation)

| Dataset | Indicator | Source |
|---|---|---|
| Personal remittances received (% of GDP) | `BX.TRF.PWKR.DT.GD.ZS` | [Data](https://data.worldbank.org/indicator/BX.TRF.PWKR.DT.GD.ZS?locations=NP) |
| Gross fixed capital formation (% of GDP) | `NE.GDI.FTOT.ZS` | [Data](https://data.worldbank.org/indicator/NE.GDI.FTOT.ZS?locations=NP) |
| Manufacturing value added (% of GDP) | `NV.IND.MANF.ZS` | [Data](https://data.worldbank.org/indicator/NV.IND.MANF.ZS?locations=NP) |
| Manufacturing value added growth | `NV.IND.MANF.KD.ZG` | [Data](https://data.worldbank.org/indicator/NV.IND.MANF.KD.ZG?locations=NP) |
| Real GDP growth | `NY.GDP.MKTP.KD.ZG` | [Data](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG?locations=NP) |

### Penn World Table / FRED

Real physical capital stock is obtained from Penn World Table 11.0 through the Federal Reserve Economic Data database.

| Dataset | Identifier | Source |
|---|---|---|
| Capital stock at constant national prices | `RKNANPNPA666NRUG` | [FRED](https://fred.stlouisfed.org/series/RKNANPNPA666NRUG) |
| Penn World Table 11.0 | `rnna` | [PWT](https://www.rug.nl/ggdc/productivity/pwt/) |

[Download Capital Stock CSV](https://fred.stlouisfed.org/graph/fredgraph.csv?id=RKNANPNPA666NRUG)

### Nepal Rastra Bank

Sectoral credit and banking statistics are obtained from Nepal Rastra Bank's financial sector databases and historical statistical publications.

| Dataset | Format | Source |
|---|---|---|
| Financial sector database | Database | [Access](https://www.nrb.org.np/database-on-nepalese-economy/financial-sector/) |
| Annual sector-wise credit | XLSX | [Download](https://www.nrb.org.np/contents/uploads/2026/09/Loan-to-the-BFIs-Sectorwise.xlsx) |
| Monthly sector-wise credit | XLSX | [Download](https://www.nrb.org.np/contents/uploads/2026/09/Loans-of-the-BFIs-Sectorwise-DDD.xlsx) |
| Monthly banking statistics | Historical publications | [Access](https://www.nrb.org.np/category/monthly-statistics/?department=bfr) |
| Bank supervision reports | PDF | [NRB](https://www.nrb.org.np/) |
| Financial stability reports | PDF | [NRB](https://www.nrb.org.np/) |

### Supplementary Sources

- [National Statistics Office, Nepal](https://nsonepal.gov.np/)
- [International Monetary Fund — Nepal](https://www.imf.org/en/Countries/NPL)
- [World Bank — Nepal](https://www.worldbank.org/en/country/nepal)

Historical source references and data provenance are maintained within the repository.

---

## Repository Structure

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
│   ├── processed/
│   └── source_manifest.csv
│
├── outputs/
├── requirements.txt
├── .gitignore
└── README.md
```

## Workflow

```mermaid
flowchart LR
    A[Data Sources] --> B[Extraction]
    B --> C[Cleaning and Validation]
    C --> D[Analytical Dataset]
    D --> E[Empirical Analysis]
```

| Notebook | Description |
|---|---|
| [`data_extraction.ipynb`](src/data_extraction.ipynb) | Acquisition and extraction of source datasets |
| [`data_cleaning.ipynb`](src/data_cleaning.ipynb) | Data cleaning, validation and transformation |
| [`preliminary_analysis.ipynb`](src/preliminary_analysis.ipynb) | Descriptive and econometric analysis |

---

## Installation

### Prerequisites

- Python 3.13
- Git
- Jupyter Notebook or JupyterLab

### 1. Clone the repository

```bash
git clone https://github.com/sajagsilwal123/nepal-remittance-capital-accumulation.git

cd nepal-remittance-capital-accumulation
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Launch JupyterLab

```bash
jupyter lab
```

## Execution

Run the notebooks sequentially:

```text
1. src/data_extraction.ipynb
2. src/data_cleaning.ipynb
3. src/preliminary_analysis.ipynb
```

Alternatively, execute from the command line:

```bash
jupyter nbconvert --to notebook --execute --inplace src/data_extraction.ipynb

jupyter nbconvert --to notebook --execute --inplace src/data_cleaning.ipynb

jupyter nbconvert --to notebook --execute --inplace src/preliminary_analysis.ipynb
```

### Offline Execution

Existing local source datasets can be reused by enabling offline mode.

**macOS / Linux**

```bash
export NEPAL_OFFLINE=1
```

**Windows PowerShell**

```powershell
$env:NEPAL_OFFLINE = "1"
```

---

## Reproducibility

The project maintains separate raw, extracted and processed datasets to support reproducibility, data validation and source traceability.

Original source files are preserved, and missing observations are retained without artificial interpolation.

---

## Author

**Sajag Silwal**

Master of Finance  
Peking University HSBC Business School (PHBS)

---

<div align="center">
<sub>Development Economics · Empirical Research · PHBS</sub>
</div>
