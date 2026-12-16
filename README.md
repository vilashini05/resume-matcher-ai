# Smart Resume-to-Job Matching Assistant

A Python-based AI/ML project that generates synthetic candidate profiles, job postings, and application outcomes for developing and evaluating a resume-to-job matching system.

## Project Overview

This project is designed to match candidate resumes with suitable job postings using machine learning and text similarity techniques.

The initial stage focuses on generating realistic, reproducible synthetic datasets for development and testing.

**Important:** All generated candidate and job information is synthetic. No real personal CVs or sensitive information are used.

## Technologies Used

- Python 3.12
- FastAPI
- Pydantic
- Scikit-learn
- Pytest
- JSONL

## Dataset

The project generates three synthetic datasets:

| Dataset | Records | Description |
|---|---:|---|
| Candidates | 300 | Candidate profiles, skills, experience, and resume text |
| Jobs | 60 | Job titles, required skills, and preferred skills |
| Applications | 1,200 | Candidate-job applications and shortlist outcomes |

Dataset files are stored in `data/synthetic/`.

### Dataset Features

**Candidates**
- candidate_id
- city
- years_exp
- raw_skills
- resume_text

**Jobs**
- job_id
- title
- required_skills
- preferred_skills
- created_at

**Applications**
- candidate_id
- job_id
- applied_at
- shortlisted

The generated dates cover January to June 2026. Skill data includes variations in capitalization, whitespace, and aliases.

## Project Structure

```text
resume-matcher-ai/
│
├── src/
│   └── matcher/
│       ├── __init__.py
│       ├── data_gen.py
│       ├── taxonomy/
│       ├── ranking/
│       ├── safety/
│       └── api/
│
├── tests/
│   └── test_data_gen.py
│
├── data/
│   └── synthetic/
│       ├── candidates.jsonl
│       ├── jobs.jsonl
│       └── applications.jsonl
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup Instructions

### Step 1: Clone the repository

```bash
git clone https://github.com/vilashini05/resume-matcher-ai.git
cd resume-matcher-ai
```

### Step 2: Create a virtual environment and install dependencies

Windows:

```bash
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
```

### Step 3: Generate the synthetic dataset

```bash
python src\matcher\data_gen.py
```

Generated JSONL files will be saved in `data/synthetic/`.

## Run Tests

Run the following command from the project root:

```bash
python -m pytest tests/test_data_gen.py -v