# Model Card: Intelligent Resume Screening

**Status:** no model has been trained. Unknown fields are left as "Not yet available".

| Field | Value |
|---|---|
| Intended use | Demonstrating explainable resume matching with human review |
| Out-of-scope use | Automatic rejection or hiring decisions without human review |
| Training data | Not yet available |
| Evaluation data | Not yet available |
| Metrics | Not yet evaluated |
| Known failure modes | Not yet available |

## Limitations

- Scores are decision support. The system must never reject a candidate automatically.
- Unusual layouts and scanned PDFs may be parsed poorly.
- Text can reveal protected characteristics indirectly, even after redaction.
- A fairness audit on a small sample cannot prove that a system is fair.
