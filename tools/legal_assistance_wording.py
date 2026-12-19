"""Say "legal assistance" instead of "legal help" across the repository.

IMR's own wording is "legal assistance" (18 Dec 2026). Run this after
resolving a merge conflict in a file that still has the old words, or after
adding new pages:

    python3 tools/legal_assistance_wording.py          # change files
    python3 tools/legal_assistance_wording.py --check  # list files only

Page addresses such as /legal-help/ are not touched (they use a hyphen),
nor is "legal helper". CHANGELOG.md keeps its history.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "node_modules"}
SKIP_FILES = {os.path.join(ROOT, "CHANGELOG.md"), os.path.abspath(__file__)}
TEXT_EXT = {".html", ".js", ".json", ".py", ".md", ".txt", ".csv", ".xml",
            ".webmanifest", ".css", ".toml", ".yml", ".yaml"}
PAT = re.compile(r"\b([Ll]egal|LEGAL)( |&nbsp;)(help|Help|HELP)(?![A-Za-z])")
NEW = {"help": "assistance", "Help": "Assistance", "HELP": "ASSISTANCE"}


def fix(text):
    return PAT.sub(lambda m: m.group(1) + m.group(2) + NEW[m.group(3)], text)


def main():
    check = "--check" in sys.argv
    changed = []
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            p = os.path.join(d, f)
            if p in SKIP_FILES or os.path.splitext(f)[1].lower() not in TEXT_EXT:
                continue
            try:
                with open(p, encoding="utf-8", newline="") as fh:
                    text = fh.read()
            except (UnicodeDecodeError, OSError):
                continue
            new = fix(text)
            if new != text:
                changed.append(os.path.relpath(p, ROOT))
                if not check:
                    with open(p, "w", encoding="utf-8", newline="") as fh:
                        fh.write(new)
    print(("Still says legal help: " if check else "Changed: ") + str(len(changed)) + " files")
    for c in changed[:20]:
        print("  " + c)
    return 1 if (check and changed) else 0


if __name__ == "__main__":
    sys.exit(main())
