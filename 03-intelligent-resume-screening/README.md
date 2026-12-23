# Intelligent Resume Screening

Match resumes to a job description with explainable rankings and human review.

> **Status: project skeleton (Milestone A).** The structure, configuration and health-check endpoint work. Data processing, models, evaluation and GenAI features are not implemented. No model has been trained.

## Problem and intended users

Reading many resumes for one role is slow, and keyword filters can miss relevant experience. This project aims to rank resumes against a job description and show the evidence for each score. It is intended to support recruiters, who make every decision themselves.

## Planned features

- PDF and DOCX parsing with file checks
- Skill and experience extraction
- TF-IDF baseline compared with sentence embeddings
- Ranking measured with Precision@K, Recall@K and NDCG
- Fairness audit and removal of personal details before matching
- Optional LLM extraction with schema checks and human review

## Architecture

```mermaid
flowchart LR
    A[PDF or DOCX] --> B[Check and parse]
    B --> C[Redact personal details]
    C --> D[Extract skills and experience]
    J[Job description] --> E
    D --> E[TF-IDF or embedding match]
    E --> F[Rank and explain]
    F --> G[Flask API]
    G --> H[React interface]
    H --> I[Human review]
```

See [docs/architecture.md](docs/architecture.md) for what each part does.

## Data

No resumes or job descriptions are included. Never add a real resume to this repository. See [data/README.md](data/README.md).

## Tech stack

- **NLP and ranking:** scikit-learn, Sentence Transformers (optional extra)
- **Document parsing:** pypdf, python-docx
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
pip install -e ".[embeddings]"   # sentence-embedding matching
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

- Scores are decision support. The system must never reject a candidate automatically.
- Unusual layouts and scanned PDFs may be parsed poorly.
- Text can reveal protected characteristics indirectly, even after redaction.
- A fairness audit on a small sample cannot prove that a system is fair.

## Roadmap

- [x] **A:** skeleton, environment and planned data contract
- [ ] **B:** exploratory analysis, preprocessing and baseline
- [ ] **C:** advanced methods, evaluation and explainability
- [ ] **D:** API, interface and optional GenAI feature
- [ ] **E:** full tests, documentation and final review

## License

Code: [MIT](LICENSE). Datasets keep their own licenses.
