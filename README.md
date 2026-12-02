# Well Connected Applied Maths

Ronan Downes's developing Leaving Certificate Applied Mathematics PreTeXt book.

- Book landing page: https://ronandownes.github.io/appliedmathsbook/
- Online book: https://ronandownes.github.io/appliedmathsbook/book/frontmatter.html
- Source repository: https://github.com/ronandownes/appliedmathsbook

## First teaching edition

Fifteen substantive teaching chapters span modelling, networks, the physical world and changing-world models. Worked examples lead to supported and independent practice, with feedback. The teaching covers all four strands and provides 36 linked outcome-domain entries, 40 worked examples and 64 exercises. Short sections, explained vocabulary, labelled diagrams and a worked/supported/independent sequence support access without reducing the mathematical challenge. The teacher should select and extend practice for the relevant level. The source of the curriculum structure is the [NCCA specification](https://www.curriculumonline.ie/getmedia/46931efd-8fa6-4c31-9ec3-dfb9e870fa1a/Leaving-Certificate-Specification-Applied-Mathematics_EN_1.pdf); check its exact wording and typography for official Ordinary/Higher Level distinctions.

## Build

Use Python with `pip install -r requirements.txt`, then run `pretext build web` from the directory containing `project.ptx`. Use `pretext build print` for the native PDF; this also requires XeLaTeX and its standard packages. PreTeXt 2.57.0 is pinned because it is the verified environment. The print XSL uses Latin Modern Mono rather than requiring optional Inconsolata.

On Windows, run `./scripts/build.ps1 -Install -Target all` in PowerShell. The script displays and saves a build report and copies it to the clipboard when available.

`python scripts/build_site.py` assembles `site/` from native web and PDF output and adds the front cover and book navigation. Run it after the web build. To update the downloadable print edition, run the native print target, review the PDF, then copy it into downloads/well-connected-applied-maths.pdf before packaging. The Pages workflow builds only HTML and uses this reviewed PDF. `site/index.html` is the hand-maintained landing page; generated reader pages live below `site/book/`.

## Edit

`source/main.ptx` assembles the course through relative XInclude paths. Each subject folder contains modular chapters with stable IDs. `publication/publication.ptx` controls the native presentation, and `assets/well-connected.css` contains focused styling. `source/learning-outcomes/coverage.json` records topic coverage without inventing official outcome codes. Examples in this book are original and hypothetical unless explicitly stated otherwise.

## Authoring policy

Follow [AUTHORING.md](AUTHORING.md) when extending the book, including its low-literacy access policy.
