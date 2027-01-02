# Contributing

The aim of this project is **accurate, verifiable** information. Every contribution should follow three rules.

## 1. Every claim has a source

- Prefer, in this order: **standards** (ITU, SMPTE, CIE, EBU) → **official documents** (UHD Alliance, Dolby, manufacturers) → **independent measurements** (RTINGS, HDTVTest, magazines with labs) and **published studies** → **popular explainers**. A claim supported only by an explainer gets 🎬, not ✅.
- For videos, give the **timestamp** as a direct link: `https://youtu.be/ID?t=SECONDS`.
- If you cannot find a source, you may still add the information with the ❓ label and explain what is missing.
- When you add a new source, add it to the [bibliography](sources/bibliography.md) with a short **assessment** answering the five questions at the top of that page (type, independence, method, date and scope, what you actually read). The same critical standard applies to every source: standards, manufacturers, magazines and videos alike.

## 2. Use the labels

✅ verified · 🎬 reported · ⚠️ simplified · ❌ incorrect · ❓ unverified · 💬 opinion · ⏳ pending ([meaning](README.md#reliability-labels)).
When you correct a claim made in a video, **don't delete it**: keep it with the ❌ label and the correct version next to it. The comparison is part of what makes the site useful.

## 3. Keep facts and preferences apart

"D65 is the reference white" is a fact. "I like a bit of sharpening" is a preference: it is fine to write it, with 💬.

## Most useful contributions

1. **Your TV** ([how](#add-or-correct-a-tv)): exact model, year and photos of its picture menus.
2. **Before/after results** with a phone calibration app, ideally cross-checked with a colorimeter if you have access to one.
3. **Corrections** to anything marked ❓.
4. **Updates** when new measurements or documents appear, for example the Filmmaker Mode specification.
5. **Better Italian**: a clumsy sentence, a menu name that is different on your TV.

## Add or correct a TV

Each TV has one small file in [`tvs/data/`](https://github.com/NunzioLangiulli/home-cinema-guide/tree/main/tvs/data). The pages under *Find your TV* are made from it.

**The easy way:** [open an issue](https://github.com/NunzioLangiulli/home-cinema-guide/issues) with the model number from the label on the back and photos of the picture menus, submenus included. Check that the photos show nothing private.

**With a pull request:** copy an existing file, change it, then run `python tools/build_tvs.py` and `python tools/test_build_tvs.py` (Python 3, nothing to install). The pages are made in English and in Italian.

| Field | What goes in it |
|---|---|
| `models` | Exact model numbers, without the shop code at the end: `QE55S95F`, not `QE55S95FATXXU` |
| `match` | The part of the number shared by the whole series. The finder uses it for sizes that are not listed, and says that the match is not exact |
| `exclude` | Optional: numbers that look like this TV but are another one. `U8QG` in the file of the U8Q stops the finder from sending an American U8QG there |
| `path`, `name` | Menu screens and setting names, spelled as on the TV |
| `dark`, `bright` | The value for a dark and for a bright room |
| `menu` | Where the **name** comes from: see below |
| `source` | Where the **value** comes from: a key from `sources`, or `guide` for a general rule of Home Cinema |
| `why` | The heading in *TV settings* that gives the reason |

**Two languages.** Every text can be one string, when it is the same in both languages, or a pair: `{"en": "Sharpness", "it": "Nitidezza"}`. `menu` works the same way, because we may have the English manual and not the Italian one: `{"en": "official", "it": "unconfirmed"}`.

**How sure is the name?** `menu` has four values:

| Value | Meaning | On the page |
|---|---|---|
| `seen` | Read on a real TV | Plain name |
| `official` | In a manufacturer's document that covers **this** TV. A manual for a sister model doesn't count | Plain name |
| `tested` | Not in such a document, but used in a published test of this TV, for example by RTINGS | Plain name, listed under *How to read this page* |
| `unconfirmed` | None of these | ❓ after the name |

Never copy white balance numbers from another TV, and never guess a name: `unconfirmed` is a useful answer.

**Where to find menu names:** most manufacturers publish them. Search the support page of the exact model for the user guide ([where to look, by brand](settings/names-by-brand.md#official-manuals)). A manual tells you the names and the paths, not the best values.

If you change the finder itself, in `assets/javascripts/tv.js`, run `node tools/test_tv_finder.mjs` too. It tries real model numbers of every brand.

## The Italian pages

The site is in English and in Italian. The English page is the original. Its Italian version has the same path inside `it/`, and the same headings, tables, pictures and labels in the same order.

- **Change both.** If you don't write Italian, change the English page and say so in the pull request: someone will translate it.
- `python tools/translations.py` compares the two versions and lists what is missing or different.
- `python tools/translations.py --fix` corrects the links to headings in the Italian pages. Write the English `#heading`, and it puts the Italian one.
- `python tools/translations.py --mark` records that the translation is up to date. Run it last, only after you have checked the text.

The TV pages and the charts in `it/` are generated: change their data or their script, not the files.

## Charts

The charts are drawn by Python from the formulas in the standards or from published measurements. There is one script per topic in `tools/charts/`; `kit.py` holds the shared shapes and colors.

- Every text in a chart is written in both languages: `T("Dark room", "Stanza buia")`.
- `python tools/build_charts.py` writes the English and the Italian files. Add a topic, such as `audio`, to draw only that one.
- `python tools/test_build_charts.py` checks the numbers behind them.

## Test patterns

The patterns in `assets/patterns/` are ours too. `python tools/build_patterns.py` draws the pictures. Add `--video` for the videos, which need [ffmpeg](https://ffmpeg.org/). Then run `python tools/test_build_patterns.py`.

The clips in `assets/test-pack/` are drawn by `python tools/build_test_pack.py --make`, which needs numpy, ffmpeg, [dovi_tool](https://github.com/quietvoid/dovi_tool) and, for DTS-HD, [dcaxll](https://github.com/tinof/NuvioTV-Fork). Add part of a name, such as `hlg`, to make only that clip. `--zip` packs them; the site does this by itself, so the ZIP is not in the repository. Then run `python tools/test_build_test_pack.py` with ffmpeg installed: without it, the checks on formats and rhythm are skipped.

The words on the screen are in `tools/test_pack_texts.py`, in English only. The explanations are in `wiki/tests/`, one page per folder, with one entry per clip. The QR code of each clip, drawn by `tools/qr.py`, opens `t/index.html`, which sends the phone to that entry. So the number of a clip never changes, and a new clip goes at the end of its folder. `python tools/build_test_stills.py` takes the pictures of those pages from the finished clips.

`tv/index.html` shows them in a TV's browser. TVs keep old browsers for years, so the page uses only what a 2018 browser knows; `node tools/test_tv_page.mjs` checks it. The rest of the site has a *TV view* for the same browsers, in `assets/javascripts/tvmode.js`; `viewer.js`, beside it, opens the pictures full screen.

## Structure

```
README.md                 index and principles
QUICK-START.md            what to do, in order
settings/                 every setting explained, TV or box, names by brand, boxes and players, your setup
wiki/                     concepts (one page per topic); wiki/tests/ explains the test files
tvs/                      one page per TV, made from tvs/data/
sources/                  bibliography, with an assessment of every source
tv/                       test patterns for the TV's own browser
t/                        where the QR codes of the test files arrive
it/                       the same pages in Italian
assets/                   charts, test patterns and clips, styles and scripts of the site
overrides/                one small change to the site's template, for the TV view
tools/                    scripts that build the TV pages, charts, patterns and clips, with their tests
mkdocs.yml, mkdocs.it.yml website configuration (GitHub Pages), one per language
.github/workflows/        link check and site publishing
```

## Automatic checks

Before a pull request, run the checks for what you touched:

| You changed | Run |
|---|---|
| A TV | `python tools/build_tvs.py`, `python tools/test_build_tvs.py` |
| The TV finder | `node tools/test_tv_finder.mjs` |
| A chart | `python tools/build_charts.py`, `python tools/test_build_charts.py` |
| A test pattern | `python tools/build_patterns.py`, `python tools/test_build_patterns.py` |
| A test clip | `python tools/build_test_pack.py --make NAME`, `python tools/test_build_test_pack.py` |
| The page for the TV's browser | `node tools/test_tv_page.mjs` |
| The picture viewer or the TV view | `node tools/test_site_scripts.mjs` |
| Any page | `python tools/translations.py` |
| The translation script | `python tools/test_translations.py` |

The Python checks run again when the site is published. A GitHub Action ([link-check.yml](https://github.com/NunzioLangiulli/home-cinema-guide/blob/main/.github/workflows/link-check.yml)) checks that links to other sites still work. If a link dies, replace it with an archived copy ([Wayback Machine](https://web.archive.org/)) instead of removing the source.

## Style

- Plain English; explain technical terms on first use or link them to the [glossary](wiki/00-glossary.md).
- Short sentences, one idea per paragraph. Tables for comparisons.
- Numbers with their unit and their source.
