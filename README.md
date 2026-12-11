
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

An empirical research project on remittances, capital accumulation and structural transformation in Nepal, using a reproducible Python notebook workflow.

**Research area:** Development Economics · **Country:** Nepal

**Study period:** 1993–2023 · **Frequency:** Annual

Data providers: World Bank WDI, Penn World Table/FRED and Nepal Rastra Bank. Nepal’s National Statistics Office provides supplementary publication and classification references. See [DATA_SOURCES.md](DATA_SOURCES.md) for detailed sources.

## Repository structure

```text
src/
  data_extraction.ipynb
  data_cleaning.ipynb
  preliminary_analysis.ipynb
  config.py
  nrb_credit.py
data/
  candidates/
  extracted/
  processed/
  source_manifest.csv
outputs/
requirements.txt
requirements-dev.txt
ruff.toml
README.md
DATA_SOURCES.md
```

## Notebook workflow

1. [Extract source data](src/data_extraction.ipynb)
2. [Clean and validate data](src/data_cleaning.ipynb)
3. [Run preliminary analysis](src/preliminary_analysis.ipynb)

Run the notebooks in order. The extraction notebook uses the retained CSV datasets by default; set `REFRESH_SOURCE_DATA = True` in its setup cell to retrieve and validate updated source data. Refresh stops for review if official observations differ from the retained research vintage.

## Installation and execution

Use Python 3.13.

```bash
git clone https://github.com/sajagsilwal123/nepal-remittance-capital-accumulation.git
cd nepal-remittance-capital-accumulation
python3 -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
jupyter lab
```

Open the notebooks in JupyterLab, select the virtual environment’s Python kernel, and run them in the order above.

For code formatting checks, install `requirements-dev.txt`, then run `ruff check src` and `ruff format --check src`.

## Author

**Sajag Silwal** · Peking University HSBC Business School (PHBS)
