# Well Connected Computer Science

**Think. Design. Code. Connect. — Ronan Downes**

A native PreTeXt book for Leaving Certificate Computer Science, built in the `ronandownes/computersciencebook` repository.

## First teaching edition

The course contains **15 teaching chapters**, original worked examples, supported tasks, independent practice and feedback. All **59 numbered current-specification outcomes** link to actual teaching and practice. A separate reference preserves the **52 outcomes for introduction in September 2027**; identical numbers across these two versions are not treated as identical requirements.

The teaching includes problem-solving, Python, data types, modules, recursion, logic, searching, sorting, heuristics, computer systems, data representation, networks, accessible design, computing and society, relational databases, a working local website, statistics algorithms, charts, simulations, agent-based models, embedded systems and testing.

A visual glossary and four explanatory graphics support reading. Runnable Python examples and a small SQLite website are supplied. The micro:bit activity includes code, test cases and a measurement investigation; actual hardware observations must be carried out in class.

The [authoring policy](AUTHORING.md) records the low-literacy design requirements: short explanations, terms explained beside use, one action at a time, worked examples followed by fading support, visual representations and accessible navigation.

Coverage is a description of the material, not proof of student mastery. Ordinary/Higher Level distinctions must be checked against the original PDF's bold typography and companion content. This edition teaches the current course; the 2027 material is a separately labelled reference.

## Read and download

- Book landing page: https://ronandownes.github.io/computersciencebook/
- Reader: https://ronandownes.github.io/computersciencebook/book/welcome.html
- PDF: https://ronandownes.github.io/computersciencebook/downloads/well-connected-computer-science.pdf
- Python examples: https://ronandownes.github.io/computersciencebook/downloads/examples.zip

These are the configured publication routes. A successful Pages deployment is required before a changed version is visible.

## Build on Windows

Open the project folder in VS Code. In a **PowerShell 7** terminal run:

```powershell
& .\scripts\build.ps1 -Install -Target all
```

The script checks the files, creates a local virtual environment if needed, installs the pinned PreTeXt release, builds HTML and PDF, displays the report and copies it with `Set-Clipboard`. Reports are saved under `output/build-reports/`.

Python 3.12 or later is required. The PDF target requires XeLaTeX. Node.js is used when PreTeXt builds the theme. Use `-Target web` when only the web edition needs rebuilding. Omit `-Install` once dependencies are installed.

## Direct commands

Run from this project root, in an environment with `requirements.txt` installed:

```text
python scripts/check_course.py
python examples/check_examples.py
python scripts/prepare_cover.py
pretext build web
pretext build print
```

After a verified print build, copy `output/print/well-connected-computer-science.pdf` into `downloads/`. Then run:

```text
python scripts/build_site.py
```

The final static site is `output/site/`. It contains the cover landing, native book under `book/`, PDF and downloadable examples. The assembly script checks local HTML links and requires a real PDF.

## Publishing

`.github/workflows/publish.yml` runs the content checks and code tests, builds native HTML, assembles the site and publishes it using GitHub Pages Actions. The verified PDF is committed under `downloads/`, so a web publication does not need to install LaTeX. Rebuild and validate the print edition after changing teaching content, then commit the updated PDF with its source.

The build script inserts Book cover, All books and All resources links into every native reader page. It fails if the expected masthead is present but navigation insertion did not occur.

## Source layout

| Path | Purpose |
| --- | --- |
| `project.ptx` | Native `web` and `print` targets |
| `source/main.ptx` | Book assembly, preface and visual glossary |
| `source/practices-and-principles/` | Problem-solving, design, society, testing |
| `source/core-concepts/` | Programming, algorithms, systems and representation |
| `source/computer-science-in-practice/` | Applied work in data, websites, models and devices |
| `source/learning-outcomes/` | Separate sourced outcome datasets and coverage maps |
| `publication/publication.ptx` | Navigation, theme, print geometry and cover |
| `assets/` | Cover, diagrams, five-dot mark and focused CSS |
| `examples/` | Runnable desktop Python and micro:bit code |
| `site/index.html` | Book landing page |
| `scripts/build_site.py` | Static-site assembly and local-link verification |
| `xsl/print.xsl` | Standard code font and duplicate-cover suppression |
| `downloads/` | Verified PDF for web publication |

## Attribution and source integrity

Official learning-outcome wording is © National Council for Curriculum and Assessment (NCCA), reused under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) under the [NCCA reuse policy](https://ncca.ie/en/open-data-and-the-re-use-of-public-sector-information/). Every outcome records its source page. Whitespace and typographic apostrophes have been normalised; wording is preserved. Editorial explanations, lessons, progress labels and illustrations are additions; no NCCA endorsement is implied.

Official curriculum versions:

- [Subject page and version labels](https://www.curriculumonline.ie/senior-cycle/senior-cycle-subjects/computer-science/)
- [Current specification, updated 2023](https://www.curriculumonline.ie/getmedia/cff6eb86-9ff8-4e68-abf9-e42ca637492d/LC-Computer-Science-specification-updated.pdf)
- [Specification for introduction in September 2027](https://www.curriculumonline.ie/getmedia/e794b22c-902f-4a8d-babb-fc7610454198/SC-Computer-Science-ENG-INT.pdf)

The content check verifies unique identifiers, resolved native cross-references, exact stored outcome wording, source links, coverage links and image paths. Native schema validation, HTML/PDF builds, code tests and rendered-page review are separate checks. See `BUILD-STATUS.md` for the latest results.
