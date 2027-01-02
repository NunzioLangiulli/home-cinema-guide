"""Keep the Italian pages in it/ in step with the English ones.

Every English page has an Italian page with the same path and the same structure: the same headings,
in the same order. That is what lets this script translate the #anchors of links.

  python tools/translations.py           report what is missing or different
  python tools/translations.py --fix     turn English #anchors in Italian links into Italian ones
  python tools/translations.py --mark    record that the Italian pages match the English ones as they are now

Standard library only. Exit code 1 if a page is missing or its structure or links differ.
English pages changed after the last --mark are only a warning.
"""
import hashlib
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKS = Path("it/translated.json")
FOLDERS = ("tvs", "settings", "wiki", "wiki/tests", "sources")
PAGES = ("README.md", "QUICK-START.md", "CONTRIBUTING.md")
LABELS = "✅🎬⚠❌❓💬⏳"
LINK = re.compile(r"\]\(([^)\s]+)\)")


def pages(root=ROOT):
    """English pages, as paths relative to the repository."""
    found = [Path(p) for p in PAGES]
    for folder in FOLDERS:
        found += sorted(p.relative_to(root) for p in (root / folder).glob("*.md"))
    return found


def read(path):
    return path.read_text(encoding="utf-8")


def headings(text):
    """(level, anchor) of every heading, with GitHub-style anchors."""
    out, seen = [], {}
    text = re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)
    for marks, title in re.findall(r"^(#{1,6}) (.+)$", text, re.M):
        title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)
        anchor = re.sub(r"[^\w\- ]", "", title.strip().lower()).replace(" ", "-")
        n = seen.get(anchor, 0)
        seen[anchor] = n + 1
        out.append((len(marks), f"{anchor}-{n}" if n else anchor))
    return out


def anchor_map(page, root=ROOT):
    """English anchor -> Italian anchor for one page; empty while the page is not translated."""
    english, italian = root / page, root / "it" / page
    if not english.exists() or not italian.exists():
        return {}
    a, b = headings(read(english)), headings(read(italian))
    if [level for level, _ in a] != [level for level, _ in b]:
        return {}
    return {x: y for (_, x), (_, y) in zip(a, b)}


def localize_links(text, page, root=ROOT, cache=None):
    """Replace English #anchors with Italian ones in the text of the Italian version of `page`."""
    cache = {} if cache is None else cache

    def swap(match):
        link = match.group(1)
        if "#" not in link or link.startswith(("http", "mailto")):
            return match.group(0)
        path, anchor = link.split("#", 1)
        target = Path(os.path.normpath(Path(page).parent / path)) if path else Path(page)
        if target not in cache:
            cache[target] = anchor_map(target, root)
        return f"]({path}#{cache[target].get(anchor, anchor)})"

    return LINK.sub(swap, text)


def outside(text):
    """External addresses used in a page. Each language may link its own home page on the site."""
    text = text.replace("home-cinema-guide/it/)", "home-cinema-guide/)")
    return sorted(set(re.findall(r"\]\((https?://[^)\s]+)\)", text)))


def compare(english, italian, generated=False):
    """Differences in structure between a page and its translation.

    The TV pages are generated from one data file, where menu names, their sources and how sure we are
    of them can differ by language: for those only headings, tables, pictures and boxes must match.
    """
    found = []
    a, b = headings(english), headings(italian)
    if [level for level, _ in a] != [level for level, _ in b]:
        found.append(f"headings differ: {len(a)} in English, {len(b)} in Italian")
    for name, pattern in (("table rows", r"^\s*\|"), ("list items", r"^\s*(?:[-*+]|\d+\.) "),
                          ("pictures", r"!\["), ("expert boxes", r"<details")):
        if generated and name == "list items":
            continue
        n, m = (len(re.findall(pattern, t, re.M)) for t in (english, italian))
        if n != m:
            found.append(f"{name}: {n} in English, {m} in Italian")
    if generated:
        return found
    for label in LABELS:
        if english.count(label) != italian.count(label):
            found.append(f"label {label}: {english.count(label)} in English, {italian.count(label)} in Italian")
    missing = set(outside(english)) - set(outside(italian))
    extra = set(outside(italian)) - set(outside(english))
    found += [f"address only in English: {u}" for u in sorted(missing)]
    found += [f"address only in Italian: {u}" for u in sorted(extra)]
    return found


def save(path, text):
    """Write a new file and put it in place of the old one: in a folder that is being synchronized, overwriting can fail."""
    new = path.with_name(path.name + ".new")
    new.write_text(text, encoding="utf-8", newline="\n")
    new.replace(path)


def digest(path):
    return hashlib.sha256(read(path).encode("utf-8")).hexdigest()[:16]


def check(root=ROOT):
    problems, warnings = [], []
    marks = json.loads(read(root / MARKS)) if (root / MARKS).exists() else {}
    for page in pages(root):
        name = page.as_posix()
        if not (root / "it" / page).exists():
            problems.append(f"{name}: no Italian page")
            continue
        problems += [f"{name}: {p}" for p in
                     compare(read(root / page), read(root / "it" / page), page.parts[0] == "tvs")]
        if marks.get(name) != digest(root / page):
            warnings.append(f"{name}: the English page changed after the last check of the translation")
    for path in sorted((root / "it").rglob("*.md")):
        if not (root / path.relative_to(root / "it")).exists():
            problems.append(f"{path.relative_to(root).as_posix()}: no English page")
    return problems, warnings


def main(argv):
    if "--fix" in argv:
        cache = {}
        for page in pages():
            target = ROOT / "it" / page
            if target.exists():
                old = read(target)
                new = localize_links(old, page, cache=cache)
                if new != old:
                    save(target, new)
                    print("links fixed in", target.relative_to(ROOT).as_posix())
    if "--mark" in argv:
        marks = {p.as_posix(): digest(ROOT / p) for p in pages()}
        save(ROOT / MARKS, json.dumps(marks, indent=1) + "\n")
    problems, warnings = check()
    for w in warnings:
        print("warning:", w)
    for p in problems:
        print("PROBLEM", p)
    print(f"{len(problems)} problems, {len(warnings)} warnings")
    return 1 if problems else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
