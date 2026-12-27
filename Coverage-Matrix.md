# CCAR-P Coverage Matrix (`v1.1 · Effective December 7, 2026`)

This matrix maps all **39 named skills** from the active December 7, 2026 `CCAR-P` blueprint to their exact Domain Study Guide sections (`D1`–`D7`), `Mock-Exam-1..6` item ranges, `cert_diagnostics.py` helpers, scenarios, diagnostics, and practice questions. Status values strictly use `Covered`, `Partial`, `Missing`, or `Needs current-version verification`.

---

## Domain 1: Solution Design and Architecture (`18%`)

| Skill | D1 Guide Section | Prep Artifacts & `Mock-Exam-1..6` | `cert_diagnostics.py` | Status |
|---|---|---|---|---|
| Task Delegation Between Claude and Humans | [D1 Section 4.1](./Domain-Study-Guides/D1-Solution-Design-and-Architecture.md#41-task-delegation-between-claude-and-humans) | [Scenarios S1–S3](./Architecture-Scenarios/Scenarios.md), [Mock 1–6 (`M1–M6`)](./Mock-Exams/Mock-Exam-1.md) | — | `Covered` |
| End-to-End Architecture Evaluation | [D1 Section 4.2](./Domain-Study-Guides/D1-Solution-Design-and-Architecture.md#42-end-to-end-architecture-evaluation) | [Diag 1](./Decision-Tradeoffs/Diagnostics.md), [Mock 1–6 (`M1–M6`)](./Mock-Exams/Mock-Exam-2.md) | `solve_deployment_architecture` | `Covered` |
| Architectural Pattern Selection | [D1 Section 4.3](./Domain-Study-Guides/D1-Solution-Design-and-Architecture.md#43-architectural-pattern-selection) | [Q1–Q5](./Question-Bank/Questions.md), [Mock 1–6 (`M1–M6`)](./Mock-Exams/Mock-Exam-3.md) | — | `Covered` |
| Orchestrator and Subagent Decomposition | [D1 Section 4.4](./Domain-Study-Guides/D1-Solution-Design-and-Architecture.md#44-orchestrator-and-subagent-decomposition) | [Diag 2](./Decision-Tradeoffs/Diagnostics.md), [Mock 1–6 (`M1–M6`)](./Mock-Exams/Mock-Exam-4.md) | — | `Covered` |
| Value-Based Architectural Decisions | [D1 Section 4.5](./Domain-Study-Guides/D1-Solution-Design-and-Architecture.md#45-value-based-architectural-decisions) | [Scenarios S2–S3](./Architecture-Scenarios/Scenarios.md), [Mock 1–6 (`M1–M6`)](./Mock-Exams/Mock-Exam-5.md) | — | `Covered` |
| Deployment Surface and Agent Runtime Selection | [D1 Section 4.6](./Domain-Study-Guides/D1-Solution-Design-and-Architecture.md#46-deployment-surface-and-agent-runtime-selection) | [Diag 1](./Decision-Tradeoffs/Diagnostics.md), [Mock 1–6 (`M1–M6`)](./Mock-Exams/Mock-Exam-6.md) | [`solve_deployment_architecture`](./cert_diagnostics.py) | `Covered` |

---

## Domain 2: Claude Models, Prompting, and Context Engineering (`13%`)

| Skill | D2 Guide Section | Prep Artifacts & `Mock-Exam-1..6` | `cert_diagnostics.py` | Status |
|---|---|---|---|---|
| Model Tier Selection | [D2 Section 4.1](./Domain-Study-Guides/D2-Claude-Models-Prompting-and-Context-Engineering.md#41-model-tier-selection) | [Q6](./Question-Bank/Questions.md), [Mock 1–6 (`M7–M11`)](./Mock-Exams/Mock-Exam-1.md) | — | `Covered` |
| System Prompt Diagnosis and Revision | [D2 Section 4.2](./Domain-Study-Guides/D2-Claude-Models-Prompting-and-Context-Engineering.md#42-system-prompt-diagnosis-and-revision) | [Diag 3](./Decision-Tradeoffs/Diagnostics.md), [Mock 1–6 (`M7–M11`)](./Mock-Exams/Mock-Exam-2.md) | — | `Covered` |
| Prompting Technique Selection | [D2 Section 4.3](./Domain-Study-Guides/D2-Claude-Models-Prompting-and-Context-Engineering.md#43-prompting-technique-selection) | [Q7](./Question-Bank/Questions.md), [Mock 1–6 (`M7–M11`)](./Mock-Exams/Mock-Exam-3.md) | — | `Covered` |
| Context Composition and Token Economics | [D2 Section 4.4](./Domain-Study-Guides/D2-Claude-Models-Prompting-and-Context-Engineering.md#44-context-composition-and-token-economics) | [Scenarios S4–S6](./Architecture-Scenarios/Scenarios.md), [Mock 1–6 (`M7–M11`)](./Mock-Exams/Mock-Exam-4.md) | — | `Covered` |
| Cache Breakpoints and Reusable Packaging | [D2 Section 4.5](./Domain-Study-Guides/D2-Claude-Models-Prompting-and-Context-Engineering.md#45-cache-breakpoints-and-reusable-packaging) | [TRAP-03](./Error-Notebook.md), [Mock 1–6 (`M7–M11`)](./Mock-Exams/Mock-Exam-5.md) | [`validate_cache_floor`](./cert_diagnostics.py) | `Covered` |
| Reasoning Effort and Context Lifecycle | [D2 Section 4.6](./Domain-Study-Guides/D2-Claude-Models-Prompting-and-Context-Engineering.md#46-reasoning-effort-and-context-lifecycle) | [Q8–Q9](./Question-Bank/Questions.md), [Mock 1–6 (`M7–M11`)](./Mock-Exams/Mock-Exam-6.md) | — | `Covered` |

---

## Domain 3: Integration (`21%`)

| Skill | D3 Guide Section | Prep Artifacts & `Mock-Exam-1..6` | `cert_diagnostics.py` | Status |
|---|---|---|---|---|
| Least-Privilege Tool Configuration | [D3 Section 4.1](./Domain-Study-Guides/D3-Integration.md#41-least-privilege-tool-configuration) | [Q10](./Question-Bank/Questions.md), [Mock 1–6 (`M12–M18`)](./Mock-Exams/Mock-Exam-1.md) | — | `Covered` |
| Authentication and Authorization Posture | [D3 Section 4.2](./Domain-Study-Guides/D3-Integration.md#42-authentication-and-authorization-posture) | [Diag 4](./Decision-Tradeoffs/Diagnostics.md), [Mock 1–6 (`M12–M18`)](./Mock-Exams/Mock-Exam-2.md) | — | `Covered` |
| Relieving the Binding Performance Constraint | [D3 Section 4.3](./Domain-Study-Guides/D3-Integration.md#43-relieving-the-binding-performance-constraint) | [Scenarios S7–S9](./Architecture-Scenarios/Scenarios.md), [Mock 1–6 (`M12–M18`)](./Mock-Exams/Mock-Exam-3.md) | `select_retrieval_architecture` | `Covered` |
| Instrumentation and Monitoring Gaps | [D3 Section 4.4](./Domain-Study-Guides/D3-Integration.md#44-instrumentation-and-monitoring-gaps) | [Q11](./Question-Bank/Questions.md), [Mock 1–6 (`M12–M18`)](./Mock-Exams/Mock-Exam-4.md) | — | `Covered` |
| Retrieval Architecture Selection | [D3 Section 4.5](./Domain-Study-Guides/D3-Integration.md#45-retrieval-architecture-selection) | [Scenarios S7–S9](./Architecture-Scenarios/Scenarios.md), [Mock 1–6 (`M12–M18`)](./Mock-Exams/Mock-Exam-5.md) | [`select_retrieval_architecture`](./cert_diagnostics.py) | `Covered` |
| Connection Mechanism Selection | [D3 Section 4.6](./Domain-Study-Guides/D3-Integration.md#46-connection-mechanism-selection) | [Q12–Q13](./Question-Bank/Questions.md), [Mock 1–6 (`M12–M18`)](./Mock-Exams/Mock-Exam-6.md) | — | `Covered` |
| Progressive Discovery vs. Monolithic Context Loading | [D3 Section 4.7](./Domain-Study-Guides/D3-Integration.md#47-progressive-discovery-vs-monolithic-context-loading) | [Diag 5](./Decision-Tradeoffs/Diagnostics.md), [Mock 1–6 (`M12–M18`)](./Mock-Exams/Mock-Exam-1.md) | — | `Covered` |
| Production Reliability Controls | [D3 Section 4.8](./Domain-Study-Guides/D3-Integration.md#48-production-reliability-controls) | [Q14–Q15](./Question-Bank/Questions.md), [TRAP-04](./Error-Notebook.md), [Mock 1–6 (`M12–M18`)](./Mock-Exams/Mock-Exam-2.md) | — | `Covered` |

---

## Domain 4: Evaluation, Testing, and Optimization (`17%`)

| Skill | D4 Guide Section | Prep Artifacts & `Mock-Exam-1..6` | `cert_diagnostics.py` | Status |
|---|---|---|---|---|
| Evaluation Coverage Gaps | [D4 Section 4.1](./Domain-Study-Guides/D4-Evaluation-Testing-and-Optimization.md#41-evaluation-coverage-gaps) | [Q16](./Question-Bank/Questions.md), [Mock 1–6 (`M19–M24`)](./Mock-Exams/Mock-Exam-1.md) | [`score_mock_exam`](./cert_diagnostics.py) | `Covered` |
| Deriving Evaluations from Business Processes | [D4 Section 4.2](./Domain-Study-Guides/D4-Evaluation-Testing-and-Optimization.md#42-deriving-evaluations-from-business-processes) | [Scenarios S10–S12](./Architecture-Scenarios/Scenarios.md), [Mock 1–6 (`M19–M24`)](./Mock-Exams/Mock-Exam-2.md) | — | `Covered` |
| LLM-as-Judge Design and Bias | [D4 Section 4.3](./Domain-Study-Guides/D4-Evaluation-Testing-and-Optimization.md#43-llm-as-judge-design-and-bias) | [Diag 6](./Decision-Tradeoffs/Diagnostics.md), [Mock 1–6 (`M19–M24`)](./Mock-Exams/Mock-Exam-3.md) | — | `Covered` |
| Experimental Design for Configuration Comparison | [D4 Section 4.4](./Domain-Study-Guides/D4-Evaluation-Testing-and-Optimization.md#44-experimental-design-for-configuration-comparison) | [Q17–Q18](./Question-Bank/Questions.md), [TRAP-05](./Error-Notebook.md), [Mock 1–6 (`M19–M24`)](./Mock-Exams/Mock-Exam-4.md) | `score_mock_exam` | `Covered` |
| Root-Cause Isolation from Logs and Traces | [D4 Section 4.5](./Domain-Study-Guides/D4-Evaluation-Testing-and-Optimization.md#45-root-cause-isolation-from-logs-and-traces) | [Diag 7](./Decision-Tradeoffs/Diagnostics.md), [Mock 1–6 (`M19–M24`)](./Mock-Exams/Mock-Exam-5.md) | — | `Covered` |
| Cost and Latency Optimization | [D4 Section 4.6](./Domain-Study-Guides/D4-Evaluation-Testing-and-Optimization.md#46-cost-and-latency-optimization) | [Q19](./Question-Bank/Questions.md), [Mock 1–6 (`M19–M24`)](./Mock-Exams/Mock-Exam-6.md) | — | `Covered` |
| Model Version Migration | [D4 Section 4.7](./Domain-Study-Guides/D4-Evaluation-Testing-and-Optimization.md#47-model-version-migration) | [Q20](./Question-Bank/Questions.md), [Diag 3](./Decision-Tradeoffs/Diagnostics.md), [Mock 1–6 (`M19–M24`)](./Mock-Exams/Mock-Exam-1.md) | — | `Covered` |

---

## Domain 5: Governance, Safety, and Risk Management (`16%`)

| Skill | D5 Guide Section | Prep Artifacts & `Mock-Exam-1..6` | `cert_diagnostics.py` | Status |
|---|---|---|---|---|
| Guardrail Placement | [D5 Section 4.1](./Domain-Study-Guides/D5-Governance-Safety-and-Risk-Management.md#41-guardrail-placement-precision-over-blanket-blocking) | [Q21](./Question-Bank/Questions.md), [Mock 1–6 (`M25–M30`)](./Mock-Exams/Mock-Exam-1.md) | `evaluate_hitl_gate` | `Covered` |
| Prompt Injection Surface and Controls | [D5 Section 4.2](./Domain-Study-Guides/D5-Governance-Safety-and-Risk-Management.md#42-prompt-injection-surface-and-controls) | [Diag 8](./Decision-Tradeoffs/Diagnostics.md), [Mock 1–6 (`M25–M30`)](./Mock-Exams/Mock-Exam-2.md) | — | `Covered` |
| Risk Assessment and Ranking | [D5 Section 4.3](./Domain-Study-Guides/D5-Governance-Safety-and-Risk-Management.md#43-risk-assessment-and-ranking-by-exposure) | [Scenarios S13–S15](./Architecture-Scenarios/Scenarios.md), [Mock 1–6 (`M25–M30`)](./Mock-Exams/Mock-Exam-3.md) | — | `Covered` |
| Human-in-the-Loop Checkpoints | [D5 Section 4.4](./Domain-Study-Guides/D5-Governance-Safety-and-Risk-Management.md#44-human-in-the-loop-hitl-checkpoints) | [TRAP-06](./Error-Notebook.md), [Mock 1–6 (`M25–M30`)](./Mock-Exams/Mock-Exam-4.md) | [`evaluate_hitl_gate`](./cert_diagnostics.py) | `Covered` |
| Architectural Controls for Compliance Obligations | [D5 Section 4.5](./Domain-Study-Guides/D5-Governance-Safety-and-Risk-Management.md#45-architectural-controls-for-compliance-obligations) | [Q22–Q24](./Question-Bank/Questions.md), [Mock 1–6 (`M25–M30`)](./Mock-Exams/Mock-Exam-5.md) | — | `Covered` |
| Bias Source Identification and Mitigation | [D5 Section 4.6](./Domain-Study-Guides/D5-Governance-Safety-and-Risk-Management.md#46-bias-source-identification-and-mitigation) | [Q25](./Question-Bank/Questions.md), [Mock 1–6 (`M25–M30`)](./Mock-Exams/Mock-Exam-6.md) | — | `Covered` |

---

## Domain 6: Stakeholder Communication and Lifecycle Management (`7%`)

| Skill | D6 Guide Section | Prep Artifacts & `Mock-Exam-1..6` | `cert_diagnostics.py` | Status |
|---|---|---|---|---|
| Unsupportable Commitments in Requirements and SLAs | [D6 Section 4.1](./Domain-Study-Guides/D6-Stakeholder-Communication-and-Lifecycle-Management.md#41-unsupportable-commitments-in-requirements-and-slas) | [Scenarios S16–S18](./Architecture-Scenarios/Scenarios.md), [Mock 1–6 (`M31–M32`)](./Mock-Exams/Mock-Exam-1.md) | — | `Covered` |
| Architecture Decision Records | [D6 Section 4.2](./Domain-Study-Guides/D6-Stakeholder-Communication-and-Lifecycle-Management.md#42-architecture-decision-records-adrs) | [Diag 9](./Decision-Tradeoffs/Diagnostics.md), [Mock 1–6 (`M31–M32`)](./Mock-Exams/Mock-Exam-3.md) | — | `Covered` |
| Operational Handoff Completeness | [D6 Section 4.3](./Domain-Study-Guides/D6-Stakeholder-Communication-and-Lifecycle-Management.md#43-operational-handoff-completeness) | [Q26–Q27](./Question-Bank/Questions.md), [Mock 1–6 (`M31–M32`)](./Mock-Exams/Mock-Exam-5.md) | — | `Covered` |

---

## Domain 7: Developer Productivity and Operational Enablement (`8%`)

| Skill | D7 Guide Section | Prep Artifacts & `Mock-Exam-1..6` | `cert_diagnostics.py` | Status |
|---|---|---|---|---|
| Packaging and Distributing Claude Code Workflows | [D7 Section 4.1](./Domain-Study-Guides/D7-Developer-Productivity-and-Enablement.md#41-packaging-and-distributing-claude-code-workflows) | [Scenarios S19–S21](./Architecture-Scenarios/Scenarios.md), [Mock 1–6 (`M33–M35`)](./Mock-Exams/Mock-Exam-2.md) | — | `Covered` |
| Agent SDK and Claude Code Configuration | [D7 Section 4.2](./Domain-Study-Guides/D7-Developer-Productivity-and-Enablement.md#42-agent-sdk-and-claude-code-configuration) | [Diag 10](./Decision-Tradeoffs/Diagnostics.md), [Mock 1–6 (`M33–M35`)](./Mock-Exams/Mock-Exam-4.md) | — | `Covered` |
| Accountability for AI-Generated Code | [D7 Section 4.3](./Domain-Study-Guides/D7-Developer-Productivity-and-Enablement.md#43-accountability-for-ai-generated-code) | [Q28–Q30](./Question-Bank/Questions.md), [TRAP-07](./Error-Notebook.md), [Mock 1–6 (`M33–M35`)](./Mock-Exams/Mock-Exam-6.md) | — | `Covered` |

---

## Verification Summary: `Mock-Exam-1..6` & `cert_diagnostics.py`

- **Total Official Named Skills Covered:** `39 / 39` (`D1`: 6, `D2`: 6, `D3`: 8, `D4`: 7, `D5`: 6, `D6`: 3, `D7`: 3).
- **Weighted Mock Exams (`Mock-Exam-1.md`–`Mock-Exam-7-Full-Length.md`):** Six 35-item timed sprints mirror the exact `CCAR-P` domain distribution (`D1`: `M1–M6`, `D2`: `M7–M11`, `D3`: `M12–M18`, `D4`: `M19–M24`, `D5`: `M25–M30`, `D6`: `M31–M32`, `D7`: `M33–M35`), plus one full-length 70-item / 120-minute simulation (`Mock-Exam-7-Full-Length.md`).
  - [Mock-Exam-1.md](./Mock-Exams/Mock-Exam-1.md) · [Mock-Exam-2.md](./Mock-Exams/Mock-Exam-2.md) · [Mock-Exam-3.md](./Mock-Exams/Mock-Exam-3.md) · [Mock-Exam-4.md](./Mock-Exams/Mock-Exam-4.md) · [Mock-Exam-5.md](./Mock-Exams/Mock-Exam-5.md) · [Mock-Exam-6.md](./Mock-Exams/Mock-Exam-6.md) · [Mock-Exam-7-Full-Length.md](./Mock-Exams/Mock-Exam-7-Full-Length.md)
- **Additional Study Suites:** [Notebooks (`D1`–`D7` `.ipynb`)](./Notebooks/README.md) · [One-Doc Master Notes](./Refreshers/CCAR-P-One-Doc-Master-Notes.md) · [Enterprise Capstone (`architect_engine.py`)](./Capstone/README.md)
- **Executable Reference Functions in [`cert_diagnostics.py`](./cert_diagnostics.py):**
  - `solve_deployment_architecture` → `D1 Section 4.6` (cloud-boundary residency, zero-data retention, Managed Agents, and Foundry HTTP `400` exclusions)
  - `validate_cache_floor` → `D2 Section 4.5` (model-tier prompt-cache minimum prefix floors)
  - `select_retrieval_architecture` → `D3 Sections 4.3 and 4.5` (corpus scale, latency SLA, freshness, and Contextual Retrieval)
  - `score_mock_exam` → `D4 Section 4.1` & `Mock-Exam-1..6` (weighted domain readiness scoring)
  - `evaluate_hitl_gate` → `D5 Sections 4.1 and 4.4` (reversibility-based Human-in-the-Loop checkpointing)
