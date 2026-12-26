"""Build Abhinav's cover letter PDF from a plain-text JSON spec, then check the house rules.

usage: python3 build_cover_letter.py spec.json
"""
import json, sys, re
from pathlib import Path
sys.path.insert(0, "/Users/abhinav/Ats_resume_parser/Curate_pointers/.claude/skills/resume-builder/scripts")
from latex_common import esc, compile_tex, pdf_text

VISA = ("I would welcome visa sponsorship, and if that is not possible I am happy to cover it myself "
        "once I have the opportunity.")
BANNED = ["i am excited to apply", "i am writing to express", "passionate", "thrilled",
          "i believe i would be a great fit", "leverage", "cutting-edge", "dynamic", "fast-paced",
          "furthermore", "moreover", "in conclusion", "perfect fit", "keen interest", "spearheaded",
          "synergy", "self-starter", "results-driven"]

TEMPLATE = r"""\documentclass[11pt,a4paper]{article}
\usepackage{fontspec}
\defaultfontfeatures{Ligatures={NoCommon}}
\setmainfont{lmroman10-regular}[Extension=.otf, BoldFont=lmroman10-bold,
  ItalicFont=lmroman10-italic, BoldItalicFont=lmroman10-bolditalic, Kerning=Off]
\usepackage[margin=0.9in]{geometry}
\usepackage[hidelinks]{hyperref}
\hypersetup{pdftitle={Abhinav Kaushik - Cover Letter}, pdfauthor={Abhinav Kaushik}}
\pagestyle{empty}
\setlength{\parindent}{0pt}
\setlength{\parskip}{10pt}
\raggedright
\begin{document}

{\Large\bfseries Abhinav Kaushik}\\
HEADLINE\\
New Delhi, India \textbar{} +91 8700571859 \textbar{} \href{mailto:aabhinav.kaushik@gmail.com}{aabhinav.kaushik@gmail.com} \textbar{} \href{https://www.linkedin.com/in/abhinav-kaushik10/}{LinkedIn} \textbar{} \href{https://github.com/abhinavkaushikl}{GitHub}

DATE

Hiring Team\\
RECIPIENT

\textbf{Re: RELINE}

Dear Hiring Team,

BODY

Sincerely,\\[4pt]
Abhinav Kaushik

\end{document}
"""

def main():
    spec = json.load(open(sys.argv[1]))
    paras = spec["paragraphs"]
    problems = []
    if len(paras) != 4: problems.append(f"{len(paras)} paragraphs, need exactly 4")
    p2 = paras[1] if len(paras) > 1 else ""
    for w in ["fiancée", "Berlin", spec["city"]]:
        if w not in p2: problems.append(f"paragraph 2 must contain '{w}'")
    if VISA not in " ".join(paras): problems.append("visa sentence missing or altered")
    if "ThinkTree.AI" not in paras[-1]: problems.append("last paragraph must tell the ThinkTree.AI story")
    allt = " ".join(paras).lower()
    problems += [f"banned phrase: {b}" for b in BANNED if b in allt]
    if "—" in allt or " - " in " ".join(paras): problems.append("em dash or spaced dash used")
    body = "\n\n".join(esc(p) for p in paras)
    t = (TEMPLATE.replace("HEADLINE", esc(spec["headline"])).replace("DATE", esc(spec["date"]))
         .replace("RECIPIENT", esc(spec["recipient"])).replace("RELINE", esc(spec["re_line"]))
         .replace("BODY", body))
    t = t.replace("New Delhi, India", esc(spec.get("location", "New Delhi, India")), 1)
    src = Path(spec["source_dir"]); src.mkdir(parents=True, exist_ok=True)
    tex = src / f"{spec['out_name']}.tex"
    tex.write_text(t)
    pdf = compile_tex(tex)
    pages, _ = pdf_text(pdf)
    if pages != 1: problems.append(f"{pages} pages, must be 1")
    print(f"PDF: {pdf}\npages: {pages}")
    print("CHECKS: OK" if not problems else "PROBLEMS:\n- " + "\n- ".join(problems))

if __name__ == "__main__":
    main()
