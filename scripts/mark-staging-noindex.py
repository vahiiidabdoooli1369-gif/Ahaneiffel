#!/usr/bin/env python3
"""Mark every HTML document in ahaneiffel.top as a crawlable noindex staging page."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {".git", "node_modules", ".venv"}
NOINDEX = "noindex,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"
META_RE = re.compile(r'<meta\\b(?=[^>]*\\bname\\s*=\\s*["\\'](robots|googlebot|bingbot)["\\'])[^>]*>', re.I)

def transform(source: str) -> str:
    tags = list(META_RE.finditer(source))
    if tags:
        for match in reversed(tags):
            tag = match.group(0)
            updated = re.sub(r'\\bcontent\\s*=\\s*(["\\'])[^"\\']*\\1', lambda m: 'content="' + NOINDEX + '"', tag, flags=re.I)
            if updated == tag and not re.search(r'\\bcontent\\s*=', tag, re.I):
                updated = tag[:-1] + ' content="' + NOINDEX + '">'
            source = source[:match.start()] + updated + source[match.end():]
        if not any(re.search(r'<meta\\b(?=[^>]*\\bname\\s*=\\s*["\\']robots["\\'])', source, re.I) for _ in (0,)):
            head = re.search(r'<head\\b[^>]*>', source, re.I)
            if not head:
                raise ValueError("HTML document has no head element")
            source = source[:head.end()] + '\\n<meta name="robots" content="' + NOINDEX + '">' + source[head.end():]
        return source
    head = re.search(r'<head\\b[^>]*>', source, re.I)
    if not head:
        raise ValueError("HTML document has no head element")
    return source[:head.end()] + '\\n<meta name="robots" content="' + NOINDEX + '">' + source[head.end():]

def self_test():
    samples = [
        '<head><meta name="robots" content="index,follow"><meta name="googlebot" content="index,follow"></head>',
        "<head><meta content='index, follow' name='robots'></head>",
        '<html><head></head></html>',
    ]
    for sample in samples:
        result = transform(sample)
        assert NOINDEX in result
        for name in ("robots", "googlebot", "bingbot"):
            for tag in re.findall(r'<meta\\b(?=[^>]*\\bname\\s*=\\s*["\\']' + name + r'["\\'])[^>]*>', result, re.I):
                assert NOINDEX in tag
        assert len(re.findall(r'<meta\\b(?=[^>]*\\bname\\s*=\\s*["\\']robots["\\'])', result, re.I)) == 1
    print("Staging noindex self-test passed (3 cases, including Googlebot override).")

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
        print("\\n".join(changed[:30]))

if __name__ == "__main__":
    main()
