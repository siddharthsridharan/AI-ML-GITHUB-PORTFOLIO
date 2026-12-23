# Data

**Status:** no data is included in this repository.

## Rules

- Never commit real contact details, scraped data or records from the internship.
- Any future demo records must be synthetic, clearly labelled and approved for this project.
- Use only sources allowed by their terms, robots rules and applicable law.
- Never bypass a login, rate limit or access control.

## Planned contract

| Field | Required | Notes |
|---|---|---|
| `company_name` | Yes | Original name is kept for review |
| `source` | Yes | Where the record came from |
| `industry` | No | Supplied or predicted |
| `size` | No | Kept as given by the source |
| `location` | No | Standardized separately |
| `website`, `email`, `phone` | No | Business contact details only |

The matching code definition is `src/leadgen/schemas.py`.

## Folders

- `input/`: supplied CSV files
- `processed/`: generated files
- `exports/`: Excel exports

Git ignores the contents of all three folders.
