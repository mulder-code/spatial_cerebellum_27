# Notes for Claude

This repository is one scientific manuscript in LaTeX (biomedical research,
Karolinska Institutet). Co-authors edit it through GitHub, Overleaf or locally.

## Layout
- `main.tex` is the root file. It only switches modes and `\input`s the parts.
- `setup/preamble.tex` packages and layout; `setup/macros.tex` shortcuts and
  co-author comment commands; `setup/metadata.tex` title, authors, affiliations.
- `sections/` one file per section; `tables/` one file per table;
  `figures/` image files; `references/references.bib` the bibliography.
- `supplementary.tex` separate supplementary PDF (S-numbered figures/tables).
- `response/response.tex` point-by-point reply to reviewers.

## Build
- `latexmk` builds `main.pdf` (pdfLaTeX + biber). `latexmk -c` cleans.
- `scripts/track-changes.sh <tag>` builds `diff.pdf` against an earlier tag.
- GitHub Actions builds PDFs on every push; tags get a Release with the PDFs.

## How to edit
- Prefer one sentence per line in `sections/*.tex`, so diffs and reviews are
  readable. Do not re-wrap paragraphs you are not changing.
- Cite with `\cite{key}` using keys that exist in `references.bib`. Never
  invent a reference: if a source is needed and not in the .bib, write
  `\citeneeded` and say so.
- Do not rename existing citation keys or `\label`s.
- Use `\cref{}` for cross-references, `siunitx` (`\qty`, `\num`) for numbers
  with units, `\pval{}` / `\plt{}` for P values, `\gene{}` for gene names.
- Leave co-author comments (`\ab{...}`, `\todo{...}`) in place unless asked to
  resolve them.
- Run `latexmk` after changes and fix any errors or undefined references.
- Spelling: follow the journal's requirement (default British English).
