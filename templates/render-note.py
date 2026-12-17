"""Export the checked Markdown, article-size vectors, tables and typeset review copies."""

import argparse
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

OUTPUT = Path(__file__).resolve().parents[1] / "output"

HEADER = r"""
\usepackage[section]{placeins}
\usepackage{caption}
\usepackage{needspace}
\usepackage{microtype}
\captionsetup[figure]{labelformat=empty,font=small,justification=raggedright,singlelinecheck=false}
\setlength{\emergencystretch}{2em}
\setlength{\parindent}{1.1em}
\setlength{\parskip}{3pt plus 1pt}
\setlength{\textfloatsep}{10pt plus 3pt minus 2pt}
\AtBeginEnvironment{longtable}{\small\renewcommand{\arraystretch}{1.15}}
\widowpenalty=10000
\clubpenalty=10000
"""


REVIEW_HEADER = r"""
\usepackage{setspace,footmisc}
\AtBeginDocument{\doublespacing}
\renewcommand{\footnotelayout}{\normalsize\doublespacing}
\captionsetup[figure]{font=normalsize}
\AtBeginEnvironment{longtable}{\normalsize}
"""


def typeset(source: Path, header: Path, *, review: bool = False) -> None:
    """Set real page footnotes and use the PDF counterpart of each vector figure."""

    title, _, body = source.read_text().partition("\n")
    body = body.replace("*Research Note*\n", "").replace(".svg)", ".pdf)")
    if review:
        figure = r"^!\[Figure \d\..*?\]\(figures/[^)]+\)"
        table = r"^\*\*Table \d\.[^\n]+\*\*\n\n(?:^\|.*\n)+"
        exhibits = [*re.findall(figure, body, re.M), *re.findall(table, body, re.M)]
        if len(exhibits) != 8:
            raise ValueError("The ISR layout requires all five figures and three tables")
        for exhibit in exhibits:
            body = body.replace(exhibit, "", 1)
        body += "".join("\n\n" + r"\clearpage" + "\n\n" + exhibit for exhibit in exhibits)
    body = re.sub(
        r"^\*\*(Table \d\..+)\*\*$", r"\\needspace{8\\baselineskip}\n\n**\1**", body, flags=re.M
    )
    body = re.sub(r"^#{2,3} ", lambda m: m.group()[1:], body, flags=re.M)
    cmd = [
        "pandoc",
        "-f",
        "markdown",
        "--pdf-engine=xelatex",
        "-H",
        str(header),
        "-M",
        f"title={title.removeprefix('# ')}",
        "-M",
        "date=",
        "-V",
        "fontsize=11pt",
        "-V",
        "mainfont=Liberation Serif",
        "-V",
        "geometry=letterpaper,margin=1in" if review else "geometry=letterpaper,margin=0.93in",
        "-V",
        "linestretch=1.618" if review else "linestretch=1.09",
        "-V",
        "colorlinks=true",
        "-V",
        "urlcolor=teal",
        "-o",
        str(source.with_name("MANUSCRIPT-ISR.pdf") if review else source.with_suffix(".pdf")),
    ]
    if source.stem == "MANUSCRIPT":
        cmd.extend(["-M", "subtitle=Research Note"])
    subprocess.run(cmd, input=body, cwd=source.parent, text=True, check=True)


def main() -> None:
    """Publish the current validated outputs into the specified revision directory."""

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    target = parser.parse_args().destination.resolve()
    body = (OUTPUT / "PAPER_OUTLINE.md").read_text()
    if "![Figure 5." not in body or "## References" not in body:
        raise ValueError("The manuscript inputs require revalidation before export")
    figs, tables = target / "figures", target / "tables"
    figs.mkdir(parents=True, exist_ok=True)
    tables.mkdir(parents=True, exist_ok=True)
    for name in re.findall(r"^!\[Figure \d\..*?\]\(figures/([^)]+)\)", body, flags=re.M):
        svg = figs / name
        shutil.copyfile(OUTPUT / "figures" / name, svg)
        subprocess.run(
            [
                "inkscape",
                str(svg),
                "--export-type=pdf",
                f"--export-filename={svg.with_suffix('.pdf')}",
            ],
            check=True,
        )
    captions = [
        "# Article figures",
        "",
        "The detailed figures are designed for the full manuscript text width. "
        "SVG and PDF files retain vector marks and direct labels.",
        "",
    ]
    for caption, name in re.findall(r"^!\[(Figure \d\..*?)\]\(figures/([^)]+)\)", body, flags=re.M):
        captions.extend(
            [caption, "", f"[SVG]({name}) · [PDF]({Path(name).with_suffix('.pdf')})", ""]
        )
    (figs / "CAPTIONS.md").write_text("\n".join(captions), encoding="utf-8")
    for table in sorted((OUTPUT / "tables").glob("note-*.csv")):
        shutil.copyfile(table, tables / table.name)
    shutil.copyfile(OUTPUT / "PAPER_OUTLINE.md", target / "MANUSCRIPT.md")
    shutil.copyfile(OUTPUT / "BENCHMARK_SUPPLEMENT.md", target / "SUPPLEMENT.md")
    with tempfile.TemporaryDirectory() as work:
        header = Path(work) / "format.tex"
        header.write_text(HEADER)
        for name in ("MANUSCRIPT.md", "SUPPLEMENT.md"):
            typeset(target / name, header)
        header.write_text(HEADER + REVIEW_HEADER)
        typeset(target / "MANUSCRIPT.md", header, review=True)


if __name__ == "__main__":
    main()
