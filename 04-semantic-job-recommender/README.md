# Semantic Job Recommender

Recommend relevant jobs from a user profile and explain why each one matches.

> **Status: project skeleton (Milestone A).** The structure, configuration and health-check endpoint work. Data processing, models, evaluation and GenAI features are not implemented. No model has been trained.

## Problem and intended users

Keyword search can miss suitable jobs that use different wording, and it rarely explains its results. This project aims to combine text similarity with clear user preferences, then show the job fields behind each recommendation. It is intended for students and early-career job seekers.

## Planned features

- Documented job data checks
- TF-IDF baseline compared with sentence embeddings
- Hybrid ranking using skills, title, location and experience
- Reasons based on actual job fields
- User feedback signal
- Optional career assistant that cites the job fields it uses

## Architecture

```mermaid
flowchart LR
    A[Job dataset] --> B[Validate and clean]
    B --> C[TF-IDF and embedding indexes]
    U[User profile] --> D[Retrieve jobs]
    C --> D
    D --> E[Hybrid ranking]
    E --> F[Grounded reasons]
    F --> G[Flask API]
    G --> H[React interface]
    H --> I[Feedback]
    I --> E
```

See [docs/architecture.md](docs/architecture.md) for what each part does.

## Data

No data is included and no job dataset has been chosen. See [data/README.md](data/README.md).

## Tech stack

- **Retrieval and ranking:** scikit-learn, Sentence Transformers (optional extra)
- **Data:** pandas, NumPy
- **API:** Flask, Pydantic
- **Interface:** React, Vite
- **Quality:** pytest, Ruff, GitHub Actions

## Setup

Requires Python 3.12 or newer and Node.js 22 or newer. Commands are for Windows PowerShell; on macOS or Linux, activate with `source .venv/bin/activate`.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
cd frontend
npm ci
cd ..
```

For the exact pinned versions, run `pip install -r requirements-dev.txt` and then `pip install --no-deps -e .`.

Optional extras, only needed for later milestones:

```powershell
pip install -e ".[embeddings]"   # sentence-embedding retrieval
```

## Run

```powershell
# Terminal 1: API at http://localhost:8000/api/health
flask --app api.main run --port 8000

# Terminal 2: interface at http://localhost:5173
cd frontend
npm run dev
```

## Test

```powershell
pytest
ruff check .
```

Skipped tests describe planned behaviour that is not built yet.

## Results

Not yet evaluated. This section will compare each model with the baseline using measured results.

## Screenshots

None yet. They will be added once the interface works.

## Limitations and responsible use

- Recommendations depend on how complete and current the job dataset is.
- A match does not mean the user is qualified or will be hired.
- Feedback can narrow recommendations and repeat existing preferences.
- Offline metrics may not reflect real user satisfaction.

## Roadmap

- [x] **A:** skeleton, environment and planned data contract
- [ ] **B:** exploratory analysis, preprocessing and baseline
- [ ] **C:** advanced methods, evaluation and explainability
- [ ] **D:** API, interface and optional GenAI feature
- [ ] **E:** full tests, documentation and final review

## License

Code: [MIT](LICENSE). Datasets keep their own licenses.
