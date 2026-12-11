# Data sources and provenance

This file documents the sources used by the Nepal remittance research project. The fixed analytical study period is **1993–2023**. The source input grid retains 1991–1992 for transformations and lag validation. Periods below distinguish the range requested from providers from the non-missing years present in the repository’s extracted CSVs.

## 1. World Bank

The project uses annual Nepal observations from the World Development Indicators (WDI). The API requests in the manifest ask for 1991–2023 using WDI source 2. The extracted file contains non-missing remittance observations from 1993 onward; the other four series have non-missing values for 1991–2023.

| WDI dataset / indicator | Code | Unit in the extracted data | Non-missing years | Official indicator page | Direct API response |
|---|---|---|---|---|---|
| Personal remittances, received (% of GDP) | `BX.TRF.PWKR.DT.GD.ZS` | % of GDP | 1993–2023 | [World Bank indicator](https://data.worldbank.org/indicator/BX.TRF.PWKR.DT.GD.ZS?locations=NP) | [Nepal API, source 2, 1991–2023](https://api.worldbank.org/v2/country/NPL/indicator/BX.TRF.PWKR.DT.GD.ZS?source=2&date=1991:2023&format=json&per_page=100&footnote=y&page=1) |
| Gross fixed capital formation (% of GDP) | `NE.GDI.FTOT.ZS` | % of GDP | 1991–2023 | [World Bank indicator](https://data.worldbank.org/indicator/NE.GDI.FTOT.ZS?locations=NP) | [Nepal API, source 2, 1991–2023](https://api.worldbank.org/v2/country/NPL/indicator/NE.GDI.FTOT.ZS?source=2&date=1991:2023&format=json&per_page=100&footnote=y&page=1) |
| Manufacturing, value added (% of GDP) | `NV.IND.MANF.ZS` | % of GDP | 1991–2023 | [World Bank indicator](https://data.worldbank.org/indicator/NV.IND.MANF.ZS?locations=NP) | [Nepal API, source 2, 1991–2023](https://api.worldbank.org/v2/country/NPL/indicator/NV.IND.MANF.ZS?source=2&date=1991:2023&format=json&per_page=100&footnote=y&page=1) |
| Manufacturing, value added (annual % growth) | `NV.IND.MANF.KD.ZG` | Annual real % growth | 1991–2023 | [World Bank indicator](https://data.worldbank.org/indicator/NV.IND.MANF.KD.ZG?locations=NP) | [Nepal API, source 2, 1991–2023](https://api.worldbank.org/v2/country/NPL/indicator/NV.IND.MANF.KD.ZG?source=2&date=1991:2023&format=json&per_page=100&footnote=y&page=1) |
| GDP growth (annual %) | `NY.GDP.MKTP.KD.ZG` | Annual real % growth | 1991–2023 | [World Bank indicator](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG?locations=NP) | [Nepal API, source 2, 1991–2023](https://api.worldbank.org/v2/country/NPL/indicator/NY.GDP.MKTP.KD.ZG?source=2&date=1991:2023&format=json&per_page=100&footnote=y&page=1) |

The API endpoint template is `https://api.worldbank.org/v2/country/NPL/indicator/{indicator_code}?source=2&date=1991:2023&format=json&per_page=100&footnote=y&page=1`. WDI indicator definitions are also retrieved through `https://api.worldbank.org/v2/indicator/{indicator_code}?format=json`. See the [World Bank Indicators API documentation](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation).

## 2. Penn World Table and FRED

Capital stock is taken from the FRED series associated with Penn World Table (PWT) 11.0. The project extraction contains Nepal observations for 1991–2023; the source series and PWT cross-check cover 1960–2023.

| Dataset | Variable or series | Description and unit | Official database / download |
|---|---|---|---|
| Penn World Table 11.0 | `rnna` | Capital stock at constant 2021 national prices; million 2021 US dollars | [PWT project page](https://www.rug.nl/ggdc/productivity/pwt/), [Dataverse record (DOI 10.34894/FABVLR)](https://doi.org/10.34894/FABVLR), [catalog API](https://dataverse.nl/api/datasets/:persistentId/?persistentId=doi:10.34894/FABVLR), [PWT 11.0 workbook download](https://dataverse.nl/api/access/datafile/554105) |
| FRED capital-stock series for Nepal | `RKNANPNPA666NRUG` | Annual capital stock; millions of 2021 US dollars; not seasonally adjusted | [FRED series page](https://fred.stlouisfed.org/series/RKNANPNPA666NRUG), [direct CSV](https://fred.stlouisfed.org/graph/fredgraph.csv?id=RKNANPNPA666NRUG) |

PWT 11.0 variable `rnna` is used to check the FRED capital-stock series. The analytic extract is in [capital_stock.csv](data/extracted/capital_stock.csv).

## 3. Nepal Rastra Bank

### Sectoral credit datasets

The annual and monthly sector-wise credit workbooks provide outstanding credit by reported economic sector and institution group. The extracted institution groups cover Class A commercial banks, Class B development banks, Class C finance companies, and aggregates where published. Original values are in rupees millions.

| Dataset | Official download / archive | Coverage represented in the extracted rows | Frequency and worksheets |
|---|---|---|---|
| Annual sector-wise loans to BFIs | [NRB Excel workbook](https://www.nrb.org.np/contents/uploads/2026/09/Loan-to-the-BFIs-Sectorwise.xlsx) · [Financial-sector database](https://www.nrb.org.np/database-on-nepalese-economy/financial-sector/) | July 2003–July 2023; 21 annual July source periods | Annual July observations. Worksheets: `Sectorwise Credit_CBs`, `Sectorwise Credit_DBs`, `Sectorwise Credit_FCs`. |
| Monthly sector-wise loans to BFIs | [NRB Excel workbook](https://www.nrb.org.np/contents/uploads/2026/09/Loans-of-the-BFIs-Sectorwise-DDD.xlsx) · [Monthly statistics archive](https://www.nrb.org.np/category/monthly-statistics/?department=bfr) | July observations for 2009–2023; 15 distinct reporting years (original period labels include spelling variants) | The source is a monthly series, but the repository extraction contains July snapshots rather than a complete month-by-month panel. Worksheets: `Sect_CBs`, `Sect_DBs`, `Sect_FCs`, `Sect_creditTotal`. |
| Banking and Financial Statistics workbooks used for direct C10 extraction | [Mid-July 2021 Excel](https://www.nrb.org.np/contents/uploads/2021/08/Ashadh-2078-2.xlsx) · [mid-July 2022 Excel](https://www.nrb.org.np/contents/uploads/2022/08/Ashar2079_Publish.xlsx) · [mid-July 2023 Excel](https://www.nrb.org.np/contents/uploads/2023/08/Asar_2080_Publish.xlsx) | Mid-July 2021–2023 | C10 worksheets contain the direct manufacturing and total-credit rows; the 2023 workbook also supplies the C7 cross-check. Exact cells and bank scope are recorded in the extraction CSVs and manifest. |
| Historical and current banking statistics | [Banking and Financial Statistics archive](https://www.nrb.org.np/category/banking-and-financial-statistics/) · [Statistics data links](https://www.nrb.org.np/departments/statistics-data-links/) | Publication references listed below; selected source tables are also represented in the extracted sectoral-credit CSV | Reporting dates and institution coverage are identified in each publication and the source manifest. |

Annual and monthly workbook entries, source periods, worksheet names, cell locations and institution scopes are recorded in [nrb_sectoral_credit.csv](data/extracted/nrb_sectoral_credit.csv). Direct C10 manufacturing extracts for mid-July 2021–2023 are recorded in [nrb_manufacturing_credit.csv](data/extracted/nrb_manufacturing_credit.csv) and the matching Class A subset in [nrb_manufacturing_credit_class_a.csv](data/extracted/nrb_manufacturing_credit_class_a.csv). These series use the NRB-reported “Manufacturing (Producing) Related” row and matching reported total; classification detail is linked below.

NRB supporting metadata: [Database Description workbook](https://www.nrb.org.np/contents/uploads/2022/07/Database-Description-for-public.xlsx) and [General Information note](https://www.nrb.org.np/contents/uploads/2022/07/General-Information.docx). The latter documents NRB’s mid-June to mid-July reporting-date convention.

### Candidate historical manufacturing observations

A provisional bank-level extraction for 2015–2020 is retained in [data/candidates/nrb_historical_manufacturing_credit.csv](data/candidates/nrb_historical_manufacturing_credit.csv). It records the reported manufacturing and total-credit rows, named bank columns, source URLs and printed/PDF page references. The extraction code is in [src/nrb_credit.py](src/nrb_credit.py).

**Historical classification comparability remains pending researcher review.** The final audit reproduced all 169 candidate rows from official PDFs matching the recorded original checksums, including reporting-bank coverage and arithmetic checks. The manifest retains the `candidate` role and `pending_final_verification` status, with source-value verification recorded separately. These observations remain excluded from accepted analytical data, classification decisions and regression samples; numerical agreement alone does not approve their historical classification.

| Source year | Candidate PDF pages | Printed pages | Leading Class A columns per page |
|---|---|---|---|
| 2015 | 37–38 | 36–37 | 20, 10 |
| 2016 | 34–35 | 36–37 | 19, 9 |
| 2017 | 33–35 | 31–33 | 12, 12, 4 |
| 2018 | 32–34 | 31–33 | 12, 12, 4 |
| 2019 | 33–36 | 31–34 | 9, 9, 9, 1 |
| 2020 | 33–36 | 31–34 | 6, 7, 7, 7 |

### Historical NRB PDF publications

All PDF publication URLs used as historical NRB references are listed below. “Not specified in manifest” means the source ledger does not record a table or page locator for that publication.

| Publication | Recorded use and table / page reference |
|---|---|
| [Mobilizing Remittances for Productive Use: A Policy-Oriented Approach (2008)](https://www.nrb.org.np/contents/uploads/2019/12/NRB_Working_Paper-NRB-WP-04-Apr_2008_Mobilizing_Remittances_for_Productive_Use__A-Policy-Oriented_Approach-Bhubanesh_Pant.pdf) | PDF p.10, formal-channel context; no numerical values transcribed. |
| [Official 2079 Statistical Reporting Definitions / Unified Directives](https://www.nrb.org.np/contents/uploads/2023/02/Circular-No-9-ABC-Unified-Directives-2079.pdf) | Reporting Form 3.1, printed pp.100–101; PDF pp.290–291. |
| [Banking and Financial Statistics, July 2013](https://www.nrb.org.np/contents/uploads/2019/12/Banking_and_Financial_Statistics-No_59-July-2013.pdf) | Historical “Manufacturing (Producing) Related” label; specific table/page not recorded in manifest. |
| [Monthly Statistics, mid-July 2014](https://www.nrb.org.np/contents/uploads/2019/12/Monthly_Statistics-2071-03-Mid-July-2014.pdf) | Last inspected pre-change direct-category report; specific table/page not recorded in manifest. |
| [Monthly Statistics, mid-July 2015](https://www.nrb.org.np/contents/uploads/2019/12/Monthly_Statistics-2072-03-Mid-July-2015.pdf) | Revised broader sector heading and historical table; specific table/page not recorded in manifest. |
| [Annual Bank Supervision Report 2015](https://www.nrb.org.np/contents/uploads/2019/12/Annual_Reports-Annual_Bank_Supervision_Report_2015-new.pdf) | Table 3-1, printed p.21 / PDF p.28; Class A loan shares and the reporting-category notes. |
| [Banking and Financial Statistics, July 2016](https://www.nrb.org.np/contents/uploads/2019/12/Monthly_Statistics-2073-03-Mid-July-2016.pdf) | Sectorwise components and total, printed pp.11–12 / PDF pp.13–14; the mid-July 2014 column is recorded in the historical cross-check CSV. |
| [Banking and Financial Statistics, July 2017](https://www.nrb.org.np/contents/uploads/2019/12/Asar-2074.pdf) | Historical sector-label reference; specific table/page not recorded in manifest. |
| [Annual Bank Supervision Report 2017](https://www.nrb.org.np/contents/uploads/2019/12/Annual_Reports-Annual_Bank_Supervision_Report_2017.pdf) | Table 3-1, printed p.19 / PDF p.26; rows 4–6 and the 2010–2017 columns. This is the report cited by the reconciliation file. |
| [Banking and Financial Statistics, July 2018](https://www.nrb.org.np/contents/uploads/2019/12/Asar_2075.pdf) | Historical sector-label reference; specific table/page not recorded in manifest. |
| [Banking and Financial Statistics, July 2019](https://www.nrb.org.np/contents/uploads/2020/11/Asar_2076-Mid-Jul-2019.pdf) | Historical sector-label reference; specific table/page not recorded in manifest. |
| [Monthly Statistics, July 2020](https://www.nrb.org.np/contents/uploads/2020/08/Monthly-Statistics-_-2077_03-July-2020.pdf) | Revised sector heading; the reconciliation file references printed p.12, row 4, column 5. |
| [Financial Stability Report 2022/23](https://www.nrb.org.np/contents/uploads/2024/06/FSR-2022_23-2.pdf) | Figure 2.10, p.27; Class A institution counts used to identify the 2021–2023 bank columns. |

## 4. Supplementary sources

- **National Statistics Office, Nepal Statistical Yearbook 2023:** [official publication PDF](https://giwmscdnone.gov.np/media/pdf_upload/Nepal%20Statistical%20Year%20book%202023_e3ovoqz.pdf). Table 14.4, printed pp.305–306 / PDF pp.322–323, covers 2011–2023. The publication is a reference only; no cells were transcribed into the research data.
- **Nepal Standard Industrial Classification (NSIC) activity definitions:** [NSO classification page](https://ec.nsonepal.gov.np/html/nsic.html). This URL is recorded as a classification reference, but retrieval failed in the source manifest; no NSIC crosswalk or additional numerical dataset is used.
- The source manifest does not identify another supplementary official numerical dataset used in the analysis.

## 5. Data storage policy

After the relevant contents have been successfully extracted, validated and converted into structured CSV datasets, original PDFs, Excel workbooks and API responses are temporary inputs and are not permanently stored in the working repository. Validated CSV data and the source manifest retain extracted values, source URLs, checksums and available extraction references. The extraction notebook downloads refreshed inputs into temporary storage and compares them with the retained research vintage before accepting verification metadata.

Refresh retries temporary download failures with bounded timeouts and backoff. An unavailable FRED web metadata page does not block numerical verification against the official PWT workbook. A PWT fallback may verify identical capital-stock values while the retained FRED provenance and CSV stay unchanged.

The default workflow reuses validated CSVs. When `REFRESH_SOURCE_DATA = True`, downloads and candidate extracts stay in a temporary directory. Candidates are compared with the retained CSVs before source verification metadata is accepted. A changed observation, failed extraction or unavailable required source stops refresh and preserves the established research vintage; original publications and candidate files are removed when the temporary stage closes.

## 6. Source traceability

The [source manifest](data/source_manifest.csv) links source IDs to institution, publication or dataset, original and resolved URLs, checksums, coverage, extracted files, worksheets, cell references, verification state and notes.

Relevant extracted data and classification records:

- [World Bank observations](data/extracted/world_bank.csv)
- [Capital-stock observations](data/extracted/capital_stock.csv)
- [NRB sectoral-credit observations](data/extracted/nrb_sectoral_credit.csv)
- [Historical NRB credit cross-check](data/extracted/nrb_historical_credit_crosscheck.csv)
- [NRB credit classification audit](data/nrb_credit_classification_audit.csv)
- [NRB credit year reconciliation](data/nrb_credit_year_reconciliation.csv)
- [NRB manufacturing classification metadata](data/nrb_manufacturing_classification.csv)
- [Validated annual research dataset](data/processed/annual_nepal_data.csv)
