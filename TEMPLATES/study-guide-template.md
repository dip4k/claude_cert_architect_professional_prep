# Domain Study Guide Template (`CCAR-P`)

Use this structure when authoring or updating a file in `Domain-Study-Guides/`.

---

# `DX` — `<Official Domain Name>` (`<Weight>%`)

**Blueprint Target:** ~`<N>` of 60 scored items (`v1.1`, Dec 7, 2026) · **Named Skills:** `<Skill List>`

## 1. Why This Domain Matters
1–2 short paragraphs framing the architectural decisions tested in this domain, expanding every acronym on first use.

## 2. Core Mental Model & Diagram
Include a GitHub-safe Mermaid diagram (`htmlLabels: false` + `fontFamily: "Arial, sans-serif"` + `flowchart: { padding: 16 }`, labels `<= 25` chars/line).

## 3. Skill-by-Skill Walkthrough (`DX.1` – `DX.N`)
For each named skill:
- Explain the *why*, *how*, and trade-offs in full, fluent sentences before introducing jargon.
- Include a concise Python 3.12+ snippet or configuration example where applicable.
- Include at least 1 worked comparison table or numerical trade-off trace per guide.

## 4. Common Architectural Traps & Look-Alikes
Highlight tempting but wrong enterprise choices—linking to [Cheat-Sheets/Exam-Distractors-and-Lookalikes.md](../Cheat-Sheets/Exam-Distractors-and-Lookalikes.md) instead of duplicating long tables.

## 5. Quick Practice Links
Link directly to matching scenarios in `Architecture-Scenarios/`, diagnostic cases in `Decision-Tradeoffs/`, and the domain notebook in `Notebooks/`.
