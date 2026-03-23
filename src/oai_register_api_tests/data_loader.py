from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .paths import PROJECT_ROOT


def load_json(path: str | Path) -> Any:
    file_path = Path(path)
    if not file_path.is_absolute():
        file_path = PROJECT_ROOT / file_path

    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)

