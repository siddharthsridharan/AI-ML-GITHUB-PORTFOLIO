# Data

`sample/companies.json` contains **five fictional companies** made for this demo. They do not exist. Their websites use `.example`, a web ending reserved for examples.

| Field | Meaning |
|---|---|
| `id` | Unique ID within the file |
| `name`, `website` | Company name and web address |
| `origin` | Where the record came from; it must be listed in `configs/permitted_sources.yaml` |
| `sources` | Source text, each with its own ID |

There are no fields for people, email addresses or phone numbers. Records with unknown fields are refused.

`processed/` holds the local database. Git ignores its contents.

Never commit real leads, contact details or internship records.
