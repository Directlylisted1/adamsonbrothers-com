# -*- coding: utf-8 -*-
"""Extract page bodies from the WP theme's inc/page-content.php into
content/<slug>.html, applying the 2026-12-27 ordered edits only."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
PHP = r"C:\httpswww.adamsonbrothers.com\adamson-brothers\inc\page-content.php"
OUT = os.path.join(HERE, "content")
os.makedirs(OUT, exist_ok=True)

src = open(PHP, encoding="utf-8").read()
blocks = []
segments = re.split(r"\$pages\['([\w-]+)'\]", src)
# segments: [prefix, slug1, body1, slug2, body2, ...]
for i in range(1, len(segments), 2):
    m = re.search(r"<<<'HTML'\n(.*?)\nHTML", segments[i + 1], re.S)
    if m:
        blocks.append((segments[i], m.group(1)))

EDITS = {
    "exchange-listing-advisory": [(
        "the listing is paired with a Regulation A+ or registered offering, with Reg D and Reg S tracks sequenced around it.",
        "the listing is paired with a Regulation A+ or registered offering, with Reg D and Reg S tracks sequenced around it. Any fundraising is issuer-driven and self-administered — the issuer conducts its own offering, and Adamson Brothers acts as advisor.",
    )],
    "regulation-a-going-public": [(
        "<li><strong>Raise and close</strong> — conduct the offering through a platform, broker-dealer, or directly, as structured.</li>",
        "<li><strong>Raise and close</strong> — the issuer conducts and administers its own offering, as structured. Any fundraising is issuer-driven and self-administered; Adamson Brothers acts as advisor.</li>",
    )],
    "sitemap": [("/wp-sitemap.xml", "/sitemap.xml")],
}

count = 0
for slug, body in blocks:
    if slug in ("home", "faq"):
        continue
    for old, new in EDITS.get(slug, []):
        assert old in body, "edit anchor missing in %s" % slug
        body = body.replace(old, new)
    with open(os.path.join(OUT, slug + ".html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(body + "\n")
    print("extracted", slug)
    count += 1
assert count == 13, "expected 13 pages, got %d" % count
print("ok")
