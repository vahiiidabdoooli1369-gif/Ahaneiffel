#!/usr/bin/env python3
"""Apply indexable robots directives to the active Ahaneiffel brand website."""
from pathlib import Path
import re
import sys
import json

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "site-config.json").read_text(encoding="utf-8"))
ACTIVE = CONFIG.get("environment") == "brand-site" and CONFIG.get("active_brand_site", "").rstrip("/") == "https://ahaneiffel.top"
EXCLUDED = {".git", "node_modules", ".venv"}
INDEX = "index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"
META_RE = re.compile(r'<meta\\b(?=[^>]*\\bname\\s*=\\s*["\\'](robots|googlebot|bingbot)["\\'])[^>]*>', re.I)

def transform(source: str) -> str:
    tags = list(META_RE.finditer(source))
    names = set()
    for match in reversed(tags):
        tag = match.group(0)
        name_match = re.search(r'\\bname\\s*=\\s*["\\'](robots|googlebot|bingbot)["\\']', tag, re.I)
        if not name_match:
            continue
        name = name_match.group(1).lower()
        names.add(name)
        updated = re.sub(r'\\bcontent\\s*=\\s*(["\\'])[^"\\']*\\1', lambda m: 'content="' + INDEX + '"', tag, flags=re.I)
        if updated == tag and not re.search(r'\\bcontent\\s*=', tag, re.I):
            updated = tag[:-1] + ' content="' + INDEX + '">'
        source = source[:match.start()] + updated + source[match.end():]
    head = re.search(r'<head\\b[^>]*>', source, re.I)
    if not head:
        raise ValueError("HTML document has no head element")
    missing = [name for name in ("robots", "googlebot") if name not in names]
    if missing:
        tags = "".join('\\n<meta name="' + name + '" content="' + INDEX + '">' for name in missing)
        source = source[:head.end()] + tags + source[head.end():]
    return source

def self_test():
    sample = '<head><meta name="robots" content="noindex,follow"><meta name="googlebot" content="noindex"></head>'
    result = transform(sample)
    assert result.count("noindex") == 0
    assert result.count('name="robots"') == 1
    assert result.count('name="googlebot"') == 1
    assert INDEX in result
    print("Active brand-site indexability self-test passed.")

def main():
    if not ACTIVE:
        raise SystemExit("Refusing to change robots directives: site is not configured as the active brand website.")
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
    print(f"Indexable robots directives applied to {len(changed)} HTML pages.")
    if changed:
        print("\\n".join(changed[:30]))

if __name__ == "__main__":
    main()
