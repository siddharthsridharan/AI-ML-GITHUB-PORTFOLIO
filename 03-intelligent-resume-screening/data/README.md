# Data

**Status:** no data is included in this repository.

## Rules

- Never commit a real resume, even with the name removed.
- Any future samples must be synthetic, clearly labelled and approved for this project.
- Results from synthetic samples must be described as illustrative.

## Planned contract

| Item | Format | Notes |
|---|---|---|
| Resume | PDF or DOCX | Parsed into the `ParsedResume` schema |
| Job description | Text | Parsed into the `JobDescription` schema |
| Relevance label | CSV | Human judgement used to evaluate ranking |

## Folders

- `sample_resumes/`, `sample_jobs/`: empty and ignored by Git
- `relevance_labels/`: format for human relevance labels

To commit approved synthetic samples later, change the matching rule in `.gitignore`.
