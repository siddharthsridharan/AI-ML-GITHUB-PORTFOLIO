# Data handling

## Allowed

- CSV files the user has permission to process
- Sources listed in `configs/permitted_sources.yaml` after their terms are reviewed
- Synthetic demo records that are clearly labelled

## Not allowed

- Real leads or internship records in Git
- Data from behind a login, or collected against a site's rules
- Bypassing rate limits or access controls
- Describing a contact as verified after only a format check

## Requirements for the planned system

- Record the source of every company.
- Collect only the business fields that are needed.
- Support correction and deletion requests.
- Export only records approved by a person.

These requirements guide the work ahead. They are not all implemented yet.
