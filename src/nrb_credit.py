"""Extract the published Class A manufacturing rows from historical NRB PDFs."""

import re
from decimal import Decimal
from pathlib import Path

import pandas as pd
from pypdf import PdfReader

# PDF page and number of leading Class A columns; the final page also contains
# development banks, which must not enter the commercial-bank denominator.
HISTORICAL_PAGES = {
    2015: [(37, 20), (38, 10)],
    2016: [(34, 19), (35, 9)],
    2017: [(33, 12), (34, 12), (35, 4)],
    2018: [(32, 12), (33, 12), (34, 4)],
    2019: [(33, 9), (34, 9), (35, 9), (36, 1)],
    2020: [(33, 6), (34, 7), (35, 7), (36, 7)],
}
NUMBER = re.compile(r"\d[\d,]*\.\d{2}")


def extract_historical_credit(path: Path, year: int, source_url: str) -> pd.DataFrame:
    """Read matched bank columns and verify their sector arithmetic and coverage.

    Normal PDF extraction supplies rotated bank names. Layout extraction supplies
    numeric column positions; it intentionally omits the rotated headings. Empty
    source cells are never used as manufacturing values or total-credit values.
    """
    reader = PdfReader(path)
    notes = next(
        (
            page.extract_text()
            for page in reader.pages[:5]
            if "Data available , out of total number" in (page.extract_text() or "")
        ),
        None,
    )
    if notes is None:
        raise ValueError(f"{year}: reporting-bank coverage notes not found in the original PDF.")
    reported_count = int(re.search(r"Data available , out of total number\s+(\d+)", notes)[1])
    licensed_count = int(re.search(r"Total Number of Licensed BFIs\*?\s+(\d+)", notes)[1])
    if reported_count != licensed_count:
        raise ValueError(f"{year}: not all licensed commercial banks report; inspect coverage.")
    records = []
    for pdf_page, bank_count in HISTORICAL_PAGES[year]:
        page = reader.pages[pdf_page - 1]
        text = page.extract_text()
        if not re.search(rf"Mid-July,?\s*{year}", text, re.IGNORECASE):
            raise ValueError(f"{year}, PDF p.{pdf_page}: reporting date does not match.")
        lines = page.extract_text(extraction_mode="layout").splitlines()
        manufacturing_line = next(
            line for line in lines if line.strip().startswith("Manufacturing (Producing) Related")
        )
        total_line = next(line for line in lines if line.strip().startswith("TOTAL sectorwise"))
        manufacturing = list(NUMBER.finditer(manufacturing_line))
        totals = list(NUMBER.finditer(total_line))
        if min(len(manufacturing), len(totals)) < bank_count:
            raise ValueError(f"{year}, PDF p.{pdf_page}: a required credit value is missing.")
        heading = text.split("BFI Name", 1)[1]
        if heading.lstrip().startswith("Sector Wise"):
            heading = re.split(r"\n[\d,]+\.\d{2}", heading.split("\nTotal\n", 1)[1], maxsplit=1)[0]
        else:
            heading = heading.split("Sector Wise", 1)[0]
        banks = [line.strip() for line in heading.splitlines() if line.strip()][:bank_count]
        if len(banks) != bank_count:
            raise ValueError(f"{year}, PDF p.{pdf_page}: bank headings are incomplete.")
        start = next(i for i, line in enumerate(lines) if line.strip() == "Sector Wise") + 1
        sector_lines = [
            line for line in lines[start : lines.index(total_line)] if re.search(r"[A-Za-z]", line)
        ]
        if len(sector_lines) != 15:
            raise ValueError(f"{year}, PDF p.{pdf_page}: sector table structure changed.")
        sector_sums = [Decimal(0) for _ in banks]
        for line in sector_lines:
            for match in NUMBER.finditer(line):
                column = min(range(len(totals)), key=lambda i: abs(totals[i].end() - match.end()))
                if column < bank_count:
                    if abs(totals[column].end() - match.end()) > 10:
                        raise ValueError(f"{year}, PDF p.{pdf_page}: ambiguous numeric alignment.")
                    sector_sums[column] += Decimal(match.group().replace(",", ""))
        for column, bank in enumerate(banks):
            if abs(manufacturing[column].end() - totals[column].end()) > 2:
                raise ValueError(f"{year}, {bank}: numerator and denominator columns differ.")
            numerator = Decimal(manufacturing[column].group().replace(",", ""))
            denominator = Decimal(totals[column].group().replace(",", ""))
            difference = sector_sums[column] - denominator
            if not 0 < numerator < denominator or abs(difference) > Decimal("0.10"):
                raise ValueError(
                    f"{year}, {bank}: invalid amounts or sector total does not reconcile."
                )
            records.append(
                {
                    "year": year,
                    "source_period": f"Mid-July {year}",
                    "bank_name": bank,
                    "institution_scope": "Class A commercial banks",
                    "manufacturing_credit_npr_million": str(numerator),
                    "total_credit_npr_million": str(denominator),
                    "reported_sector_sum_npr_million": str(sector_sums[column]),
                    "sector_sum_minus_total_npr_million": str(difference),
                    "raw_unit": "NPR million",
                    "source_id": f"nrb_banking_statistics_july{year}",
                    "source_url": source_url,
                    "pdf_page": pdf_page,
                    "printed_page": text.strip().splitlines()[-1],
                    "manufacturing_row": "Manufacturing (Producing) Related",
                    "total_row": "TOTAL sectorwise",
                    "bank_column": column + 1,
                }
            )
    frame = pd.DataFrame(records)
    if len(frame) != reported_count or frame.bank_name.duplicated().any():
        raise ValueError(f"{year}: bank columns do not match the report's Class A count.")
    if frame.bank_name.iloc[0] != "NBL" or frame.bank_name.iloc[-1] != "Sanima":
        raise ValueError(f"{year}: unexpected Class A table boundaries.")
    return frame
