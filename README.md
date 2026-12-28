# 🎓 Claude Certified Architect – Professional (`CCAR-P`)

> **Pass the `CCAR-P` (`v1.1`) exam with zero local setup.** Read all `30` study pages, explore enterprise architecture trade-offs, and drill **`310` exam-style questions** in the live **Study Wiki & Exam Simulator** on GitHub Pages.

[![Open Study Wiki](https://img.shields.io/badge/Live_Study_Wiki-30_Pages-2563eb?style=for-the-badge)](https://dip4k.github.io/claude_cert_architect_professional_prep/)
[![Launch Exam Simulator](https://img.shields.io/badge/Exam_Simulator-310_Questions-059669?style=for-the-badge)](https://dip4k.github.io/claude_cert_architect_professional_prep/#simulator)
[![Blueprint v1.1](https://img.shields.io/badge/Blueprint-v1.1_(Dec_7%2C_2026)-6d28d9?style=for-the-badge)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Exam-Blueprint.md)

**Active Blueprint:** `v1.1` (Effective Dec 7, 2026) · **Official Guides:** [v1.1 PDF (Dec 7)](./official-guides/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf) · [Pre-Dec-7 PDF](./official-guides/Claude_Certified_Architect_-_Professional_Exam_Guide.pdf) · [Delta (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Pre-Dec-7-to-Dec-7-Delta.md)

A standalone Python 3.12+ preparation suite for **`CCAR-P`**, pairing enterprise architecture scenarios, decision trade-off diagnostics, Jupyter labs, a 7-domain Capstone engine, and timed simulations.

---

## 🌐 Study Online via GitHub Pages (Recommended)

You do **not** need to clone this repository or read raw Markdown files one by one on GitHub. Everything in this repository is published as an interactive web app:

- **📚 [Open the Interactive Study Wiki](https://dip4k.github.io/claude_cert_architect_professional_prep/)** — Browse all `30` pages, interactive Mermaid diagrams, full-text search (`Ctrl+K` or `/`), reading progress tracking, and per-page **`📝 My Notes`** saved in your browser.
- **📝 [Launch the 310-Item Exam Simulator](https://dip4k.github.io/claude_cert_architect_professional_prep/#simulator)** — Practice in **Timed Exam Mode** (`70` questions in `120` minutes, `720` scaled passing score) or **Study / Practice Mode** with instant checking, full rationales, and domain drills.
- **📘 [Jump Straight to One-Doc Master Notes](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Refreshers%2FCCAR-P-One-Doc-Master-Notes.md)** — Want one single plain-English summary covering all `7` domains and `39` skills? Start here.

---

## 🧭 Start Here: Choose Your Path in 10 Seconds

| If you have... | Start with | Then do this |
|---|---|---|
| **⚡ 1–2 Hours** *(Exam-week refresh)* | [One-Doc Master Notes (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Refreshers%2FCCAR-P-One-Doc-Master-Notes.md) | Review [Exam Distractors (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Cheat-Sheets%2FExam-Distractors-and-Lookalikes.md) → [Pre-Exam Refresher (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Refreshers%2FPre-Exam-Refresher.md) |
| **🎯 A Few Days** *(Constraint trade-offs & stamina)* | [Exam Simulator (`310` items)](https://dip4k.github.io/claude_cert_architect_professional_prep/#simulator) | Sit `Mock-Exam-7` (`70Q / 120m`) and `Mock-Exam-1`–`6` → Debug [Decision Trade-Offs `AD01`–`AD10` (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Decision-Tradeoffs%2FDiagnostics.md) |
| **📚 1–2 Weeks** *(End-to-end 39-skill mastery)* | [Learning Action Plan (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/LEARNING-ACTION-PLAN.md) | Study top 4 domains (`72%` of score): [D3 (21%)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Domain-Study-Guides%2FD3-Integration.md) → [D1 (18%)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Domain-Study-Guides%2FD1-Solution-Design-and-Architecture.md) → [D4 (17%)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Domain-Study-Guides%2FD4-Evaluation-Testing-and-Optimization.md) → [D5 (16%)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Domain-Study-Guides%2FD5-Governance-Safety-and-Risk-Management.md) |

---

## 📋 Exam at a Glance (`v1.1`, Effective Dec 7, 2026)

| Exam Detail | Verified Specification |
|---|---|
| **Questions & Time** | **70 items** (`60` scored, `10` unscored pretest) in **120 minutes** (~1.71 min/item) |
| **Format** | Scenario-based multiple-choice (Pearson VUE OnVUE or test center) |
| **Passing Score & Fee** | **720** scaled score (`100`–`1,000`) · **`$175 USD`** · Valid **12 months** (free on-time renewal) |
| **Retake Policy** | **14 / 30 / 90 days** after failed attempts (max 4 per rolling 12-month period) |
| **Top 4 Domains (`72%`)** | `D3` Integration (`21%`) · `D1` Solution Design (`18%`) · `D4` Eval & Testing (`17%`) · `D5` Governance & Risk (`16%`) |
| **Remaining Domains (`28%`)** | `D2` Models & Context (`13%`) · `D7` Dev Productivity (`8%`) · `D6` Stakeholder Comms & Lifecycle (`7%`) |

Full objective list: [Exam Blueprint (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Exam-Blueprint.md) · Skill-by-skill map: [Coverage Matrix (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Coverage-Matrix.md).

---

## 🧠 5 Architectural Rules & 7 One-Line Memory Cues

1. **Separate cloud residency from retention (`ZDR`):** Zero Data Retention (`ZDR`) never keeps compute inside AWS/GCP/Azure (`Bedrock`/`Vertex`/`Foundry`).
2. **Enforce safety in code, not prompts:** Never rely on system-prompt reminders for financial approvals or injection defense.
3. **Preserve `Tools -> System -> Messages`:** Keep static prefixes immutable and append mid-session deltas cleanly.
4. **Gate only irreversible exposure:** Place Human-in-the-Loop (`HITL`) checkpoints on high-stakes mutations—never on reads or confidence scores.
5. **Diagnose bottom-up:** Check **Retrieval → Tools/Subagents → Prompt/Schema → Grounding → Model Tier** before upgrading models.

| Domain | Weight | One-Line Memory Cue |
|---|---:|---|
| **D1 Design** | `18%` | Simplest pattern first; empty `[]` hub-and-spoke subagents; match runtime to residency (`Foundry` lacks Files/Skills/Programmatic Tool Calling (`PTC`)). |
| **D2 Models/Context** | `13%` | `Haiku <=100K` cliff; `output_config.format` (never with Citations); cache floors `512`/`1024`/`2048`/`4096`. |
| **D3 Integration** | `21%` | `strict: true` schemas; `RFC 8707` audience tokens; Hybrid RAG (Access Control Lists (`ACL`s)) vs. Agentic Search; gateway `idempotency_key`. |
| **D4 Evals/Debug** | `17%` | Retrieval → Tools → Prompt → Grounding; swap `(A,B)/(B,A)` judges; `pass@k` vs. `pass^k`; re-baseline model retirements. |
| **D5 Governance** | `16%` | Personally Identifiable Information (`PII`) scrub before API + XML `<untrusted_document>` + code guards; `HITL` by exposure * reversibility. |
| **D6 Lifecycle** | `7%` | Reject `"100% accuracy"` Service Level Agreements (`SLA`s); write honest Architecture Decision Records (`ADR`s) naming residual risks; hand over retirement dates + named owners. |
| **D7 Dev Enablement** | `8%` | Versioned plugins + `managed-settings.json` (`deny > ask > allow`); `dontAsk` in `-p` CI; fresh-context PR reviews. |

---

## 🗂️ Study Wiki & Repository Map

| Area | What You Get | Quick Links |
|---|---|---|
| **Domain Study Guides (`D1`–`D7`)** | `7` canonical guides (`D1`–`D7`, `100%` weight, opens in **Study Wiki**). | [D3](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Domain-Study-Guides%2FD3-Integration.md) · [D1](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Domain-Study-Guides%2FD1-Solution-Design-and-Architecture.md) · [D4](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Domain-Study-Guides%2FD4-Evaluation-Testing-and-Optimization.md) · [D5](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Domain-Study-Guides%2FD5-Governance-Safety-and-Risk-Management.md) · [D2](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Domain-Study-Guides%2FD2-Claude-Models-Prompting-and-Context-Engineering.md) · [D7](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Domain-Study-Guides%2FD7-Developer-Productivity-and-Enablement.md) · [D6](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Domain-Study-Guides%2FD6-Stakeholder-Communication-and-Lifecycle-Management.md) |
| **Architecture Scenarios & Deep Dives** | `21` enterprise scenarios + `2` cross-domain deep dives + `architecture_sim.py`. | [Scenarios (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Architecture-Scenarios%2FScenarios.md) · [Residency/Compliance (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Architecture-Scenarios%2FResidency-Runtime-And-Compliance-Deep-Dive.md) · [Integration/RAG (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Architecture-Scenarios%2FIntegration-Retrieval-And-Reliability-Deep-Dive.md) |
| **Decision Trade-Offs (`AD01`–`AD10`)** | `10` architecture, config, trace & ADR diagnostic cases. | [Diagnostics (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Decision-Tradeoffs%2FDiagnostics.md) |
| **Cheat Sheets & Refreshers** | Parity tables, 8 decision sequences, confusion pairs, red-flag filters, and master notes. | [One-Doc Master Notes (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Refreshers%2FCCAR-P-One-Doc-Master-Notes.md) · [Quick Reference (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Cheat-Sheets%2FQuick-Reference.md) · [Distractors (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Cheat-Sheets%2FExam-Distractors-and-Lookalikes.md) · [Pre-Exam Refresher (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Refreshers%2FPre-Exam-Refresher.md) |
| **Question Bank & Mock Exams (`310`)** | `30` standalone items + `6` × 35-item sprints + `1` × 70-item full simulation. | [Open Exam Simulator](https://dip4k.github.io/claude_cert_architect_professional_prep/#simulator) · [Questions.md](./Question-Bank/Questions.md) · [Mock-7.md](./Mock-Exams/Mock-Exam-7-Full-Length.md) |
| **Notebooks & Source Docs** | `7` offline-first `.ipynb` notebooks (`D1`–`D7`), 7-domain Python engine, and simulator docs. | [Notebooks (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Notebooks%2FREADME.md) · [Capstone (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Capstone%2FREADME.md) · [Error Notebook (Wiki)](https://dip4k.github.io/claude_cert_architect_professional_prep/#wiki/Error-Notebook.md) · [docs/README.md](./docs/README.md) |

---

## 💻 Optional: Run Locally (Python 3.12+)

```powershell
# 1. Run diagnostics + architecture simulator tests (Python 3.12+, stdlib unittest)
python -m unittest discover -s tests -t . -v

# 2. Run integrated 7-domain Capstone tests
python -m unittest discover -s Capstone -t Capstone -v

# 3. Validate links & required files
python scripts/validate_repo.py

# 4. Launch the interactive Study Wiki & Exam Simulator locally
python -m http.server 8003 --directory docs
```

---

## 🎓 Other Claude Certification Prep Suites

| Certification Track | Focus | Live GitHub Pages (Wiki & Simulator) | Source Repo |
|---|---|---|---|
| **Claude Certified Architect – Professional (`CCAR-P`)** | Enterprise design, cloud residency, governance, `ADR`s (`310` items) *(this repo)* | [Open `CCAR-P` Wiki & Simulator](https://dip4k.github.io/claude_cert_architect_professional_prep/) | [`dip4k/claude_cert_architect_professional_prep`](https://github.com/dip4k/claude_cert_architect_professional_prep) |
| **Claude Certified Developer – Foundations (`CCDV-F`)** | Core API, agents, Claude Code, evals, security, MCP (`627` items) | [Open `CCDV-F` Wiki & Simulator](https://dip4k.github.io/claude_cert_developer_foundation_prep/) | [`dip4k/claude_cert_developer_foundation_prep`](https://github.com/dip4k/claude_cert_developer_foundation_prep) |
| **Claude Certified Architect – Foundations (`CCAR-F`)** | Systems architecture, 5 exam domains, 6 production scenarios (`400` items) | [Open `CCAR-F` Wiki & Simulator](https://dip4k.github.io/claude_cert_architect_foundation_prep/) | [`dip4k/claude_cert_architect_foundation_prep`](https://github.com/dip4k/claude_cert_architect_foundation_prep) |
| **Claude Certified Developer – Professional (`CCDV-P`)** | Production integration, OpenTelemetry, `ZDR`, guardrails, fleet ops (`312` items) | [Open `CCDV-P` Wiki & Simulator](https://dip4k.github.io/claude_cert_developer_professional_prep/) | [`dip4k/claude_cert_developer_professional_prep`](https://github.com/dip4k/claude_cert_developer_professional_prep) |

---

## 📝 Notes & Maintenance
- **Agentic setup:** Shared rules in [AGENTS.md](./AGENTS.md), [GEMINI.md](./GEMINI.md), [CLAUDE.md](./CLAUDE.md), [SESSION-HANDOFF.md](./SESSION-HANDOFF.md), and [WORKLOG.md](./WORKLOG.md); templates in [TEMPLATES/](./TEMPLATES/); skills in [.agents/skills/](./.agents/skills/ccarp-authoring/SKILL.md) and [.claude/skills/](./.claude/skills/ccarp-authoring/SKILL.md); Claude Code subagents in `.claude/agents/`.
- **Attribution:** Official exam content, weights, and policies belong to Anthropic; verify post-December 2026 updates in Anthropic Partner Academy before booking your exam.
