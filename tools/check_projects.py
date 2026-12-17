"""Inventory explicit Keil project inputs. Run from any working directory."""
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
    totals = Counter()
    for project in sorted(ROOT.rglob("*.uvprojx")):
        device, missing = inspect(project)
        print(project.relative_to(ROOT), device, len(missing))
        for name in missing:
            print("  ", name)
        totals["partial" if missing else "resolved"] += 1
    print(dict(totals))
