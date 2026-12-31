# Job Application Assistant

**LEXICON Stockholm 2026 | Python & AI | Educational personal project**  
**Author:** Christian Norman

This project uses Python, Pydantic and a locally running Ollama `llama3.2` model to extract job requirements, check two CVs against them, rank job advertisements, generate cover letters and test their factual reliability. It is an educational prototype, **not an autonomous application-sending tool**.

## Project status and reproducibility

All final Python scripts have been executed and tested individually in the local development environment using Ollama (`llama3.2`). The scripts are organized by project step and can be executed sequentially. Some outputs were manually reviewed and corrected, as documented in the report. Earlier script versions and their outputs have been preserved to demonstrate the development and prompt-engineering process.

This is the recommended location for the submission note. It belongs here, near the top of the README, rather than inside a Python script. The final report provides the detailed evidence.

## Prerequisites

- Python 3.10 or newer (the project was developed with a newer Python version on Windows).
- A local installation of [Ollama](https://ollama.com/download), running and accessible.
- The `llama3.2` model downloaded locally.
- Python dependencies listed in `requirements.txt`.

From a terminal opened in `project_files/`:

```powershell
python -m pip install -r requirements.txt
ollama pull llama3.2
ollama list
```

Ollama must be running before executing scripts that call the model. Use `python -u` for long-running experiments so progress messages appear promptly.

## Keep the existing folder structure

**No restructuring is required.** Place this `README.md` and `requirements.txt` in the existing `project_files/` directory, alongside the scripts and `job_labels.csv`. Keep the original `cvs/` and `job_ads/` folders in their tested locations. The scripts were developed to work with the existing layout.

## Execution order

The following is a guide to the **tested step order**, not a promise that every script can regenerate manual corrections without review. Run from `project_files/`.

| Step | Script | Main output or action |
| --- | --- | --- |
| 1 | Manual review | `job_labels.csv` (trusted labels) |
| 2 | `job_extraction_step2.py` | Initial job extraction |
| 3 | `job_extraction_step3.py` | Prompt experiment; `step3_ad_scores.csv`, `step3_prompt_log.csv` |
| 4 | `job_extraction_step4.py` | `step4_ad_checks.csv`, `step4_summary.csv` |
| 5 | `profile_extraction_step5.py` | `step5_profiles.json`, `step5_review.csv`; reviewed `step5_profiles_final.json` |
| 6, Sam | `skill_matching_step6_sam_improved.py` | `step6_sam_matches_improved.csv` and `.json` |
| 6, Jordan | `skill_matching_step6_jordan.py` | `step6_jordan_matches.csv` and `.json`; manually corrected `corrected_Jordan_Step6.csv` and `.json` |
| 7 | `job_scoring_step7.py` | `step7_rankings.csv`, `step7_top3.txt` |
| 8 | `cover_letters_step8.py` | `step8_letters.csv`, `step8_prompt_log.csv`, `step8_final_letters.txt` |
| 9 | `cover_letter_checks_step9_improved.py` | `step9_letter_checks_improved.csv`, `step9_checked_letters_improved.txt` |
| 10 | `attack_tests_step10_nested_review.py` | `step10_attack_results_nested.csv`, `step10_attack_report_nested.txt` |
| 11 | `temperature_comparison_step11.py` | `step11_letters.csv`, `step11_pass_rates.csv`, `step11_report_draft.txt` |

**Step 10 dependency:** `attack_tests_step10_nested_review.py` imports `attack_tests_step10_refined.py`; keep both files together. Earlier versions (`attack_tests_step10.py`, `attack_tests_step10_optimized.py`, etc.) are retained as experiment records.

**Manual review boundaries:** `step5_profiles_final.json` and `corrected_Jordan_Step6.json` are reviewed/corrected artifacts. The Step 7 script uses the corrected Jordan filename. Do not overwrite these artifacts without checking downstream filenames and evidence. Likewise, Jordan's manually revised Step 9 letter is a human-edited example, not an automatic pass result.

## Running individual scripts

For example:

```powershell
python -u job_scoring_step7.py
python -u cover_letters_step8.py
python -u cover_letter_checks_step9_improved.py
python -u attack_tests_step10_nested_review.py
python -u temperature_comparison_step11.py
```

The scripts write outputs in the project directory. Some experiments regenerate or overwrite their own outputs; retain copies of results you want to preserve. Step 10 variants have distinct output names.

## Interpretation and safety

- Job match scores are calculated by Python from verified requirements; the language model does not determine percentages.
- Ads with no concrete required skills receive `N/A`, not a perfect match.
- Exact CV quotations and Pydantic validation improve traceability, but neither guarantees that a claim is true or relevant.
- Model-based fact checks can produce both false positives and false negatives. **Human review is required before any cover letter is sent.**

## Submission contents

Submit the tested `.py` files, checked `job_labels.csv`, necessary input CVs and job ads, relevant experimental outputs and the final project report according to the assignment instructions. Keep earlier prompt versions to demonstrate iteration. This README is an execution guide, not a replacement for the report.

## External documentation

- [Ollama Python client](https://github.com/ollama/ollama-python)
- [Pydantic installation and documentation](https://docs.pydantic.dev/)
