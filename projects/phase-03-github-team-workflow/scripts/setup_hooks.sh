#!/usr/bin/env bash
# Configure repository to use version-controlled .githooks directory
set -Eeuo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd -- "${SCRIPT_DIR}/.." && pwd)"

chmod +x "${REPO_ROOT}/.githooks/"*
git -C "${REPO_ROOT}" config core.hooksPath .githooks
printf 'Configured core.hooksPath=.githooks for %s\n' "${REPO_ROOT}"
