"""Measure Precision@3 and Precision@5 with labels made by a person.

No labels are included. See data/README.md for the file format.
"""

import json

from job_recommender.config import PROJECT_ROOT
from job_recommender.data import load_jobs, load_skills
from job_recommender.evaluation.metrics import precision_at_k
from job_recommender.matching.recommender import Recommender
from job_recommender.schemas import Profile


def main() -> None:
    """Print the average precision over all labelled profiles."""
    path = PROJECT_ROOT / "data" / "labels" / "relevance.json"
    if not path.is_file():
        raise SystemExit("Not evaluated: data/labels/relevance.json does not exist.")
    examples = json.loads(path.read_text(encoding="utf-8"))
    recommender = Recommender(load_jobs(), load_skills())
    for k in (3, 5):
        scores = []
        for example in examples:
            results = recommender.recommend(Profile.model_validate(example["profile"]), k)
            ranked = [item.job.id for item in results]
            scores.append(precision_at_k(ranked, set(example["relevant"]), k))
        print(f"Precision@{k}: {sum(scores) / len(scores):.2f} over {len(scores)} profiles")


if __name__ == "__main__":
    main()
