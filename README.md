# 🎓 Claude Certified Architect – Professional (`CCAR-P`) Exam Prep

**Active Blueprint:** `v1.1` (Effective Dec 7, 2026) · **Practice Bank:** **`310` items** · **Official Guides:** [v1.1 PDF (Dec 7)](./official-guides/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf) · [Pre-Dec-7 PDF](./official-guides/Claude_Certified_Architect_-_Professional_Exam_Guide.pdf) · [Delta](./Pre-Dec-7-to-Dec-7-Delta.md)

A standalone Python 3.12+ preparation suite for **`CCAR-P`**, pairing enterprise architecture scenarios, decision trade-off diagnostics, Jupyter labs, a 7-domain Capstone engine, and timed simulations.

---

## 🧭 Start Here: Pick Your Track

| Your Goal | Start Here | Next Step |
|---|---|---|
| **⚡ Exam-Week Refresh** *(1–2 hours)* | [One-Doc Master Notes](./Refreshers/CCAR-P-One-Doc-Master-Notes.md) | [Exam-Distractors-and-Lookalikes.md](./Cheat-Sheets/Exam-Distractors-and-Lookalikes.md) → [Pre-Exam-Refresher.md](./Refreshers/Pre-Exam-Refresher.md) |
| **🎯 Timed Practice** *(Constraint trade-offs & stamina)* | [Mock-Exam-7 (Full 70Q / 120m)](./Mock-Exams/Mock-Exam-7-Full-Length.md) | [Mock-Exam-1](./Mock-Exams/Mock-Exam-1.md)–[6](./Mock-Exams/Mock-Exam-6.md) → [Decision Trade-Offs `AD01`–`AD10`](./Decision-Tradeoffs/Diagnostics.md) |
| **📚 Full Guided Study** *(End-to-end 39-skill mastery)* | [LEARNING-ACTION-PLAN.md](./LEARNING-ACTION-PLAN.md) | Study top 4 (`72%`): [D3 (21%)](./Domain-Study-Guides/D3-Integration.md) → [D1 (18%)](./Domain-Study-Guides/D1-Solution-Design-and-Architecture.md) → [D4 (17%)](./Domain-Study-Guides/D4-Evaluation-Testing-and-Optimization.md) → [D5 (16%)](./Domain-Study-Guides/D5-Governance-Safety-and-Risk-Management.md) |

- **Interactive Practice:** [Start Exam Simulator →](#simulator) to drill all `310` items timed or by domain (or run `python -m http.server 8003 --directory docs` locally; see [docs/README.md](./docs/README.md)).

---

## 📋 Exam at a Glance (`v1.1`, Effective Dec 7, 2026)

| Attribute | Verified Specification |
|---|---|
| **Items & Time** | **70 items** (`60` scored, `10` unscored pretest) in **120 minutes** (~1.71 min/item) |
| **Format** | Scenario-based multiple-choice (`Pearson VUE OnVUE` or test center) |
| **Passing Score** | **720** scaled (`100`–`1,000`) · Fee **`$175 USD`** · Valid **12 months** (free on-time renewal) |
| **Retakes** | **14 / 30 / 90 days** after failed attempts (max 4 per rolling 12-month period) |
| **Top 4 Domains (`72%`)** | `D3` Integration (`21%`) · `D1` Solution Design (`18%`) · `D4` Eval & Testing (`17%`) · `D5` Governance & Risk (`16%`) |
| **Remaining (`28%`)** | `D2` Models & Context (`13%`) · `D7` Dev Productivity (`8%`) · `D6` Stakeholder Comms & Lifecycle (`7%`) |

Full objective list: [Exam-Blueprint.md](./Exam-Blueprint.md) · Skill-by-skill map: [Coverage-Matrix.md](./Coverage-Matrix.md).

---

## 🧠 5 Architectural Rules & 7 Memory Lines

1. **Separate cloud residency from retention (`ZDR`):** `ZDR` never keeps compute inside AWS/GCP/Azure (`Bedrock`/`Vertex`/`Foundry`).
2. **Enforce safety in code, not prompts:** Never rely on system-prompt reminders for financial approvals or injection defense.
3. **Preserve `Tools -> System -> Messages`:** Keep static prefixes immutable and append mid-session deltas cleanly.
4. **Gate only irreversible exposure:** Place `HITL` checkpoints on high-stakes mutations—never on reads or confidence scores.
5. **Diagnose bottom-up:** Check **Retrieval -> Tools/Subagents -> Prompt/Schema -> Grounding -> Model Tier** before upgrading models.

| Domain | One-Line Memory Cue |
|---|---|
| **D1 Design (`18%`)** | Simplest pattern first; empty `[]` hub-and-spoke subagents; match runtime to residency (`Foundry` lacks Files/Skills/`PTC`). |
| **D2 Models/Context (`13%`)** | `Haiku <=100K` cliff; `output_config.format` (never w/ Citations); cache floors `512`/`1024`/`2048`/`4096`. |
| **D3 Integration (`21%`)** | `strict: true` schemas; `RFC 8707` audience tokens; Hybrid RAG (`ACL`s) vs. Agentic Search; gateway `idempotency_key`. |
| **D4 Evals/Debug (`17%`)** | Retrieval -> Tools -> Prompt -> Grounding; swap `(A,B)/(B,A)` judges; `pass@k` vs. `pass^k`; re-baseline model retirements. |
| **D5 Governance (`16%`)** | `PII` scrub before API + XML `<untrusted_document>` + code guards; `HITL` by exposure * reversibility. |
| **D6 Lifecycle (`7%`)** | Reject `"100% accuracy"` SLAs; write honest `ADR`s naming residual risks; hand over retirement dates + named owners. |
| **D7 Dev Enablement (`8%`)** | Versioned plugins + `managed-settings.json` (`deny > ask > allow`); `dontAsk` in `-p` CI; fresh-context PR reviews. |

---

## 🗂️ Directory & Navigation Guide

| Folder / Area | What It Contains | Best Starting File |
|---|---|---|
| **[Domain-Study-Guides/](./Domain-Study-Guides/D3-Integration.md)** | `7` canonical guides (`D1`–`D7`, `100%` weight). | [D3](./Domain-Study-Guides/D3-Integration.md) · [D1](./Domain-Study-Guides/D1-Solution-Design-and-Architecture.md) · [D4](./Domain-Study-Guides/D4-Evaluation-Testing-and-Optimization.md) · [D5](./Domain-Study-Guides/D5-Governance-Safety-and-Risk-Management.md) · [D2](./Domain-Study-Guides/D2-Claude-Models-Prompting-and-Context-Engineering.md) · [D7](./Domain-Study-Guides/D7-Developer-Productivity-and-Enablement.md) · [D6](./Domain-Study-Guides/D6-Stakeholder-Communication-and-Lifecycle-Management.md) |
| **[Architecture-Scenarios/](./Architecture-Scenarios/Scenarios.md)** | `21` enterprise scenarios + `2` cross-domain deep dives + `architecture_sim.py`. | [Scenarios.md](./Architecture-Scenarios/Scenarios.md) · [Residency/Compliance](./Architecture-Scenarios/Residency-Runtime-And-Compliance-Deep-Dive.md) · [Integration/RAG](./Architecture-Scenarios/Integration-Retrieval-And-Reliability-Deep-Dive.md) |
| **[Decision-Tradeoffs/](./Decision-Tradeoffs/Diagnostics.md)** | `10` architecture, config, trace & ADR diagnostic cases (`AD01`–`AD10`). | [Diagnostics.md](./Decision-Tradeoffs/Diagnostics.md) |
| **[Cheat-Sheets/](./Cheat-Sheets/Quick-Reference.md)** | Parity tables, 8 decision sequences, confusion pairs, and red-flag filters. | [Quick-Reference.md](./Cheat-Sheets/Quick-Reference.md) · [Exam-Distractors-and-Lookalikes.md](./Cheat-Sheets/Exam-Distractors-and-Lookalikes.md) |
| **[Refreshers/](./Refreshers/CCAR-P-One-Doc-Master-Notes.md)** | Single-document master notes + 15–30 min exam-day rapid sheet. | [One-Doc Master Notes](./Refreshers/CCAR-P-One-Doc-Master-Notes.md) · [Pre-Exam-Refresher.md](./Refreshers/Pre-Exam-Refresher.md) |
| **[Question-Bank/](./Question-Bank/Questions.md) & [Mock-Exams/](./Mock-Exams/Mock-Exam-7-Full-Length.md)** | `30` standalone items + `6` × 35-item sprints + `1` × 70-item full simulation (`310` total). | [Questions.md](./Question-Bank/Questions.md) · [Mock-1](./Mock-Exams/Mock-Exam-1.md)–[6](./Mock-Exams/Mock-Exam-6.md) · [Mock-7 (70Q)](./Mock-Exams/Mock-Exam-7-Full-Length.md) |
| **[Notebooks/](./Notebooks/README.md) · [Capstone/](./Capstone/README.md)** | `7` offline-first `.ipynb` notebooks (`D1`–`D7`) + 7-domain Python engine + `cert_diagnostics.py`. | [Notebooks/README.md](./Notebooks/README.md) · [Capstone/README.md](./Capstone/README.md) · [Error-Notebook.md](./Error-Notebook.md) |
| **[docs/](./docs/README.md)** | Browser Study Wiki (`30` pages + per-page notes) & Timed Exam Simulator (`310` items). | [docs/README.md](./docs/README.md) |

---

## 🚀 Quick Start (Local Labs & Tests)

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

## 📝 Notes & Maintenance
- **Agentic setup:** Shared rules in [AGENTS.md](./AGENTS.md), [GEMINI.md](./GEMINI.md), [CLAUDE.md](./CLAUDE.md), [SESSION-HANDOFF.md](./SESSION-HANDOFF.md), and [WORKLOG.md](./WORKLOG.md); templates in [TEMPLATES/](./TEMPLATES/); skills in [.agents/skills/](./.agents/skills/ccarp-authoring/SKILL.md) and [.claude/skills/](./.claude/skills/ccarp-authoring/SKILL.md); Claude Code subagents in `.claude/agents/`.
- **Attribution:** Official exam content, weights, and policies belong to Anthropic; verify post-December 2026 updates in Anthropic Partner Academy before booking your exam.
