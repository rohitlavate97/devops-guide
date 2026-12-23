# Phase 04 — Bash, Python and Infrastructure Automation

> **Verified Phase 04 Baseline (December 2026):**  
> **GNU Bash:** `5.3.x` (Ubuntu 26.04 ships `5.3.9`; local validator `5.3.20`) / `5.2.x` portable subset  
> **Python & Tooling:** **Python 3.14.x / 3.13.x** (local validator `3.12.10` stdlib-compatible), **`uv` `0.13.x`**, **`ruff` `0.17.8`**, `pytest`, `httpx`, `PyYAML`  
> **Phase Project:** `projects/phase-04-automation-toolkit/` — *NexusFlow Automated Server Maintenance & Backup Toolkit*

---

## 4.1 Bash Scripting Deep Dive (Topics 1–10)

### A. Fundamentals

Phase 01 introduced the safe Bash starter template. Here we master the full **production Bash automation toolkit**—focusing on *reliability under adversarial input* (spaces, missing vars, partial failures, signals, and retries).

```mermaid
flowchart LR
    IN["CLI Flags / Env / Config"] --> PARSE["Validation & Defaults (${var:?}, regex)"]
    PARSE --> LOCK["Single-Instance Lock (flock)"]
    LOCK --> EXEC["Core Ops (functions, arrays, subprocesses)"]
    EXEC -- "success" --> ATOM["Atomic Write (mktemp -> mv)"]
    EXEC -- "error / signal" --> TRAP["ERR / EXIT Trap (cleanup + structured log)"]
    ATOM --> EXIT["Deterministic Exit Code (0/1/2/3)"]
    TRAP --> EXIT
```

### B. Variables, Parameter Expansion, Operators, and Conditions (Topics 2–4)

| Expression | Meaning | Production Example |
| :--- | :--- | :--- |
| `${VAR:-default}` | Use `default` if unset or empty | `ENV="${APP_ENV:-staging}"` |
| `${VAR:?err msg}` | **Abort immediately** with message if unset/empty | `: "${BACKUP_DIR:?BACKUP_DIR must be set}"` |
| `${VAR#prefix}` / `${VAR##*/}` | Strip shortest / longest prefix | `name="${path##*/}"` (faster than `basename`!) |
| `${VAR%suffix}` / `${VAR%.*}` | Strip shortest / longest suffix | `stem="${file%.tar.gz}"` |
| `${VAR//old/new}` | Replace all occurrences | `safe="${raw// /_}"` |
| `${#ARR[@]}` | Element count of array | `(( ${#items[@]} == 0 )) && exit 0` |

**Operators & Conditions:**
- **Strings / files:** always use **`[[ ... ]]`** (no word splitting, supports `==` glob and `=~` ERE regex!):
  - `[[ -f "${p}" && -r "${p}" ]]` (regular readable file), `[[ -d "${p}" ]]` (directory), `[[ -s "${p}" ]]` (non-empty file), `[[ -L "${p}" ]]` (symlink).
- **Integer math & comparisons:** always use **`(( ... ))`** (`==`, `!=`, `<`, `<=`, `>`, `>=`): `(( retries >= max_retries ))`. *Remember: `(( 0 ))` returns exit status `1`, which triggers `set -e` if unguarded!*

### C. Loops, Functions, Arrays, and File Operations (Topics 5–8)

```bash
#!/usr/bin/env bash
set -Eeuo pipefail
IFS=$'\n\t'

# Indexed & associative arrays
readonly -a TARGETS=("order-service" "catalog-service" "nginx")
declare -A PORTS=( [order-service]=8081 [catalog-service]=8083 [nginx]=443 )

# Function using `local` + nameref (Bash 4.3+) to avoid global side effects
add_unique() {
  local -n _arr="$1"
  local val="$2" item
  for item in "${_arr[@]+"${_arr[@]}"}"; do
    [[ "${item}" == "${val}" ]] && return 0
  done
  _arr+=("${val}")
}

# Safe line-by-line file read (preserves spaces & trailing line without newline!)
read_targets_file() {
  local file="$1" line
  while IFS= read -r line || [[ -n "${line}" ]]; do
    [[ "${line}" =~ ^[[:space:]]*(#|$) ]] && continue
    printf 'target=%s\n' "${line}"
  done < "${file}"
}

# Atomic config write (readers NEVER see a half-written truncated file!)
atomic_write() {
  local dest="$1" content="$2" tmp
  tmp="$(mktemp "${dest}.XXXXXX")"
  printf '%s\n' "${content}" > "${tmp}"
  chmod 0644 "${tmp}"
  mv -f -- "${tmp}" "${dest}"
}

for svc in "${TARGETS[@]}"; do
  printf 'service=%s port=%d\n' "${svc}" "${PORTS[${svc}]}"
done
```

> **Bash 5.3 Performance Feature:** On Ubuntu 26.04 (`Bash 5.3+`), `${ cmd; }` executes `cmd` inside the **current shell** instead of forking a subshell—dramatically faster inside tight loops. Keep `$(cmd)` when targeting mixed `5.2`/RHEL/Ubuntu 24.04 fleets.

### D. Error Handling, Traps, and Exit Codes (Topics 9–10)

| Exit Code | Meaning | Convention |
| :---: | :--- | :--- |
| `0` | Success / OK | Probe passed, backup verified |
| `1` | Warning / General error | Nagios `WARN`, transient failure |
| `2` | Critical / Misuse | Nagios `CRIT`, invalid CLI flags |
| `126` / `127` | Not executable / Command not found | Missing `chmod +x` or wrong `PATH` (classic cron bug!) |
| `130` | `SIGINT` (`128 + 2`, `Ctrl+C`) | Operator cancelled |
| `137` | `SIGKILL` (`128 + 9`) | **OOM killer** or `kill -9` |
| `143` | `SIGTERM` (`128 + 15`) | Graceful `systemctl stop` |

**Remember the Phase 01 Trap Rule:** Always declare temporary paths referenced inside `trap cleanup EXIT` at **global scope** (`TMP_FILE=""`), *never* as `local` inside `main()`.
