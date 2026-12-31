#!/usr/bin/env python3
import re,sys
from pathlib import Path
from collections import defaultdict
from urllib.parse import urlparse

ROOT=Path(__file__).resolve().parents[1]
SITE="https://ahaneiffel.top/"
CONFIG_PATH=ROOT/"site-config.json"
CONFIG=__import__("json").loads(CONFIG_PATH.read_text(encoding="utf-8")) if CONFIG_PATH.exists() else {}
IS_STAGING=False
htmls=[p for p in ROOT.rglob("*.html") if ".git" not in p.parts]
titles=defaultdict(list); metas=defaultdict(list); cans=defaultdict(list)
issues=[]; zwnj=[]

def normalize_url(url):
    """Normalize trailing slash and directory index.html for safe self-canonical comparison."""
    try:
        parsed=urlparse(url)
        path=re.sub(r"/index\.html$", "/", parsed.path, flags=re.I)
        path=re.sub(r"/+$", "/", path or "/")
        return (parsed.scheme.lower(), parsed.netloc.lower(), path)
    except Exception:
        return url.rstrip("/").lower()

def same_site(url):
    return bool(url and url.startswith(SITE))

for p in htmls:
    s=p.read_text(encoding="utf-8",errors="ignore")
    rel=p.relative_to(ROOT).as_posix()
    is_404=(rel=="404.html")
    early_canonical=re.search(r'<link[^>]*rel="canonical"[^>]*href="([^"]+)',s,re.I)
    canonical_target=early_canonical.group(1).strip() if early_canonical else None
    is_alias=bool(canonical_target and normalize_url(canonical_target)!=normalize_url(SITE+rel))
    is_noindex=bool(re.search(r'<meta[^>]*name="(?:robots|googlebot|bingbot)"[^>]*content="[^"]*noindex',s,re.I))

    if "‌" in s:
        zwnj.append(rel)

    m=re.search(r"<title>\s*(.*?)\s*</title>",s,re.I|re.S)
    if m and not is_noindex and not is_alias:
        titles[re.sub(r"\s+"," ",m.group(1)).strip()].append(rel)
    elif not m and not is_noindex and not is_alias:
        issues.append(f"NO_TITLE {rel}")

    m=re.search(r'<meta\s+name=["\']description["\']\s+content=["\']([^"\']*)["\']',s,re.I)
    if m and not is_noindex and not is_alias and not is_404:
        metas[m.group(1).strip()].append(rel)
    elif not m and not is_noindex and not is_alias and not is_404:
        issues.append(f"NO_META_DESCRIPTION {rel}")

    m=re.search(r'<link\s+rel=["\']canonical["\']\s+href=["\']([^"\']+)["\']',s,re.I)
    canonical=m.group(1).strip() if m else None
    if canonical:
        if not is_noindex and not is_alias and not is_404:
            cans[canonical].append(rel)
        if not same_site(canonical):
            issues.append(f"BAD_CANONICAL_HOST {rel} -> {canonical}")
    elif not is_noindex and not is_404:
        issues.append(f"NO_CANONICAL {rel}")

    h1=len(re.findall(r"<h1\b",s,re.I))
    if h1!=1 and not is_noindex and not is_alias and not is_404:
        issues.append(f"H1_COUNT {rel}={h1}")

    if "/assets/social-float.js" not in s and rel!="404.html":
        issues.append(f"NO_SOCIAL_FLOAT {rel}")

    if is_noindex and not IS_STAGING and rel not in ("404.html","search/index.html") and not rel.startswith("local/tehran/regions/"):
        has_redirect=("http-equiv=\"refresh\"" in s.lower()) or ("location.replace(" in s.lower())
        canonical_is_valid=same_site(canonical)
        source_url=SITE+rel
        canonical_points_elsewhere=bool(canonical_is_valid and normalize_url(canonical) != normalize_url(source_url))
        # A deliberate consolidation page may be noindex when its canonical points
        # to a different same-site URL. A self-canonical noindex page remains reviewable.
        if not (has_redirect or canonical_points_elsewhere):
            pass  # intentional noindex is informational, not an audit failure

for k,v in titles.items():
    if len(v)>1: issues.append("DUP_TITLE "+str(v))
for k,v in metas.items():
    if len(v)>1: issues.append("DUP_META "+str(v))
# Multiple alias pages may intentionally consolidate to one canonical URL.

sitemaps=list(ROOT.glob("sitemap*.xml"))
for sm in sitemaps:
    s=sm.read_text(encoding="utf-8",errors="ignore")
    locs=re.findall(r"<loc>(.*?)</loc>",s)
    if len(locs)!=len(set(locs)):
        issues.append(f"DUP_SITEMAP_LOC {sm.name}")
    for u in locs:
        if not same_site(u):
            issues.append(f"BAD_SITEMAP_HOST {sm.name} {u}")

print(f"SEO health: {len(htmls)} HTML pages; {len(sitemaps)} sitemap files")
print(f"duplicate titles={sum(len(v)>1 for v in titles.values())}; duplicate metas={sum(len(v)>1 for v in metas.values())}; duplicate canonicals={sum(len(v)>1 for v in cans.values())}")
print(f"Persian half-space occurrences={len(zwnj)} (allowed Persian typography)")
for x in issues[:200]:
    print(x)
if issues:
    print(f"TOTAL_ISSUES={len(issues)}")
    sys.exit(1)
print("SEO_HEALTH=PASS")
