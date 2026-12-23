#!/usr/bin/env python3
"""Automated unit & integration tests for Phase 02 Nginx Reverse Proxy project."""

from __future__ import annotations

import ipaddress
import json
import sys
import unittest
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import mock_backends  # noqa: E402
import test_nginx_config  # noqa: E402


class TestNginxProject(unittest.TestCase):
    def test_static_nginx_and_spring_config(self) -> None:
        errors = test_nginx_config.validate_project(ROOT)
        self.assertEqual(errors, [], f"Static validation errors: {errors}")

    def test_balanced_braces_checker(self) -> None:
        errs = test_nginx_config.check_balanced_braces("server { listen 443 ssl; }", "t")
        self.assertEqual(errs, [])
        bad = test_nginx_config.check_balanced_braces("server { listen 443 ssl;", "t")
        self.assertTrue(bad)

    def test_nexusflow_vpc_cidr_non_overlapping(self) -> None:
        subnets = [
            ipaddress.ip_network("10.20.0.0/24"),   # public AZ-a
            ipaddress.ip_network("10.20.1.0/24"),   # public AZ-b
            ipaddress.ip_network("10.20.16.0/20"),  # private app/EKS AZ-a
            ipaddress.ip_network("10.20.32.0/20"),  # private app/EKS AZ-b
            ipaddress.ip_network("10.20.64.0/24"),  # private data AZ-a
            ipaddress.ip_network("10.20.65.0/24"),  # private data AZ-b
            ipaddress.ip_network("10.20.80.0/22"),  # future GPU/AI AZ-a
        ]
        vpc = ipaddress.ip_network("10.20.0.0/16")
        for s in subnets:
            self.assertTrue(s.subnet_of(vpc), f"{s} must lie inside {vpc}")
        for i, a in enumerate(subnets):
            for b in subnets[i + 1 :]:
                self.assertFalse(a.overlaps(b), f"CIDR overlap detected: {a} vs {b}")

    def test_mock_backends_round_trip_and_forwarded_headers(self) -> None:
        # Use ephemeral port 0 avoids colliding with anything running locally
        servers = mock_backends.start_cluster((0, 0, 0))
        try:
            p1, p2, p3 = [s.server_address[1] for s in servers]
            for port, expected_inst in [(p1, "order-01"), (p2, "order-02"), (p3, "catalog-01")]:
                req = urllib.request.Request(
                    f"http://127.0.0.1:{port}/api/v1/orders",
                    headers={
                        "X-Forwarded-Proto": "https",
                        "X-Real-IP": "203.0.113.42",
                        "X-Request-ID": "req-test-123",
                    },
                )
                with urllib.request.urlopen(req, timeout=3) as resp:
                    self.assertEqual(resp.status, 200)
                    data = json.loads(resp.read().decode("utf-8"))
                    self.assertEqual(data["instance"], expected_inst)
                    self.assertEqual(data["x_forwarded_proto"], "https")
                    self.assertEqual(data["x_real_ip"], "203.0.113.42")
                    self.assertEqual(data["x_request_id"], "req-test-123")
        finally:
            for s in servers:
                s.shutdown()
                s.server_close()

    def test_nftables_rules_present(self) -> None:
        text = (ROOT / "firewall" / "nftables-edge.conf").read_text(encoding="utf-8")
        self.assertIn("policy drop;", text)
        self.assertIn("ipv6-icmp accept", text)
        self.assertIn("ct state established,related accept", text)
        self.assertIn("8081-8083", text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
