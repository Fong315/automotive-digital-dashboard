"""Inventory explicit Keil project inputs. Run from any working directory."""
import argparse
import json
from pathlib import Path
from xml.etree import ElementTree
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]


def inspect(project):
    tree = ElementTree.parse(project)
    device = tree.findtext(".//Device")
    missing = []
    for node in tree.iter("FilePath"):
        relative = node.text.replace("\\", "/")
        path = (project.parent / relative).resolve()
        path.relative_to(ROOT)
        if not path.is_file():
            missing.append(relative)
    return device, missing


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict", action="store_true", help="also fail on missing local dependencies")
    args = parser.parse_args()
    local = json.loads((ROOT / "tools/local_files.json").read_text(encoding="utf-8"))
    unexpected = set()
    totals = Counter()
    for project in sorted(ROOT.rglob("*.uvprojx")):
        device, missing = inspect(project)
        print(project.relative_to(ROOT), device, len(missing))
        for name in missing:
            print("  ", name)
            key = (project.parent / name).resolve().relative_to(ROOT).as_posix()
            if key not in local:
                unexpected.add(key)
        totals["partial" if missing else "resolved"] += 1
    print(dict(totals))
    if unexpected:
        print("Unexpected missing inputs:", *sorted(unexpected), sep="\n")
    if not totals or unexpected or (args.strict and totals["partial"]):
        raise SystemExit(1)
