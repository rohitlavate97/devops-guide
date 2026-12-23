#!/usr/bin/env bash
# generate_dev_certs.sh — Generate local lab TLS certificate WITH proper SAN extension
# Production uses ACME / Let's Encrypt (certbot) or AWS ACM — NEVER self-signed!
set -Eeuo pipefail
IFS=$'\n\t'

DOMAIN="${1:-api.nexusflow.example}"
OUT_DIR="${2:-/etc/nginx/ssl}"

umask 0077
mkdir -p -- "${OUT_DIR}"

openssl req -x509 -nodes -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 \
  -days 30 \
  -keyout "${OUT_DIR}/${DOMAIN}.key" \
  -out "${OUT_DIR}/${DOMAIN}.crt" \
  -subj "/CN=${DOMAIN}/O=NexusFlow Lab" \
  -addext "subjectAltName=DNS:${DOMAIN},DNS:localhost,IP:127.0.0.1" \
  -addext "keyUsage=critical,digitalSignature" \
  -addext "extendedKeyUsage=serverAuth"

chmod 0600 "${OUT_DIR}/${DOMAIN}.key"
chmod 0644 "${OUT_DIR}/${DOMAIN}.crt"
printf 'Generated ECDSA P-256 SAN cert for %s in %s\n' "${DOMAIN}" "${OUT_DIR}"
openssl x509 -in "${OUT_DIR}/${DOMAIN}.crt" -noout -dates -ext subjectAltName
