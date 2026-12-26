# B2B Lead Research Assistant

Check company claims against source text, then let a person approve each lead.

> **Status: working demo with fictional data.** It runs locally and has not been deployed.
>
> Inspired by internship work at Ascendia Expansion Solutions LLP. This is a new demonstration project. It contains no company data, contacts or internal workflows from the internship.

![Research results](docs/images/research.png)

## Problem

Business teams need to know whether a company really offers a service and where its office is. Research lists often contain duplicates, gaps and claims with no source. This project shows the exact sentence behind every claim and stops uncertain records from being exported.

## Example

The team wants **structural engineering** companies with an office in the **United Kingdom**.

| Company | Result | Why |
|---|---|---|
| A01 | Awaiting review | Both facts have supporting text |
| A02 | Duplicate | Same domain as A01, with `www` added |
| A03 | Needs evidence | It has UK customers, but no office is stated |
| A04 | Conflict | One source says Bristol, another says Austin |
| A05 | Needs evidence | It offers payroll, not engineering |

Only A01 can be approved. Trying to approve A04 is refused.

## Features

- Quotes the exact source text for every finding
- Ignores plans and negatives, such as "we will open an office in London"
- Flags duplicates, gaps and conflicts
- Requires a named person to approve each lead
- Exports only approved leads to Excel
- Records every agent step

## How it works

```mermaid
flowchart TD
    A[Company records] --> B[Check origin]
    B --> C{Duplicate?}
    C -- Yes --> D[Mark as duplicate]
    C -- No --> E[Planner picks next check]
    E --> F[Python finds exact quotes]
    F --> E
    F --> G{Evidence}
    G -- Missing --> H[Needs evidence]
    G -- Disagrees --> I[Conflict]
    G -- Complete --> J[Human review]
    J -- Approve --> K[Excel export]
    J -- Reject --> L[Closed]
```

### What the agent can do

The agent picks which of two checks to run next. By default, simple rules make this choice. You can also use a local AI model through Ollama.

Python stays in control. It limits the steps, finds the evidence and decides the result. The planner cannot approve a lead, send a message or see company text. If the AI gives a bad answer, the rules take over.

**Is AI needed here?** Not for two fixed checks: the order does not change the result, and a test confirms this. A planner would become useful with many slow or costly checks.

More detail: [architecture](docs/architecture.md), [methodology](docs/methodology.md) and [data handling](docs/data_handling.md).

## Tech stack

- **Workflow:** Python, Pydantic, SQLite
- **API:** Flask
- **Dashboard:** Streamlit
- **Export:** openpyxl
- **Optional AI planner:** Ollama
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

To try the AI planner, install [Ollama](https://ollama.com), download a model with `ollama pull llama3.2:3b`, set `OLLAMA_MODEL` to `llama3.2:3b` before starting the API, and choose "Local AI model" in the dashboard.

| Endpoint | Purpose |
|---|---|
| `GET /api/health` | Check that the service is running |
| `GET /api/research/options` | List available services and countries |
| `POST /api/research/start` | Start a research run |
| `GET /api/research/<id>` | Get totals for a run |
| `GET /api/leads?run_id=` | List leads |
| `GET /api/leads/<id>/evidence` | See quotes and sources |
| `POST /api/leads/<id>/approve` | Approve a lead |
| `POST /api/leads/<id>/reject` | Reject a lead |
| `GET /api/leads/export?run_id=` | Download approved leads |

## Test

```powershell
pytest
ruff check .
```

## Limitations and responsible use

- The five sample companies are fictional, and the text rules were written with them in mind. Accuracy on real company text has not been measured.
- The rules know only the phrases in `configs/research_terms.yaml`. Other wording is missed.
- Customers and products are recognised from a short list of English words. Some will be missed, and some real providers will be marked as needing evidence.
- A company with real offices in two countries is marked as a conflict.
- Finding a quote shows what a source says. It does not prove the source is correct.
- Duplicates are found by exact domain or cleaned name, and only within one run.
- The optional AI planner adds no value yet. In three live runs with Llama 3.2 3B, it chose the same order as the rules every time and gave the same results, but took about 8 seconds instead of a fraction of a second. Both checks always run, so the order cannot change the result.
- There is no login, so a reviewer's name is not verified. Run it only on your own computer.

This project does not search the web, scrape sites, collect personal contact details or send messages.

## Next steps

- Measure accuracy on company text labelled by independent reviewers
- Give the AI planner a real choice, such as when to look for more evidence
- Find duplicates across earlier runs

## License

Code: [MIT](LICENSE).
