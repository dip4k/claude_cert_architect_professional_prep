"""Bundle CCAR-P Markdown guides, scenarios, cheat sheets, and Jupyter notebooks into docs/wiki-data.js."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"

SECTIONS: list[tuple[str, str, list[str]]] = [
    (
        "overview",
        "Overview & Blueprint",
        [
            "README.md",
            "LEARNING-ACTION-PLAN.md",
            "Exam-Blueprint.md",
            "Pre-Dec-7-to-Dec-7-Delta.md",
            "Coverage-Matrix.md",
            "Error-Notebook.md",
        ],
    ),
    (
        "domains",
        "Domain Study Guides (D1–D7)",
        [
            "Domain-Study-Guides/D1-Solution-Design-and-Architecture.md",
            "Domain-Study-Guides/D2-Claude-Models-Prompting-and-Context-Engineering.md",
            "Domain-Study-Guides/D3-Integration.md",
            "Domain-Study-Guides/D4-Evaluation-Testing-and-Optimization.md",
            "Domain-Study-Guides/D5-Governance-Safety-and-Risk-Management.md",
            "Domain-Study-Guides/D6-Stakeholder-Communication-and-Lifecycle-Management.md",
            "Domain-Study-Guides/D7-Developer-Productivity-and-Enablement.md",
        ],
    ),
    (
        "scenarios",
        "Architecture Scenarios & Deep Dives",
        [
            "Architecture-Scenarios/Scenarios.md",
            "Architecture-Scenarios/Integration-Retrieval-And-Reliability-Deep-Dive.md",
            "Architecture-Scenarios/Residency-Runtime-And-Compliance-Deep-Dive.md",
        ],
    ),
    (
        "diagnostics",
        "Tradeoffs, Cheat Sheets & Refreshers",
        [
            "Decision-Tradeoffs/Diagnostics.md",
            "Cheat-Sheets/Quick-Reference.md",
            "Cheat-Sheets/Exam-Distractors-and-Lookalikes.md",
            "Refreshers/CCAR-P-Complete-Exam-Refresher.md",
            "Refreshers/Pre-Exam-Refresher.md",
        ],
    ),
    (
        "notebooks",
        "Practice Notebooks (D1–D7)",
        [
            "Notebooks/README.md",
            "Notebooks/D1-Solution-Design-Practice.ipynb",
            "Notebooks/D2-Models-Prompting-Context-Practice.ipynb",
            "Notebooks/D3-Integration-Practice.ipynb",
            "Notebooks/D4-Evaluation-and-Optimization-Practice.ipynb",
            "Notebooks/D5-Governance-and-Safety-Practice.ipynb",
            "Notebooks/D6-Stakeholder-and-Lifecycle-Practice.ipynb",
            "Notebooks/D7-Developer-Productivity-and-Enablement-Practice.ipynb",
        ],
    ),
    (
        "labs",
        "Capstone & Simulators",
        [
            "Capstone/README.md",
        ],
    ),
]


def _extract_md_title(content: str, fallback: str) -> str:
    for line in content.splitlines():
        if line.startswith("# "):
            title = line.lstrip("#").strip()
            title = re.sub(r"^[^\w`]+", "", title).strip()
            return title.replace("`", "")
    return fallback


def _parse_notebook(nb_path: Path) -> dict[str, Any]:
    raw = json.loads(nb_path.read_text(encoding="utf-8"))
    cells_out: list[dict[str, Any]] = []
    title = nb_path.stem

    for cell in raw.get("cells", []):
        ctype = cell.get("cell_type", "code")
        source = "".join(cell.get("source", []))
        if ctype == "markdown":
            if title == nb_path.stem:
                for line in source.splitlines():
                    if line.startswith("# "):
                        title = line.lstrip("#").strip()
                        title = re.sub(r"^[^\w`]+", "", title).strip().replace("`", "")
                        break
            cells_out.append({"type": "markdown", "source": source})
        elif ctype == "code":
            outputs_text: list[str] = []
            for out in cell.get("outputs", []):
                if "text" in out:
                    outputs_text.append("".join(out["text"]))
                elif "data" in out and "text/plain" in out["data"]:
                    val = out["data"]["text/plain"]
                    outputs_text.append("".join(val) if isinstance(val, list) else str(val))
            cells_out.append(
                {
                    "type": "code",
                    "source": source,
                    "output": "\n".join(outputs_text).strip(),
                }
            )

    return {
        "kind": "notebook",
        "title": title,
        "cells": cells_out,
    }


def build_wiki_data() -> dict[str, Any]:
    """Collect all configured Markdown and Notebook pages into a structured wiki index."""
    sections_out: list[dict[str, Any]] = []
    pages_by_path: dict[str, dict[str, Any]] = {}

    for sec_id, sec_title, rel_paths in SECTIONS:
        sec_items: list[dict[str, str]] = []
        for rel in rel_paths:
            path = ROOT / rel
            if not path.exists():
                raise FileNotFoundError(f"Wiki source file missing: {rel}")

            if path.suffix == ".ipynb":
                parsed = _parse_notebook(path)
                page_obj: dict[str, Any] = {
                    "path": rel,
                    "sectionId": sec_id,
                    "sectionTitle": sec_title,
                    "kind": "notebook",
                    "title": parsed["title"],
                    "cells": parsed["cells"],
                }
            else:
                md_text = path.read_text(encoding="utf-8")
                title = _extract_md_title(md_text, path.stem)
                page_obj = {
                    "path": rel,
                    "sectionId": sec_id,
                    "sectionTitle": sec_title,
                    "kind": "markdown",
                    "title": title,
                    "content": md_text,
                }

            pages_by_path[rel] = page_obj
            sec_items.append({"path": rel, "title": page_obj["title"], "kind": page_obj["kind"]})

        sections_out.append({"id": sec_id, "title": sec_title, "items": sec_items})

    python_files: dict[str, str] = {}
    for py_rel in [
        "Notebooks/env_setup.py",
        "cert_diagnostics.py",
        "Architecture-Scenarios/architecture_sim.py",
        "Capstone/architect_engine.py",
    ]:
        py_path = ROOT / py_rel
        if py_path.exists():
            python_files[py_rel] = py_path.read_text(encoding="utf-8")

    return {
        "sections": sections_out,
        "pages": pages_by_path,
        "pageCount": len(pages_by_path),
        "pythonFiles": python_files,
    }


def main() -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    data = build_wiki_data()
    js_path = DOCS_DIR / "wiki-data.js"
    json_text = json.dumps(data, ensure_ascii=False)
    js_path.write_text(f"window.CCDVF_WIKI_DATA = {json_text};\n", encoding="utf-8")
    size_kb = js_path.stat().st_size / 1024
    print(f"Generated wiki-data.js: {data['pageCount']} pages ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
