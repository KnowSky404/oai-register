from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT_DIR = Path(__file__).resolve().parents[1]


def load_json(path: str | Path) -> Any:
    file_path = Path(path)
    if not file_path.is_absolute():
        file_path = ROOT_DIR / file_path

    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)

