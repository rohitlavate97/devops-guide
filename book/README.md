# Modern DevOps Engineering: Complete Industry-Level Guide for Software Developers and AI Engineers

> **Master Source Repository & Progressive Book Builder**  
> **Target Final PDF:** `Modern_DevOps_Software_AI_Engineering_Complete_Guide.pdf` (generated **only after Phase 20** is completed and consolidated — not 20 separate PDFs).

## Current Build Status

| Field | Value |
| :--- | :--- |
| **Current Phase Completed** | Phase 20 — Enterprise Production Engineering and Final Capstone *(complete; **20/20**)* |
| **Final PDF Deliverable** | `Modern_DevOps_Software_AI_Engineering_Complete_Guide.pdf` *(consolidated Edition 1.0)* |
| **Consolidated Master Markdown** | `book/master/Modern_DevOps_Software_AI_Engineering_Master.md` |
| **Live Table of Contents** | `book/master/TOC_AND_INDEX.md` |
| **State Registry** | `book/BOOK_STATE.json` |
| **Reference Platform** | **NexusFlow** — evolving enterprise software & AI platform |

## Directory Layout

```text
C:\Data\DevOps\
├── Modern_DevOps_Software_AI_Engineering_Master_Prompt.md
├── book\
│   ├── README.md
│   ├── BOOK_STATE.json
│   ├── chapters\
│   │   ├── 00_front_matter\
│   │   ├── phase_01_linux\
│   │   ├── phase_02_networking\
│   │   ├── phase_03_git_github\
│   │   ├── phase_04_automation\
│   │   ├── phase_05_ansible\
│   │   ├── phase_06_build_testing\
│   │   ├── phase_07_github_actions\
│   │   ├── phase_08_jenkins\
│   │   ├── phase_09_docker\
│   │   ├── phase_10_terraform\
│   │   ├── phase_11_aws\
│   │   ├── phase_12_kubernetes\
│   │   ├── phase_13_gitops\
│   │   ├── phase_14_observability\
│   │   ├── phase_15_devsecops\
│   │   ├── phase_16_mlops\
│   │   ├── phase_17_ml_serving\
│   │   ├── phase_18_llmops\
│   │   ├── phase_19_rag_agents\
│   │   └── phase_20_capstone\
│   ├── appendices\
│   │   ├── 01_glossary.md
│   │   └── 02_references.md
│   ├── master\
│   │   ├── Modern_DevOps_Software_AI_Engineering_Master.md
│   │   └── TOC_AND_INDEX.md
│   └── scripts\
│       ├── build_master.py
│       └── build_pdf.py
└── projects\
    ├── phase-01-linux-admin-toolkit\
    ├── phase-02-nginx-reverse-proxy\
    ├── phase-03-github-team-workflow\
    ├── phase-04-automation-toolkit\
    ├── phase-05-ansible-fleet\
    ├── phase-06-spring-build-testing\
    ├── phase-07-github-actions\
    ├── phase-08-jenkins-enterprise\
    ├── phase-09-docker-stack\
    ├── phase-10-terraform-aws\
    ├── phase-11-aws-ha-fullstack\
    ├── phase-12-kubernetes-eks\
    ├── phase-13-gitops-argocd\
    ├── phase-14-observability\
    ├── phase-15-devsecops\
    ├── phase-16-mlops-training\
    ├── phase-17-ml-serving\
    ├── phase-18-llmops-gateway\
    ├── phase-19-rag-agents\
    └── phase-20-enterprise-capstone\
```

## How to Rebuild the Consolidated Master Document

```powershell
python book\scripts\build_master.py
```

This script:
1. Reads `book/BOOK_STATE.json` for deterministic chapter ordering.
2. Concatenates Front Matter + all completed Phases + Appendices into **one** consolidated Markdown file (`book/master/Modern_DevOps_Software_AI_Engineering_Master.md`).
3. Generates a clickable GitHub-flavored Table of Contents (`#anchor` links) inside the master document and writes `book/master/TOC_AND_INDEX.md`.
4. Validates heading hierarchy, Mermaid fenced blocks, duplicate IDs, and missing files.
5. Prints word count, line count, section count, and Mermaid diagram count.

## Final PDF Compilation (Phase 20 Gate)

`book/scripts/build_pdf.py` converts the single consolidated master Markdown file to HTML (with syntax highlighting, print CSS headers/footers, page numbers, and Mermaid SVG rendering) and prints it via headless Chrome/Edge to `Modern_DevOps_Software_AI_Engineering_Complete_Guide.pdf`.

Do **not** label any intermediate build as the final complete book. Use `--allow-draft` only if you want an internal preview PDF before Phase 20 is complete.

## Continuation Protocol (Context-Safe)

If resuming in a fresh session:
1. Read `book/BOOK_STATE.json` and `book/README.md`.
2. Read the most recent phase summary file in `book/chapters/phase_XX_*/`.
3. Add the next phase directory under `book/chapters/` and project directory under `projects/`.
4. Update `book/BOOK_STATE.json`, `book/appendices/01_glossary.md`, and `book/appendices/02_references.md`.
5. Run `python book\scripts\build_master.py`.
6. Never overwrite or delete previous phase chapters.
