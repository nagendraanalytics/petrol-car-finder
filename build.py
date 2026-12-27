"""Puts src/data.json into src/template.html and writes index.html."""
from pathlib import Path

root = Path(__file__).parent
data = (root / "src/data.json").read_text(encoding="utf-8").replace("<", "\\u003c")
page = (root / "src/template.html").read_text(encoding="utf-8").replace("__DATA__", data)
(root / "index.html").write_text(page, encoding="utf-8")
print("Wrote index.html")
