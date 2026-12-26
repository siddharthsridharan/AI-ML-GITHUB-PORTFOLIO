# AI/ML Portfolio

[![Tests](https://github.com/siddharthsridharan/AI-ML-GITHUB-PORTFOLIO/actions/workflows/ci.yml/badge.svg)](https://github.com/siddharthsridharan/AI-ML-GITHUB-PORTFOLIO/actions)

Five independent AI and machine learning projects by [Siddharth Sridharan](https://github.com/siddharthsridharan), a B.Tech Artificial Intelligence and Machine Learning student at Panimalar Engineering College, Chennai, Class of 2027.

Each project shows the reasons behind its results and says where it falls short.

> **Status:** All five are working demos that run locally. None has been deployed. They use public or clearly labelled fictional data.

## Projects

| Project | AI and ML methods | Built with |
|---|---|---|
| [Student Performance Prediction](01-student-performance-ai/) | Logistic regression, random forest, neural network, cross-validation | scikit-learn, Flask, Streamlit, Plotly |
| [Chest X-ray Image Classification](02-health-risk-prediction/) | Convolutional neural network (CNN), logistic regression | TensorFlow, Keras, Streamlit |
| [Resume Screening Assistant](03-intelligent-resume-screening/) | Text similarity (TF-IDF), skill matching with quotes | scikit-learn, Flask, Streamlit |
| [Job Recommender for Students](04-semantic-job-recommender/) | Text similarity (TF-IDF), skill gaps, optional local AI model | scikit-learn, Flask, React, SQLite |
| [B2B Lead Research Assistant](05-ascendia-lead-generation/) | Evidence checks, human approval, optional local AI planner | Flask, Streamlit, SQLite |

## What the projects found

- **Student performance:** The random forest made the same decisions as a one-line grade rule, "first grade below 9". It had the best F1 score (0.729), but the simpler rule "first grade below 10" found 18 more of the students who needed support.
- **Chest X-rays:** The CNN's balanced accuracy fell from 95.6% on validation images to 81.3% on test images. Logistic regression did slightly better on the test images, at 83.0%. This project is for education only and is not a medical tool.
- **Resume screening:** In a fictional example, the resume that says "Planning to learn Python, SQL and Excel" got the highest similarity score. The app marks those skills as unclear and asks a person to check.

## Screenshots

Select an image to open its project.

| Student performance | Chest X-rays |
|:---:|:---:|
| [<img src="01-student-performance-ai/reports/figures/model_comparison.png" width="400" alt="Student performance dashboard comparing four methods">](01-student-performance-ai/) | [<img src="02-health-risk-prediction/docs/images/results.png" width="400" alt="Chest X-ray results on validation and test images">](02-health-risk-prediction/) |
| **Resume screening** | **Job recommender** |
| [<img src="03-intelligent-resume-screening/docs/images/results.png" width="400" alt="Ranked resumes with a warning about the top result">](03-intelligent-resume-screening/) | [<img src="04-semantic-job-recommender/docs/images/matches.png" width="400" alt="Job matches with reasons and missing skills">](04-semantic-job-recommender/) |
| **Lead research** | |
| [<img src="05-ascendia-lead-generation/docs/images/research.png" width="400" alt="Company research results with evidence and status">](05-ascendia-lead-generation/) | |

## Background

- **Student performance** is based on an internship at Edufyi Tech Solutions. This is a new version built with public data, and its results are separate from the internship.
- **Chest X-rays** is a new project, separate from Siddharth's 2024 academic project on medical images.
- **Lead research** was inspired by an internship at Ascendia Expansion Solutions LLP. It contains no company data, contacts or internal workflows.

## Current limits

- Ranking quality in the resume and job projects has not been measured with human reviewers.
- The optional local AI model works in both the job and lead projects, tested with Llama 3.2 3B. Some of its practice tasks were wrong, and in lead research it gave the same results as simple rules, only slower.

## Run a project

Each project installs and runs separately. Open its README for setup, run and test commands. GitHub Actions runs every project's tests on each push to `main`.

## License

Each project includes its own MIT license.
