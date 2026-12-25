"""Tests for ranking, reasons and skill gaps."""

import pytest

from job_recommender.data import get_job, load_jobs
from job_recommender.errors import InvalidRequestError
from job_recommender.matching.skills import replace_aliases, skill_gap
from job_recommender.schemas import Profile


def ranked(recommender, limit=8, **profile):
    return recommender.recommend(Profile(**profile), limit)


def test_best_match_shares_most_skills(recommender):
    results = ranked(recommender, skills=["python", "sql"])
    assert results[0].job.id == "J01"
    assert results[0].gap.matching == ["python", "sql"]
    assert results[0].gap.missing == ["excel"]


def test_scores_are_sorted_and_unrelated_jobs_are_hidden(recommender):
    results = ranked(recommender, skills=["python", "sql"])
    scores = [item.similarity for item in results]
    assert scores == sorted(scores, reverse=True)
    assert "J03" not in {item.job.id for item in results}


def test_changing_skills_changes_the_best_match(recommender):
    assert ranked(recommender, skills=["docker", "linux"])[0].job.id == "J03"


def test_nothing_in_common_returns_no_jobs(recommender):
    assert ranked(recommender, interests="zzzz qqqq") == []


def test_repeating_a_skill_does_not_raise_its_weight(recommender):
    once = ranked(recommender, skills=["python", "sql"])
    assert ranked(recommender, skills=["python", "python", "python", "sql"]) == once


def test_different_wording_can_match(recommender):
    results = ranked(recommender, interests="data visualization")
    assert [item.job.id for item in results] == ["J05"]


def test_every_result_has_a_reason_from_the_job(recommender, skills):
    for item in ranked(recommender, skills=["sql"], interests="reports for finance"):
        assert item.reasons
        labels = {skills[skill]["label"] for skill in item.job.skills}
        for reason in item.reasons:
            kind, _, values = reason.partition(": ")
            if kind == "Job skills you listed":
                assert set(values.split(", ")) <= labels
            else:
                job_text = f"{item.job.title} {item.job.description}".lower()
                assert all(v in labels or v.lower() in job_text for v in values.split(", "))


@pytest.mark.parametrize("profile", [{}, {"interests": "  "}, {"skills": ["juggling"]}])
def test_unusable_profile_is_refused(recommender, profile):
    with pytest.raises(InvalidRequestError):
        ranked(recommender, **profile)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("I like Scikit-Learn", "i like scikit_learn"),
        ("ReactJS and React.js", "react and react"),
        ("JavaScript is not Java", "javascript is not java"),
        ("digital", "digital"),
    ],
)
def test_aliases(skills, text, expected):
    assert replace_aliases(text, skills) == expected


def test_gap_covers_every_job_skill():
    for job in load_jobs():
        gap = skill_gap(["python", "git"], job)
        assert sorted(gap.matching + gap.missing) == sorted(job.skills)
    assert skill_gap(["python", "sql", "excel"], get_job("J01")).missing == []
