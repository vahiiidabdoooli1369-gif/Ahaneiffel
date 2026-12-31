#!/usr/bin/env python3
"""Static acceptance checks for the Ahaneiffel 12-principle design system."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / "style.css").read_text(encoding="utf-8")
REQUIRED = {
    "01 hierarchy": "main h1",
    "02 grid system": "grid-template-columns",
    "03 spacing scale": "--ae-space-12",
    "04 type scale": "--ae-text-3xl",
    "05 color contrast": "--ae-color-on-dark",
    "06 alignment": "margin-inline:auto",
    "07 consistency": "--ae-radius-md",
    "08 design tokens": "--ae-color-orange:#FF851B",
    "09 layered depth": "isolation:isolate",
    "10 soft shadows": "--ae-shadow-3",
    "11 micro-interactions": ":focus-visible",
    "12 responsive": "@media(max-width:760px)",
}
def main():
    missing = [name for name, token in REQUIRED.items() if token not in CSS]
    depth = 0
    min_depth = 0
    for char in CSS:
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
        min_depth = min(min_depth, depth)
    if depth or min_depth < 0:
        missing.append(f"CSS brace balance (depth={depth}, minimum={min_depth})")
    if "prefers-reduced-motion:reduce" not in CSS:
        missing.append("reduced-motion accessibility")
    if "overflow-x:clip" not in CSS:
        missing.append("mobile horizontal overflow protection")
    if missing:
        raise SystemExit("Design system audit failed: " + "; ".join(missing))
    print("12-principle design-system audit passed.")
    for name in REQUIRED:
        print("PASS", name)
if __name__ == "__main__":
    main()
