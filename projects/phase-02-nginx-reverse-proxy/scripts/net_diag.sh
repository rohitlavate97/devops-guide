#!/usr/bin/env bash
# net_diag.sh — Reusable Phase 02 L3->L7 network troubleshooting wrapper
set -Eeuo pipefail
IFS=$'\n\t'

HOST="${1:-}"
PORT="${2:-443}"
if [[ -z "${HOST}" ]]; then
  printf 'Usage: %s <hostname> [port]\n' "$(basename "$0")" >&2
  exit 2
fi

printf '=== NexusFlow Network Diagnostics: %s:%s ===\n' "${HOST}" "${PORT}"
if command -v dig >/dev/null 2>&1; then
  printf '\n[1] DNS (dig +short):\n'
  dig +short "${HOST}" A || true
  dig +short "${HOST}" AAAA || true
fi
if command -v ip >/dev/null 2>&1; then
  printf '\n[2] Local interfaces & default route:\n'
  ip -br addr show || true
  ip route show default || true
fi
if command -v ss >/dev/null 2>&1; then
  printf '\n[3] Listening TCP sockets:\n'
  ss -tlnp | head -n 20 || true
fi
if command -v curl >/dev/null 2>&1; then
  printf '\n[4] HTTP/TLS timing breakdown:\n'
  curl -sS --max-time 8 -o /dev/null -w \
    "code=%{http_code} dns=%{time_namelookup}s tcp=%{time_connect}s tls=%{time_appconnect}s ttfb=%{time_starttransfer}s total=%{time_total}s\n" \
    "https://${HOST}:${PORT}/healthz" || printf '(curl probe failed — check TLS/DNS/port)\n'
fi
if command -v openssl >/dev/null 2>&1; then
  printf '\n[5] TLS certificate dates & SAN:\n'
  echo | openssl s_client -connect "${HOST}:${PORT}" -servername "${HOST}" 2>/dev/null \
    | openssl x509 -noout -subject -issuer -dates -ext subjectAltName 2>/dev/null || printf '(TLS check unavailable)\n'
fi
