from pathlib import Path
import json
root=Path(__file__).parent
p=root/("results.json" if (root/"results.json").exists() else "research-results.json")
data=json.loads(p.read_text())
assert len(data)==len({d["id"] for d in data})
for d in data:
    assert d["statement"] and d["source"] and d["coverage"]
    f=root/d["proof"]
    assert f.is_file() and "原有证明" in f.read_text()
assert not list(root.rglob("*.pdf"))
print(f"{len(data)} entries: unique IDs, statement, proof link and no PDF checks passed.")
print("This is a registry integrity check, not a mathematical proof verifier.")
