# Job Recommender for Students

Match students with jobs, explain each match and suggest practice for missing skills.

> **Status: working demo with fictional jobs.** It runs locally and has not been deployed.

![Job matches](docs/images/matches.png)

## Problem

Job sites often show students long lists without saying why a job fits or what to learn next. This app ranks jobs for one student, shows the reason for each match and turns a missing skill into a small practice task.

## Example

A student lists **Python and SQL**. These are the top matches from the eight fictional jobs:

| Job | Similarity | Skills listed | Missing skills |
|---|---:|---|---|
| Junior Data Analyst | 0.270 | Python, SQL | Excel |
| NLP Engineer, Graduate | 0.147 | Python | Natural language processing, TensorFlow |
| Machine Learning Intern | 0.146 | Python | Machine learning, scikit-learn, pandas |

Platform Engineer is hidden because it has nothing in common with the profile. If the student chooses **React and Flask** instead, Web Developer becomes the top match.

Similarity is useful for ordering jobs. It is not a percentage fit.

## Features

- Ranks jobs without needing any history from the student
- Recognizes different names for a skill, such as "dashboards" and "data visualization"
- Gives reasons taken only from the job posting
- Shows missing skills and suggests a practice task for each
- Compares two jobs side by side and saves jobs for later

## How it works

```mermaid
flowchart LR
    A[Student skills and interests] --> C[Give each skill one name]
    B[Job postings] --> C
    C --> D[TF-IDF and cosine similarity]
    D --> E[Ranked jobs with reasons]
    E --> F[Missing skills]
    F --> G[Practice task]
    M[Optional local AI model] -.-> G
    E --> H[React app]
    G --> H
```

**Where AI fits:** TF-IDF ranks the jobs. An optional local AI model can only draft a practice task. It sees the skill name, not the student's profile, and cannot change the ranking. If the draft is unusable or no model is set up, the app shows a built-in task and says so.

More detail: [architecture](docs/architecture.md) and [methodology](docs/methodology.md).

## Tech stack

- **Matching:** scikit-learn (TF-IDF, cosine similarity)
- **API:** Flask, Pydantic, SQLite
- **Interface:** React, Vite
- **Optional AI:** Ollama
- **Quality:** pytest, Ruff, GitHub Actions

## Set up

Requires Python 3.12 or newer and Node.js 22 or newer. These commands are for Windows PowerShell; on macOS or Linux, activate with `source .venv/bin/activate`.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
pip install --no-deps -e .
cd frontend
npm ci
cd ..
```

## Run

```powershell
# Quick look in the terminal
python scripts/recommend.py --skills python sql

# Terminal 1: API
flask --app api.main run --port 8000

# Terminal 2: app at http://localhost:5173
cd frontend
npm run dev
```

To try AI drafts, install [Ollama](https://ollama.com), download a model with `ollama pull llama3.2:3b`, and set `OLLAMA_MODEL` to `llama3.2:3b` before starting the API. This is the only model tested. Without a graphics card, each draft took about 4 to 10 seconds.

| Endpoint | Purpose |
|---|---|
| `GET /api/health` | Check that the service is running |
| `GET /api/skills` | List known skills |
| `POST /api/jobs/recommend` | Rank jobs for a profile |
| `GET /api/jobs/<id>` | See one job |
| `POST /api/skills/gap` | Compare skills with one job |
| `POST /api/ai/learning-plan` | Get a practice task |
| `GET`, `POST /api/jobs/saved` | List or save jobs |
| `DELETE /api/jobs/saved/<id>` | Remove a saved job |

## Test

```powershell
pytest
ruff check .
```

## Results

**Not yet evaluated.** The tests check that the code works, not that the recommendations are good. To measure that, ask students to mark relevant jobs before they see the ranking, then run `python scripts/evaluate.py` for Precision@3 and Precision@5. The label format is in [data/README.md](data/README.md).

## Limitations and responsible use

- All eight jobs are fictional. Recommendation quality has **not** been measured, because no one has labelled which jobs are relevant.
- Similarity compares words. It does not measure ability or the chance of being hired.
- Longer job descriptions can lower a score, even when the same skills match.
- Only skills listed in `configs/skills.yaml` are recognized as skills.
- Student skills are self-reported and are not checked.
- AI drafts can be wrong, so check them. In one live run with Llama 3.2 3B, all 18 drafts passed the automatic checks, but at least two were bad: one used a Flask command that does not exist, and one was not about its skill. The prompt was improved using these same skills, so other skills or models may do worse.
- Saved jobs are for one person on one computer. There is no login.

Profiles are not stored, and the app does not ask for a name or contact details.

## Next steps

- Collect labels from students and measure Precision@3
- Compare the ranking with a simple count of matching skills
- Try sentence embeddings only if labelled results show that wording is a common problem

## License

Code: [MIT](LICENSE).
