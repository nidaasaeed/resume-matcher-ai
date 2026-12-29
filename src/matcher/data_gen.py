import json
import random
from datetime import datetime, timedelta
from pathlib import Path

SEED = 42
START_DATE = datetime(2026, 1, 1)
END_DATE = datetime(2026, 6, 30, 23, 59, 59)

CITIES = [
    "Peshawar", "Islamabad", "Lahore",
    "Karachi", "Rawalpindi", "Quetta"
]

ROLES = {
    "Data Scientist": [
        "Python", "SQL", "Machine Learning",
        "Pandas", "NumPy", "Statistics"
    ],
    "ML Engineer": [
        "Python", "TensorFlow", "PyTorch",
        "Docker", "Scikit-learn", "Git"
    ],
    "Backend Developer": [
        "Python", "FastAPI", "SQL",
        "Docker", "Git", "Node.js"
    ],
    "Frontend Developer": [
        "JavaScript", "React", "HTML",
        "CSS", "TypeScript", "Node.js"
    ],
    "Data Analyst": [
        "SQL", "Excel", "Power BI",
        "Python", "Tableau", "Pandas"
    ],
    "DevOps Engineer": [
        "Docker", "Kubernetes", "Linux",
        "Git", "Jenkins", "Azure"
    ]
}

ALIASES = {
    "Python": ["Python", "python ", "PYTHON"],
    "Node.js": ["Node.js", "NodeJS", "nodejs"],
    "JavaScript": ["JavaScript", "JS", "javascript"],
    "Scikit-learn": ["Scikit-learn", "sklearn"],
    "Machine Learning": ["Machine Learning", "ML"],
    "SQL": ["SQL", "sql", "Sql"]
}


def generate_dataset(seed=SEED):
    rng = random.Random(seed)

    candidates = []
    jobs = []
    outcomes = []
    candidate_skills = {}

    role_names = list(ROLES)

    for i in range(1, 301):
        role = rng.choice(role_names)
        years = rng.choices(
            range(13),
            weights=[12, 12, 11, 10, 9, 8, 7,
                     6, 5, 4, 3, 2, 1]
        )[0]

        count = rng.randint(1, 3) if years == 0 else rng.randint(3, 6)
        skills = rng.sample(ROLES[role], count)

        raw_skills = [
            rng.choice(ALIASES.get(skill, [skill]))
            for skill in skills
        ]

        candidate_id = f"C{i:04d}"
        candidate_skills[candidate_id] = set(skills)

        resume_text = (
            f"Entry-level {role} with academic projects in "
            if years == 0 else
            f"{role} with {years} years of experience in "
        ) + ", ".join(raw_skills) + "."

        candidates.append({
            "candidate_id": candidate_id,
            "city": rng.choice(CITIES),
            "years_exp": years,
            "raw_skills": raw_skills,
            "resume_text": resume_text
        })

    for i in range(1, 61):
        role = role_names[(i - 1) % len(role_names)]
        skills = rng.sample(ROLES[role], len(ROLES[role]))

        created = START_DATE + timedelta(
            days=rng.randint(0, 120),
            seconds=rng.randint(0, 86399)
        )

        jobs.append({
            "job_id": f"J{i:03d}",
            "title": role,
            "required_skills": skills[:3],
            "preferred_skills": skills[3:5],
            "created_at": created.isoformat()
        })

    pairs = rng.sample(
        [(c, j) for c in range(300) for j in range(60)],
        1200
    )

    for candidate_index, job_index in pairs:
        candidate = candidates[candidate_index]
        job = jobs[job_index]

        created = datetime.fromisoformat(job["created_at"])
        available_seconds = int(
            (END_DATE - created).total_seconds()
        )

        applied = created + timedelta(
            seconds=rng.randint(0, available_seconds)
        )

        skills = candidate_skills[candidate["candidate_id"]]
        required = set(job["required_skills"])
        preferred = set(job["preferred_skills"])

        match = len(skills & required) / len(required)
        bonus = len(skills & preferred) * 0.05
        experience = min(candidate["years_exp"], 5) * 0.03

        probability = min(
            0.95, 0.05 + match * 0.65 + bonus + experience
        )

        outcomes.append({
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": applied.isoformat(),
            "shortlisted": int(rng.random() < probability)
        })

    return {
        "candidates": candidates,
        "jobs": jobs,
        "outcomes": outcomes
    }


def write_dataset(output_dir, seed=SEED):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    dataset = generate_dataset(seed)

    for name, records in dataset.items():
        content = json.dumps(
            records, indent=2, ensure_ascii=False
        ) + "\n"

        (output_dir / f"{name}.jsonl").write_bytes(
            (
                "\n".join(
                    json.dumps(row, ensure_ascii=False)
                    for row in records
                ) + "\n"
            ).encode("utf-8")
        )

    return dataset


if __name__ == "__main__":
    output = (
        Path(__file__).resolve().parents[2]
        / "data" / "synthetic"
    )

    dataset = write_dataset(output)

    print(f"Random seed: {SEED}")
    print(f"Candidates: {len(dataset['candidates'])}")
    print(f"Job postings: {len(dataset['jobs'])}")
    print(f"Application outcomes: {len(dataset['outcomes'])}")
    print("Dataset generated successfully.")