#!/usr/bin/env python3
"""Checks a built esilva.net site (the _site folder) before it goes live.

Usage: python3 _scripts/check_site.py [_site]

Checks:
  1. Internal links point to a page that exists (redirect pages count).
  2. Links with an #anchor point to an id that exists on the target page.
  3. Agreed wording on the pages in the shared style: "in-company training" (never
     "in-house" or "short training"), "every two weeks" (never "bi-weekly").
  4. Pages in the shared style have no inline style="" attributes or <style> blocks.
  5. Tally links use a form id from _data/forms.yml.

Problems on the pages in the shared style are errors (exit code 1). Problems on older
pages and posts are listed as warnings only. Only the Python standard library is used.
Folders starting with "_" are ignored by Jekyll, so this script is not published.
"""
import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "_site"))

# Pages built in the shared style (2026-12); older pages and posts are not checked for inline styles.
SHARED_STYLE_PAGES = [
    "index.html", "training/index.html", "consulting/index.html", "newsletter/index.html",
    "about/index.html", "talks/index.html", "articles/index.html", "projects/index.html",
    "continuous-modernization.html", "mod4ai.html", "sociotechnical.html", "enabling-teams.html",
    "architecture-topologies.html", "amet.html", "everyone-architects.html",
    "well-rounded-product-teams.html", "enabling-thinking-teams-series.html",
]
BANNED_WORDING = [r"\bin-house\b", r"\bshort training", r"\bbi-weekly\b"]


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.inline_styles, self.style_blocks = set(), [], 0, 0
        self.text, self._skip = [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "a" and a.get("name"):
            self.ids.add(a["name"])
        for key in ("href", "src", "data-tally-src"):
            if a.get(key):
                self.links.append(a[key])
        if "style" in a:
            self.inline_styles += 1
        if tag == "style":
            self.style_blocks += 1
        if tag in ("script", "style"):
            self._skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self._skip:
            self._skip -= 1

    def handle_data(self, data):
        if not self._skip:
            self.text.append(data)


def target_file(path):
    """Built file for a site path, or None."""
    rel = unquote(path).lstrip("/")
    candidates = [rel] if rel else []
    candidates += [os.path.join(rel, "index.html"), rel + ".html"]
    for c in candidates:
        full = os.path.join(SITE, c)
        if os.path.isfile(full):
            return full
    return None


def load_form_ids():
    ids = set()
    with open(os.path.join(ROOT, "_data", "forms.yml"), encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^\s*\w+:\s*([A-Za-z0-9]+)", line)
            if m:
                ids.add(m.group(1))
    return ids


def main():
    if not os.path.isdir(SITE):
        sys.exit("No built site at %s: build it first (jekyll build)." % SITE)
    pages = {}
    for dirpath, _, files in os.walk(SITE):
        for name in files:
            if name.endswith(".html"):
                full = os.path.join(dirpath, name)
                p = Page()
                with open(full, encoding="utf-8", errors="replace") as f:
                    p.feed(f.read())
                pages[full] = p

    form_ids = load_form_ids()
    errors, warnings = [], []
    for full, p in sorted(pages.items()):
        rel = os.path.relpath(full, SITE)
        shared = rel in SHARED_STYLE_PAGES
        problems = errors if shared else warnings
        for link in p.links:
            parts = urlsplit(link)
            if parts.netloc in ("tally.so", "www.tally.so"):
                fid = parts.path.rstrip("/").split("/")[-1]
                if fid not in form_ids and fid != "embed.js":
                    problems.append("%s: Tally form %s is not in _data/forms.yml" % (rel, fid))
                continue
            if parts.scheme or parts.netloc or link.startswith(("mailto:", "tel:", "javascript:")):
                continue
            if not parts.path and not parts.fragment:
                continue
            target = full if not parts.path else (
                target_file(parts.path) if parts.path.startswith("/")
                else target_file(os.path.relpath(os.path.normpath(os.path.join(os.path.dirname(full), parts.path)), SITE)))
            if target is None:
                problems.append("%s: broken link %s" % (rel, link))
                continue
            frag = unquote(parts.fragment)
            if frag and target in pages and frag not in pages[target].ids \
                    and 'http-equiv="refresh"' not in open(target, encoding="utf-8", errors="replace").read(2000):
                problems.append("%s: missing anchor #%s on %s" % (rel, frag, os.path.relpath(target, SITE)))
        raw = open(full, encoding="utf-8", errors="replace").read()
        if 'http-equiv="refresh"' not in raw[:2000] and "wrapper wrapper--wide" not in raw:
            errors.append("%s: page not on the wide layout (wrapper--wide)" % rel)
        if not shared:
            continue
        text = " ".join(p.text)
        for pattern in BANNED_WORDING:
            for m in re.finditer(pattern, text, re.I):
                problems.append("%s: wording \"%s\"" % (rel, m.group(0)))
        if p.inline_styles or p.style_blocks:
            problems.append("%s: %d inline style attributes, %d <style> blocks"
                            % (rel, p.inline_styles, p.style_blocks))

    for page in SHARED_STYLE_PAGES:
        if not os.path.isfile(os.path.join(SITE, page)):
            errors.append("%s: page missing from the build" % page)

    for line in warnings:
        print("warning: " + line)
    for line in errors:
        print("ERROR: " + line)
    print("%d pages checked: %d errors, %d warnings (older pages and posts)"
          % (len(pages), len(errors), len(warnings)))
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
