# Phase 07 (Part 3) — Subsection C: Advanced Workflow Engineering

## 7.3 DAGs, Matrices, Dynamic Matrices, and Outputs

- **Parallel by default; serialize via `needs:`:** Jobs run concurrently across independent runners. Use `outputs:` to pass small strings (`version`, `image_digest`, `changed_services`) downstream:
  ```yaml
  jobs:
    detect:
      runs-on: ubuntu-latest
      outputs:
        matrix: ${{ steps.set.outputs.matrix }}
      steps:
        - id: set
          run: echo 'matrix=["order-service","catalog-service"]' >> "$GITHUB_OUTPUT"

    build:
      needs: detect
      if: ${{ needs.detect.outputs.matrix != '[]' }}
      strategy:
        fail-fast: false        # Show ALL broken services, don't cancel siblings!
        matrix:
          service: ${{ fromJSON(needs.detect.outputs.matrix) }}
      runs-on: ubuntu-latest
      steps:
        - run: echo "Building ${{ matrix.service }}"
  ```
- **Concurrency & Cancellation:**
  ```yaml
  concurrency:
    group: ${{ github.workflow }}-${{ github.ref }}
    cancel-in-progress: true    # TRUE for PR CI; FALSE for production deploys (never kill mid-terraform-apply!)
  ```

## 7.4 Reusable Workflows vs. Composite, JavaScript, and Docker Actions

| Mechanism | Purpose | Supports Secrets / Multiple Jobs? | Runs On |
| :--- | :--- | :--- | :--- |
| **Reusable Workflow (`workflow_call`)** | Standardize full multi-job pipelines across 50 repos | **Yes** (multi-job, Environments, explicit `secrets:`) | Caller's runners |
| **Composite Action (`action.yml`)** | Reuse a sequence of shell/action steps inside one job | Uses caller step env/inputs | Any OS |
| **JavaScript Action (Node 24)** | Fast cross-platform API/logic actions | Yes (via inputs) | Linux/macOS/Windows |
| **Docker Action (`Dockerfile`)** | Bundle arbitrary CLI tools cleanly | Yes (via inputs/env) | **Linux runners only** |

**Rule of Thumb:** Start with a **composite action** for shared setup steps (`setup-java` + Maven cache + auth), graduate to **`workflow_call` reusable workflows** for org-wide build/scan/deploy contracts, and write **JS/Docker actions** only when reusable logic genuinely outgrows shell scripts.
