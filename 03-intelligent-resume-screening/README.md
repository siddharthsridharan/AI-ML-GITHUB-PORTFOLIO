# Resume Screening Assistant

Compare resumes with a job description, see the text behind each match and keep a person in charge of every decision.

> **Status: working demo with fictional resumes.** It runs locally and has not been deployed. Ranking quality has not been measured on real applications.

![Ranked resumes with a warning about the top result](docs/images/results.png)

## Problem

Reading many resumes takes time, but a keyword score can mislead. Someone who writes "Planning to learn Python" can score higher than someone who has used it. This project ranks resumes, then shows the exact sentences so a reviewer can spot the difference.

## Example

The fictional job asks for **Python, SQL and Excel**.

| Resume | Similarity | What the text says |
|---|---:|---|
| P02 | 0.633 | "Planning to learn Python, SQL and Excel this year." |
| P01 | 0.492 | Used Python for reports and SQL for event records |
| P03 | 0.452 | Used structured query language (SQL) and spreadsheets (Excel) |
| P04 | 0.269 | "No experience with SQL." |
| P05 | 0.000 | No words in common with the job |

**P02 has the highest score but shows no experience.** The dashboard keeps the original score, marks all three skills as unclear and tells the reviewer to check. These figures come from made-up resumes and only illustrate the method.

## Features

- Reads PDF and Word files without saving them
- Removes emails, phone numbers, links and labelled personal details
- Recognises different names for a skill, such as "structured query language"
- Separates clear mentions from plans and gaps
- Compares two resumes side by side
- Requires a name and reason for every decision
- Exports reviewed results to Excel or CSV

## How it works

```mermaid
flowchart TD
    A[PDF or Word file] --> B[Check file and read text]
    B --> C[Remove contact details]
    C --> D[TF-IDF similarity]
    J[Job description] --> D
    C --> E[Find skill sentences]
    J --> E
    D --> F[Ranked list with quotes]
    E --> F
    F --> G[Person decides]
    G --> H[Excel or CSV]
```

**TF-IDF** gives rare words more weight. **Cosine similarity** then measures how closely two texts use the same words. The project uses no deep learning or generative AI, so every match can be traced to words in the text.

More detail: [architecture](docs/architecture.md), [methodology](docs/methodology.md) and [responsible use](docs/responsible_use.md).

## Tech stack

- **Matching:** scikit-learn
- **File reading:** pypdf, python-docx
- **API:** Flask, Pydantic
- **Dashboard:** Streamlit
- **Export:** openpyxl
- **Quality:** pytest, Ruff, GitHub Actions

## Set up

Requires Python 3.12 or newer. These commands are for Windows PowerShell; on macOS or Linux, activate with `source .venv/bin/activate`.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
pip install --no-deps -e .
```

## Run

```powershell
# Quick look in the terminal
python scripts/run_demo.py

# Terminal 1: API
flask --app api.main run --port 8000

# Terminal 2: dashboard at http://localhost:8501
streamlit run frontend/streamlit_app.py
```

| Endpoint | Purpose |
|---|---|
| `GET /api/health` | Check that the service is running |
| `GET /api/skills` | List known skills |
| `GET /api/sample` | Get the fictional job and resumes |
| `POST /api/resumes/upload` | Read one file and remove contact details |
| `POST /api/resumes/match` | Rank resumes and return the evidence |
| `POST /api/resumes/export` | Download reviewed results |

## Test

```powershell
pytest
ruff check .
```

## Evaluation

**Not yet evaluated.** Precision@K and Recall@K are ready to use, but they need resumes that independent reviewers have marked as relevant. No labels have been invented. See [data/README.md](data/README.md) for the format.

## Limitations and responsible use

- Similarity compares words. It does not measure ability or predict job performance.
- "Mentioned" means only that a sentence names the skill. The reviewer must judge what it shows.
- Plans and gaps are found with a short list of English words. Some will be missed, and some real experience will be marked unclear.
- Only the skills in `configs/skills.yaml` are recognised.
- Names in a heading are not removed, because they cannot be found reliably. They do not affect the score unless the same word is in the job description.
- Text can still hint at gender, age, religion or background. The tests cover a few direct cases and do not prove the system is fair.
- Scanned PDFs are refused, and unusual layouts may be read in the wrong order.
- There is no login. Run it only on your own computer, with resumes you have permission to use.

Every resume stays in the list, whatever its score. The project never rejects anyone automatically.

## Next steps

- Measure ranking quality with labels from independent reviewers
- Compare TF-IDF with a model that understands meaning
- Test the plan and gap rules on text they were not written for

## License

Code: [MIT](LICENSE).
