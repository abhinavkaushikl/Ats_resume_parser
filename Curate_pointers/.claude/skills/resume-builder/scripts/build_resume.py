"""Build Abhinav's resume PDF from a plain-text JSON spec.

usage: python3 build_resume.py spec.json [--company "Name"]
Writes <source_dir>/<out_name>.tex and Curate_pointers/<out_name>.pdf, then checks:
2 pages max, no em dash, no target company name, German only when spec says so.
"""
import json, sys, argparse, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from latex_common import esc, compile_tex, pdf_text

PREAMBLE = r"""\documentclass[10pt,a4paper]{article}
\usepackage{fontspec}
\setmainfont{lmroman10-regular}[Extension=.otf, BoldFont=lmroman10-bold,
  ItalicFont=lmroman10-italic, BoldItalicFont=lmroman10-bolditalic, Kerning=Off, Ligatures=CommonOff]
\usepackage[margin=0.5in,top=0.45in,bottom=0.45in]{geometry}
\usepackage{enumitem}
\usepackage{titlesec}
\usepackage{xcolor}
\definecolor{link}{HTML}{0B4F8A}
\definecolor{certbg}{HTML}{DCEBF7}
\usepackage[colorlinks=true,urlcolor=link]{hyperref}
\hyphenation{LangGraph LangSmith LightGBM XGBoost BigQuery scikit-learn ClickHouse}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}
\emergencystretch=2em
\titleformat{\section}{\large\bfseries\uppercase}{}{0pt}{}[\vspace{1pt}\hrule]
\titlespacing*{\section}{0pt}{SECSPACE}{2pt}
\setlist[itemize]{leftmargin=1.2em, itemsep=0pt, topsep=1pt, parsep=0pt, label=\textbullet}
\pagestyle{empty}
\begin{document}
\begin{center}
  {\Large\bfseries ABHINAV KAUSHIK}\\[1pt]
  {\large HEADLINE}\\[2pt]
  New Delhi, India \textbar{} +91 8700571859 \textbar{} aabhinav.kaushik@gmail.com \textbar{}
  \href{https://www.linkedin.com/in/abhinav-kaushik10/}{LinkedIn} \textbar{}
  \href{https://github.com/abhinavkaushikl}{GitHub} \textbar{}
  \href{https://abhinavkaushikl.github.io/personal-profile}{Portfolio}\\
\end{center}
"""

EDUCATION = r"""\section{Education}
\textbf{Master of Science, Machine Learning and AI \textbar{} Liverpool John Moores University} \hfill Jan 2021 -- Jan 2023\par
\textbf{Bachelor of Technology, Information Technology \textbar{} Jamia Hamdard} \hfill Aug 2013 -- Aug 2017\par
"""

# Added to every resume automatically (Abhinav, 2026-12-25)
CERTS = ["Claude Certified Architect - Foundations (CCA-F)", "Claude Certified Developer - Foundations (CCDV-F)"]
CERTIFICATIONS = ("\\section{Certifications (Anthropic)}\n{\\setlength{\\fboxsep}{3pt}\\colorbox{certbg}{"
                  "\\parbox{\\dimexpr\\linewidth-2\\fboxsep}{\\centering\\small\\color{link}\\bfseries "
                  + " \\textbar{} ".join(CERTS) + "}}}\\par\n")

BULLETS = []   # every bullet text, in order; the index is written to the log with its line count

def items(bullets):
    out = "\\begin{itemize}\n"
    for b in bullets:
        BULLETS.append(b)
        t = esc(b)
        # typeset the bullet once in an invisible box at the bullet's width and log its line count
        out += (f"  \\item \\setbox0=\\vbox{{\\everypar{{}}\\hsize=\\linewidth\\noindent {t}\\par"
                f"\\xdef\\bulletlines{{\\the\\prevgraf}}}}"
                f"\\typeout{{BULLETLINES={len(BULLETS)-1}:\\bulletlines}}{t}\n")
    return out + "\\end{itemize}\n"

MAX_LINES = 2

def long_bullets(log_path):
    """Bullets that print on more than MAX_LINES lines, read from LaTeX's own line count."""
    if not log_path.exists():
        return []
    found = re.findall(r"BULLETLINES=(\d+):(\d+)", log_path.read_text(errors="ignore"))
    return [(int(n), BULLETS[int(i)]) for i, n in found if int(n) > MAX_LINES]

def render(spec, secspace):
    t = PREAMBLE.replace("SECSPACE", secspace).replace("HEADLINE", esc(spec["headline"]))
    t = t.replace("New Delhi, India", esc(spec.get("location", "New Delhi, India")), 1)
    t += "\\section{Summary}\n" + esc(spec["summary"]) + "\n\n\\section{Professional Experience}\n"
    for r in spec["experience"]:
        t += (f"\\textbf{{{esc(r['title'])}}} \\textbar{{}} {esc(r['company'])} \\hfill "
              f"{esc(r['location'])} \\textbar{{}} {esc(r['dates']).replace('-', '--')}\\par\n")
        t += items(r["bullets"]) + "\\vspace{3pt}\n\n"
    t += "\\section{Projects}\n"
    for p in spec["projects"]:
        if p.get("link"):
            u = p["link"]
            t += (f"\\textbf{{\\href{{{u}}}{{{esc(p['name'])}}} \\textbar{{}} {esc(p['subtitle'])}}} "
                  f"\\textbar{{}} \\href{{{u}}}{{GitHub}}\\par\n") + items([p["bullet"]])
        else:
            t += f"\\textbf{{{esc(p['name'])} \\textbar{{}} {esc(p['subtitle'])}}}\\par\n" + items([p["bullet"]])
    if spec.get("open_source"):
        t += "\n\\section{Open Source}\n{\\sloppy " + esc(spec["open_source"]) + "\\par}\n"
    t += "\n" + EDUCATION + "\n" + CERTIFICATIONS + "\n\\section{Skills}\n"
    for cat, vals in spec["skills"]:
        t += f"\\textbf{{{esc(cat)}:}} {esc(vals)}\\par\n"
    t += "\n\\section{Languages}\n" + esc(spec.get("languages", "English: Native")) + "\\par\n\n\\end{document}\n"
    return t

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec"); ap.add_argument("--company", default="")
    a = ap.parse_args()
    spec = json.load(open(a.spec))
    src = Path(spec["source_dir"]); src.mkdir(parents=True, exist_ok=True)
    tex = src / f"{spec['out_name']}.tex"
    for secspace in ["6pt", "4pt", "3pt"]:
        BULLETS.clear()
        tex.write_text(render(spec, secspace))
        pdf = compile_tex(tex, keep_log=True)
        pages, text = pdf_text(pdf)
        if pages <= 2:
            break
    problems = []
    log = pdf.with_suffix(".log")
    for n, b in long_bullets(log):
        problems.append(f"bullet is {n} lines (max {MAX_LINES}), shorten it: {b[:90]}...")
    log.unlink(missing_ok=True)
    if text.count("\u2022") < len(BULLETS):
        problems.append(f"only {text.count(chr(0x2022))} bullet symbols for {len(BULLETS)} bullets: bullet markers are missing")
    if pages > 2: problems.append(f"{pages} pages: cut the weakest bullet or project and rebuild")
    if "\u2014" in text: problems.append("em dash found")
    if a.company and re.search(r'\b' + re.escape(a.company) + r'\b', text, re.I): problems.append(f"company name '{a.company}' appears in resume")
    if "German" in text and not spec.get("german_ok"): problems.append("German listed but german_ok is false")
    for need in ("Claude Certified Architect (CCA-F)", "Claude Certified Developer (CCDV-F)"):
        if need not in spec["summary"]: problems.append(f"summary must mention '{need}'")
    if "neobank" in text.lower(): problems.append("neobank fraud bullet must be left out")
    print(f"PDF: {pdf}\npages: {pages}")
    print("CHECKS: OK" if not problems else "PROBLEMS:\n- " + "\n- ".join(problems))

if __name__ == "__main__":
    main()
