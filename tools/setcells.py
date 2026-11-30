"""Usage: setcells.py notebook.ipynb cells.py
Blocks:  '#%% <id>'                      -> replace source of existing cell
         '#%% <newid> after=<id> [md]'   -> insert new cell (code, or markdown with 'md') after cell <id>
"""
import json, sys, re
nb_path, src_path = sys.argv[1], sys.argv[2]
nb = json.load(open(nb_path, encoding="utf-8"))
blocks = re.split(r"^#%% (.+)\n", open(src_path, encoding="utf-8").read(), flags=re.M)[1:]
for head, body in zip(blocks[::2], blocks[1::2]):
    parts = head.split(); cid = parts[0]
    src = body.rstrip("\n").splitlines(keepends=True)
    ids = [c.get("id") for c in nb["cells"]]
    if len(parts) > 1 and parts[1].startswith("after="):
        md = "md" in parts[2:]
        cell = {"cell_type": "markdown", "id": cid, "metadata": {}, "source": src} if md else \
               {"cell_type": "code", "id": cid, "metadata": {}, "source": src, "outputs": [], "execution_count": None}
        if cid in ids:  # re-run safe: replace instead of duplicating
            nb["cells"][ids.index(cid)] = cell
        else:
            nb["cells"].insert(ids.index(parts[1][6:]) + 1, cell)
    else:
        c = nb["cells"][ids.index(cid)]
        c["source"] = src
        if c["cell_type"] == "code":
            c["outputs"], c["execution_count"] = [], None
json.dump(nb, open(nb_path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("updated")
