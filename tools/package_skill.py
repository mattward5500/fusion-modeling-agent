"""Build Claude's upload ZIP with a single skill folder at the archive root."""
import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "fusion-modeling-skill.zip")
    args = parser.parse_args()
    source = ROOT / "skills" / "fusion-modeling"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(args.output, "w", ZIP_DEFLATED) as package:
        for file in sorted(source.rglob("*")):
            if file.is_file() and file.suffix in {".md", ".json"}:
                package.write(file, file.relative_to(source.parent))
    print(args.output)


if __name__ == "__main__":
    main()
