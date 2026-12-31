#!/usr/bin/env python3
"""Version all local style.css links after the shared design-system stylesheet changes."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
VERSION = "20270101-12principles-v2"
EXCLUDED = {".git", "node_modules", ".venv"}
LINK_RE = re.compile(r'''(href\s*=\s*["'])([^"']*style\.css(?:\?[^"']*)?)(["'])''', re.I)

def version_url(url: str) -> str:
    clean = re.sub(r'([?&])v=[^&]*', '', url)
    clean = clean.rstrip('?&')
    return clean + ('&' if '?' in clean else '?') + 'v=' + VERSION

def self_test():
    assert version_url("style.css?v=old") == "style.css?v=" + VERSION
    assert version_url("/style.css?x=1&v=old") == "/style.css?x=1&v=" + VERSION
    assert version_url("../style.css") == "../style.css?v=" + VERSION
    print("Stylesheet cache-version self-test passed (3 cases).")

def main():
    if "--self-test" in sys.argv:
        self_test()
        return
    changed = []
    for path in sorted(ROOT.rglob("*.html")):
        if any(part in EXCLUDED for part in path.parts):
            continue
        source = path.read_text(encoding="utf-8")
        updated = LINK_RE.sub(lambda m: m.group(1) + version_url(m.group(2)) + m.group(3), source)
        if updated != source:
            path.write_text(updated, encoding="utf-8")
            changed.append(path.relative_to(ROOT).as_posix())
    print(f"Updated shared stylesheet cache key in {len(changed)} HTML pages.")

if __name__ == "__main__":
    main()
