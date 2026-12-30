# Contributing

The aim of this project is **accurate, verifiable** information. Every contribution should follow three rules.

## 1. Every claim has a source

- Prefer, in this order: **standards** (ITU, SMPTE, CIE, EBU) → **official documents** (UHD Alliance, Dolby, manufacturers) → **independent measurements** (RTINGS, HDTVTest, magazines with labs) and **published studies** → **popular explainers**. A claim supported only by an explainer gets 🎬, not ✅.
- For videos, give the **timestamp** as a direct link: `https://youtu.be/ID?t=SECONDS`.
- If you cannot find a source, you may still add the information with the ❓ label and explain what is missing.
- When you add a new source, add it to the [bibliography](sources/bibliography.md) with a short **assessment** answering the five questions at the top of that page (type, independence, method, date and scope, what you actually read). The same critical standard applies to every source: standards, manufacturers, magazines and videos alike.

## 2. Use the labels

✅ verified · 🎬 reported · ⚠️ simplified · ❌ incorrect · ❓ unverified · 💬 opinion · ⏳ pending ([meaning](README.md#how-to-read-the-reliability-labels)).
When you correct a claim made in a video, **don't delete it**: keep it with ❌ and the correct version next to it. The comparison is part of what makes the guide useful.

## 3. Keep facts and preferences apart

"D65 is the reference white" is a fact. "I like a bit of sharpening" is a preference: it is fine to write it, with 💬.

## Most useful contributions

1. **Your TV** ([how](#add-or-correct-a-tv)): exact model, year and photos of its picture menus.
2. **Before/after results** with a phone calibration app, ideally cross-checked with a colorimeter if you have access to one.
3. **Corrections** to anything marked ❓.
4. **Updates** when new videos, measurements or documents appear (e.g. the Filmmaker Mode specification, or a review of the [TV Calibrator source code](https://github.com/slidebean/tv-calibrator), public as of 2026-12-07).

## Add or correct a TV

Each TV has one small file in [`tvs/data/`](https://github.com/NunzioLangiulli/home-cinema-guide/tree/main/tvs/data). The pages under *Find your TV* are made from it.

**The easy way:** [open an issue](https://github.com/NunzioLangiulli/home-cinema-guide/issues) with the model number from the label on the back and photos of the picture menus, submenus included. Check that the photos show nothing private.

**With a pull request:** copy an existing file, change it, then run `python tools/build_tvs.py` and `python tools/test_build_tvs.py` (Python 3, nothing to install).

| Field | What goes in it |
|---|---|
| `models`, `match` | Exact model numbers, and the part of the number shared by the whole series |
| `path`, `name` | Menu screens and setting names, spelled as on the TV |
| `dark`, `bright` | The value for a dark and for a bright room |
| `menu` | `seen` (on a real TV), `official` (in the manufacturer's documents) or `unconfirmed` (shown with ❓) |
| `source` | Where the **value** comes from: a key from `sources`, or `guide` for a general rule of this guide |
| `why` | The heading in *Settings explained* that gives the reason |

Never copy white balance numbers from another TV, and never guess a name: `unconfirmed` is a useful answer.

## Structure

```
README.md                 index and principles
QUICK-START.md            what to do, in order
tvs/                      one page per TV, made from tvs/data/
settings/                 every setting explained + names by brand
wiki/                     concepts (one page per topic)
sources/                  bibliography, with an assessment of every source
tools/                    script that builds the TV pages, with its tests
mkdocs.yml                website configuration (GitHub Pages)
.github/workflows/        link check and site publishing
```

## Automatic checks

A GitHub Action ([link-check.yml](https://github.com/NunzioLangiulli/home-cinema-guide/blob/main/.github/workflows/link-check.yml)) periodically checks that links still work. If a link dies, replace it with an archived copy ([Wayback Machine](https://web.archive.org/)) instead of removing the source.

## Style

- Plain English; explain technical terms on first use or link them to the [glossary](wiki/00-glossary.md).
- Short sentences, one idea per paragraph. Tables for comparisons.
- Numbers with their unit and their source.
