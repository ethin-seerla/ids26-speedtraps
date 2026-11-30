"""Usage: show.py notebook.ipynb id1 id2 ... -- print text outputs/errors of the given cells."""
import json, sys
nb = json.load(open(sys.argv[1], encoding="utf-8"))
want = set(sys.argv[2:])
for c in nb["cells"]:
    if c.get("id") in want:
        print(f"--- {c['id']}")
        for o in c.get("outputs", []):
            if o.get("output_type") == "error":
                print("ERROR", o["ename"], o["evalue"])
            elif o.get("output_type") == "stream":
                print("".join(o["text"]))
            elif "text/plain" in o.get("data", {}):
                t = "".join(o["data"]["text/plain"])
                if not t.startswith("<Figure"):
                    print(t)
