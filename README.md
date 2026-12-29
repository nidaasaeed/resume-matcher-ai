# Resume Matcher AI

A Python-based AI resume matching project with reproducible synthetic datasets.

## Week 1: Repository Bootstrap

- 300 synthetic candidates
- 60 synthetic job postings
- 1,200 application outcomes
- Six months of timestamps
- Fixed random seed: 42

## Setup

### 1. Create and activate a virtual environment

    python -m venv .venv
    .venv\Scripts\activate

### 2. Install dependencies

    pip install -r requirements.txt

### 3. Generate data and run tests

    python src/matcher/data_gen.py
    python -m pytest -v

## Expected Output

    Random seed: 42
    Candidates: 300
    Job postings: 60
    Application outcomes: 1200
    Dataset generated successfully.

## Dataset

Generated JSONL files are stored in data/synthetic/.

- candidates.jsonl: Candidate profiles and resume text.
- jobs.jsonl: Job titles and skill requirements.
- outcomes.jsonl: Application timestamps and shortlist labels.

The dataset includes inconsistent skill casing, whitespace,
skill aliases, varied experience levels and sparse graduate profiles.

## Reproducibility

The generator uses a fixed seed and fixed date range.
Tests verify identical outputs, record counts, valid references
and application timestamps.

## Privacy and Security

All records are synthetic. No real resumes, personal information
or API credentials are required.

## Project Roadmap

- Week 1: Repository setup and synthetic data
- Week 2: Skill normalization
- Week 3: Hybrid matching and FastAPI
- Week 4: Fairness and prompt guardrails
