# Methodology

1. **Skill names.** Known names for a skill are replaced with one ID. "sklearn" and "scikit-learn" become the same word.
2. **Vocabulary.** TF-IDF learns words from the job titles, descriptions and skills. Words found in many jobs count for less.
3. **Profile.** The student's skills and interests are placed in the same vocabulary. Each chosen skill counts once.
4. **Ranking.** Cosine similarity compares the profile with each job. Jobs with a score of 0 are hidden.
5. **Reasons.** The app lists the job skills the student chose and any other shared words.
6. **Gap.** Missing skills are the job's skills minus the student's skills.

## Why content-based matching?

It uses only the profile and the jobs, so it works for a student with no history. Collaborative filtering would need data on what many students chose.

## Evaluation plan

Ask students to mark relevant jobs before they see the ranking. Report Precision@3 and Precision@5 with the number of students. Compare with a simple baseline that counts matching skills. This has not been done yet.
