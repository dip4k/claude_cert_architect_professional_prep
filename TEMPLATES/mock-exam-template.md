# Mock Exam Template (`CCAR-P v1.1`)

Use this blueprint distribution when authoring a new mock exam under `Mock-Exams/`.

## Target Distributions

| Domain | Weight | 35-Item Sprint | Full 70-Item (60 Scored + 10 Unscored) |
|---|---:|---:|---:|
| **D1** Solution Design and Architecture | 18% | 6 | 11 scored + 2 pretest (`13`) |
| **D2** Claude Models, Prompting, and Context Engineering | 13% | 5 | 8 scored + 1 pretest (`9`) |
| **D3** Integration | 21% | 7 | 12 scored + 2 pretest (`14`) |
| **D4** Evaluation, Testing, and Optimization | 17% | 6 | 10 scored + 2 pretest (`12`) |
| **D5** Governance, Safety, and Risk Management | 16% | 6 | 10 scored + 1 pretest (`11`) |
| **D6** Stakeholder Communication and Lifecycle Management | 7% | 2 | 4 scored + 1 pretest (`5`) |
| **D7** Developer Productivity and Operational Enablement | 8% | 3 | 5 scored + 1 pretest (`6`) |
| **Total** | **100%** | **35 (60 min)** | **70 (120 min)** |

## Required Header & Quality Checklist
- State target blueprint (`v1.1`, effective Dec 7, 2026), time limit, and passing benchmark (`>= 720` scaled via `score_mock_exam()` in `cert_diagnostics.py`).
- Every item follows [question-template.md](./question-template.md) with Domain & Main Topic, Why Correct, per-letter Why Other Options Are Incorrect, and Exam Hint.
- All `Select TWO` items include 5 options (`A`–`E`).
- Update `README.md`, `Coverage-Matrix.md`, `SESSION-HANDOFF.md`, and `WORKLOG.md` after adding a mock exam.
