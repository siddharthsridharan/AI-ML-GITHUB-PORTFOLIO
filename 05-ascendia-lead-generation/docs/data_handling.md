# Data handling

## Allowed

- The included fictional records
- Text you have permission to process, marked `supplied_by_user`

## Not allowed

- Real leads or internship records in Git
- Data from behind a login, or collected against a site's rules
- Personal contact details

## What the project does

- Refuses records without a permitted origin
- Refuses unknown fields, such as an email address
- Keeps the source of every quote
- Exports only leads approved by a person

It cannot detect personal details written inside source text, so check your text first. To delete all saved runs, stop the API and delete `data/processed/leads.db`.
