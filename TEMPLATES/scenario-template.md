# Architecture Scenario Format Template (`CCAR-P`)

Use this format when adding new enterprise scenarios to `Architecture-Scenarios/Scenarios.md`.

---

## `SXX` — `<Descriptive Enterprise Scenario Title>` (`DX.Y`, `<Secondary Skill IDs>`)

### Context & Constraints
Describe the organization, deployment boundary (Anthropic API vs Bedrock/Vertex/Foundry), latency SLA, corpus size, compliance/ZDR requirement, and operational risk.

### Binding Constraint & Trade-Off
Name the single constraint that drives the architecture (for example: hard data residency, irreversible side effects, or strict p95 latency) and state what must be traded off to satisfy it.

### Recommended Architecture
Explain the recommended design in plain, full sentences, including a short Python 3.12+ snippet or decision diagram when helpful.

### Rejected Alternatives
- **Rejected Approach 1:** Explain why it looks tempting and what concrete failure mode or parity gap breaks it here.
- **Rejected Approach 2:** Explain the hidden operational, governance, or cost flaw.

### Follow-Up Twister
Change one constraint (for example: switch from first-party API to Bedrock, or add an irreversible payment step) and state how the architecture changes.
