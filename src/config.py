"""Shared periods, source identifiers and retained-data validation."""

from hashlib import sha256
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
SOURCE_START, STUDY_START, STUDY_END = 1991, 1993, 2023
YEARS = list(range(SOURCE_START, STUDY_END + 1))
INDICATORS = {
    "R": "BX.TRF.PWKR.DT.GD.ZS",
    "I": "NE.GDI.FTOT.ZS",
    "M": "NV.IND.MANF.ZS",
    "gM": "NV.IND.MANF.KD.ZG",
    "GDP_growth": "NY.GDP.MKTP.KD.ZG",
}
# Descriptive figure input, kept outside the analytical dataset and model specifications.
REMITTANCE_USD_INDICATOR = "BX.TRF.PWKR.CD.DT"
INVESTMENT_USD_INDICATOR = "NE.GDI.FTOT.CD"
FRED_SERIES = "RKNANPNPA666NRUG"
FIGURE_DPI = 300


def file_digest(path: Path) -> str:
    """Return the SHA-256 of a retained dataset."""
    return sha256(path.read_bytes()).hexdigest()


def load_manifest(root: Path = ROOT) -> pd.DataFrame:
    """Load provenance with a unique source ID and explicit blank fields."""
    path = root / "data/source_manifest.csv"
    if not path.is_file():
        raise FileNotFoundError("Missing data/source_manifest.csv; restore the source manifest.")
    frame = pd.read_csv(path, keep_default_na=False)
    required = {
        "source_id",
        "extracted_file",
        "extracted_checksum",
        "status",
        "sha256",
        "local_filename",
    }
    if not required.issubset(frame.columns):
        raise ValueError(
            f"Source manifest is missing columns: {sorted(required - set(frame.columns))}"
        )
    if frame.source_id.eq("").any() or frame.source_id.duplicated().any():
        raise ValueError("Source manifest IDs must be nonempty and unique.")
    return frame.set_index("source_id")


def verified_dataset(source_id: str, manifest: pd.DataFrame, root: Path = ROOT) -> Path:
    """Verify a retained CSV linked to a source, without requiring removed originals."""
    if source_id not in manifest.index:
        raise ValueError(f"{source_id}: no provenance record; run source extraction first.")
    row = manifest.loc[source_id]
    if row.status != "verified":
        raise ValueError(f"{source_id}: source is not verified ({row.status}).")
    relative = row.extracted_file or row.local_filename
    if not relative or relative.startswith("data/raw/"):
        raise ValueError(f"{source_id}: no retained structured dataset is linked.")
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()) or path.suffix != ".csv":
        raise ValueError(f"{source_id}: expected a repository-relative CSV path.")
    if not path.is_file():
        raise FileNotFoundError(f"Missing {relative}; restore the retained CSV or refresh sources.")
    expected = row.extracted_checksum or row.sha256
    if not expected or file_digest(path) != expected:
        raise ValueError(f"{relative}: checksum mismatch; inspect changes before proceeding.")
    return path
