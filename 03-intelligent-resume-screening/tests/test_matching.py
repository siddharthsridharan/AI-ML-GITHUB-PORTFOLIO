"""Tests for ranking and evidence."""

import pytest

from resume_screening.data import load_sample
from resume_screening.errors import ScreeningError
from resume_screening.matching.ranker import rank_resumes
from resume_screening.matching.skills import find_evidence
from resume_screening.schemas import Resume


def status(text, skill, skills):
    return find_evidence(text, [skill], skills)[0].status


@pytest.fixture
def ranked(skills):
    job, resumes = load_sample()
    return rank_resumes(job, resumes, skills)


def test_misleading_example_ranks_first_but_is_unclear(ranked):
    assert ranked[0].id == "P02"
    assert {item.status for item in ranked[0].skills} == {"unclear"}
    first = next(match for match in ranked if match.id == "P01")
    assert [item.status for item in first.skills] == ["mentioned", "mentioned", "not_found"]


def test_no_resume_is_dropped(ranked):
    assert sorted(match.id for match in ranked) == ["P01", "P02", "P03", "P04", "P05"]
    assert ranked[-1].similarity == 0


def test_every_quote_is_exact(ranked):
    texts = {resume.id: resume.text for resume in load_sample()[1]}
    for match in ranked:
        assert all(quote in texts[match.id] for item in match.skills for quote in item.quotes)


@pytest.mark.parametrize(
    ("text", "skill", "expected"),
    [
        ("Used structured query language daily.", "sql", "mentioned"),
        ("No experience with Docker.", "docker", "unclear"),
        ("I haven't used Docker.", "docker", "unclear"),
        ("Currently learning React.js.", "react", "unclear"),
        ("Built a machine learning model.", "machine_learning", "mentioned"),
        ("Interested in Python. Built a Python tool.", "python", "mentioned"),
        ("Planning to learn\nPython this year.", "python", "unclear"),
        ("No experience with\nDocker", "docker", "unclear"),
        ("Interested in design\nPython project for a club", "python", "mentioned"),
        ("Wrote JavaScript.", "java", "not_found"),
    ],
)
def test_context(skills, text, skill, expected):
    assert status(text, skill, skills) == expected


def test_unknown_skill_and_repeated_ids_are_refused(job, skills):
    resume = Resume(id="P01", text="Python")
    with pytest.raises(ScreeningError, match="different ID"):
        rank_resumes(job, [resume, resume], skills)
    job.required_skills = ["juggling"]
    with pytest.raises(ScreeningError, match="Unknown skills"):
        rank_resumes(job, [resume], skills)
