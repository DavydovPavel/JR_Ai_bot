from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
ASSETS_DIR = BASE_DIR / "assets"

def asset_path(filename: str) -> str:
    return str(ASSETS_DIR / filename)