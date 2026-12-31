"""Count solved problems by difficulty and write them into README.md.

LeetHub puts each problem in a folder like `2053-kth-distinct-string-in-an-array/`
whose README.md starts with `<h3>Easy</h3>` (or Medium / Hard). This script counts
those folders and rewrites the block between the STATS markers in the root README.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
START, END = "<!---Stats Start-->", "<!---Stats End-->"
COLORS = {"Easy": "5CB85C", "Medium": "F0AD4E", "Hard": "D9534F"}

counts = {level: 0 for level in COLORS}
for folder in ROOT.iterdir():
    if not (folder.is_dir() and re.match(r"\d{4}-", folder.name)):
        continue
    problem_readme = folder / "README.md"
    if not problem_readme.exists():
        continue
    match = re.search(r"<h3>(Easy|Medium|Hard)</h3>", problem_readme.read_text(encoding="utf-8"))
    if match:
        counts[match.group(1)] += 1

badges = " ".join(
    f'<img src="https://img.shields.io/badge/{level}-{n}-{COLORS[level]}?style=for-the-badge" alt="{level}: {n}">'
    for level, n in counts.items()
)
block = (
    f"{START}\n"
    f'<p align="center"><b>Problems Solved: {sum(counts.values())}</b></p>\n'
    f'<p align="center">{badges}</p>\n'
    f"{END}"
)

text = README.read_text(encoding="utf-8")
if START not in text:
    raise SystemExit(f"{START} marker not found in README.md")
new = re.sub(re.escape(START) + r".*?" + re.escape(END), block, text, flags=re.S)
if new != text:
    README.write_text(new, encoding="utf-8")
print(counts)
