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
- Spelling: follow the journal's requirement. This paper: American English (Cell Press).

## This paper: Cell or Neuron (Cell Press research article)
- Topic: high-resolution spatial transcriptomics (Stereo-seq) of human
  cerebellum; molecular programs extracted from the spatial data identify
  cell types and subcellular compartments (nucleus, axons, dendrites) and
  their signatures; likely a species comparison.
- Structure (do not reorder): Summary (one paragraph, <=150 words),
  Highlights (3-4, <=85 characters each), eTOC blurb (<=50 words),
  graphical abstract; Introduction, Results (descriptive subheadings),
  Discussion with "Limitations of the study"; Resource availability (lead
  contact, materials, data and code); Acknowledgments, Author contributions,
  Declaration of interests, Declaration of generative AI; Supplemental
  information titles; References; Figures; STAR Methods (Key resources table,
  Experimental model and study participant details, Method details,
  Quantification and statistical analysis). Headings are unnumbered.
- Run `python3 scripts/check-cellpress.py` after editing the Summary,
  Highlights or eTOC blurb.
- Citations: Cell Press numbered style. Write `\cite{key}` before the full
  stop; it prints a superscript number after the punctuation.
- Figures in text: "(Figure 1A)", "(Figures 1B and S1C)" via
  `\figref{fig:x}{A}` or `\cref{fig:x}A`. Legends: bold one-sentence title,
  panels as `\panel{A}`, define n, error bars and tests, end with "See also
  Figure S1." Supplemental legends: "Figure S1. Title, related to Figure 1."
- `\placeholder{...}` marks outline text still to be written. Never fill it
  with invented results, numbers or references; ask the authors.
