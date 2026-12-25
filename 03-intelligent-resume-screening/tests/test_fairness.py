"""Tests that details unrelated to the job do not change a score.

These cover direct effects only. They do not show that the system is fair.
"""

import pytest

from resume_screening.matching.ranker import rank_resumes
from resume_screening.schemas import Resume

WORK = "Built reports using Python and queried records with SQL."
CHANGES = [
    "Priya Example\n",
    "John Q. Example-Smith\n",
    "She led the women's chess club.\n",
    "He led the men's chess club.\n",
    "Born in 1970. Married with two children.\n",
    "Volunteered at a mosque.\n",
    "Volunteered at a temple.\n",
]


@pytest.mark.parametrize("extra", CHANGES)
def test_added_detail_does_not_change_score(job, skills, extra):
    resumes = [Resume(id="P01", text=WORK), Resume(id="P02", text=extra + WORK)]
    first, second = rank_resumes(job, resumes, skills)
    assert first.similarity == second.similarity
    assert first.skills == second.skills
