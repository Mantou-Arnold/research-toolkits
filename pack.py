"""Check or package the six research toolkits. Requires Python 3.9+."""
import argparse
import ast
import json
import re
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
TOOLS = ROOT / "toolkits"
NAMES = ("learning", "scientific", "electronics", "project", "writing", "creative")


def check(name):
    slug = name + "-toolkit"
    folder = TOOLS / slug
    manifest = json.loads((folder / "plugin.json").read_text(encoding="utf-8"))
    entry = folder / "skills" / slug / "SKILL.md"
    body = entry.read_text(encoding="utf-8")
    if manifest["name"] != slug or f"name: {slug}\n" not in body:
        raise ValueError(f"Name mismatch in {slug}")
    for rel in re.findall(r"\]\((references/[^)]+)\)", body):
        if not (entry.parent / rel).is_file():
            raise FileNotFoundError(rel)
    files = []
    for p in sorted(folder.rglob("*")):
        if p.is_symlink():
            raise ValueError(f"Unexpected symlink: {p}")
        if not p.is_file() or "__pycache__" in p.parts:
            continue
        if p.suffix not in {".md", ".py", ".json", ".ipynb", ".yaml", ".txt",
                            ".sty", ".svg", ".sh"} and p.name != "LICENSE":
            raise ValueError(f"Unexpected file: {p}")
        text = p.read_text(encoding="utf-8-sig")
        if p.suffix in {".json", ".ipynb"}:
            json.loads(text)
        if p.suffix == ".py":
            ast.parse(text, filename=str(p))
        if p.suffix == ".md" and "components" not in p.parts and "ppt-master" not in p.parts:
            for link in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", text):
                if ":" in link:
                    continue
                target = (p.parent / link).resolve()
                if folder.resolve() not in target.parents or not target.is_file():
                    raise ValueError(f"Invalid local link in {p}: {link}")
        files.append(p)
    print(f"{slug}: {len(files)} files checked")
    return folder, files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("toolkit", nargs="?", choices=(*NAMES, "all"), default="all")
    parser.add_argument("--check", action="store_true", help="Verify without creating archives")
    args = parser.parse_args()
    for name in NAMES if args.toolkit == "all" else (args.toolkit,):
        folder, files = check(name)
        if args.check:
            continue
        dest = ROOT / "dist" / (folder.name + ".zip")
        dest.parent.mkdir(exist_ok=True)
        with ZipFile(dest, "w", ZIP_DEFLATED) as z:
            for p in files:
                z.write(p, p.relative_to(folder))
            for doc in ("LICENSE", "THIRD_PARTY.md"):
                z.write(ROOT / doc, doc)
        with ZipFile(dest) as z:
            if z.testzip() or "plugin.json" not in z.namelist():
                raise ValueError(f"Invalid archive: {dest}")
        print(dest)


if __name__ == "__main__":
    main()
