<div align="center">

# Remittance Dependence, Capital Accumulation and Structural Transformation in Nepal

**Empirical Research in Development Economics**

Peking University HSBC Business School (PHBS)

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat-square&logo=jupyter&logoColor=white)
![Research](https://img.shields.io/badge/Research-Development_Economics-003B70?style=flat-square)
![Data](https://img.shields.io/badge/Data-1993--2023-228B22?style=flat-square)

</div>

---

## Overview

An empirical research project examining remittance dependence, capital accumulation and structural transformation in Nepal through a reproducible Python notebook workflow.

| Research Information | Details |
|---|---|
| **Research area** | Development Economics |
| **Country** | Nepal |
| **Study period** | 1993–2023 |
| **Data frequency** | Annual |
| **Programming language** | Python |
| **Research environment** | Jupyter Notebook |

---

## Data Sources

The project uses macroeconomic and financial sector data from official sources. Actual coverage varies by series; see the linked documentation.

| Data Provider | Dataset Coverage | Official Source |
|---|---|---|
| **World Bank** | Remittances, investment, manufacturing and macroeconomic indicators | [World Development Indicators](https://data.worldbank.org/country/nepal) |
| **Penn World Table** | Real physical capital stock | [PWT 11.0](https://www.rug.nl/ggdc/productivity/pwt/) |
| **Federal Reserve Bank of St. Louis** | Access to the PWT capital-stock series for Nepal | [FRED](https://fred.stlouisfed.org/series/RKNANPNPA666NRUG) |
| **Nepal Rastra Bank** | Sectoral credit, banking statistics and historical financial publications | [NRB Financial Sector Database](https://www.nrb.org.np/database-on-nepalese-economy/financial-sector/) |
| **National Statistics Office, Nepal** | Supplementary statistical publications and classification references | [NSO](https://nsonepal.gov.np/) |

> [!NOTE]
> **[View Complete Data Sources and Documentation →](DATA_SOURCES.md)**
>
> Includes original publication links, dataset identifiers, API endpoints, historical statistical reports, measurement units and source references.

### Data Management

Source observations are stored as CSV files. Candidate observations remain separate for review, extracted data preserve source values and references, and processed data feed the analysis.

Original PDFs, Excel workbooks and API responses are not permanently retained where their relevant contents have been successfully extracted and validated.

Source links, checksums and extraction metadata are maintained in the [Source Manifest](data/source_manifest.csv).

---

## Repository Structure

```text
nepal-remittance-capital-accumulation/
│
├── src/
│   ├── data_extraction.ipynb
│   ├── data_cleaning.ipynb
│   ├── preliminary_analysis.ipynb
│   ├── config.py
│   └── nrb_credit.py
│
├── data/
│   ├── candidates/
│   ├── extracted/
│   ├── processed/
│   ├── source_manifest.csv
│   └── nrb_*.csv
│
├── outputs/
│
├── requirements.txt
├── requirements-dev.txt
├── ruff.toml
├── .gitignore
├── README.md
├── DATA_SOURCES.md
└── FINAL_CHECKLIST.md
```

| Directory | Purpose |
|---|---|
| `src/` | Research notebooks, configuration and supporting utilities |
| `data/candidates/` | Candidate observations awaiting review |
| `data/extracted/` | Structured source datasets |
| `data/processed/` | Validated analytical datasets |
| `data/nrb_*.csv` | Credit classification and reconciliation records |
| `outputs/` | Five PNG outputs, including the combined remittance and fixed capital formation figure |

---

## Research Workflow

```mermaid
flowchart LR
    A[Official Data Sources] --> B[Data Extraction]
    B --> C[Data Cleaning and Validation]
    C --> D[Analytical Dataset]
    D --> E[Empirical Analysis]
```

Execute the notebooks sequentially:

| Step | Notebook | Description |
|---|---|---|
| 1 | [Data Extraction](src/data_extraction.ipynb) | Load verified CSVs or retrieve and extract official sources |
| 2 | [Data Cleaning](src/data_cleaning.ipynb) | Validation, reconciliation and transformation |
| 3 | [Preliminary Analysis](src/preliminary_analysis.ipynb) | Descriptive and econometric analysis |

### Source Refresh

The default workflow reuses retained CSV datasets without downloading source publications.

To retrieve and validate updated source data, enable the following configuration in the extraction notebook:

```python
REFRESH_SOURCE_DATA = True
```

Downloads use temporary storage. Source refresh stops for review if official observations differ from the retained research vintage.

---

## Installation and Execution

### Prerequisites

- Python 3.13
- Git

JupyterLab is installed with the project dependencies.

### 1. Clone the Repository

```bash
git clone https://github.com/sajagsilwal123/nepal-remittance-capital-accumulation.git

cd nepal-remittance-capital-accumulation
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows PowerShell** (use `python` instead of `python3` when creating the environment)

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Launch JupyterLab

```bash
jupyter lab
```

Select the virtual environment's Python kernel and run the three notebooks in the workflow order above.

---

## Development

Install the optional development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Run code quality and formatting checks:

```bash
ruff check src
ruff format --check src
```

The settings in [ruff.toml](ruff.toml) cover Python files and notebooks.

---

## Documentation

| Document | Description |
|---|---|
| [DATA_SOURCES.md](DATA_SOURCES.md) | Complete dataset documentation and official source links |
| [Source Manifest](data/source_manifest.csv) | Structured data provenance |
| [FINAL_CHECKLIST.md](FINAL_CHECKLIST.md) | Final execution, numerical and document checks |
| [Requirements](requirements.txt) | Research environment dependencies |
| [Development Requirements](requirements-dev.txt) | Optional development dependencies |

---

## Author

**Sajag Silwal**

Master of Finance<br>
Peking University HSBC Business School (PHBS)

[GitHub](https://github.com/sajagsilwal123)

---

<div align="center">

<sub>Development Economics · Empirical Research · Reproducible Analysis</sub>

</div>
