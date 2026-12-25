"""Rank jobs with TF-IDF and cosine similarity."""

from __future__ import annotations

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

from job_recommender.errors import InvalidRequestError
from job_recommender.matching.skills import check_skills, replace_aliases, skill_gap
from job_recommender.schemas import Job, Profile, Recommendation, SkillGap


class Recommender:
    """Content-based recommender. It needs no history, so it works for a new student."""

    def __init__(self, jobs: tuple[Job, ...], skills: dict[str, dict]) -> None:
        self.jobs = jobs
        self.skills = skills
        self.vectorizer = TfidfVectorizer(stop_words="english")
        texts = [f"{job.title} {job.description} {' '.join(job.skills)}" for job in jobs]
        self.matrix = self.vectorizer.fit_transform([replace_aliases(t, skills) for t in texts])
        self.words = self.vectorizer.get_feature_names_out()

    def recommend(self, profile: Profile, limit: int = 5) -> list[Recommendation]:
        """Return the best matches first. Jobs with nothing in common are left out."""
        check_skills(profile.skills, self.skills)
        if not profile.skills and not profile.interests.strip():
            raise InvalidRequestError("Add at least one skill or interest")
        # Use each skill once, however often the student repeats it.
        chosen = list(dict.fromkeys(profile.skills))
        text = f"{' '.join(chosen)} {replace_aliases(profile.interests, self.skills)}"
        query = self.vectorizer.transform([text])
        scores = linear_kernel(query, self.matrix)[0]
        ranked = sorted(range(len(self.jobs)), key=lambda i: (-scores[i], self.jobs[i].id))
        results = []
        for index in ranked[:limit]:
            if scores[index] <= 0:
                break
            job = self.jobs[index]
            gap = skill_gap(chosen, job)
            shared = self.matrix[index].multiply(query).tocoo()
            words = {self.words[column] for column in shared.col} - set(chosen)
            results.append(
                Recommendation(
                    job=job,
                    similarity=round(float(scores[index]), 3),
                    gap=gap,
                    reasons=self._reasons(gap, words),
                )
            )
        return results

    def _reasons(self, gap: SkillGap, words: set[str]) -> list[str]:
        """Explain the match using only the job's own fields."""
        reasons = []
        if gap.matching:
            labels = ", ".join(self.skills[skill]["label"] for skill in gap.matching)
            reasons.append(f"Job skills you listed: {labels}")
        if words:
            labels = sorted(self.skills[w]["label"] if w in self.skills else w for w in words)
            reasons.append(f"Words shared with your interests: {', '.join(labels)}")
        return reasons
