# Contributions — Group 39

## Members
| Name | BITS ID | Institute e-mail |
|---|---|---|
| Jayant Kumar Samal | 2025aa05850 | 2025aa05850@wilp.bits-pilani.ac.in |
| Jandyala Sasanka | 2025aa05970 | 2025aa05970@wilp.bits-pilani.ac.in |
| Jahnavi Kollipara | 2025ab05120 | 2025ab05120@wilp.bits-pilani.ac.in |
| Chaitra P | 2025ab05200 | 2025ab05200@wilp.bits-pilani.ac.in |

## Contribution summary
| Member | What they did |
|---|---|
| Jayant Kumar Samal | English regression audit and Flask API testing with Codex assistance. Compared 359 token decisions across 44 sentences, documented language protection and ranking errors in section 6.5.1, and added five API tests and the audit results to the submission. |
| Jandyala Sasanka | Packaging and reproducibility, done with the AI coding assistant (see "AI assistance"). Checked the project against the assignment brief and listed what was missing. Diagnosed why the app failed on a fresh clone (Brown corpus and lexicon cache excluded by `.gitignore`), removed those entries from `.gitignore` and bundled `nltk_data/` and `data/cache/` so the repository runs as cloned. Added a Quick start section to the README. Cloned the final GitHub repository in the BITS Prayogshala lab, ran the tests, both evaluations and the web application there, and took the eight lab screenshots in section 10.1 of the report (session address hidden). Ran the 18 unit tests, `eval-en` and `eval-hi` from a clean copy and confirmed the figures match the report. Consolidated the Microsoft Word findings into section 7.4 and the product CSV, and merged them with Jahnavi's LanguageTool results. Pushed the repository to GitHub. |
| Jahnavi Kollipara | Conducted independent LanguageTool testing on eight multilingual sentences; documented experimental observations and screenshots; reproduced all 18 unit tests (the suite at that time) and the 27-sentence multilingual evaluation in GitHub Codespaces; evaluated the proposed application on the same eight-sentence subset; analyzed mixed-script processing and false corrections; resolved NLTK resource permission issues through configurable resource directories; improved reproducibility and technical documentation; implemented a reproducible Hindi failure-cause audit, distinguished broken Devanagari fragments from intact Hindi tokens, and verified the remaining multilingual language-identification failures. |
| Chaitra P | Set up the base implementation of the spell checker (Flask web application and HTML/JS front end; engine with candidate generation, ranking, real-word detection and protection of names and domain terms; dictionary baseline; evaluation code and metrics; English datasets). Set up the project in the Prayogshala lab and ran the application, the unit tests and both evaluations there; took the lab screenshots. |

## AI assistance
Claude (Anthropic) was used as a coding and writing assistant for the initial implementation, the datasets, the first report draft and the repository packaging. Codex (OpenAI) assisted Jayant with the English regression audit and the Flask API tests. All results come from running the code, and the group ran, tested and reviewed everything. See the statement at the top of `report/report.md`.
