#!/usr/bin/env python3
"""Validate the documentation tree before the site is built and deployed.

Checks (all must pass; exits non-zero otherwise):
  1. Required files exist (reports, diagram sources and renders, README).
  2. Every relative link and image reference in docs/*.md resolves.
  3. Mermaid sources are well-formed enough to render (flowchart
     declaration, balanced subgraph/end).
  4. SVG renders are well-formed XML.
  5. The deploy workflow YAML parses.
  6. The English report (docs/index.md) uses no decorative em dashes
     outside the References section, where official citation titles keep
     them (see vale_eng.ini).

Usage:
    python3 scripts/validate_docs.py
"""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DIAGRAMS = DOCS / "diagrams"

REQUIRED_FILES = [
    "docs/index.md",
    "docs/index_es.md",
    "docs/diagrams/README.md",
    # Spanish diagram sources and renders
    "docs/diagrams/conceptual-data-map.mmd",
    "docs/diagrams/personal-data-flow.mmd",
    "docs/diagrams/additional-diagrams/risk-treatment-map.mmd",
    "docs/diagrams/additional-diagrams/aiaa-lifecycle.mmd",
    "docs/diagrams/conceptual-data-map.svg",
    "docs/diagrams/personal-data-flow.svg",
    "docs/diagrams/risk-treatment-map.svg",
    "docs/diagrams/aiaa-lifecycle.svg",
    "docs/diagrams/conceptual-data-map.png",
    "docs/diagrams/personal-data-flow.png",
    "docs/diagrams/risk-treatment-map.png",
    "docs/diagrams/aiaa-lifecycle.png",
    # English diagram sources and renders
    "docs/diagrams/conceptual-data-map_en.mmd",
    "docs/diagrams/personal-data-flow_en.mmd",
    "docs/diagrams/additional-diagrams/risk-treatment-map_en.mmd",
    "docs/diagrams/additional-diagrams/aiaa-lifecycle_en.mmd",
    "docs/diagrams/conceptual-data-map_en.svg",
    "docs/diagrams/personal-data-flow_en.svg",
    "docs/diagrams/risk-treatment-map_en.svg",
    "docs/diagrams/aiaa-lifecycle_en.svg",
    "docs/diagrams/conceptual-data-map_en.png",
    "docs/diagrams/personal-data-flow_en.png",
    "docs/diagrams/risk-treatment-map_en.png",
    "docs/diagrams/aiaa-lifecycle_en.png",
]

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\)")
EXTERNAL_RE = re.compile(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|//|#|mailto:)")


def check_required_files(errors: list[str]) -> None:
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"missing required file: {rel}")


def check_relative_links(errors: list[str]) -> None:
    if not DOCS.is_dir():
        return
    for md in sorted(DOCS.rglob("*.md")):
        base = md.parent
        text = md.read_text(encoding="utf-8")
        for target in LINK_RE.findall(text):
            target = target.split("#", 1)[0]
            if not target or EXTERNAL_RE.match(target):
                continue
            if not (base / target).exists():
                errors.append(
                    f"{md.relative_to(ROOT)}: broken relative link '{target}'"
                )


def check_mermaid(errors: list[str]) -> None:
    for mmd in sorted(DIAGRAMS.rglob("*.mmd")):
        text = mmd.read_text(encoding="utf-8")
        if not re.search(r"^\s*(flowchart|graph)\s+(TD|TB|BT|LR|RL)\b", text, re.MULTILINE):
            errors.append(f"{mmd.relative_to(ROOT)}: no flowchart declaration")
        opens = len(re.findall(r"^\s*subgraph\b", text, re.MULTILINE))
        closes = len(re.findall(r"^\s*end\s*$", text, re.MULTILINE))
        if opens != closes:
            errors.append(
                f"{mmd.relative_to(ROOT)}: unbalanced subgraph/end "
                f"({opens} open, {closes} close)"
            )


def check_svg(errors: list[str]) -> None:
    for svg in sorted(DIAGRAMS.rglob("*.svg")):
        try:
            ET.parse(svg)
        except ET.ParseError as exc:
            errors.append(f"{svg.relative_to(ROOT)}: malformed SVG ({exc})")


def check_workflow_yaml(errors: list[str]) -> None:
    workflow = ROOT / ".github" / "workflows" / "deploy-docs.yml"
    if not workflow.is_file():
        errors.append("missing workflow: .github/workflows/deploy-docs.yml")
        return
    try:
        import yaml  # type: ignore
    except ImportError:
        print("  note: PyYAML not available; skipped workflow YAML parse")
        return
    try:
        data = yaml.safe_load(workflow.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        errors.append(f"workflow YAML does not parse: {exc}")
        return
    if not isinstance(data, dict) or "jobs" not in data:
        errors.append("workflow YAML: missing top-level 'jobs'")
        return
    for job, spec in data["jobs"].items():
        if not isinstance(spec, dict) or "runs-on" not in spec or "steps" not in spec:
            errors.append(f"workflow job '{job}': missing runs-on or steps")


def check_english_em_dashes(errors: list[str]) -> None:
    """The English report avoids decorative em dashes outside References,
    where official citation titles retain them."""
    report = DOCS / "index.md"
    if not report.is_file():
        return
    text = report.read_text(encoding="utf-8")
    lines = text.splitlines()
    in_references = False
    for lineno, line in enumerate(lines, start=1):
        if re.match(r"^##\s+References\b", line):
            in_references = True
            continue
        if in_references and re.match(r"^##\s", line) and "References" not in line:
            in_references = False
        if in_references:
            continue
        if "\u2014" in line:
            errors.append(
                f"docs/index.md:{lineno}: decorative em dash outside References"
            )


def main() -> int:
    errors: list[str] = []
    checks = [
        ("required files", check_required_files),
        ("relative links", check_relative_links),
        ("mermaid syntax", check_mermaid),
        ("svg well-formedness", check_svg),
        ("workflow yaml", check_workflow_yaml),
        ("english em dashes", check_english_em_dashes),
    ]
    for name, fn in checks:
        fn(errors)
        status = "FAIL" if errors else "ok"
        print(f"[{status}] {name}")

    if errors:
        print(f"\n{len(errors)} problem(s):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("\nall checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
