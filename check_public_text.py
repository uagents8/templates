"""Fails when a template's text refers to something its reader can't open.

These folders are the starting point of other people's agents, so a comment must make sense to
someone who has only this repository: no links to an issue tracker they can't see, no paths to
files that aren't here, no work-log notes. Say what the code does and why, not how we found out.

Run: python check_public_text.py   (CI runs it on every pull request)
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEXT = {".py", ".md", ".yml", ".yaml", ".toml", ".json", ".in", ".txt", ".example"}

RULES = [
    (re.compile(r"(?<![\w&/#])#\d{3,}\b"), "an issue number the reader can't open"),
    (re.compile(r"\b(?:TODO|FIXME|XXX|HACK)\b"), "a note to ourselves"),
    (re.compile(r"\bconfirmed (?:live|on)\b|\bowner decision\b", re.I), "a work-log note: state the fact itself"),
    (re.compile(r"\b(?:the|our|main|private) (?:main )?(?:monorepo|backend)\b", re.I), "a part of the platform the reader can't see"),
    (re.compile(r"https?://[\w.-]+\.(?:local|svc)\b"), "an internal address: use http://mind.example.internal:8080"),
]
# A source path in a comment or text must exist here, from the root or from the template's folder.
SOURCE_PATH = re.compile(r"(?<![\w/.-])((?:[\w-]+/)+[\w-]+\.(?:py|ya?ml))\b")


def problems(path: Path, text: str) -> list[str]:
    """What is wrong in `text`, the content of the file `path` (relative to ROOT)."""
    found = []
    template = ROOT / path.parts[0] if len(path.parts) > 1 else ROOT
    for number, line in enumerate(text.splitlines(), 1):
        for pattern, why in RULES:
            for match in pattern.finditer(line):
                found.append(f"{path}:{number}: {match.group(0)!r} is {why}")
        for match in SOURCE_PATH.finditer(line):
            name = match.group(1)
            if not any((base / name).exists() for base in (ROOT, template, (ROOT / path).parent)):
                found.append(f"{path}:{number}: {name!r} is a file that isn't in this repository")
    return found


def main() -> int:
    names = subprocess.run(["git", "ls-files"], cwd=ROOT, check=True, capture_output=True, text=True).stdout.split("\n")
    files = [Path(name) for name in names if Path(name).suffix in TEXT and name != Path(__file__).name]
    found = [problem for path in files for problem in problems(path, (ROOT / path).read_text(encoding="utf-8"))]
    print("\n".join(found) or f"{len(files)} files checked, nothing internal found.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
