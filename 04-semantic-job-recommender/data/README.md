# Data

`sample/jobs.json` contains **eight fictional job postings** made for this demo. The companies and jobs do not exist.

| Field | Meaning |
|---|---|
| `id` | Unique ID |
| `title`, `company`, `location`, `description` | Job details |
| `skills` | Skill IDs from `configs/skills.yaml` |

`processed/` holds the local list of saved jobs. Git ignores its contents.

## Relevance labels

No labels are included. To evaluate the ranking, create `labels/relevance.json` with choices made by people:

```json
[
  {"profile": {"skills": ["python", "sql"], "interests": ""}, "relevant": ["J01"]}
]
```

This line only shows the format. Real labels must be chosen before seeing the app's ranking.
