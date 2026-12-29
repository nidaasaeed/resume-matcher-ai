# Engineering RFC: Smart Resume-to-Job Matching Assistant

**Author:** Nida Saeed  
**Version:** 1.0  
**Status:** Proposed  
**Scale:** 50,000 candidates and 5,000 active jobs

## 1. Two-Stage Architecture Flow

The system uses a two-stage architecture to provide fast, transparent and skill-based job recommendations.

### Stage 1: Candidate Job Retrieval

- Normalize candidate skills using a canonical skill taxonomy.
- Retrieve jobs through a skill-based inverted index and precomputed vector embeddings.
- Combine skill overlap and semantic similarity.
- Return the top 100 relevant jobs.
- Target P95 retrieval latency: below 25 ms.

### Stage 2: Explainable Re-Ranking

Each retrieved job receives a score between 0 and 100:

- Mandatory skill coverage: 60 points
- Preferred skill coverage: 20 points
- Relevant experience: 10 points
- Semantic similarity: 10 points

Final Score = 60R + 20P + 10E + 10S

All component values are normalized between 0 and 1.

If 50% or more mandatory skills are missing, the final score is capped at 40/100, regardless of semantic similarity.

The system returns ranked jobs, matched skills, missing skills and score explanations.

Target P95 re-ranking latency: below 125 ms.

## 2. Canonical Skill Taxonomy Design

| Raw Skill Aliases | Canonical Skill |
|---|---|
| Vue3, Vue.js, Vue | vue |
| sklearn, scikit-learn | scikit-learn |
| Postgres, PostgreSQL | postgresql |
| NodeJS, Node.js | node.js |
| JS, JavaScript | javascript |
| Py, Python, PYTHON | python |
| ReactJS, React.js | react |
| ML, Machine Learning | machine learning |
| K8s, Kubernetes | kubernetes |
| C++, CPP | c++ |

Normalization includes trimming whitespace, case normalization, alias mapping and duplicate removal.

Mandatory skills receive higher weight because they represent core job requirements. Preferred skills improve ranking but cannot compensate for major mandatory skill gaps.

Missing preferred skills do not trigger the mandatory skill penalty. Unknown skills are preserved for future taxonomy updates.

## 3. Explainable API JSON Contract

Endpoint: POST /api/v1/match

Example response:

```json
{
  "candidate_id": "C0001",
  "job_id": "J001",
  "score": 67,
  "matched_required": [
    "python",
    "sql"
  ],
  "missing_required": [
    "scikit-learn"
  ],
  "score_breakdown": {
    "required_skills": 40,
    "preferred_skills": 10,
    "experience": 9,
    "semantic_similarity": 8,
    "mandatory_skill_cap_applied": false
  },
  "model_version": "matcher-v1.0",
  "upskilling_tip": "Learn scikit-learn to improve eligibility for this role."
}
```

Score explanations are calculated from actual matching features rather than generated as unsupported AI reasoning.

## 4. Anti-Leakage, Fairness and Fallback Policy

### Chronological Data Split

- Training: January-April 2026
- Validation: May 2026
- Testing: June 2026

Historical applications are split chronologically to prevent future information from leaking into training. Feature preprocessing is fitted only on training data. Application outcomes are labels, not scoring inputs.

### Fairness Prevention

Exclude gender, age, names, photographs, university prestige, city stereotypes and other irrelevant demographic proxies from scoring.

Rank candidates using job-relevant skills and experience. Monitor ranking quality and fairness using group-level audits where lawful, consented data is available.

### Operational SLO

- Stage 1 P95 latency: below 25 ms
- Stage 2 P95 latency: below 125 ms
- End-to-end P95 latency: below 150 ms
- Target availability: 99.9%

Precompute embeddings, cache active job features and version the taxonomy and ranking model.

### Failure Modes and Fallbacks

- Embedding failure: use skill-based inverted-index retrieval.
- ML model failure: use deterministic weighted scoring.
- LLM failure: generate explanations from predefined templates.
- Missing experience: assign zero experience points and disclose missing information.
- Missing mandatory job requirements: flag the job for review rather than assign a misleading score.

The mandatory skill cap remains active during fallback operation.

Latency, failures and fallback usage will be monitored. These SLOs are proposed targets and must be validated through load testing.
