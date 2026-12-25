"""Rank the fictional resumes and print the evidence."""

from resume_screening.data import load_sample, load_skills
from resume_screening.matching.ranker import rank_resumes


def main() -> None:
    """Print every resume with its score and quotes."""
    job, resumes = load_sample()
    print(f"Fictional demo data. Job: {job.title}\n")
    for match in rank_resumes(job, resumes, load_skills()):
        print(f"{match.id}  similarity {match.similarity:.3f}")
        for item in match.skills:
            quotes = " / ".join(f'"{quote}"' for quote in item.quotes)
            print(f"       {item.label}: {item.status.value.replace('_', ' ')} {quotes}")


if __name__ == "__main__":
    main()
