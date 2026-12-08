#!/usr/bin/env python3
"""Free SEO audit for the Fadlon Pharmacy static site. Standard library only.
Run from the repo root:  python3 automation/seo_audit.py
Writes automation/reports/latest.md, latest.json and appends automation/reports/history.csv.
Exit code is 0 always (it reports, it never edits pages)."""
import re, json, glob, os, csv, datetime, collections
from urllib.parse import urlparse
B = "https://fadlonpharmacy.github.io/fadlon-pharmacy/"
SKIP = {"404.html"}
issues = collections.defaultdict(list)
def add(k, f, note=""): issues[k].append(f + (" " + note if note else ""))
pages = [p for p in sorted(glob.glob("*.html")) if p not in SKIP and not p.startswith("google")]
titles = collections.defaultdict(list); descs = collections.defaultdict(list); inlinks = collections.Counter()
BADRE = re.compile(r"(?:ال)?(?:أفضل|افضل|أحسن|احسن|أقرب|اقرب)\s+صيدلية")
for p in pages:
    h = open(p, encoding="utf8", errors="ignore").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S)
    d = re.search(r'<meta\s+name="description"\s+content="(.*?)"', h, re.S)
    if not t: add("missing_title", p)
    else:
        titles[t.group(1).strip()].append(p)
        if len(t.group(1)) > 80: add("title_long", p, str(len(t.group(1))))
    if not d: add("missing_description", p)
    else:
        descs[d.group(1).strip()].append(p)
        if len(d.group(1)) > 200: add("description_long", p, str(len(d.group(1))))
    n1 = len(re.findall(r"<h1[ >]", h))
    if n1 != 1: add("h1_count_not_1", p, str(n1))
    if 'rel="canonical"' not in h: add("missing_canonical", p)
    if "viewport" not in h: add("missing_viewport", p)
    if "application/ld+json" not in h: add("missing_schema", p)
    else:
        for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
            try: json.loads(m)
            except Exception: add("bad_jsonld", p)
    if "BreadcrumbList" not in h and p != "site-map.html": add("missing_breadcrumb", p)
    if "og:image" not in h: add("missing_og_image", p)
    if "#pharmacy" not in h: add("missing_pharmacy_entity_ref", p)
    if "noindex" in h.lower(): add("noindex_found", p)
    if re.search(r'"@type":\s*"(Review|AggregateRating)"', h): add("review_schema_found", p)
    for im in re.findall(r"<img\b[^>]*>", h):
        if "alt=" not in im: add("img_missing_alt", p); break
    if "http://" in re.sub(r"http://www\.w3\.org|http://schema\.org", "", h): add("http_link", p)
    text = re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)
    m = BADRE.search(re.sub(r"<[^>]+>", " ", text))
    if m: add("best_or_nearest_claim", p, m.group(0))
    for ph in set(re.findall(r"(?<!\d)(01\d{9})(?!\d)", text)):
        if ph != "01040491009": add("other_phone", p, ph)
    for href in set(re.findall(r'href=["\']([^"\'#?]+)["\']', h)):
        if href.startswith(("http", "mailto", "tel", "//", "javascript")):
            if href.startswith(B): inlinks[href[len(B):] or "index.html"] += 1
            continue
        f = os.path.normpath(os.path.join(os.path.dirname(p), href))
        if f.endswith("/") or os.path.isdir(f): f = os.path.join(f, "index.html")
        inlinks[os.path.basename(f)] += 1
        if not os.path.exists(f): add("broken_internal_link", p, href)
for k, v in titles.items():
    if len(v) > 1: add("duplicate_title", ", ".join(v))
for k, v in descs.items():
    if len(v) > 1: add("duplicate_description", ", ".join(v))
for p in pages:
    if p != "index.html" and inlinks[p] == 0: add("orphan_page", p)
sm = open("sitemap.xml", encoding="utf8").read() if os.path.exists("sitemap.xml") else ""
locs = re.findall(r"<loc>(.*?)</loc>", sm)
for p in pages:
    if p not in ("site-map.html",) and B + p not in locs and not (p == "index.html" and B in locs): add("not_in_sitemap", p)
for u in locs:
    f = u[len(B):] or "index.html"
    if not os.path.exists(f): add("sitemap_url_has_no_file", u)
if not os.path.exists("robots.txt") or "Sitemap:" not in open("robots.txt").read(): add("robots_or_sitemap_line_missing", "robots.txt")
if not os.path.exists("llms.txt"): add("llms_txt_missing", "llms.txt")
if not os.path.exists("for-ai-assistants.html"): add("for_ai_assistants_missing", "for-ai-assistants.html")
now = datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
counts = {k: len(v) for k, v in sorted(issues.items())}
total = sum(counts.values())
md = ["# SEO audit report", "", "Run: %s" % now, "Pages checked: %d | sitemap URLs: %d | issues: %d" % (len(pages), len(locs), total), ""]
if not issues: md.append("All checks passed.")
for k, v in sorted(issues.items()):
    md.append("## %s (%d)" % (k, len(v))); md += ["- " + x for x in v[:25]]
    if len(v) > 25: md.append("- ... and %d more" % (len(v) - 25))
    md.append("")
os.makedirs("automation/reports", exist_ok=True)
open("automation/reports/latest.md", "w", encoding="utf8").write("\n".join(md) + "\n")
json.dump({"run": now, "pages": len(pages), "sitemap_urls": len(locs), "issues": counts}, open("automation/reports/latest.json", "w"), ensure_ascii=False, indent=1)
hp = "automation/reports/history.csv"; new = not os.path.exists(hp)
with open(hp, "a", newline="") as fh:
    w = csv.writer(fh)
    if new: w.writerow(["run", "pages", "sitemap_urls", "issues_total"])
    w.writerow([now, len(pages), len(locs), total])
print("pages", len(pages), "issues", total, counts)
