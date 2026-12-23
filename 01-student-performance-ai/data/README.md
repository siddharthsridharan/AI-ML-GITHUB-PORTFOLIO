# Data

**Status:** no data is included in this repository.

## Proposed source

[UCI Student Performance](https://archive.ics.uci.edu/dataset/320/student+performance). Confirm the license and required citation on the source page before downloading.

## Planned contract

| Group | Examples | Notes |
|---|---|---|
| Student and family | age, parental education | Review sensitive fields before use |
| School behaviour | absences, study time, past failures | Candidate features |
| Earlier grades | G1, G2 | Closely related to the final grade; report results with and without them |
| Target source | G3 | Used only to define the target category, never as a feature |

The category thresholds have not been decided. Record them in `configs/config.yaml` before training.

## Folders

- `raw/`: original files, never edited
- `processed/`: generated files

Git ignores the contents of both folders.
