# 📘 `CCAR-P` One-Document Master Notes (`v1.1`, Effective December 7, 2026)

Everything you need to pass **Claude Certified Architect – Professional (`CCAR-P`, Blueprint `v1.1`, Effective Dec 7, 2026)** in one clean, plain-English master document. Use this as your core synthesis read, then test yourself on [Scenarios.md](../Architecture-Scenarios/Scenarios.md), [Diagnostics.md](../Decision-Tradeoffs/Diagnostics.md), and [Mock-Exam-7-Full-Length.md](../Mock-Exams/Mock-Exam-7-Full-Length.md).

---

## 0. Exam at a Glance & The 5 Architectural Rules

**Logistics (`v1.1`):** `70` items (`60` scored + `10` unscored) · **`120` minutes** (`~1.71` min/item) · Passing score **`720`** (`100`–`1,000`) · Fee `$175 USD` · Valid `12` months (free on-time renewal) · Retakes `14 / 30 / 90` days (max 4/year).

**Domain Weights (`100%`):** `D3` Integration **`21%`** · `D1` Solution Design **`18%`** · `D4` Evaluation & Testing **`17%`** · `D5` Governance & Risk **`16%`** *(top 4 = `72%`)* · `D2` Models & Context **`13%`** · `D7` Dev Productivity **`8%`** · `D6` Stakeholder Comms & Lifecycle **`7%`**.

**5 Architectural Builder Rules** *(every `CCAR-P` item hinges on finding the binding constraint first)*:
1. **Separate cloud residency from retention (`ZDR`):** `ZDR` stops post-call storage on `1P`; it does **not** keep compute inside AWS/GCP/Azure (`Bedrock`/`Vertex`/`Foundry`).
2. **Enforce invariants in code, not prompts:** Never rely on `"ask before wiring money"` or `"ignore injections"` inside system prompts.
3. **Never change `Tools -> System -> Messages` mid-session:** Keep static tools/instructions/Skills at the front and append deltas cleanly.
4. **Gate only irreversible side effects:** Put Human-in-the-Loop (`HITL`) pauses on destructive/financial mutations—never on read-only lookups or self-confidence scores.
5. **Measure the real failure layer before tuning:** Walk **Retrieval -> Tools/Subagents -> Prompt/Schema -> Grounding -> Model Tier/Effort**.

| Domain | One-Line Memory Cue |
|---|---|
| **D1 Design (`18%`)** | Workflow before agent; flat `[]` hub-and-spoke subagents; match runtime to cloud residency (`Foundry` lacks Files/Skills/`PTC`). |
| **D2 Models/Context (`13%`)** | `Haiku` `<=100K` cliff; `output_config.format` on first call (never w/ Citations); `Tools -> System -> Messages` cache floors. |
| **D3 Integration (`21%`)** | `strict: true` schemas; `RFC 8707` audience tokens; Hybrid RAG (`ACL`s + huge) vs. Agentic Search (`max_steps`); gateway `idempotency_key`. |
| **D4 Evals/Debug (`17%`)** | Trace Retrieval -> Tools -> Prompt -> Grounding; swap `(A,B)/(B,A)` judges; `pass@k` vs. `pass^k`; re-baseline after model retirements. |
| **D5 Governance (`16%`)** | `PII` scrub before API + XML `<untrusted_document>` + code validation; `HITL` on exposure * reversibility; don't blame prompts for skewed data. |
| **D6 Lifecycle (`7%`)** | Push back on `"100% accuracy"`; honest `ADR`s naming accepted risks; hand over model retirement dates + named MCP owners. |
| **D7 Dev Enablement (`8%`)** | Versioned team plugins + `managed-settings.json` (`deny > ask > allow`); `dontAsk` in `-p` CI; fresh-context human PR review. |

---

## 1. Domain 1 — Solution Design & Architecture (`18%`)

```mermaid
---
config:
  fontFamily: "Arial, sans-serif"
  flowchart:
    padding: 16
---
flowchart LR
  subgraph C["Hard Cloud Residency?"]
    direction TB
    B1["Yes -> Bedrock / Vertex / Foundry"] --> B2["Own Agent SDK loop\nAccept feature lag"]
  end
  subgraph A["Anthropic 1P API / ZDR"]
    direction TB
    A1["Managed Agents GA"] --> A2["Files API + Skills + PTC\n(Hub-and-spoke empty [])"]
  end
```

- **Task Delegation (`D1.1`):** Let Claude read, summarize, and draft; pause irreversible external mutations (payments, legal commitments) in application code for human sign-off.
- **End-to-End Bottlenecks (`D1.2`–`D1.3`):** Trace peak traffic before scaling web pods—real bottlenecks are usually uncached `80K` prompts, single-process tool servers, or missing `ACL` checks. Pick the simplest pattern: single call -> fixed workflow -> bounded open-ended agent.
- **Hub-and-Spoke Subagents (`D1.4`):** Subagents start with empty memory (`[]`) and pass structured outputs back to a single orchestrator (no nested peer chatter). Preserve `ThinkingBlock` signatures and replay `stop_reason == "pause_turn"` unchanged.
- **Surface Parity (`D1.5`–`D1.6`):** `Claude Managed Agents` is GA on `1P`, Public Preview on Bedrock, and **unavailable on Vertex AI and Microsoft Foundry**. **Microsoft Foundry** rejects `Files API`, `Agent Skills`, `Dynamic Filtering`, `Programmatic Tool Calling (PTC)`, `response inclusion`, and `cache bypass` with **`HTTP 400`**.

---

## 2. Domain 2 — Claude Models, Prompting & Context (`13%`)

- **Model Tiers & Prompts (`D2.1`–`D2.3`):** `Haiku 5.5` for triage/guardrails (`5x` price jump above **`100K` tokens**), `Sonnet 5.5` as default workhorse, `Opus 5.5` for dense multi-constraint reasoning. Never upgrade tiers to mask unclear prompts or broken search. Enforce JSON on call #1 via `output_config={"format": ...}` or `.parse()`—**never combine Structured Outputs with Citations** (`HTTP 400`), and never send trailing `"{"` assistant prefill on `4.6+`/`5.x` (`HTTP 400`).
- **Cache Ordering & Floors (`D2.4`–`D2.5`):** Prefix hashing runs strictly **`Tools -> System -> Messages`**. Keep `tool_choice`, `output_config.effort`, and `citations` unchanged mid-session. Meet exact minimum floors (`512` on `5.2`/`5.5`, `1,024` on `sonnet-4-6`/`4-8`/`5`, `2,048` on `opus-4-7`, `4,096` on `haiku-4-5`/`opus-4-5`/`4-6`) or caching silently skips.
- **Adaptive Thinking & Long Sessions (`D2.6`):** On `4.7+`/`5.x`, pass `thinking={"type": "adaptive"}` + `output_config={"effort": ...}` (`budget_tokens` returns `HTTP 400`). Pair tool pruning (`clear_tool_uses_20250919`) with on-demand **`compact-2026-09-04`** (never `compact-2026-01-12` -> `400`), and pin exact **Case Facts** outside compaction summaries.

---

## 3. Domain 3 — Integration (`21%`, Highest Weight)

```mermaid
---
config:
  fontFamily: "Arial, sans-serif"
  flowchart:
    padding: 16
---
flowchart LR
  subgraph R["Retrieval Strategy"]
    direction TB
    FC["<=60% Window Static\n-> Full-Corpus Cache"] --> HG["Millions / Tight SLA\n-> Hybrid RAG + ACLs"]
    HG --> AG["Live Multi-Hop\n-> Agentic Search (max_steps)"]
  end
  subgraph T["Safe Tooling & Auth"]
    direction TB
    O1["OAuth 2.1 + RFC 8707\n+ Origin check"] --> I1["Gateway idempotency_key\n+ strict: true (4-5 tools)"]
  end
```

- **Tools & Schemas (`D3.1`):** Scope each agent to `4–5` tools, split read vs. write, set `strict: true` (`additionalProperties: false`), return **`isError: false`** on `0` valid search hits (`isError: true` for real failures; note `MCP` `isError` vs. Messages `is_error`), and remember thinking mode allows only `tool_choice` `"auto"` or `"none"`.
- **Auth (`D3.2`):** Short-lived `OAuth 2.1` tokens with **`RFC 8707`** audience binding + `RFC 9207` issuer checks, `Origin` validation on Streamable HTTP `MCP`, and backend per-caller `ACL` enforcement.
- **Retrieval (`D3.3`, `D3.5`):** Full-corpus caching (`<= 60%` window, static) · Hybrid `RAG` (`BM25` + dense vectors + reranking + Contextual Retrieval + pre-filter `ACL`s + abstention) · Agentic Search (`max_steps` cap, live data).
- **Connections, Tracing & Retries (`D3.4`, `D3.6`–`D3.8`):** Propagate `OpenTelemetry` (`OTel`) trace IDs (`anthropic>=2.0` ships built-in OTel). Use `MCPServer` (`mcp>=2.0.0`, `streamable_http_client`) for shared governed tools, and `A2A` for cross-agent delegation. Load large toolsets via Progressive Discovery. Handle `429`/`529` with jitter backoff, and deduplicate write side effects via **`idempotency_key` inside the downstream tool server** (`/v1/messages` does not accept `Idempotency-Key`).

---

## 4. Domains 4 & 5 — Evaluation (`17%`) & Governance/Risk (`16%`)

- **Debugging Order (`D4.5`):** (1) Retrieval facts found? → (2) Tools/subagents succeeded? → (3) Prompt & schema clear? → (4) Grounding/abstention enforced? → (5) Model tier or `effort`.
- **Evaluation Quality (`D4.1`–`D4.4`, `D4.7`):** Test accuracy, groundedness, `p95`/`p99` speed, cost, safety, and security across real traffic. Swap `(A, B)`/`(B, A)` pairs (position bias), use length-neutral rubrics (verbosity bias), isolate evaluator models (self-preference), and track human agreement against drift (`Cohen's κ >= 0.70`). Use `pass@k` (at least one succeeds) vs. `pass^k` (every attempt succeeds). On model retirements (`claude-sonnet-4-5-20250929` retired `2026-11-30`; `claude-opus-4-5-20251101` retires `2027-01-22`), pin dated snapshots, run your golden suite, and re-baseline before cutting over traffic.
- **Safety & Governance (`D5.1`–`D5.6`):** Scrub `PII` before API calls, validate tool args before execution, strip unsafe links after reply, and reject blanket keyword bans that block legitimate queries. Quarantine external text inside XML tags (`<untrusted_document>`), separate read/write tools, and pin third-party `MCP`/Skill versions. Place `HITL` checkpoints by exposure (`likelihood * blast radius`) and reversibility—never on read-only lookups or model confidence scores. Fix bias at its actual source (data vs. prompt vs. test set).

---

## 5. Domains 6 & 7 — Lifecycle (`7%`) & Dev Productivity (`8%`)

- **Stakeholder Comms & Handoff (`D6.1`–`D6.3`):** Reject impossible `"100% accuracy"` or `"zero hallucination in 300ms"` guarantees; negotiate measurable golden-set targets and escalation paths. Write honest **`ADR`s** documenting the binding constraint, rejected alternatives, feature-lag/loop trade-offs, and residual risks. Hand off exact model IDs, retirement dates, fallback playbooks, quota alerts, and named `MCP` owners.
- **Org-Wide Claude Code (`D7.1`–`D7.3`):** Distribute repeatable team workflows (Skills, hooks, subagents, `.mcp.json` with `${ENV_VAR}`) as **versioned marketplace plugins**, while locking non-overridable controls in **`managed-settings.json`**. Pick **`dontAsk`** with explicit allowlists for headless CI (`-p`), restrict `bypassPermissions` to disposable secret-free sandboxes, isolate noisy skills via `context: fork`, keep personal MCPs in `~/.claude.json`, and enforce **fresh-context reviewer sessions** + human `PR` accountability.

---

## 6. Exam-Day Quick Verification Checklist

- [ ] Name the **one hard constraint first** (`Bedrock`/`Vertex`/`Foundry` residency vs. `ZDR`, `HITL` irreversibility, latency SLA, idempotency).
- [ ] Remember **Microsoft Foundry `400` exclusions** (`Files API`, `Agent Skills`, `Dynamic Filtering`, `PTC`) and **Managed Agents** availability (`1P` GA, Bedrock Preview, Vertex/Foundry Unavailable).
- [ ] Keep `Tools -> System -> Messages` immutable (`512` / `1,024` / `2,048` / `4,096` cache floors; `Haiku 5.5` `<=100K` tokens).
- [ ] Sit [Pre-Exam-Refresher.md](./Pre-Exam-Refresher.md) + [Mock-Exam-7-Full-Length.md](../Mock-Exams/Mock-Exam-7-Full-Length.md) before exam day.
