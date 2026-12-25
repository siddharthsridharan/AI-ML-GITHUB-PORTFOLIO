"""Rank resumes with TF-IDF and cosine similarity."""

from __future__ import annotations

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

from resume_screening.errors import ScreeningError
from resume_screening.matching.skills import find_evidence, replace_aliases
from resume_screening.schemas import JobDescription, Match, Resume


def similarities(job: JobDescription, texts: list[str], skills: dict[str, dict]) -> list[float]:
    """Compare each text with the job, using only words from the job description.

    Words that are not in the job description, such as a person's name, cannot change a score.
    """
    job_text = replace_aliases(
        f"{job.title} {job.description} {' '.join(job.required_skills)}", skills
    )
    documents = [job_text, *(replace_aliases(text, skills) for text in texts)]
    words = TfidfVectorizer(stop_words="english").fit([job_text]).get_feature_names_out()
    matrix = TfidfVectorizer(vocabulary=words).fit_transform(documents)
    return linear_kernel(matrix[0], matrix[1:])[0].clip(0, 1).tolist()


def rank_resumes(
    job: JobDescription, resumes: list[Resume], skills: dict[str, dict]
) -> list[Match]:
    """Return every resume in order. No one is removed, whatever the score."""
    if unknown := sorted(set(job.required_skills) - set(skills)):
        raise ScreeningError(f"Unknown skills: {', '.join(unknown)}")
    if len({resume.id for resume in resumes}) != len(resumes):
        raise ScreeningError("Each resume needs a different ID")
    scores = similarities(job, [resume.text for resume in resumes], skills)
    matches = [
        Match(
            id=resume.id,
            similarity=round(score, 3),
            skills=find_evidence(resume.text, job.required_skills, skills),
        )
        for resume, score in zip(resumes, scores, strict=True)
    ]
    return sorted(matches, key=lambda match: (-match.similarity, match.id))
