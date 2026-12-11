#!/usr/bin/env bash
# Make a tracked-changes PDF on your own computer (needs latexdiff and latexmk).
# Usage:  scripts/track-changes.sh submitted-v1
set -euo pipefail
ref="${1:?Give a tag, branch or commit to compare with, e.g. submitted-v1}"
root="$(git rev-parse --show-toplevel)"
cd "$root"
tmp="$(mktemp -d)"
trap 'git worktree remove --force "$tmp/old" >/dev/null 2>&1 || true; rm -rf "$tmp"' EXIT
git worktree add --detach "$tmp/old" "$ref" >/dev/null
latexdiff --flatten --math-markup=whole "$tmp/old/main.tex" main.tex > diff.tex
latexmk diff.tex
echo "Wrote diff.pdf (changes since $ref)"
