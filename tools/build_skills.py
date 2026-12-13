"""Index local exercise descriptions without importing or executing exercises."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render(root):
    entries = []
    for path in sorted((root / "labs").glob("*/SKILL.md")):
        relative = path.relative_to(root).as_posix()
        if path.resolve() != path or not path.is_file():
            raise ValueError(f"Expected a regular local file: {relative}")
        text = path.read_text(encoding="utf-8")
        header = re.match(
            r"---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\ndescription: ([^\n]+)\n---\n",
            text,
        )
        if not header or header[1] != path.parent.name or not header[2].strip():
            raise ValueError(f"Check name and description: {relative}")
        if not text[header.end():].strip():
            raise ValueError(f"Add instructions below the header: {relative}")
        entries.append({"name": header[1], "description": header[2].strip(), "path": relative})
    if not entries:
        raise ValueError("No local skills found.")
    return (json.dumps(entries, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify without writing.")
    args = parser.parse_args()
    output = ROOT / "catalog/skills.json"
    try:
        data = render(ROOT)
        if output.resolve() != output:
            parser.error("Expected a local catalog/skills.json.")
        if args.check:
            if not output.is_file() or output.read_bytes() != data:
                parser.exit(1, "Regenerate catalog/skills.json.\n")
        else:
            output.write_bytes(data)
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
