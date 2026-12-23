# Data

**Status:** no data is included in this repository.

## Proposed first source

[UCI Heart Disease](https://archive.ics.uci.edu/dataset/45/heart+disease). Confirm the license and required citation on the source page before downloading.

A diabetes dataset has not been chosen. `configs/conditions/diabetes.yaml` stays disabled until its source and license are documented.

## Planned contract

- Each condition has its own dataset, target definition and model. Datasets are never mixed.
- Missing values and medically impossible values are reported, not silently replaced.
- Sex and age groups are kept available for subgroup checks.
- Only public, de-identified data may be used.

## Folders

- `raw/`: original files, never edited
- `processed/`: generated files
- `knowledge_base/`: list of sources approved for the health information explainer

Git ignores the contents of `raw/` and `processed/`.
