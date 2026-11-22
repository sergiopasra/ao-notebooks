"""Build one PDF per tema of the book.

Chapters are grouped by the title of their first heading, dropping the
subsection number: 'Tema 1.1', 'Tema 1.2'... go together in 'Tema 1'.
Chapters without sections (e.g. 'Uso de Python') are added to every PDF.

With --enunciados, only the statements (prob*.md) are included, without
the solved notebooks, giving a short hand-out per tema.

Usage:
    python build_pdfs.py                    # all temas in _toc.yml
    python build_pdfs.py tema-1 tema-2      # only the given temas
    python build_pdfs.py --enunciados       # statements only, all temas

The PDFs are written to ao_notebooks/_build/pdf/
"""

import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

BOOK = Path(__file__).resolve().parent / "ao_notebooks"
BUILD = BOOK / "_build"
PDF_DIR = BUILD / "pdf"


def chapter_title(chapter):
    """Return the first level-1 heading of the chapter file, e.g. 'Tema 1.1'"""
    with open(BOOK / f"{chapter}.md", encoding="utf-8") as fd:
        for line in fd:
            if line.startswith("# "):
                return line[2:].strip()
    return chapter


def group_title(title):
    """Return the tema of a chapter title, e.g. 'Tema 1.1' -> 'Tema 1'"""
    return re.sub(r"\.\d+$", "", title)


def slugify(title):
    return title.lower().replace(" ", "-")


def find_jupyter_book():
    exe = Path(sys.executable).with_name("jupyter-book")
    if exe.exists():
        return str(exe)
    return shutil.which("jupyter-book")


def build_group(jb, title, entries, common, config, statements=False):
    name = slugify(title)
    if statements:
        name += "-enunciados"
        # Only the statement of each subtema, without the notebooks
        chapters = [{"file": entry["file"]} for entry in entries]
    else:
        chapters = common + entries
    slug = "ao-" + name

    workdir = BUILD / "pdf-temas" / name
    workdir.mkdir(parents=True, exist_ok=True)

    toc = {"format": "jb-book", "root": "index", "chapters": chapters}
    toc_path = workdir / "toc.yml"
    with open(toc_path, "w", encoding="utf-8") as fd:
        yaml.safe_dump(toc, fd, allow_unicode=True, sort_keys=False)

    cfg = dict(config)
    cfg["title"] = f"{config['title']}. {title}"
    cfg["latex"] = {"latex_documents": {"targetname": f"{slug}.tex"}}
    if statements:
        cfg["title"] += ". Enunciados"
        # Short hand-out: article-like layout, without table of contents
        cfg["latex"]["latex_documents"]["theme"] = "howto"
        sphinx = dict(cfg.get("sphinx", {}))
        sphinx_config = dict(sphinx.get("config", {}))
        latex_elements = dict(sphinx_config.get("latex_elements", {}))
        latex_elements["tableofcontents"] = ""
        # The book preamble configures pgfplots, not loaded in this layout
        latex_elements.pop("preamble", None)
        sphinx_config["latex_elements"] = latex_elements
        sphinx["config"] = sphinx_config
        cfg["sphinx"] = sphinx
    cfg_path = workdir / "config.yml"
    with open(cfg_path, "w", encoding="utf-8") as fd:
        yaml.safe_dump(cfg, fd, allow_unicode=True, sort_keys=False)

    files = ", ".join(entry["file"] for entry in chapters)
    print(f"--- Building {title} ({files})", flush=True)
    result = subprocess.run(
        [
            jb, "build", str(BOOK),
            "--builder", "pdflatex",
            "--toc", str(toc_path),
            "--config", str(cfg_path),
            "--path-output", str(workdir),
        ]
    )
    pdf = workdir / "_build" / "latex" / f"{slug}.pdf"
    if result.returncode != 0 or not pdf.exists():
        print(f"*** Failed to build {title}", file=sys.stderr)
        return None

    PDF_DIR.mkdir(parents=True, exist_ok=True)
    dest = PDF_DIR / pdf.name
    shutil.copy(pdf, dest)
    return dest


def main(args):
    statements = "--enunciados" in args
    args = [arg for arg in args if arg != "--enunciados"]

    jb = find_jupyter_book()
    if jb is None:
        sys.exit("jupyter-book not found")

    with open(BOOK / "_toc.yml", encoding="utf-8") as fd:
        toc = yaml.safe_load(fd)
    with open(BOOK / "_config.yml", encoding="utf-8") as fd:
        config = yaml.safe_load(fd)

    common = [entry for entry in toc["chapters"] if "sections" not in entry]
    groups = {}
    for entry in toc["chapters"]:
        if "sections" in entry:
            title = group_title(chapter_title(entry["file"]))
            groups.setdefault(title, []).append(entry)

    if args:
        unknown = set(args) - {slugify(title) for title in groups}
        if unknown:
            names = ", ".join(slugify(title) for title in groups)
            sys.exit(f"Unknown temas: {', '.join(sorted(unknown))}. Available: {names}")
        groups = {t: e for t, e in groups.items() if slugify(t) in args}

    built, failed = [], []
    for title, entries in groups.items():
        dest = build_group(jb, title, entries, common, config, statements)
        if dest:
            built.append(dest)
        else:
            failed.append(title)

    print()
    for dest in built:
        print(f"PDF: {dest}")
    for title in failed:
        print(f"FAILED: {title}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
