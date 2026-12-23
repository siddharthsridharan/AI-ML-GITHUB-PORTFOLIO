# Data

**Status:** no data is included in this repository.

## Source

Not chosen yet. Before downloading a dataset, record its URL, license, collection date and citation here. Do not scrape job sites that prohibit it.

## Planned contract

| Field | Required | Notes |
|---|---|---|
| `job_id` | Yes | Unique identifier |
| `title` | Yes | Job title |
| `description` | Yes | Full description |
| `skills` | No | Listed skills |
| `location` | No | City, region or remote |
| `min_experience_years` | No | Empty when the source does not say |

The matching code definition is `src/job_recommender/schemas.py`.

## Folders

- `raw/`: original files, never edited
- `processed/`: generated files
- `relevance_labels/`: format for evaluation labels

Git ignores the contents of `raw/` and `processed/`.
