"""Build the project web page (docs/index.html) from docs/working-paper.md.

The page is served by GitHub Pages from the docs/ folder. Figures are copied
into docs/figures/. If data/verification_summary.json exists, the page shows
how many claims the author has checked by hand.

Usage: python scripts/build_site.py [--repo https://github.com/<user>/<repo>]
"""
import argparse
import html
import json
import re
import shutil
import subprocess
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
PAPER = DOCS / "working-paper.md"
TEMPLATE = ROOT / "scripts" / "page_template.html"
OUT = DOCS / "index.html"
SUMMARY = ROOT / "data" / "verification_summary.json"


def repo_url(cli_value):
    if cli_value:
        return cli_value.rstrip("/")
    try:
        url = subprocess.run(["git", "-C", str(ROOT), "remote", "get-url", "origin"],
                             capture_output=True, text=True, check=True).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""
    url = re.sub(r"\.git$", "", url)
    return url.replace("git@github.com:", "https://github.com/") if "github.com" in url else ""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", default="")
    repo = repo_url(parser.parse_args().repo)

    text = PAPER.read_text(encoding="utf-8")
    lines = text.splitlines()
    title = lines[0].lstrip("# ").strip()
    subtitle = lines[2].lstrip("# ").strip() if lines[2].startswith("## ") else ""
    body_lines = [l for l in (lines[3:] if subtitle else lines[1:]) if not l.startswith("**Kushal Kedia**")]
    # Python-Markdown needs a blank line before a list; GitHub does not. Add one where missing.
    fixed = []
    for line in body_lines:
        is_item = bool(re.match(r"\s*(?:[-*]|\d+\.)\s", line))
        if is_item and fixed and fixed[-1].strip() and not re.match(r"\s*(?:[-*]|\d+\.)\s", fixed[-1]):
            fixed.append("")
        fixed.append(line)
    body_md = "\n".join(fixed)

    # Figures: copy into docs/figures and point the page at them.
    (DOCS / "figures").mkdir(exist_ok=True)
    for png in (ROOT / "analysis" / "figures").glob("*.png"):
        shutil.copy2(png, DOCS / "figures" / png.name)
    body_md = body_md.replace("../analysis/figures/", "figures/")

    # Links outside docs/ go to the repository on GitHub, if known.
    if repo:
        body_md = re.sub(r"\]\(\.\./([^)]+)\)", lambda m: f"]({repo}/blob/main/{m.group(1)})", body_md)

    body_html = markdown.markdown(body_md, extensions=["tables", "toc", "sane_lists"])

    s = json.loads(SUMMARY.read_text(encoding="utf-8")) if SUMMARY.exists() else None
    if s and s["claims_checked_by_author"] > 0:
        check = (f"Author's hand-check: {s['claims_checked_by_author']} of {s['claims_total']} "
                 f"claims checked against their sources ({s['match']} match, {s['partly']} partly, "
                 f"{s['mismatch']} mismatch).")
    else:
        check = "Author's hand-check of every claim against its source: in progress."

    page = TEMPLATE.read_text(encoding="utf-8")
    for key, value in {
        "{{TITLE}}": html.escape(title),
        "{{SUBTITLE}}": html.escape(subtitle),
        "{{CHECK}}": html.escape(check),
        "{{REPO_LINK}}": (f'<a href="{html.escape(repo)}">Code, data and sources on GitHub</a>' if repo
                          else ""),
        "{{BODY}}": body_html,
    }.items():
        page = page.replace(key, value)
    OUT.write_text(page, encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
