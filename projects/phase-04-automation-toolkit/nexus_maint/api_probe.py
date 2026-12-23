"""REST API & TLS expiry probes with exponential backoff, jitter, and Retry-After support."""

from __future__ import annotations

import random
import socket
import ssl
import time
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from urllib.parse import urlparse

RETRYABLE_CODES = {429, 502, 503, 504}


@dataclass(frozen=True)
class ProbeResult:
    name: str
    url: str
    ok: bool
    status_code: int | None
    attempts: int
    latency_ms: float
    error: str | None = None

    def to_dict(self) -> dict:
        return asdict(self)


def probe_endpoint(
    name: str,
    url: str,
    *,
    expected_status: int = 200,
    timeout_s: float = 5.0,
    max_retries: int = 2,
    base_delay_s: float = 0.25,
) -> ProbeResult:
    start = time.monotonic()
    last_status: int | None = None
    last_error: str | None = None

    for attempt in range(1, max_retries + 2):
        req = urllib.request.Request(url, method="GET", headers={"User-Agent": "nexus-maint/0.1"})
        try:
            with urllib.request.urlopen(req, timeout=timeout_s) as resp:
                last_status = resp.status
                elapsed = (time.monotonic() - start) * 1000.0
                if resp.status == expected_status:
                    return ProbeResult(name, url, True, resp.status, attempt, round(elapsed, 2))
                last_error = f"Expected HTTP {expected_status}, got {resp.status}"
                if resp.status not in RETRYABLE_CODES:
                    return ProbeResult(name, url, False, resp.status, attempt, round(elapsed, 2), last_error)
                retry_after = 0.0
        except urllib.error.HTTPError as exc:
            last_status = exc.code
            last_error = f"HTTP {exc.code}: {exc.reason}"
            if exc.code not in RETRYABLE_CODES:
                elapsed = (time.monotonic() - start) * 1000.0
                return ProbeResult(name, url, False, exc.code, attempt, round(elapsed, 2), last_error)
            ra_raw = exc.headers.get("Retry-After") if exc.headers else None
            try:
                retry_after = min(float(ra_raw), 10.0) if ra_raw else 0.0
            except ValueError:
                retry_after = 0.0
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_error = str(exc)
            retry_after = 0.0

        if attempt <= max_retries:
            delay = max(retry_after, (base_delay_s * (2 ** (attempt - 1))) + random.uniform(0.0, 0.05))
            time.sleep(delay)

    elapsed = (time.monotonic() - start) * 1000.0
    return ProbeResult(name, url, False, last_status, max_retries + 1, round(elapsed, 2), last_error)


def check_tls_days_remaining(url: str, timeout_s: float = 5.0) -> int | None:
    """Return days until TLS leaf cert expires, or None for non-HTTPS URLs."""
    parsed = urlparse(url)
    if parsed.scheme != "https" or not parsed.hostname:
        return None
    port = parsed.port or 443
    ctx = ssl.create_default_context()
    with socket.create_connection((parsed.hostname, port), timeout=timeout_s) as sock:
        with ctx.wrap_socket(sock, server_hostname=parsed.hostname) as ssock:
            cert = ssock.getpeercert()
    not_after = cert.get("notAfter") if cert else None
    if not not_after:
        return None
    expiry = datetime.strptime(not_after, "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
    return (expiry - datetime.now(timezone.utc)).days
