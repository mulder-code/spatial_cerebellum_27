# Spatial transcriptomics of the human cerebellum (manuscript)

Target journal: **Cell** or **Neuron** (Cell Press research article). Made
from the lab's manuscript template; the Cell Press set-up is described
below, the general instructions follow.

## Cell Press set-up

| Item | Where | Limit |
|---|---|---|
| Summary | `sections/00-summary.tex` | one paragraph, 150 words |
| Highlights, eTOC blurb, graphical abstract | `sections/00-submission-items.tex` | 3-4 x 85 characters; 50 words; 1200 x 1200 px |
| Introduction, Results, Discussion (+ Limitations of the study) | `sections/01-03` | about 7,000 words in total for an Article (check the journal) |
| Resource availability | `sections/04-resource-availability.tex` | lead contact, materials, data and code |
| Acknowledgments ... Declaration of generative AI | `sections/05-declarations.tex` | |
| Supplemental information titles | `sections/06-supplemental-information.tex` | full legends in `supplementary.tex` |
| Main figures and legends | `sections/07-figures.tex` | after the references, one per page |
| STAR Methods, Key resources table | `sections/08-star-methods.tex`, `tables/key-resources.tex` | no limit |

- `python3 scripts/check-cellpress.py` counts the Summary, Highlights and
  eTOC words and characters; the GitHub build runs it too and warns.
- Citations print as superscript numbers in order of appearance and the
  reference list follows the Cell Press format.
- Grey text in brackets is outline still to be written (`\placeholder{}`).
- Before submitting, check the current *Information for authors* of the
  chosen journal (cell.com/cell/authors or cell.com/neuron/authors).

# Using the template

Template for writing a research paper in LaTeX on GitHub, with an automatic
PDF build, a supplement, a response-to-reviewers letter and tracked-changes
PDFs for revisions. Each paper gets its own private repository made from this
template.

## Start a new paper

1. On GitHub, open this template and click **Use this template → Create a new
   repository**. Choose the team organisation as owner, name it after the
   paper (for example `2027-cohort-biomarkers`) and keep it **Private**.
2. Edit `setup/metadata.tex` (title, authors, affiliations) and start writing
   in `sections/`.
3. Invite co-authors: **Settings → Collaborators and teams → Add people**.
   Give them *Write* access. Each paper is a separate repository, so people
   only see the papers they are invited to.

## What is where

| Path | Contents |
|---|---|
| `main.tex` | Root file. Switches for submission mode and comments. |
| `setup/preamble.tex` | Packages, layout, citation style |
| `setup/macros.tex` | Shortcuts and one comment command per co-author |
| `setup/metadata.tex` | Title, authors, affiliations |
| `sections/` | Abstract, Introduction, Methods, Results, Discussion, Declarations |
| `tables/` | One file per table |
| `figures/` | Figure files (PDF for plots, PNG/JPG at 300 dpi or more for images) |
| `references/references.bib` | Bibliography (export from Zotero/EndNote/Mendeley) |
| `supplementary.tex` | Supplementary information, figures and tables numbered S1, S2, … |
| `response/response.tex` | Point-by-point response to reviewers |
| `scripts/track-changes.sh` | Tracked-changes PDF on your own computer |
| `CLAUDE.md` | House rules for Claude when it edits this paper |

## Getting the PDF

Every push builds `main.pdf`, `supplementary.pdf` and `response.pdf` on GitHub.
Open the **Actions** tab, click the latest *Build PDF* run and download
**manuscript-pdf** under *Artifacts*. A red cross on the run means LaTeX
failed; open the run to see the error.

To build on your own computer, install TeX Live (or MiKTeX/MacTeX) and run
`latexmk` in the repository folder. `latexmk -c` removes the build files.

## Switches in `main.tex`

- `\submissiontrue` gives double spacing and line numbers for submission;
  `\submissionfalse` gives a compact draft.
- `\commentstrue` shows co-author comments; `\commentsfalse` hides them all.

## Writing together

- **Comments:** each co-author gets a command in `setup/macros.tex`, e.g.
  `\ab{Should we add the 2019 cohort here?}` shows a coloured box with
  their initials. Add one line per co-author.
- **One sentence per line** in the `.tex` files makes changes much easier to
  review, because Git compares line by line.
- **Branches and pull requests** (optional): for a larger rewrite, work on a
  branch and open a pull request so co-authors can comment on the changes.
  For small edits, committing straight to `main` is fine.
- **Overleaf:** a co-author who prefers Overleaf can link it to this
  repository (Overleaf Menu → *GitHub* → *Import from GitHub*, or *Sync* for
  an existing project). This needs an Overleaf plan with GitHub sync, and they
  must click *Pull/Push* in Overleaf to sync. Set the compiler to pdfLaTeX.
- **Claude:** connect the repository to Claude and ask it to draft, edit,
  check references or format tables. It follows the rules in `CLAUDE.md`.

## Citations

References live in `references/references.bib`. Cite with `\cite{key}`.
The default style is numbered in order of appearance ([1], [2–4]), which
most biomedical journals use. To change it, edit the `biblatex` options in
`setup/preamble.tex`:

- strict Vancouver: `style=vancouver`
- author–year (Harvard): `style=authoryear, sorting=nyt`

With **Zotero**, the *Better BibTeX* add-on can keep the `.bib` file up to
date automatically and gives stable citation keys.

Some journal submission systems compile with BibTeX rather than biber. If
yours does, upload the compiled PDF, or switch to the journal's own LaTeX
class and `.bst` file (see below).

## Submitting and revising

1. When you submit, tag the version: **Releases → Draft a new release**, tag
   `submitted-v1`, or on the command line `git tag submitted-v1 && git push --tags`.
   The PDFs are attached to that release automatically, so you always have
   the exact submitted version.
2. For a revision, write the reply in `response/response.tex`.
3. Make a tracked-changes PDF: **Actions → Track changes PDF → Run workflow**,
   type `submitted-v1`, and download `diff.pdf` from the run. Locally:
   `scripts/track-changes.sh submitted-v1` (needs `latexdiff`).
4. Tag the revision as `revision-v1`, and so on.

## Using a journal's own LaTeX template

If the journal provides a class (Elsevier `elsarticle`, Springer Nature
`sn-jnl`, PLOS, etc.), replace `\documentclass` in `main.tex` with theirs,
put the class files in the repository root, and move authors and abstract
into the form the class expects. The `sections/`, `figures/`, `tables/` and
bibliography stay the same.
