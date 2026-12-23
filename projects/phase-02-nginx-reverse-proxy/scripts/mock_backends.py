#!/usr/bin/env python3
"""Zero-dependency Python HTTP simulator for local Phase 02 reverse-proxy testing.

Launches:
  - order-01 on 127.0.0.1:8081
  - order-02 on 127.0.0.1:8082
  - catalog-01 on 127.0.0.1:8083
Useful when Maven/JDK isn't booted locally; echoes forwarded headers as JSON.
"""

from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def make_handler(service: str, instance: str, port: int):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args) -> None:  # noqa: A002
            return  # keep console clean

        def do_GET(self) -> None:  # noqa: N802
            payload = {
                "service": service,
                "instance": instance,
                "port": port,
                "path": self.path,
                "x_forwarded_proto": self.headers.get("X-Forwarded-Proto"),
                "x_real_ip": self.headers.get("X-Real-IP"),
                "x_request_id": self.headers.get("X-Request-ID"),
            }
            if self.path.startswith("/actuator/health"):
                payload = {"status": "UP", "instance": instance}
            body = json.dumps(payload).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    return Handler


def start_cluster(ports: tuple[int, int, int] = (8081, 8082, 8083)):
    specs = [
        ("order-service", "order-01", ports[0]),
        ("order-service", "order-02", ports[1]),
        ("catalog-service", "catalog-01", ports[2]),
    ]
    servers = []
    threads = []
    for svc, inst, port in specs:
        srv = ThreadingHTTPServer(("127.0.0.1", port), make_handler(svc, inst, port))
        t = threading.Thread(target=srv.serve_forever, daemon=True)
        t.start()
        servers.append(srv)
        threads.append(t)
    return servers


def main() -> None:
    servers = start_cluster()
    print("Mock NexusFlow backends listening on 127.0.0.1:8081, 8082, 8083 (Ctrl+C to stop)")
    try:
        threading.Event().wait()
    except KeyboardInterrupt:
        for s in servers:
            s.shutdown()


if __name__ == "__main__":
    main()
