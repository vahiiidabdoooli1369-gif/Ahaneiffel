#!/usr/bin/env python3
"""Mark every HTML document in ahaneiffel.top as a crawlable noindex staging page."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {".git", "node_modules", ".venv"}

def transform(source: str) -> str:
    tag_re = re.compile(r'<meta\b(?=[^>]*\bname\s*=\s*["\']robots["\'])[^>]*>', re.I)
    match = tag_re.search(source)
    if match:
        tag = match.group(0)
        updated = re.sub(r'\bcontent\s*=\s*(["\'])[^"\']*\1', 'content="noindex,follow"', tag, flags=re.I)
        if updated == tag and not re.search(r'\bcontent\s*=', tag, re.I):
            updated = tag[:-1] + ' content="noindex,follow">'
        return source[:match.start()] + updated + source[match.end():]
    head = re.search(r'<head\b[^>]*>', source, re.I)
    if not head:
        raise ValueError("HTML document has no head element")
    return source[:head.end()] + '\n<meta name="robots" content="noindex,follow">' + source[head.end():]

def self_test():
    samples = [
        ('<head><meta name="robots" content="index,follow"></head>', 'noindex,follow'),
        ("<head><meta content='index, follow' name='robots'></head>", 'noindex,follow'),
        ('<html><head></head></html>', 'noindex,follow'),
    ]
    for sample, expected in samples:
        result = transform(sample)
        assert expected in result
        assert len(re.findall(r'<meta\b(?=[^>]*\bname\s*=\s*["\']robots["\'])', result, re.I)) == 1
    print("Staging noindex self-test passed (3 cases).")

def main():
    if "--self-test" in sys.argv:
        self_test()
        return
    changed = []
    for path in sorted(ROOT.rglob("*.html")):
        if any(part in EXCLUDED for part in path.parts):
            continue
        source = path.read_text(encoding="utf-8")
        updated = transform(source)
        if updated != source:
            path.write_text(updated, encoding="utf-8")
            changed.append(path.relative_to(ROOT).as_posix())
    print(f"Staging noindex applied to {len(changed)} HTML pages.")
    if changed:
        print("\n".join(changed[:30]))

if __name__ == "__main__":
    main()
