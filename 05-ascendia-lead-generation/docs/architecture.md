# Architecture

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

| Location | Responsibility |
|---|---|
| `src/leadgen/sources` | Load records and check their origin |
| `src/leadgen/evidence` | Find duplicates and exact quotes |
| `src/leadgen/agent/planner.py` | Choose the next check |
| `src/leadgen/agent/workflow.py` | Limit steps and decide the result |
| `src/leadgen/storage` | Save runs and human decisions in SQLite |
| `src/leadgen/export` | Create the Excel file |
| `api` | Flask API |
| `frontend` | Streamlit dashboard |

## Safety choices

- **The planner only returns a name from a list.** Anything else is refused and the rules take over.
- **The planner never sees company text.** Instructions hidden in a source cannot reach the AI model.
- **There is a step limit.** An unfinished check leads to "not enough evidence", never approval.
- **Approval is checked in the database update.** Two reviewers cannot both decide on one lead.
- **Export checks approval again.** Text that looks like an Excel formula is made harmless.
