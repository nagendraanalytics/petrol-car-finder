"""Puts src/data.json and src/world.json into src/template.html and writes index.html."""
import json
from pathlib import Path

root = Path(__file__).parent
data = json.loads((root / "src/data.json").read_text(encoding="utf-8"))
data["world"] = json.loads((root / "src/world.json").read_text(encoding="utf-8"))
text = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
page = (root / "src/template.html").read_text(encoding="utf-8").replace("__DATA__", text)
(root / "index.html").write_text(page, encoding="utf-8")
print("Wrote index.html")
