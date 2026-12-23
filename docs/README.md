# 🌐 Local Study Wiki & Practice Exam Simulator (`CCAR-P`)

This folder contains a zero-dependency static web application that turns the entire `CCAR-P` repository—study guides (`D1`–`D7`), architecture scenarios, deep dives, decision tradeoffs, cheat sheets, refreshers, interactive Jupyter notebooks (via Pyodide), and practice exam questions—into a browser-based Study Wiki and Exam Simulator.

## Running Locally

```powershell
python -m http.server 8000 --directory docs
```

Then open `http://localhost:8000` in your browser (or open [index.html](./index.html) directly via `file://`).

## Rebuilding After Markdown/Notebook Edits

```powershell
python scripts/build_exam_data.py
python scripts/build_wiki_data.py
```

## Hosting on GitHub Pages

1. Push to GitHub.
2. Open **Settings → Pages** and select **GitHub Actions** (uses [.github/workflows/pages.yml](../.github/workflows/pages.yml)) or **Deploy from a branch** (`main` → `/docs`).
