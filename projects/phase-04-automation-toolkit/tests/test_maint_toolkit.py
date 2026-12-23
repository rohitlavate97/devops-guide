#!/usr/bin/env python3
"""Automated unit & integration tests for Phase 04 Automation Toolkit."""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from nexus_maint import alerting, api_probe, backup, config  # noqa: E402


class TestMaintenanceToolkit(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="nexus-p4-test-"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_config_loads_toml_and_json(self) -> None:
        toml_cfg = config.load_config(ROOT / "config/maintenance.toml")
        self.assertEqual(toml_cfg["backup"]["retention_keep"], 7)

        jpath = self.tmp / "cfg.json"
        jpath.write_text(json.dumps({"ok": True}), encoding="utf-8")
        self.assertTrue(config.load_config(jpath)["ok"])

    def test_backup_verify_tamper_detection_and_retention(self) -> None:
        src = self.tmp / "app_cfg"
        src.mkdir()
        (src / "app.yml").write_text("port: 8081\n", encoding="utf-8")
        bdir = self.tmp / "backups"

        r1 = backup.create_backup([src], bdir, prefix="test", retention_keep=2, verify_restore=True)
        self.assertTrue(r1.restore_verified)
        self.assertEqual(r1.file_count, 1)
        time.sleep(1.05)  # Distinct UTC second timestamp
        r2 = backup.create_backup([src], bdir, prefix="test", retention_keep=2, verify_restore=True)
        time.sleep(1.05)
        r3 = backup.create_backup([src], bdir, prefix="test", retention_keep=2, verify_restore=True)
        self.assertEqual(len(r3.pruned), 1)
        self.assertFalse(r1.archive_path.exists())
        self.assertTrue(r2.archive_path.exists())
        self.assertTrue(r3.archive_path.exists())

        # Tamper with checksum -> verify_backup MUST fail!
        r3.checksum_path.write_text("0" * 64 + f"  {r3.archive_path.name}\n", encoding="utf-8")
        ok, _ = backup.verify_backup(r3.archive_path, r3.checksum_path)
        self.assertFalse(ok)

    def test_api_probe_retries_transient_503_then_succeeds(self) -> None:
        calls = {"n": 0}

        class FlakyHandler(BaseHTTPRequestHandler):
            def log_message(self, format: str, *args) -> None:  # noqa: A002
                return

            def do_GET(self) -> None:  # noqa: N802
                calls["n"] += 1
                if calls["n"] < 2:
                    self.send_response(503)
                    self.send_header("Retry-After", "0")
                    self.end_headers()
                    return
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b'{"status":"ok"}')

        srv = ThreadingHTTPServer(("127.0.0.1", 0), FlakyHandler)
        t = threading.Thread(target=srv.serve_forever, daemon=True)
        t.start()
        try:
            port = srv.server_address[1]
            res = api_probe.probe_endpoint("flaky", f"http://127.0.0.1:{port}/health", max_retries=2, base_delay_s=0.05)
            self.assertTrue(res.ok)
            self.assertEqual(res.status_code, 200)
            self.assertEqual(res.attempts, 2)
        finally:
            srv.shutdown()
            srv.server_close()

    def test_alert_deduplication_cooldown(self) -> None:
        sf = self.tmp / "alerts.json"
        self.assertTrue(alerting.should_send_alert("disk-high", sf, cooldown_seconds=600, now=1000.0))
        self.assertFalse(alerting.should_send_alert("disk-high", sf, cooldown_seconds=600, now=1200.0))
        self.assertTrue(alerting.should_send_alert("disk-high", sf, cooldown_seconds=600, now=1601.0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
