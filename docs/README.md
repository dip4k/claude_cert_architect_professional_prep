# 🌐 Local Study Wiki & Practice Exam Simulator (`CCAR-P`)

This folder contains a zero-dependency static web application that turns the entire `CCAR-P` repository—**`30` Study Wiki pages (`One-Doc Master Notes`, `D1`–`D7` guides, 21 architecture scenarios, 2 deep dives, 10 decision trade-offs, cheat sheets, 7 notebooks, and Capstone)** plus **`310` practice exam items**—into a browser-based Study Wiki and Exam Simulator.

## Features

- **Study Wiki (`30` pages):**
  - Open **Suite Home**, **Learning Action Plan**, or **📘 Master Notes** directly from the topbar or expanded **Overview & Blueprint** sidebar section.
  - **Per-Page Study Notes (`📝 My Notes`):** Save personal reminders and architectural constraints per page in browser `localStorage`.
  - Renders syntax-highlighted code, Mermaid diagrams (with Light/Dark `clusterBkg` support), interactive `.ipynb` Pyodide execution, search (`Ctrl+K` or `/`), and one-click domain drill buttons.
- **Exam Simulator (`310` items):** Timed Exam Mode, Study / Practice Mode (with pause/resume & AI prompt export), and Domain Drills with `720` scaled scoring.

## Running Locally

```powershell
python -m http.server 8003 --directory docs
```

Then open `http://localhost:8003` in your browser (or open [index.html](./index.html) directly via `file://`).

## Rebuilding After Markdown/Notebook Edits

```powershell
python scripts/build_exam_data.py
python scripts/build_wiki_data.py
```

## Hosting on GitHub Pages

1. Push to GitHub.
2. Open **Settings → Pages** and select **GitHub Actions** (uses [.github/workflows/pages.yml](../.github/workflows/pages.yml)) or **Deploy from a branch** (`main` → `/docs`).
