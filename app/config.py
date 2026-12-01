from datetime import datetime
from pathlib import Path

VERSION = "5.1.0"

BUILD = datetime.now().strftime("%Y%m%d")

BASE_DIR = Path(__file__).resolve().parent.parent

OUTPUT_DIR = BASE_DIR / "data" / "output"

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

OUTPUT_FILE = (
    OUTPUT_DIR /
    "DALMAS_V5_MVP.xlsx"
)