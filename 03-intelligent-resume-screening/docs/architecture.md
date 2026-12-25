# Architecture

| Location | Responsibility |
|---|---|
| `src/resume_screening/reading` | Read files and remove contact details |
| `src/resume_screening/matching` | Find skill sentences and rank resumes |
| `src/resume_screening/export` | Create Excel and CSV files |
| `src/resume_screening/evaluation` | Precision@K and Recall@K |
| `api` | Flask API |
| `frontend` | Streamlit dashboard |
| `configs/skills.yaml` | Known skills and their other names |

## Main decisions

- **Nothing is stored on the server.** The API has no database. The dashboard keeps text and decisions in the browser session until it ends.
- **Files are checked by content, not name.** Size, page count and unpacked size are limited. Locked, damaged and scanned files get a clear message.
- **The dashboard calls the API.** All matching happens in one place.
- **pypdf reads PDFs.** Its BSD license fits this project's MIT license.
- **File names stay in the dashboard.** The API sees only IDs such as P01.
