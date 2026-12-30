"""Check checked-in chart inputs against the report, or refresh the embedded JSON."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sync", action="store_true", help="update only the reportData script")
    args = parser.parse_args()
    aa = load("aa_verified.json")
    records = {key: aa[key] for key in ("cost", "science", "hle")}
    records["progress"] = load("progress_verified.json")
    records["finance"] = load("finance_verified.json")
    html = ROOT / "index.html"
    page = html.read_text(encoding="utf-8")
    tag = '<script type="application/json" id="reportData">'
    if page.count(tag) != 1:
        raise SystemExit("Expected one reportData script")
    start = page.index(tag) + len(tag)
    end = page.index("</script>", start)
    if args.sync:
        raw = json.dumps(records, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
        page = page[:start] + raw.replace("<", r"\u003c") + page[end:]
        end = page.index("</script>", start)
    if json.loads(page[start:end]) != records:
        raise SystemExit("Stale chart inputs. Run with --sync, then review the diff.")
    for path in [html, *(ROOT / "data").glob("*.json")]:
        text = page if path == html else path.read_text(encoding="utf-8")
        if re.search(r"turn\d+[a-z]+\d+", text):
            raise SystemExit("Found an internal citation identifier")
        if path.suffix == ".json":
            json.loads(text)
    if args.sync:
        html.write_text(page, encoding="utf-8")
    print("All five chart datasets match the embedded report.")


if __name__ == "__main__":
    main()
