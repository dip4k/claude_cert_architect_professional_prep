# Claude Certified Architect – Professional (`CCAR-P`) Exam Prep

**Active Blueprint:** `Version 1.1` (Effective December 7, 2026) · **Exam Code:** `CCAR-P` · **Official Guides:** [v1.1 PDF (Dec 7, 2026)](./official-guides/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf) · [Pre-Dec-7 PDF](./official-guides/Claude_Certified_Architect_-_Professional_Exam_Guide.pdf) · [Pre-Dec-7 → Dec-7 Delta](./Pre-Dec-7-to-Dec-7-Delta.md)

This standalone repository prepares senior engineers, technical leads, and solution architects for the **Claude Certified Architect – Professional (`CCAR-P`)** certification. Every guide, architectural scenario, diagnostic case, and practice question is written in plain, direct engineering language and uses **Python 3.12+** with stdlib `unittest` for runnable architectural tooling and tests.

> 🌐 **Interactive Study Wiki & Exam Simulator (Live):** [https://dip4k.github.io/claude_cert_architect_professional_prep/](https://dip4k.github.io/claude_cert_architect_professional_prep/)  
> **Run Locally:** `python -m http.server 8003 --directory docs` (then open `http://localhost:8003`; see [docs/README.md](./docs/README.md))  
> **All Certification Wikis:** [CCDV-F](https://dip4k.github.io/claude_cert_developer_foundation_prep/) · [CCDV-P](https://dip4k.github.io/claude_cert_developer_professional_prep/) · [CCAR-F](https://dip4k.github.io/claude_cert_architect_foundation_prep/) · **CCAR-P** (`claude_cert_architect_professional_prep`)

---

## Quick Start

1. **Choose a study track:** Open [LEARNING-ACTION-PLAN.md](./LEARNING-ACTION-PLAN.md#3-choose-your-study-track-by-timeline) (**2-Day Rapid Sprint**, **7-Day Focused Prep**, or **14-Day Full Mastery**).
2. **Run the verification suites (Python 3.12+, stdlib `unittest`):**
   ```powershell
   # Diagnostics + Architecture Simulator tests
   python -m unittest discover -s tests -t . -v

   # Integrated 7-domain Capstone tests
   python -m unittest discover -s Capstone -t Capstone -v

   # Repo structure & link validator
   python scripts/validate_repo.py
   ```
3. **Explore the notebooks:** See [Notebooks/README.md](./Notebooks/README.md) for 7 offline-first `.ipynb` notebooks (`D1`–`D7`) plus `.env.example` for optional Live API experiments.

---

## 1. Exam Logistics at a Glance (`v1.1 · Effective December 7, 2026`)

| Attribute | Verified Exam Specification |
|---|---|
| **Credential & Code** | Claude Certified Architect – Professional (`CCAR-P`) |
| **Active Blueprint** | Version 1.1 · Effective December 7, 2026 (Asset `1794946420`) |
| **Item Count & Format** | **70** scenario-based multiple-choice items (**60 scored**, **10 unscored**); each item specifies how many responses to select |
| **Time Limit** | **120 minutes** |
| **Passing Standard** | Scaled score of **720** on a **100–1,000** scale (criterion-referenced) |
| **Exam Fee** | **`$175 USD`** (Anthropic Partner Academy + Pearson VUE OnVUE or test center) |
| **Prerequisites** | None required (`Claude Certified Architect – Foundations` is recommended preparation) |
| **Validity & Renewal** | **12 months**; free, non-proctored on-time renewal assessment on Anthropic Partner Academy |
| **Retake Policy** | Waiting periods of **14 / 30 / 90 days** after failed attempts (max 4 attempts per rolling 12-month period) |

---

## 2. Active Domain Weights (`100%`)

| Domain | Content Domain | Weight | Study Guide |
|---|---|---|---|
| **Domain 1** | Solution Design and Architecture | **18%** | [D1-Solution-Design-and-Architecture.md](./Domain-Study-Guides/D1-Solution-Design-and-Architecture.md) |
| **Domain 2** | Claude Models, Prompting, and Context Engineering | **13%** | [D2-Claude-Models-Prompting-and-Context-Engineering.md](./Domain-Study-Guides/D2-Claude-Models-Prompting-and-Context-Engineering.md) |
| **Domain 3** | Integration | **21%** | [D3-Integration.md](./Domain-Study-Guides/D3-Integration.md) |
| **Domain 4** | Evaluation, Testing, and Optimization | **17%** | [D4-Evaluation-Testing-and-Optimization.md](./Domain-Study-Guides/D4-Evaluation-Testing-and-Optimization.md) |
| **Domain 5** | Governance, Safety, and Risk Management | **16%** | [D5-Governance-Safety-and-Risk-Management.md](./Domain-Study-Guides/D5-Governance-Safety-and-Risk-Management.md) |
| **Domain 6** | Stakeholder Communication and Lifecycle Management | **7%** | [D6-Stakeholder-Communication-and-Lifecycle-Management.md](./Domain-Study-Guides/D6-Stakeholder-Communication-and-Lifecycle-Management.md) |
| **Domain 7** | Developer Productivity and Operational Enablement | **8%** | [D7-Developer-Productivity-and-Enablement.md](./Domain-Study-Guides/D7-Developer-Productivity-and-Enablement.md) |

---

## 3. Architecture Decision Map

In `CCAR-P`, most scenario questions test whether you can identify the **binding constraint** (such as cloud data residency, irreversible financial side effects, or tight latency Service Level Agreements (`SLAs`)) and accept the resulting architectural trade-off without pretending you can have everything for free.

```mermaid
---
config:
  fontFamily: "Arial, sans-serif"
  flowchart:
    padding: 16
---
flowchart TD
    Req["Enterprise Requirement\n& SLA"] --> Res{"Hard Cloud Boundary\nResidency?"}
    Res -- "Yes (Bedrock /\nVertex / Foundry)" --> Cloud["Cloud Marketplace:\nFeature lag + own runtime"]
    Res -- "No (ZDR /\nFirst-Party OK)" --> API["Anthropic API:\nFull parity +\nManaged Agents"]
    Cloud --> Ret{"Corpus Size &\nLatency Budget"}
    API --> Ret
    Ret -- "<=60% Window &\nStatic Corpus" --> Full["Full-Corpus Context\n+ Prompt Caching"]
    Ret -- "Large Corpus or\nTight SLA" --> RAG["Pre-Built Hybrid RAG\n+ Contextual Retrieval"]
    Ret -- "Dynamic Multi-Hop\n& Relaxed SLA" --> Agentic["Agentic Search\nwith Tools"]
    Full --> Gate{"Step\nReversibility?"}
    RAG --> Gate
    Agentic --> Gate
    Gate -- "Irreversible /\nHigh Stakes" --> HITL["Pre-Execution Human\nApproval Gate"]
    Gate -- "Reversible or\nConstrainable" --> Auto["Deterministic Constraint\n+ Audit Log"]
```

---

## 4. Study Suite Navigation

| Resource | Purpose | Link |
|---|---|---|
| **Official Blueprint** | All 7 domains, 39 exact named skills, and scoring/policy rules | [Exam-Blueprint.md](./Exam-Blueprint.md) |
| **Pre-Dec-7 → Dec-7 Delta** | Exact `63`-item (`17/13/19/16/14/14/7`) → `70`-item (`18/13/21/17/16/7/8`) shift | [Pre-Dec-7-to-Dec-7-Delta.md](./Pre-Dec-7-to-Dec-7-Delta.md) |
| **Learning Action Plan** | Weight-ordered 2-day, 7-day, and 14-day study tracks | [LEARNING-ACTION-PLAN.md](./LEARNING-ACTION-PLAN.md) |
| **Coverage Matrix** | Maps every named skill to prep artifacts | [Coverage-Matrix.md](./Coverage-Matrix.md) |
| **Error Notebook** | Mistake-tracking template + 7 pre-populated high-yield Architect traps | [Error-Notebook.md](./Error-Notebook.md) |
| **Architecture Scenarios & Deep-Dives** | 21 enterprise scenarios + 2 cross-domain deep-dives + Python simulators | [Scenarios.md](./Architecture-Scenarios/Scenarios.md) · [Residency/Compliance](./Architecture-Scenarios/Residency-Runtime-And-Compliance-Deep-Dive.md) · [Integration/RAG](./Architecture-Scenarios/Integration-Retrieval-And-Reliability-Deep-Dive.md) |
| **Decision Trade-Offs** | 10 architecture, config, trace, and ADR diagnostic cases | [Diagnostics.md](./Decision-Tradeoffs/Diagnostics.md) |
| **Quick Reference & Distractors** | Parity tables, 8 exam decision sequences, confusion pairs, red-flag filters | [Quick-Reference.md](./Cheat-Sheets/Quick-Reference.md) · [Exam-Distractors-and-Lookalikes.md](./Cheat-Sheets/Exam-Distractors-and-Lookalikes.md) |
| **Refreshers** | Complete 7-domain refresher + 15–30 minute exam-day rapid sheet | [CCAR-P-Complete-Exam-Refresher.md](./Refreshers/CCAR-P-Complete-Exam-Refresher.md) · [Pre-Exam-Refresher.md](./Refreshers/Pre-Exam-Refresher.md) |
| **Question Bank** | 30 weighted scenario questions with full A/B/C/D rationales | [Questions.md](./Question-Bank/Questions.md) |
| **Mock Exams (7 Sets)** | Six 35-item sprints + one full-length 70-item / 120-min simulation (`Mock 7`) | [Mock 1](./Mock-Exams/Mock-Exam-1.md) · [2](./Mock-Exams/Mock-Exam-2.md) · [3](./Mock-Exams/Mock-Exam-3.md) · [4](./Mock-Exams/Mock-Exam-4.md) · [5](./Mock-Exams/Mock-Exam-5.md) · [6](./Mock-Exams/Mock-Exam-6.md) · [7 (Full)](./Mock-Exams/Mock-Exam-7-Full-Length.md) |
| **Interactive Notebooks & Capstone** | 7 offline-first `.ipynb` notebooks (`D1`–`D7`) + 7-domain Python Capstone | [Notebooks](./Notebooks/README.md) · [Capstone](./Capstone/README.md) |
| **Python Diagnostics & Tests** | Runnable stdlib solvers, simulators, and `unittest` suites | [cert_diagnostics.py](./cert_diagnostics.py) · [test_cert_diagnostics.py](./tests/test_cert_diagnostics.py) · [test_architecture_sim.py](./tests/test_architecture_sim.py) |

---

## 5. Repository Layout

```text
claude_cert_architect_professional_prep/
├── README.md
├── LEARNING-ACTION-PLAN.md
├── Exam-Blueprint.md
├── Pre-Dec-7-to-Dec-7-Delta.md
├── Coverage-Matrix.md
├── Error-Notebook.md
├── cert_diagnostics.py
├── official-guides/          # Archived CCAR-P Pre-Dec-7 & Dec-7 v1.1 PDF guides
├── TEMPLATES/                # Authoring formats (question, scenario, guide, mock)
├── scripts/                  # Stdlib repo validator (validate_repo.py)
├── .agents/skills/           # Antigravity / Gemini skills
├── .claude/                  # Claude Code skills & specialized subagents
├── AGENTS.md / GEMINI.md / CLAUDE.md
├── SESSION-HANDOFF.md / WORKLOG.md
├── Domain-Study-Guides/      # D1–D7 study guides (100% blueprint weight)
├── Architecture-Scenarios/   # 21 enterprise scenarios + 2 deep dives + simulator
├── Decision-Tradeoffs/       # 10 architecture, config, trace & ADR diagnostics
├── Cheat-Sheets/             # Quick reference + distractors & look-alikes
├── Refreshers/               # Complete 7-domain refresher + pre-exam rapid sheet
├── Question-Bank/            # 30 weighted items with full A/B/C/D rationales
├── Mock-Exams/               # 6x 35-item sprints + 1x 70-item full-length sim
├── Notebooks/                # D1–D7 Jupyter practice notebooks (.env.example)
├── Capstone/                 # Integrated 7-domain architecture engine + tests
└── tests/                    # unittest suite for diagnostics & simulator
```

---

## 6. Agentic Development Setup

This repository is pre-configured for **Antigravity (Gemini)** and **Claude Code**:
- **Shared rules & context:** [AGENTS.md](./AGENTS.md), [GEMINI.md](./GEMINI.md), [CLAUDE.md](./CLAUDE.md), [SESSION-HANDOFF.md](./SESSION-HANDOFF.md), and [WORKLOG.md](./WORKLOG.md)
- **Format templates:** [TEMPLATES/](./TEMPLATES/) (question, scenario, study guide, mock exam)
- **Authoring skill:** [.agents/skills/ccarp-authoring/SKILL.md](./.agents/skills/ccarp-authoring/SKILL.md) and [.claude/skills/ccarp-authoring/SKILL.md](./.claude/skills/ccarp-authoring/SKILL.md)
- **Claude Code subagents:** `.claude/agents/` (`exam-content-author`, `technical-reviewer`, `pedagogy-reviewer`, `blueprint-auditor`)
- **Validation script:** `python scripts/validate_repo.py`

## 7. Notes
- This prep hub is extracted from the [AI Engineer Unified Master Roadmap V2](https://github.com/dip4k/AI-Engineer-Unified-Master-Roadmap-V2) repository so you can clone, study, and track progress for `CCAR-P` independently. Some headers and `Coverage-Matrix.md` still mention core module IDs (`M00`–`M14`) as optional background study references from that roadmap.
- Official exam content, weights, and policies belong to Anthropic; verify any post-December 2026 updates in Anthropic Partner Academy before booking your exam.
