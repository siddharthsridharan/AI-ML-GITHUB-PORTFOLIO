# Limitations

- All eight jobs are fictional. Recommendation quality has **not** been measured, because no one has labelled which jobs are relevant.
- Similarity compares words. It does not measure ability or the chance of being hired.
- Longer job descriptions can lower a score, even when the same skills match.
- Only skills listed in `configs/skills.yaml` are recognized as skills.
- Student skills are self-reported and are not checked.
- AI drafts can be wrong, so check them. In one live run with Llama 3.2 3B, all 18 drafts passed the automatic checks, but at least two were bad: one used a Flask command that does not exist, and one was not about its skill. The prompt was improved using these same skills, so other skills or models may do worse.
- Saved jobs are for one person on one computer. There is no login.
