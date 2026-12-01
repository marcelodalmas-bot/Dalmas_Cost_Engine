import os

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_PATH = Path(
    os.getenv(
        "DALMAS_DB",
        BASE_DIR / "dalmas.db"
    )
)

FOTOS_PATH = Path(
    os.getenv(
        "DALMAS_FOTOS",
        BASE_DIR / "data" / "fotos"
    )
)

RELATORIOS_PATH = Path(
    os.getenv(
        "DALMAS_RELATORIOS",
        BASE_DIR / "relatorios"
    )
)

MODELOS_PATH = Path(
    os.getenv(
        "DALMAS_MODELOS",
        BASE_DIR / "data" / "modelos"
    )
)