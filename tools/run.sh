#!/bin/sh
# Apply cell edits to the notebook, execute it top to bottom, print chosen cell outputs, render figure previews.
# Usage (from the project root, Git Bash):  sh tools/run.sh <cells.py> [cell_id ...]
#   <cells.py> uses blocks '#%% <cell_id>' (replace a cell) or '#%% <new_id> after=<cell_id> [md]' (insert a cell).
#   Pass "-" instead of a cells file to only re-run the notebook.
cd "$(dirname "$0")/.." || exit 1
src="$1"; shift
if [ "$src" != "-" ]; then
  python -m uv run python tools/setcells.py notebook-student.ipynb "$src" || exit 1
fi
rm -rf figures
python -m uv run --with nbconvert --with nbclient jupyter nbconvert --to notebook --execute --allow-errors \
  --inplace notebook-student.ipynb 2>&1 | grep -v WARNING | tail -1
[ $# -gt 0 ] && python -m uv run python tools/show.py notebook-student.ipynb "$@"
python -m uv run --with pymupdf python tools/render_png.py
