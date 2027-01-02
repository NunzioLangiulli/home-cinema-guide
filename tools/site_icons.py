"""MkDocs hook: simple line icons on the site, while the Markdown files stay plain on GitHub.

- an icon for every page: in the menu, next to the page title and in the list of pages on the home page;
- an icon for every group of the menu, for "What to do" and for the boxes for experts;
- the reliability labels, emoji on GitHub, become icons with their meaning as a tip and for screen readers.
The drawings are the Material Design Icons (Apache 2.0) that come with MkDocs Material.
"""
import functools
import re
from pathlib import Path

PAGES = {
    "README.md": "home-outline", "QUICK-START.md": "rocket-launch-outline", "CONTRIBUTING.md": "hand-heart-outline", "tvs/README.md": "television",
    "settings/decision-tree.md": "map-marker-path", "settings/tv-or-box.md": "swap-horizontal", "settings/settings-explained.md": "tune-variant",
    "settings/names-by-brand.md": "format-list-bulleted", "settings/players.md": "audio-video",
    "wiki/00-glossary.md": "book-open-variant-outline", "wiki/01-image-pipeline.md": "movie-outline", "wiki/02-frame-rate-and-motion.md": "motion-outline",
    "wiki/03-color.md": "palette-outline", "wiki/04-hdr.md": "white-balance-sunny", "wiki/05-aspect-ratios.md": "aspect-ratio", "wiki/06-audio.md": "volume-high",
    "wiki/07-privacy-acr.md": "shield-lock-outline", "wiki/08-calibration.md": "eyedropper", "wiki/09-tv-panels.md": "layers-outline",
    "wiki/10-room-and-distance.md": "sofa-outline", "wiki/11-popular-claims.md": "comment-question-outline", "wiki/12-hdr-formats.md": "tag-multiple-outline",
    "wiki/13-video-codecs.md": "file-video-outline", "wiki/14-picture-processing.md": "auto-fix", "wiki/15-audio-formats.md": "waveform",
    "wiki/16-test-files.md": "test-tube-empty", "wiki/17-speaker-layouts.md": "speaker-multiple",
    "wiki/tests/0-start-here.md": "numeric-0-box-outline", "wiki/tests/1-basics.md": "numeric-1-box-outline", "wiki/tests/2-hdr.md": "numeric-2-box-outline",
    "wiki/tests/3-codecs.md": "numeric-3-box-outline", "wiki/tests/4-motion.md": "numeric-4-box-outline", "wiki/tests/5-processing.md": "numeric-5-box-outline",
    "wiki/tests/6-sound.md": "numeric-6-box-outline", "wiki/tests/get-the-files.md": "usb-flash-drive-outline", "wiki/tests/other-clips.md": "movie-open-play-outline",
    "sources/bibliography.md": "bookshelf",
}
TV_PAGE = "television"
# A group of the menu takes the icon listed for its first page.
GROUPS = {"tvs/README.md": "play-circle-outline", "settings/settings-explained.md": "cog-outline", "wiki/01-image-pipeline.md": "play-box-outline",
          "wiki/06-audio.md": "speaker", "wiki/08-calibration.md": "ruler-square", "wiki/11-popular-claims.md": "information-outline"}
LABELS = {  # emoji: icon, style, English, Italian
    "✅": ("check-circle-outline", "ok", "Verified", "Verificato"), "🎬": ("video-outline", "video", "Reported", "Riportato"),
    "⚠️": ("alert-outline", "warn", "Simplified", "Semplificato"), "❌": ("close-circle-outline", "no", "Incorrect", "Errato"),
    "❓": ("help-circle-outline", "open", "Unverified", "Non verificato"), "💬": ("comment-outline", "open", "Opinion", "Opinione"),
    "⏳": ("timer-sand", "open", "Pending", "In attesa"),
}
VERDICTS = {"true", "false", "vero", "falso"}    # the words of the page of popular claims already say it
TAG = re.compile(r"(<[^>]+>)")
EMOJI = re.compile("(" + "|".join(e.rstrip("\ufe0f") + "\ufe0f?" for e in LABELS) + r")((?:\s+[^\s<&]{1,16}(?=[\s<]|$))?)")


@functools.lru_cache(maxsize=None)
def drawing(name):
    import material
    return (Path(material.__file__).parent / "templates/.icons/material" / f"{name}.svg").read_text("utf-8").strip()


def icon(name, cls="hc-icon"):
    return f'<span class="{cls}" aria-hidden="true">{drawing(name)}</span>'


def label(emoji, italian, after=""):
    """The icon of a label and, when a word follows, that word on the same line. If the word is the label's own name, the icon stays silent."""
    name, style, *words = LABELS[next(e for e in LABELS if e.rstrip("\ufe0f") == emoji.rstrip("\ufe0f"))]
    word, next_word = words[italian], after.strip()
    plain = next_word.lower().strip(".,:;()")
    said = plain and (word.lower().startswith(plain) or plain in VERDICTS)
    meaning = 'aria-hidden="true"' if said else f'role="img" aria-label="{word}" title="{word}"'
    mark = f'<span class="hc-label hc-label--{style}" {meaning}>{drawing(name)}</span>'
    return f'<span class="hc-together">{mark}{after}</span>' if next_word else mark + after


def labels(html, italian):
    """Replace the emoji in the text, not inside tags (picture descriptions keep them)."""
    return "".join(part if i % 2 else EMOJI.sub(lambda m: label(m[1], italian, m[2]), part) for i, part in enumerate(TAG.split(html)))


def page_icon(path):
    return PAGES.get(path) or (TV_PAGE if path.startswith("tvs/") else None)


def address(path):
    """Address of a page as the home page links to it."""
    return path[:-9] if path.endswith("README.md") else path[:-3] + "/"


def on_nav(nav, config, files):
    for item in nav.items:
        if item.is_section:
            first = next(child for child in item.children if child.is_page)
            item.meta = {"icon": "material/" + GROUPS[first.file.src_uri]}
    return nav


def on_page_markdown(markdown, page, config, files):
    name = page_icon(page.file.src_uri)
    if name:
        page.meta["icon"] = "material/" + name
    return markdown


def on_page_content(html, page, config, files):
    path, italian = page.file.src_uri, config.theme["language"] == "it"
    html = labels(html, italian)
    if page_icon(path):
        html = re.sub(r"(<h1[^>]*>)", lambda m: m[1] + icon(page_icon(path)), html, count=1)
    html = re.sub(r'(<h2 id="(?:what-to-do|che-cosa-fare)">)', lambda m: m[1] + icon("clipboard-check-outline"), html)
    html = re.sub(r"(<summary>)(?=For experts|Per esperti)", lambda m: m[1] + icon("school-outline"), html)
    if path == "README.md":
        for target, name in PAGES.items():
            html = re.sub(rf'(<li>)(?=<a href="{re.escape(address(target))}">)', lambda m: m[1] + icon(name), html)
        html = html.replace("🇮🇹", icon("translate")).replace("🇬🇧", icon("translate"))
    return html
