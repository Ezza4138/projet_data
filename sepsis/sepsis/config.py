from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_RAW = BASE_DIR / "data" / "raw"
DATA_PROCESSED = BASE_DIR / "data" / "processed"
DATA_CLEANED = BASE_DIR / "data" / "cleaned"
SEPSIS_PARQUET = DATA_CLEANED / "sepsis_propre.parquet"