"""Exact string replacements inside given notebook cells.
Usage: patch_cells.py notebook.ipynb patches.json   with patches.json = [[cell_id, old, new], ...]
Every `old` must occur exactly once in its cell, otherwise nothing is written."""
import json
import sys

nb_path, patch_path = sys.argv[1], sys.argv[2]
nb = json.load(open(nb_path, encoding="utf-8"))
cells = {c.get("id"): c for c in nb["cells"]}
for cid, old, new in json.load(open(patch_path, encoding="utf-8")):
    src = "".join(cells[cid]["source"])
    assert src.count(old) == 1, f"{cid}: expected exactly one match for {old!r}, found {src.count(old)}"
    cells[cid]["source"] = src.replace(old, new).splitlines(keepends=True)
json.dump(nb, open(nb_path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("patched")
