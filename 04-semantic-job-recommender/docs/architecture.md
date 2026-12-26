# Architecture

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

| Location | Responsibility |
|---|---|
| `configs/skills.yaml` | Skills, their other names and built-in practice tasks |
| `src/job_recommender/matching` | Recognize skills, rank jobs and find gaps |
| `src/job_recommender/learning` | Suggest practice tasks |
| `src/job_recommender/storage` | Remember saved job IDs in SQLite |
| `src/job_recommender/evaluation` | Precision@K |
| `api` | Flask API |
| `frontend` | React app |

## Choices

- **Ranking and AI are separate.** The AI model cannot affect which jobs appear.
- **The AI model sees one known skill name.** It never receives the student's text.
- **AI drafts are checked.** Drafts that claim experience, mention a resume, contain outside links or code blocks, or are only a title are refused. This check is simple and can miss problems, so drafts are labelled.
- **Profiles are not stored.** Only saved job IDs are kept.
