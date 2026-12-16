#!/usr/bin/env python3
"""
nx_hero.py - Single source of truth for the page hero image (generated NEXUS art).

Support pages, module overview pages and the Home page put one hero image at
the top of the dark main card. Each page's JSON carries:

    "heroImage": {
        "src": "art/web/pg-start-here.webp",     # path under the site root
        "alt": "A tiny analyst carrying a box toward a front door."
    }

render_hero() returns the HTML (or "" when the page has no hero, so a page
without art renders exactly as before). Alt text is required: a hero with no
alt text raises, so no picture ships that a screen reader cannot describe.
Styling lives in site.css (.nx-page-hero).

Make the web copies with tools/make_web_art.py. Do not point "src" at the
full-size art; it is not kept in this repo.
"""
from html import escape

ASSETS = "https://jfnewsom.github.io/is3513-assets"


def render_hero(hero, rel="../../"):
    if not hero:
        return ""
    src = (hero.get("src") or "").strip()
    alt = (hero.get("alt") or "").strip()
    if not src:
        raise ValueError("heroImage needs a src")
    if not alt:
        raise ValueError(f"heroImage {src} needs real alt text (describe the picture)")
    # Relative to the page (pages/support/ is two levels below the site root), like
    # the stylesheet link, so the image loads from wherever the page is served:
    # a local file, a staging branch, or the live site after the merge.
    url = src if src.startswith("http") else f"{rel}{src.lstrip('/')}"
    return f"""    <div class="nx-page-hero">
      <img src="{escape(url, quote=True)}" alt="{escape(alt, quote=True)}" loading="lazy">
    </div>
"""
