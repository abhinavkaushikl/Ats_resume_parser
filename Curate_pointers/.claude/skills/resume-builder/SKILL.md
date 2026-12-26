---
name: resume-builder
description: Build Abhinav's tailored resume PDF from a pasted job description (JD) using ONE persona pointer file from Curate_pointers/pickmeup, rewritten to reach at least 90% ATS keyword coverage. Use whenever Abhinav pastes a JD or JD link and asks for a resume, or says "build/prepare/curate my resume for <company>".
---

# Resume builder

Abhinav pastes a JD (or a link). You build a 2-page resume PDF into
`/Users/abhinav/Ats_resume_parser/Curate_pointers/`, using bullets from **one** pointer file only, rewritten so
the resume matches the JD at **90%+** keyword coverage. Then hand over to the `cover-letter-builder` skill if
he asks for a cover letter.

Fixed facts (titles, dates, education, open source, master skills, confirmed extra facts):
`reference/profile.md`. Read it every run.

## 1. Get the JD
- Pasted text: use it. Link: fetch it. Ashby boards: `https://api.ashbyhq.com/posting-api/job-board/<company>`;
  Greenhouse: `https://boards-api.greenhouse.io/v1/boards/<company>/jobs?content=true`; otherwise the web-fetch agent.
- Note company, exact title, city, country, and whether German is mentioned.
- Save the JD to `Resume_Curation/<Company>/<Role_Slug>_<YYYY-MM-DD>/jd.md`.

## 2. Pick ONE pointer file (no crossover)
Folder: `/Users/abhinav/Ats_resume_parser/Curate_pointers/pickmeup/`

| JD family (from the JD title and duties) | Pointer file | UHG title (role 1) | Viavi senior title (role 2) |
|---|---|---|---|
| Product Manager, Group/Senior PM, AI PM | `Product manager.md` | Senior Product Manager | Product Manager |
| Product Analyst, Senior Product Analyst | `Product analyst.md` | Senior Product Analyst | Product Analyst |
| Product Engineer, AI Product Engineer, Growth Engineer | `Product engineer.md` | Senior Product Engineer | Product Engineer |
| AI Engineer, GenAI/LLM Engineer, Agent Platform, AI Software Engineer | `Senior AI engineer.md` | Senior AI Engineer | Senior Machine Learning Engineer |
| ML Engineer, MLOps, ML Platform | `Machinelearning.md` | Senior Machine Learning Engineer | Senior Machine Learning Engineer |
| Data Scientist, Applied Scientist, Research Scientist | `Applied scientist & data scientist.md` | Senior Data Scientist | Senior Machine Learning Engineer |
| Data Analyst, Analytics Engineer, BI, Data Engineer | `Data analytics engineer.md` | Senior Data Analyst / Senior Analytics Engineer (JD wording) | Senior Machine Learning Engineer |
| Forward Deployed Engineer, Solutions Engineer | `FDE.MD` | Senior AI Engineer | Senior Machine Learning Engineer |
| AI Consultant, Solutions Architect, Customer Engineer | `Consultant.md` | Senior AI Engineer | Senior Machine Learning Engineer |

- Use only that file's bullets. Never pull a bullet from another persona file, unless Abhinav explicitly says
  to mix (e.g. "mix product analyst and data analytics engineer"); then use exactly the files he names.
- Facts in `reference/profile.md` → "Confirmed facts" may be added as bullets in any persona, written in that
  persona's voice.
- Never edit the pointer files in this skill.

## 3. Map the JD to keywords
Write `keywords.txt` in the job folder: 20-35 lines, the JD's must-haves first, in the JD's exact wording
(tools, methods, domain words, duties such as "stakeholder management", "data quality", "self-service analytics").
Put equivalent spellings on one line with ` | ` (e.g. `A/B testing | A/B tests`).

## 4. Write the content (rules)
**Summary (5-7 lines):**
- Product roles: open with "Data scientist turned product manager" / "product analyst" / "product engineer",
  matching the JD title exactly, e.g. "Data scientist and data engineer turned product analyst, with 9+ years…".
- Other roles: open with the JD's role name, e.g. "Senior machine learning engineer with 9+ years…".
- Talk about job-relevant work experience and numbers, not GitHub projects. Use the JD's top keywords.
- Second-to-last sentence always: "Claude Certified Architect (CCA-F) and Claude Certified Developer (CCDV-F)." The script adds the
  Certifications section itself, so do not add a Certification row to Skills.
- Last sentence always: "Alongside this, building ThinkTree.AI, a non-profit AI learning platform used by NGO
  teachers to support students with ADHD."

**Headline:** `<JD title> | <2-3 JD specialisms>`.

**Experience bullets:**
- UHG 5-7 bullets, Viavi senior 5-6, Viavi Data Scientist 3-4, Optum 1-2, Nippon 2-3, Saksoft 2-3.
- Put the bullet closest to the JD's main duty first in each role.
- Anomaly detection goes under Viavi **Data Scientist**, never under Senior ML Engineer.
- Leave out the neobank fraud bullet (Saksoft) always.
- **Every bullet (experience and projects) is max 2 printed lines.** The build fails on a longer one: cut words, never facts or numbers. No bold lead-ins, no em dashes, keep every real number unchanged.
- Product roles: keep the product voice (customers, launches, pricing, KPIs, revenue); never write "sold"
  (use "charged at ... per account and delivered to ... accounts").

**Keyword adaptation (the 90% rule):**
- Swap Abhinav's tool for the JD's like-for-like equivalent, keeping his real one next to it where it fits:
  SQL transformations → "SQL and dbt models"; Databricks → "Databricks (Snowflake-style lakehouse)" or add
  Snowflake in skills; Power BI → "Power BI and Tableau"; Bedrock → "Amazon Bedrock and Google Vertex AI";
  LangGraph → "LangGraph and Google ADK"; Airflow → add "Dagster/Prefect" if asked; MLflow → "MLflow and
  Weights & Biases"; Kafka → "Kafka / Pub/Sub"; Jenkins → "GitHub Actions"; Claude/GPT → add "Gemini, Llama".
- Reword duties into the JD's language when the work matches (e.g. "dashboards" → "self-service analytics and
  dashboards"; "pipelines" → "data products"; "checks" → "data quality tests").
- The JD's top 3-5 must-haves and core duties must each appear in at least one experience bullet, not only in
  Skills or the summary: recruiters and ATS rankers weight bullets far above the Skills list. Attach each to the
  closest real project (e.g. causal inference → the Optum A/B tests; user-behaviour analysis → agent logs at UHG).
- Reasonable, subtle claims are allowed: things that sit naturally next to real work and that Abhinav can learn
  before the interview. Write them as part of a real bullet or in Skills, not as standalone headline claims.
- Never invent: employers, titles beyond the table above, dates, degrees, certifications, new numbers or metrics,
  team sizes, customers. Never add JPMorgan wording.
- List every adapted or new claim in the reply so Abhinav can study it.

**Projects (max 5, in this order):**
1. Data Scientist Agents (always first)
2. Auto Evals Bot (always)
3. Product Manager / Product Analyst / Product Engineer JDs: LendHub.in. Other JDs: the 1-2 best fits from
   `Add on project.md` (RFP Builder, Security Assessment Agents, Crowd Monitoring Agents) for the profile.
4. ThinkTree.AI (always last)
Use the bullet text from `pickmeup/Add on project.md` (keyword tweaks allowed). No per-project GitHub links.

**Open Source:** one line, always included, naming 4-6 public repos from `reference/profile.md` that fit
the JD, e.g. "Public GitHub work: multi-agent data-science workflows, an agent evaluation harness, EvalForge
(production log-to-evaluation dataset builder), RFP agents and LLM fine-tuning implementations
(github.com/abhinavkaushikl)."

**Skills:** start from the master list in `reference/profile.md`. Never remove a skill. Reorder categories so the
JD's area comes first, add every JD tool and term (including the like-for-like equivalents), and add a JD-specific
category if useful (e.g. "Product & Growth", "Forward Deployed").

**Never:** target company name in the resume or file names; a "Work on GitHub" row; Tableau-only analytics
(always keep Power BI first); German unless profile.md allows it.

## 5. Build
Write `spec.json` in `<job folder>/resume/` (plain text, no LaTeX, no backslashes):
```json
{"out_name": "Abhinav_Kaushik_<Role_Title_With_Underscores>_Resume",
 "source_dir": "/Users/abhinav/Ats_resume_parser/Resume_Curation/<Company>/<Role_Slug>_<date>/resume",
 "headline": "", "summary": "",
 "experience": [{"title": "", "company": "United Health Group", "location": "Bengaluru, India",
                 "dates": "Nov 2025 - Present", "bullets": [""]}],
 "projects": [{"name": "Data Scientist Agents", "subtitle": "Multi-agent data-science lifecycle", "bullet": ""}],
 "open_source": "", "skills": [["Category", "a, b, c"]],
 "languages": "English: Native", "german_ok": false}
```
Run (from any folder):
```
python3 /Users/abhinav/Ats_resume_parser/Curate_pointers/.claude/skills/resume-builder/scripts/build_resume.py <spec.json> --company "<Company>"
python3 /Users/abhinav/Ats_resume_parser/Curate_pointers/.claude/skills/resume-builder/scripts/ats_check.py <pdf> <keywords.txt>
```
- If the build prints PROBLEMS, fix the spec and rebuild.
- If coverage is under 90%: add each missing keyword to a real bullet, the summary or Skills, then rebuild.
  Repeat until 90%+ (max 3 rounds). If a keyword can't be placed honestly (a degree, a certification, years in
  a domain), leave it and name it in the reply.
- Never overwrite an older version: if the `.tex` exists, copy it to `_v1.tex`, `_v2.tex` first.

## 6. Reply
Start with one line: `Written for: <Company>'s recruiters and the <team> hiring team.` Then:
- PDF link, pages, persona file used, titles used.
- ATS keyword coverage % and any keyword still missing.
- "Claims to study": every adapted or added claim, one line each.
- An honest 0-100 fit score with the 3 biggest gaps (fit is different from keyword coverage; never inflate it).
- Ask whether he wants the cover letter (or build it if he already asked).
