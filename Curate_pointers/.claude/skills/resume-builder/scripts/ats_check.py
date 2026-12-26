"""ATS keyword coverage: how many JD keywords appear in the built PDF.

usage: python3 ats_check.py resume.pdf keywords.txt
keywords.txt: one JD keyword per line, in the JD's own wording. Alternatives that
count as the same keyword go on one line separated by ' | ' (e.g. 'A/B testing | experimentation').
Lines starting with # are ignored. Matching is case-insensitive. Target: >= 90%.
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from latex_common import pdf_text

pdf, kw = Path(sys.argv[1]), Path(sys.argv[2])
_, text = pdf_text(pdf)
flat = re.sub(r"-\s*\n\s*", "", text)          # undo hyphenation across lines
flat = re.sub(r"\s+", " ", flat).lower()
hit, miss = [], []
for line in kw.read_text().splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    alts = [x.strip().lower() for x in line.split(" | ")]
    def found(a):
        a = re.sub(r"\s+", " ", a)
        return re.search(r"(?<![a-z0-9])" + re.escape(a) + r"(?:s|es)?(?![a-z0-9])", flat) is not None
    (hit if any(found(a) for a in alts) else miss).append(line)
total = len(hit) + len(miss)
pct = round(100 * len(hit) / total) if total else 0
print(f"ATS keyword coverage: {len(hit)}/{total} = {pct}%  (target 90%)")
if miss:
    print("MISSING:\n- " + "\n- ".join(miss))
