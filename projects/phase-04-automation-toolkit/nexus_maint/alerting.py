"""Alert dispatcher with file-backed deduplication/cooldown and secret-safe JSON payloads."""

from __future__ import annotations

import json
import time
import urllib.request
from pathlib import Path


def should_send_alert(key: str, state_file: Path, cooldown_seconds: int = 1800, *, now: float | None = None) -> bool:
    ts = now if now is not None else time.time()
    state: dict[str, float] = {}
    if state_file.is_file():
        try:
            state = json.loads(state_file.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            state = {}

    last_sent = float(state.get(key, 0.0))
    if (ts - last_sent) < cooldown_seconds:
        return False

    state[key] = ts
    state_file.parent.mkdir(parents=True, exist_ok=True)
    tmp = state_file.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2), encoding="utf-8")
    tmp.replace(state_file)
    return True


def send_webhook(url: str, payload: dict, *, timeout_s: float = 5.0, dry_run: bool = False) -> bool:
    if dry_run or not url:
        return True
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        method="POST",
        headers={"Content-Type": "application/json", "User-Agent": "nexus-maint/0.1"},
    )
    with urllib.request.urlopen(req, timeout=timeout_s) as resp:
        return 200 <= resp.status < 300
