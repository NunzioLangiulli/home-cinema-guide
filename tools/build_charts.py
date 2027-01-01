"""Draw the guide's charts as SVG files, in English and in Italian.

Each file in tools/charts/ draws the charts of one topic and lists them in CHARTS.
English goes to assets/charts/, Italian to it/assets/charts/, with the same file names.

Run:    python tools/build_charts.py            write the files
        python tools/build_charts.py audio      only the charts of tools/charts/audio.py
        python tools/build_charts.py --check    fail if a file is not up to date
"""
import importlib
import sys
from pathlib import Path

from charts import kit

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = {"en": Path("assets/charts"), "it": Path("it/assets/charts")}


def topics(only=()):
    names = only or sorted(p.stem for p in (Path(__file__).parent / "charts").glob("*.py"))
    return [importlib.import_module(f"charts.{n}") for n in names if n not in ("__init__", "kit")]


def outputs(only=()):
    files = {}
    for lang, folder in FOLDERS.items():
        kit.LANG = lang
        for topic in topics(only):
            for name, draw in topic.CHARTS.items():
                target = folder / f"{name}.svg"
                if target in files:
                    raise ValueError(f"two charts are called {name}")
                files[target] = draw()
    kit.LANG = "en"
    return files


def main(argv):
    stale = []
    for rel, content in outputs([a for a in argv if not a.startswith("-")]).items():
        target = ROOT / rel
        if target.exists() and target.read_text(encoding="utf-8") == content:
            continue
        if "--check" in argv:
            stale.append(str(rel))
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8", newline="\n")
        print("wrote", rel.as_posix())
    if stale:
        print("not up to date, run tools/build_charts.py:", ", ".join(stale))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
