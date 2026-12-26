---
name: cover-letter-builder
description: Write Abhinav's one-page, four-paragraph cover letter for a job, matching the resume built by resume-builder (same persona, same facts). Use when Abhinav asks for a cover letter ("cover too", "write cover letter", "design cover") for a JD.
---

# Cover letter builder

Run after `resume-builder` for the same job: reuse its JD (`<job folder>/jd.md`), headline, persona file and
claims. The letter must use only facts that are also in that resume.

## Story: exactly 4 paragraphs, max 4-5 lines each
1. **Intro:** the exact JD title and team, and one plain sentence on the kind of work Abhinav does that this
   role is about, in the JD's language. No "I am writing to express…".
2. **Motivation + company:** one concrete thing about the company or team, taken from the JD (product, mission,
   problem, scale). Then the move, which must contain **"fiancée"**, **"Berlin"** and the **job city**:
   - Berlin job: "My fiancée lives in Berlin, and I want to build my career in the city where we are making our home."
   - Other city: "My fiancée lives in Berlin, and we plan to move to <City> together and make it our home."
   - City unknown: ask, or use "…and we will move together to wherever the team is based" plus the city in the
     Re: line once known.
   Then this sentence verbatim:
   "I would welcome visa sponsorship, and if that is not possible I am happy to cover it myself once I have the opportunity."
3. **Contribution:** two or three real achievements from the resume that match the JD's top duties, with their
   real numbers (e.g. 800 manual tasks automated, 98% less manual analysis, 83% better alarm classification,
   $800K renewal revenue, 67% less downtime, 60% lower AI costs, 43% less human review). Use the persona's voice
   (product roles: customers, launches, metrics; engineering roles: what was built and how it runs).
4. **ThinkTree + close:** "Outside work I am building ThinkTree.AI, a non-profit AI learning platform used by NGO
   teachers to support students with ADHD." One sentence linking it to the role, then a short close offering to talk.

## Style
- Sounds like a person: plain words, short sentences, no buzzword chains.
- Banned: "I am excited to apply", "I am writing to express", "passionate", "thrilled", "I believe I would be a
  great fit", "leverage", "cutting-edge", "dynamic", "fast-paced", "Furthermore", "Moreover", "In conclusion",
  "perfect fit", "spearheaded", "synergy", em dashes (use commas or full stops).
- The company name may appear in the letter (recipient line, paragraph 2). Never in file names.
- Date = today, written "December 18, 2026".

## Build
Write `<job folder>/cover-letter/spec.json` (plain text, no LaTeX):
```json
{"out_name": "Abhinav_Kaushik_<Role_Title_With_Underscores>_Cover_Letter",
 "source_dir": "/Users/abhinav/Ats_resume_parser/Resume_Curation/<Company>/<Role_Slug>_<date>/cover-letter",
 "headline": "<same headline as the resume>", "date": "December 18, 2026",
 "recipient": "<Company>, <Team>", "re_line": "<JD title>, <City>", "city": "<City>",
 "paragraphs": ["", "", "", ""]}
```
Run:
```
python3 /Users/abhinav/Ats_resume_parser/Curate_pointers/.claude/skills/cover-letter-builder/scripts/build_cover_letter.py <spec.json>
```
Fix every PROBLEM it prints and rebuild until `CHECKS: OK` and 1 page. The PDF lands in
`/Users/abhinav/Ats_resume_parser/Curate_pointers/`.

## Reply
One line `Written for: …`, the PDF link, a one-line summary of each paragraph, and any fact you were unsure of.
