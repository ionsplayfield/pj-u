"""Put a university.json into the page.

Usage: python3 tools/build.py <university.json> <out.html>
Uses only the Python standard library.
"""
import json, re, sys
from pathlib import Path

kit = Path(__file__).resolve().parent.parent
data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
page = (kit / "university.html").read_text(encoding="utf-8")
# Every "<" is escaped so no value can close the script tag early or open a comment.
blob = json.dumps(data, indent=2, ensure_ascii=False).replace("<", "\\u003c")
out, n = re.subn(
    r'(<script type="application/json" id="university-data">).*?(</script>)',
    lambda m: m.group(1) + "\n" + blob + "\n" + m.group(2),
    page, count=1, flags=re.S)
if n != 1:
    sys.exit("Couldn't find the data block in university.html")
Path(sys.argv[2]).write_text(out, encoding="utf-8")
print("Wrote", sys.argv[2])
