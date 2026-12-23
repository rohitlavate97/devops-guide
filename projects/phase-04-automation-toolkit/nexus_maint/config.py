"""Safe multi-format config loader (TOML via stdlib tomllib, JSON, optional YAML via safe_load)."""

from __future__ import annotations

import json
import tomllib
from pathlib import Path
from typing import Any


def load_config(path: str | Path) -> dict[str, Any]:
    cfg_path = Path(path)
    if not cfg_path.is_file():
        raise FileNotFoundError(f"Config file not found: {cfg_path}")

    suffix = cfg_path.suffix.lower()
    raw = cfg_path.read_text(encoding="utf-8")

    if suffix == ".toml":
        return tomllib.loads(raw)
    if suffix == ".json":
        data = json.loads(raw)
        if not isinstance(data, dict):
            raise ValueError("JSON config root must be an object")
        return data
    if suffix in (".yaml", ".yml"):
        try:
            import yaml  # type: ignore
        except ImportError as exc:
            raise RuntimeError(
                "PyYAML is required for YAML configs (`uv add PyYAML`). Use .toml or .json for zero-dep runs."
            ) from exc
        data = yaml.safe_load(raw)  # NEVER use yaml.load()!
        if not isinstance(data, dict):
            raise ValueError("YAML config root must be a mapping")
        return data

    raise ValueError(f"Unsupported config format: {suffix}")
