# B2B Lead Research Pipeline

Organize company records into scored, deduplicated leads ready for human review.

> **Status: project skeleton (Milestone A).** The structure, configuration and health-check endpoint work. Data processing, models, evaluation and GenAI features are not implemented. No model has been trained.

> Inspired by internship work at Ascendia Expansion Solutions LLP. This is a new demonstration project and contains no company data, contacts or internal workflows.

## Problem and intended users

Company research often produces spreadsheets with duplicate names, missing fields and unclear sources. This project aims to clean supplied company records, flag uncertain ones and export reviewed leads. It is intended for business development teams that need organized and traceable research.

## Planned features

- Imports from supplied CSV files or explicitly permitted sources
- Company name and location normalization
- Duplicate detection with evidence
- Industry classification
- Completeness and confidence scores
- Human review before Excel export

## Architecture

```mermaid
flowchart LR
    A[Supplied CSV or permitted source] --> B[Check source policy]
    B --> C[Extract and normalize]
    C --> D[Validate formats]
    D --> E[Remove duplicates]
    E --> F[Classify industry]
    F --> G[Score lead]
    G --> H[Human review]
    H --> I[Excel export]
```

See [docs/architecture.md](docs/architecture.md) for what each part does.

## Data

No company or contact data is included. Never commit real leads. See [data/README.md](data/README.md).

## Tech stack

- **Data and ML:** pandas, NumPy, scikit-learn
- **Matching and validation:** RapidFuzz, phonenumbers, email-validator
- **Export:** openpyxl
- **API:** FastAPI, Pydantic
- **Interface:** Streamlit
- **Quality:** pytest, Ruff, GitHub Actions

## Setup

Requires Python 3.12 or newer. Commands are for Windows PowerShell; on macOS or Linux, activate with `source .venv/bin/activate`.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

For the exact pinned versions, run `pip install -r requirements-dev.txt` and then `pip install --no-deps -e .`.

## Run

```powershell
# Terminal 1: API at http://localhost:8000/api/health
uvicorn api.main:app --reload

# Terminal 2: interface at http://localhost:8501
streamlit run frontend/streamlit_app.py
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

- Format checks do not prove that an email address or phone number works.
- Automatic matching can merge different companies or miss duplicates.
- Confidence scores depend on rules chosen for this project.
- Users must follow privacy, marketing and source rules that apply to them.

## Roadmap

- [x] **A:** skeleton, environment and planned data contract
- [ ] **B:** exploratory analysis, preprocessing and baseline
- [ ] **C:** advanced methods, evaluation and explainability
- [ ] **D:** API, interface and optional GenAI feature
- [ ] **E:** full tests, documentation and final review

## License

Code: [MIT](LICENSE). Datasets keep their own licenses.
