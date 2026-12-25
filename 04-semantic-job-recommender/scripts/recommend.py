"""Rank the fictional jobs for a list of skills."""

import argparse

from job_recommender.data import load_jobs, load_skills
from job_recommender.matching.recommender import Recommender
from job_recommender.schemas import Profile


def main() -> None:
    """Print ranked jobs, reasons and missing skills."""
    skills = load_skills()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills", nargs="+", choices=list(skills), default=["python", "sql"])
    parser.add_argument("--interests", default="")
    args = parser.parse_args()

    print("Fictional demo jobs\n")
    profile = Profile(skills=args.skills, interests=args.interests)
    for item in Recommender(load_jobs(), skills).recommend(profile, limit=8):
        missing = ", ".join(skills[skill]["label"] for skill in item.gap.missing) or "none"
        print(f"{item.similarity:.3f}  {item.job.title}")
        print(f"       {'; '.join(item.reasons)}. Missing: {missing}")


if __name__ == "__main__":
    main()
