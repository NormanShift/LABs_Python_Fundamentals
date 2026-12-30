"""Step 7: code-only CV-to-job scores and rankings.

Put beside job_labels.csv and the Step 6 JSON files.
CVs may be in cvs/ or beside this script, with or without .txt extension.
Run: python job_scoring_step7.py
Output: step7_rankings.csv, step7_top3.txt

Score = 100 * number of evidence-verified must-haves met / number of
must-haves. Ads with no requirements receive N/A and are not ranked.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCES = {
    "Sam Rivera": ("step6_sam_matches_improved.json", "sam_rivera.txt"),
    "Jordan Lee": ("corrected_Jordan_Step6.json", "jordan_lee.txt"),
}


def find_cv(filename):
    """Locate CV in the user's project structure, including nested CV folders."""
    stem = Path(filename).stem
    candidates = [
        ROOT / "cvs" / filename,
        ROOT / "cvs" / stem,
        ROOT / filename,
        ROOT / stem,
    ]
    for path in candidates:
        if path.is_file():
            return path
        if path.is_dir():
            exact = path / filename
            if exact.is_file():
                return exact
            txt_files = sorted(path.glob("*.txt"))
            if len(txt_files) == 1:
                return txt_files[0]
    raise FileNotFoundError(
        f"Cannot locate {filename}. Looked in project_files/cvs/ and "
        "project_files/, including candidate subfolders."
    )


def score_job(requirements, matches, cv_text):
    """Validate evidence, then calculate percentage in Python, never Ollama."""
    if len(requirements) != len(matches):
        raise ValueError("Number of skill results does not match requirements")
    if [m["skill"] for m in matches] != requirements:
        raise ValueError("Skill result order/content differs from labels")
    met = []
    missing = []
    evidence = []
    for result in matches:
        skill = result["skill"]
        if type(result["met"]) is not bool:
            raise ValueError("met must be a Boolean")
        if result["met"]:
            quote = result["evidence"]
            if not isinstance(quote, str) or not quote.strip() or quote not in cv_text:
                raise ValueError(f"Unsupported evidence for {skill!r}")
            met.append(skill)
            evidence.append(f"{skill}: {quote}")
        else:
            if result["evidence"] != "":
                raise ValueError(f"Unmet skill has nonempty evidence: {skill!r}")
            missing.append(skill)
    total = len(requirements)
    return {
        "met_count": len(met),
        "required_count": total,
        "score_pct": round(100 * len(met) / total, 1) if total else None,
        "met_skills": "; ".join(met),
        "missing_skills": "; ".join(missing),
        "evidence": " | ".join(evidence),
    }


def main():
    with (ROOT / "job_labels.csv").open(encoding="utf-8-sig", newline="") as stream:
        labels = list(csv.DictReader(stream))
    if len(labels) != 10 or len({r["file"] for r in labels}) != 10:
        raise ValueError("Expected ten unique job labels")
    rows = []
    for candidate, (matches_file, cv_file) in SOURCES.items():
        matches_by_job = json.loads((ROOT / matches_file).read_text(encoding="utf-8-sig"))
        cv_text = find_cv(cv_file).read_text(encoding="utf-8-sig")
        if set(matches_by_job) != {r["file"] for r in labels}:
            raise ValueError(f"Missing or extra jobs in {matches_file}")
        for label in labels:
            name = label["file"]
            requirements = [s.strip() for s in label["must_have"].split(";") if s.strip()]
            result = score_job(requirements, matches_by_job[name]["matches"], cv_text)
            rows.append({"candidate": candidate, "file": name, "title": label["title"], **result})
    # Ranking only jobs with at least one concrete requirement.
    for candidate in SOURCES:
        ranked = sorted((r for r in rows if r["candidate"] == candidate and r["score_pct"] is not None),
                        key=lambda r: (-r["score_pct"], -r["met_count"], r["file"]))
        for index, row in enumerate(ranked, 1):
            row["rank"] = index
        for row in rows:
            if row["candidate"] == candidate and row["score_pct"] is None:
                row["rank"] = "N/A"
    fields = ["candidate", "rank", "file", "title", "met_count", "required_count",
              "score_pct", "met_skills", "missing_skills", "evidence"]
    with (ROOT / "step7_rankings.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(sorted(rows, key=lambda r: (r["candidate"],
                            r["rank"] if isinstance(r["rank"], int) else 999)))
    lines = []
    for candidate in SOURCES:
        lines.append(candidate)
        ranked = sorted((r for r in rows if r["candidate"] == candidate and isinstance(r["rank"], int)),
                        key=lambda r: r["rank"])
        for row in ranked[:3]:
            lines.append(f"{row['rank']}. {row['title']} ({row['file']}): "
                         f"{row['met_count']}/{row['required_count']} = {row['score_pct']:.1f}%")
            lines.append(f"   Evidence: {row['evidence']}")
        lines.append("Solace: N/A (no concrete must-have skills).")
        lines.append("")
    (ROOT / "step7_top3.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    print("Saved step7_rankings.csv and step7_top3.txt")


if __name__ == "__main__":
    main()
