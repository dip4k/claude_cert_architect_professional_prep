# 🎓 Claude Certified Architect – Professional (`CCAR-P`)

Welcome to the interactive **Study Wiki & Exam Simulator** for **`CCAR-P` (Blueprint `v1.1`, Effective Dec 7, 2026)**. Explore all `7` enterprise domains, `39` skills, `21` architecture scenarios, and **`310` practice items** right in your browser.

> **🚀 Fastest Start:** Open [**📘 One-Doc Master Notes**](./Refreshers/CCAR-P-One-Doc-Master-Notes.md) for the complete `7`-domain summary, or jump straight into [**📝 Exam Simulator (`310` items)**](#simulator).

---

## 🧭 Choose Your Path

| If you have... | Start Here | Next Step |
|---|---|---|
| **⚡ 1–2 Hours** *(Exam-week refresh)* | [**One-Doc Master Notes**](./Refreshers/CCAR-P-One-Doc-Master-Notes.md) | [Exam Distractors](./Cheat-Sheets/Exam-Distractors-and-Lookalikes.md) → [Pre-Exam Refresher](./Refreshers/Pre-Exam-Refresher.md) |
| **🎯 A Few Days** *(Constraint trade-offs)* | [**Exam Simulator (`310` items)**](#simulator) | Sit `Mock-Exam-7` (`70Q / 120m`) → [Decision Trade-Offs (`AD01`–`AD10`)](./Decision-Tradeoffs/Diagnostics.md) |
| **📚 1–2 Weeks** *(Full mastery)* | [**Learning Action Plan**](./LEARNING-ACTION-PLAN.md) | Top `4` domains (`72%`): [D3 (21%)](./Domain-Study-Guides/D3-Integration.md) → [D1 (18%)](./Domain-Study-Guides/D1-Solution-Design-and-Architecture.md) → [D4 (17%)](./Domain-Study-Guides/D4-Evaluation-Testing-and-Optimization.md) → [D5 (16%)](./Domain-Study-Guides/D5-Governance-Safety-and-Risk-Management.md) |

---

## 📋 Exam at a Glance (`v1.1`, Effective Dec 7, 2026)

| Detail | Specification |
|---|---|
| **Questions & Time** | **70 items** (`60` scored, `10` unscored pretest) in **120 minutes** |
| **Passing Score & Fee** | **720** scaled (`100`–`1,000`) · **`$175 USD`** · Valid **12 months** |
| **Retakes** | **14 / 30 / 90 days** after failed attempts (max 4 per 12 months) |
| **Domain Weights** | `D3` (`21%`) · `D1` (`18%`) · `D4` (`17%`) · `D5` (`16%`) · `D2` (`13%`) · `D7` (`8%`) · `D6` (`7%`) |

---

## 🧠 5 Architectural Rules & 7 Memory Cues

1. **Separate cloud residency from retention (`ZDR`):** Zero Data Retention never keeps compute inside AWS/GCP/Azure (`Bedrock`/`Vertex`/`Foundry`).
2. **Enforce safety in code, not prompts:** Never rely on system-prompt reminders for financial approvals or injection defense.
3. **Preserve `Tools -> System -> Messages`:** Keep static prefixes immutable and append mid-session deltas cleanly.
4. **Gate only irreversible exposure:** Place `HITL` checkpoints on high-stakes mutations—never on reads or confidence scores.
5. **Diagnose bottom-up:** Check **Retrieval → Tools/Subagents → Prompt/Schema → Grounding → Model Tier** before upgrading models.

| Domain | Weight | One-Line Memory Cue |
|---|---:|---|
| [**D1 Design**](./Domain-Study-Guides/D1-Solution-Design-and-Architecture.md) | `18%` | Simplest pattern first; empty `[]` hub-and-spoke subagents; match runtime to residency (`Foundry` lacks Files/Skills/`PTC`). |
| [**D2 Models & Context**](./Domain-Study-Guides/D2-Claude-Models-Prompting-and-Context-Engineering.md) | `13%` | `Haiku <=100K` cliff; `output_config.format` (never with Citations); cache floors `512`/`1024`/`2048`/`4096`. |
| [**D3 Integration**](./Domain-Study-Guides/D3-Integration.md) | `21%` | `strict: true` schemas; `RFC 8707` audience tokens; Hybrid RAG (`ACL`s) vs. Agentic Search; gateway `idempotency_key`. |
| [**D4 Evals & Debug**](./Domain-Study-Guides/D4-Evaluation-Testing-and-Optimization.md) | `17%` | Retrieval → Tools → Prompt → Grounding; swap `(A,B)/(B,A)` judges; `pass@k` vs. `pass^k`; re-baseline model retirements. |
| [**D5 Governance**](./Domain-Study-Guides/D5-Governance-Safety-and-Risk-Management.md) | `16%` | `PII` scrub before API + XML `<untrusted_document>` + code guards; `HITL` by exposure * reversibility. |
| [**D6 Lifecycle**](./Domain-Study-Guides/D6-Stakeholder-Communication-and-Lifecycle-Management.md) | `7%` | Reject `"100% accuracy"` `SLA`s; write honest `ADR`s naming residual risks; hand over retirement dates + named owners. |
| [**D7 Dev Enablement**](./Domain-Study-Guides/D7-Developer-Productivity-and-Enablement.md) | `8%` | Versioned plugins + `managed-settings.json` (`deny > ask > allow`); `dontAsk` in `-p` CI; fresh-context PR reviews. |

---

## 🗂️ Quick Wiki Navigation

- **Guides & Blueprint:** [Exam Blueprint](./Exam-Blueprint.md) · [Pre-Dec-7 → Dec-7 Delta](./Pre-Dec-7-to-Dec-7-Delta.md) · [Coverage Matrix](./Coverage-Matrix.md) · [Error Notebook](./Error-Notebook.md)
- **Scenarios & Trade-Offs:** [21 Enterprise Scenarios](./Architecture-Scenarios/Scenarios.md) · [Decision Trade-Offs (`AD01`–`AD10`)](./Decision-Tradeoffs/Diagnostics.md)
- **Cheat Sheets & Labs:** [One-Doc Master Notes](./Refreshers/CCAR-P-One-Doc-Master-Notes.md) · [Quick Reference](./Cheat-Sheets/Quick-Reference.md) · [Practice Notebooks](./Notebooks/README.md) · [Exam Simulator (`310` Items)](#simulator)

---

## 🎓 Other Claude Certification Prep Suites

| Track | Focus | Open Wiki & Simulator |
|---|---|---|
| **Claude Certified Developer – Foundations (`CCDV-F`)** | Core API, agents, Claude Code, evals, security, MCP (`627` items) | [Open `CCDV-F`](https://dip4k.github.io/claude_cert_developer_foundation_prep/) |
| **Claude Certified Architect – Foundations (`CCAR-F`)** | Systems architecture, 5 domains, 6 production scenarios (`400` items) | [Open `CCAR-F`](https://dip4k.github.io/claude_cert_architect_foundation_prep/) |
| **Claude Certified Developer – Professional (`CCDV-P`)** | Production integration, `OTel`, `ZDR`, guardrails, fleet ops (`312` items) | [Open `CCDV-P`](https://dip4k.github.io/claude_cert_developer_professional_prep/) |
