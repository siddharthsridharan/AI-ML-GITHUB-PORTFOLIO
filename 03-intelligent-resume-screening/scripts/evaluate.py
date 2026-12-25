"""Measure Precision@K and Recall@K with labels made by a person.

No labels are included. See data/README.md for the file format.
"""

import json

from resume_screening.config import PROJECT_ROOT
from resume_screening.data import load_skills
from resume_screening.evaluation.metrics import precision_at_k, recall_at_k
from resume_screening.matching.ranker import rank_resumes
from resume_screening.schemas import JobDescription, Resume


def main() -> None:
    """Print the average results over all labelled jobs."""
    path = PROJECT_ROOT / "data" / "labels" / "relevance.json"
    if not path.is_file():
        raise SystemExit("Not evaluated: data/labels/relevance.json does not exist.")
    rankings = []
    for example in json.loads(path.read_text(encoding="utf-8")):
        job = JobDescription.model_validate(example["job"])
        resumes = [Resume.model_validate(item) for item in example["resumes"]]
        ranked = [match.id for match in rank_resumes(job, resumes, load_skills())]
        rankings.append((ranked, set(example["relevant"])))
    for k in (1, 3, 5):
        precision = sum(precision_at_k(*item, k) for item in rankings) / len(rankings)
        recall = sum(recall_at_k(*item, k) for item in rankings) / len(rankings)
        print(f"K={k}: precision {precision:.2f}, recall {recall:.2f}, {len(rankings)} jobs")


if __name__ == "__main__":
    main()
