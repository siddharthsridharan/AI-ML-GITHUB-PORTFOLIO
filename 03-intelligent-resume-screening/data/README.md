# Data

`sample/screening_example.json` contains one job and five resumes. All of them are **fictional** and were written for this demo. They include cases that are easy to get wrong, such as a plan to learn a skill.

## Rules

- Never commit a real resume, even with the name removed.
- Use only resumes you have permission to process.
- Describe results from the fictional sample as illustrative.

Git ignores PDF, Word, Excel and CSV files, and the `labels/` folder.

## Add labels for evaluation

Save reviewer labels as `data/labels/relevance.json`, then run `python scripts/evaluate.py`. `relevant` lists the resumes that a reviewer judged suitable for the job. Each job needs at least one.

```json
[
  {
    "job": {
      "title": "Junior Data Analyst",
      "description": "Prepare weekly reports with Python.",
      "required_skills": ["python"]
    },
    "resumes": [{"id": "P01", "text": "Built reports using Python."}],
    "relevant": ["P01"]
  }
]
```

Reviewers should label resumes before seeing the scores. Otherwise, the scores may influence them.
