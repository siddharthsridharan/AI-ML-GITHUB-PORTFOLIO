# Methodology

## Similarity

1. Replace each known skill name with one ID, so "SQL" and "structured query language" match.
2. Keep only words that appear in the job title, description or required skills.
3. Weight the words with TF-IDF, using the job and all resumes in the batch.
4. Measure cosine similarity between the job and each resume.

Step 2 means that a name or hobby cannot change a score unless the same word is in the job description. Because of step 3, a score can change when the batch changes. Compare scores only within one batch.

## Skill evidence

| Status | Meaning |
|---|---|
| Mentioned | At least one sentence part names the skill without a warning word |
| Unclear | Every sentence part that names it also has a word such as "planning", "no" or "without" |
| Not found | No sentence names it |

The status never changes the score. The dashboard warns the reviewer when a resume with unclear skills ranks above one with more clear mentions.

A sentence is split where it turns, for example at "but" or before "no" or "planning". In "I used Python in production but plan to learn SQL", Python is mentioned and SQL is unclear. A part that names no known skill stays with its neighbour, so "Python, but no professional experience" is still unclear.

PDFs often break a sentence over two lines. Lines that clearly continue are read together, so "Planning to learn" is not separated from "Python".

## Evaluation

- **Precision@K:** the share of the first K resumes that are relevant
- **Recall@K:** the share of all relevant resumes that appear in the first K

Neither has been measured, because there are no independent labels yet. The fictional resumes were written alongside the rules, so they cannot show how well the rules work on new text.
