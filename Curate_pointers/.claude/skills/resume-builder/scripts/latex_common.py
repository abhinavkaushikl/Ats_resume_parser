"""Shared helpers: LaTeX escaping, compile with tectonic, read PDF text."""
import subprocess, sys
from pathlib import Path

TECTONIC = "/Users/abhinav/.local/bin/tectonic"
OUT_DIR = Path("/Users/abhinav/Ats_resume_parser/Curate_pointers")
VENV_PY = "/Users/abhinav/Ats_resume_parser/.venv/bin/python"

def esc(s: str) -> str:
    """Plain text -> LaTeX. Specs are written in plain text, never LaTeX."""
    if "\\" in s:
        raise ValueError(f"Backslash in spec text (write plain text, not LaTeX): {s[:60]}")
    for a, b in [("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_"),
                 ("|", r"\textbar{}"), ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}")]:
        s = s.replace(a, b)
    return s

def compile_tex(tex_path: Path, keep_log: bool = False) -> Path:
    cmd = [TECTONIC, "-o", str(OUT_DIR), str(tex_path)] + (["--keep-logs"] if keep_log else [])
    r = subprocess.run(cmd, capture_output=True, text=True)
    log = r.stdout + r.stderr
    if r.returncode != 0:
        sys.exit("tectonic failed:\n" + log[-3000:])
    for line in log.splitlines():
        if "Overfull" in line:
            print("WARN", line)
    return OUT_DIR / (tex_path.stem + ".pdf")

def pdf_text(pdf: Path):
    out = subprocess.run([VENV_PY, "-c",
        "import sys;from pypdf import PdfReader;r=PdfReader(sys.argv[1]);"
        "print(len(r.pages));print('\\n'.join(p.extract_text() for p in r.pages))", str(pdf)],
        capture_output=True, text=True, check=True).stdout
    n, _, text = out.partition("\n")
    return int(n), text
