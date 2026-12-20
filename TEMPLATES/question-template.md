# Question Format Template (`CCAR-P`)

Use this format for every new item in `Question-Bank/Questions.md` and `Mock-Exams/*.md`.

- Single-choice items use **4 options (`A`–`D`)**.
- **`Select TWO`** items use **5 options (`A`–`E`)**.
- Every distractor gets its own explicit per-letter explanation—never lump wrong options together.
- Write full, plain-English sentences (no telegraphic `=` / `;` / `+` shorthand outside code blocks).

---

## Single-Choice Item Template

**QXX (DX — `<Skill ID>`).** `<Enterprise architecture scenario stating binding constraints such as cloud residency, SLA, cost, reversibility, or governance.>` Which architecture best meets these requirements?
- A. `<Option A>`
- B. `<Option B>`
- C. `<Option C>`
- D. `<Option D>`

<details>
<summary>Answer & Rationale</summary>

- **Correct Answer:** **`B`**
- **Domain & Main Topic:** `DX` — `<Domain Name>` / `<Skill ID>: <Skill Name>`
- **Why Correct:** `<Plain-language explanation of the architectural trade-off and why option B satisfies the binding constraint.>`
- **Why Other Options Are Incorrect:**
  - **A:** `<Specific architectural reason option A fails or violates the constraint.>`
  - **C:** `<Specific architectural reason option C fails or violates the constraint.>`
  - **D:** `<Specific architectural reason option D fails or violates the constraint.>`
- **When to Pick Which (Exam Hint):** `<Concise decision rule separating B from the closest look-alike architecture.>`

</details>

---

## Multiple-Response (`Select TWO`) Item Template

**QXX (DX — `<Skill ID>`).** `<Enterprise scenario requiring two complementary architectural controls or decisions.>` Which **TWO** actions should the architect recommend? *(Select TWO.)*
- A. `<Option A>`
- B. `<Option B>`
- C. `<Option C>`
- D. `<Option D>`
- E. `<Option E>`

<details>
<summary>Answer & Rationale</summary>

- **Correct Answers:** **`A`, `D`**
- **Domain & Main Topic:** `DX` — `<Domain Name>` / `<Skill ID>: <Skill Name>`
- **Why Correct:** `<Explain why A and D together resolve the binding constraints without duplicating effort.>`
- **Why Other Options Are Incorrect:**
  - **B:** `<Specific reason option B is wrong.>`
  - **C:** `<Specific reason option C is wrong.>`
  - **E:** `<Specific reason option E is wrong.>`
- **When to Pick Which (Exam Hint):** `<Decision cue separating the two required controls from plausible distractors.>`

</details>
