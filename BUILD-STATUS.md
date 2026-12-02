# Build status — 2 December 2026

The first teaching edition is built and packaged from modular PreTeXt source. The reviewed PDF is committed separately so that web publication does not require TeX.

## Contents

| Item | Count |
| --- | ---: |
| Teaching chapters | 15 |
| Outcome-map chapter | 1 |
| Modular PreTeXt source files | 18 |
| Source words, including mathematical text | 11,711 |
| Worked examples | 40 |
| Exercises, each with feedback | 64 |
| Numbered supported-practice sequences | 22 |
| Modelling projects | 2 |
| Labelled mathematical figures | 10 |
| Editorial outcome domains linked to teaching | 36 |
| Glossary entries | 19 |
| Index marks | 24 |
| Native standalone HTML reader pages | 133 |
| Reviewed A4 PDF pages, including cover/front matter | 60 |

The course teaches modelling, networks and graphs, the physical world and a changing world. It includes derivations, numerical computation, worked applications, supported practice, independent questions and answers. The curriculum map uses brief editorial labels, source page links and native cross-references; it does not invent official learning-outcome codes. Read [AUTHORING.md](AUTHORING.md) for the teaching and accessibility policy.

## Verification

- PreTeXt 2.57.0 native web and print targets completed successfully.
- `pretext validate --engine salve` passed with no schema errors and no validation-plus messages.
- `python scripts/check_book.py` passed: all source IDs, cross-references, image descriptions, exercise feedback and map targets resolved. It checked 148 local HTML documents/fragments, with no broken local publication links.
- The final XeLaTeX pass has no undefined references and no overfull boxes.
- All PDF pages were rendered for visual inspection. Updated source-link displays and headings were checked in the final rendering. No extracted text lies outside a page.
- The reviewed PDF and the packaged download are byte-identical.
- The HTML package includes the cover, glossary, outcome map, index, book-home/PDF/resource navigation and reading-size/spacing controls. The collection link is `https://ronandownes.github.io/#books`.

## Deliverables

- Source: `source/main.ptx`, included modular files, `project.ptx`, `publication/publication.ptx`.
- Reviewed PDF: `downloads/well-connected-applied-maths.pdf` (2,610,289 bytes).
- PDF SHA-256: `c395e69d9c83edd13c964499432544b0746cdfab229023c8388d21fce3fad258`.
- Packaged site: `site/index.html`, `site/book/`, `site/downloads/` and `site/assets/`.
- Rebuild instructions: [README.md](README.md).

The generated site and intermediate output are reproducible and excluded from source control. The GitHub Actions workflow rebuilds HTML, packages it with the reviewed PDF, and deploys the site through GitHub Pages. Deployment and live browser verification are separate from this local build record.
