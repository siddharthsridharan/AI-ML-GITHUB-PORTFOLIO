# Data

No data files are included in this repository. Run `python scripts/download_data.py` to download them.

| Item | Detail |
|---|---|
| Source | [UCI Student Performance](https://archive.ics.uci.edu/dataset/320/student+performance) |
| Citation | P. Cortez (2008), https://doi.org/10.24432/C5TG7T |
| License | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| File used | `student-por.csv`: 649 students, 33 columns, no missing values |
| Change made | A yes/no target is created from the final grade |

The script checks the file's SHA-256 checksum, so a changed file is rejected.

## Columns used

| Column | Role | Reason |
|---|---|---|
| `G1` | Input | First-period grade, known when the prediction is made |
| `failures` | Input | Past class failures (0 to 3), known when the prediction is made |
| `G3` | Target only | Final grade; below 10 is the group of interest |
| `G2` | Blocked | Second-period grade, known only later |
| `absences` | Blocked | Full-year total, known only later |

The other columns are not used. Some, such as sex and family background, are sensitive.

`raw/` holds the download and `processed/` is reserved for generated files. Git ignores the contents of both.
