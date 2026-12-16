
import json
import random
from datetime import date, timedelta
from pathlib import Path


CITIES = [
    "Chennai", "Bangalore", "Hyderabad",
    "Mumbai", "Delhi", "Coimbatore",
    "Madurai", "Pune"
]

SKILL_VARIATIONS = [
    ["Python", "python ", "PYTHON"],
    ["SQL", "sql ", "MySQL"],
    ["Machine Learning", "machine learning", "ML"],
    ["Java", "java ", "JAVA"],
    ["React", "react ", "ReactJS"],
    ["Node.js", "NodeJS", "node.js "],
    ["FastAPI", "fastapi ", "Fast API"],
    ["Pandas", "pandas ", "PANDAS"],
    ["Docker", "docker ", "DOCKER"],
    ["Scikit-learn", "sklearn", "scikit learn"],
    ["HTML", "html ", "HTML5"],
    ["CSS", "css ", "CSS3"],
    ["JavaScript", "javascript ", "JS"],
    ["Deep Learning", "deep learning", "DL"],
    ["Git", "git ", "GIT"]
]

JOB_TITLES = [
    "Python Developer",
    "AI/ML Engineer",
    "Data Scientist",
    "Backend Developer",
    "Machine Learning Engineer",
    "Full Stack Developer",
    "Software Engineer",
    "AI Engineer"
]

START_DATE = date(2026, 1, 1)
END_DATE = date(2026, 6, 30)


def generate_dataset(seed=42):
    rng = random.Random(seed)

    candidates = []

    # Generate 300 synthetic candidates
    for i in range(1, 301):
        years_exp = rng.choices(
            [0, 1, 2, 3, 4, 5, 6, 7],
            weights=[30, 20, 15, 12, 8, 7, 5, 3]
        )[0]

        skill_count = rng.randint(2, 8)
        selected_groups = rng.sample(
            SKILL_VARIATIONS, skill_count
        )

        raw_skills = [
            rng.choice(group) for group in selected_groups
        ]

        resume_text = (
            f"Candidate {i} is a synthetic "
            f"{years_exp}-year experience professional. "
            f"Skills: {', '.join(raw_skills)}."
        )

        candidates.append({
            "candidate_id": f"C{i:03d}",
            "city": rng.choice(CITIES),
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": resume_text
        })

    jobs = []

    # Generate 60 synthetic job postings
    for i in range(1, 61):
        required_count = rng.randint(3, 5)
        required_skills = [
            group[0]
            for group in rng.sample(SKILL_VARIATIONS, required_count)
        ]

        remaining_groups = [
            group for group in SKILL_VARIATIONS
            if group[0] not in required_skills
        ]

        preferred_count = rng.randint(1, 3)
        preferred_skills = [
            rng.choice(group)
            for group in rng.sample(
                remaining_groups,
                min(preferred_count, len(remaining_groups))
            )
        ]

        created_date = START_DATE + timedelta(
            days=rng.randint(0, (END_DATE - START_DATE).days)
        )

        jobs.append({
            "job_id": f"J{i:03d}",
            "title": rng.choice(JOB_TITLES),
            "required_skills": required_skills,
            "preferred_skills": preferred_skills,
            "created_at": created_date.isoformat()
        })

    applications = []

    # Generate 1,200 unique candidate-job applications
    possible_pairs = [
        (candidate["candidate_id"], job["job_id"])
        for candidate in candidates
        for job in jobs
    ]

    selected_pairs = rng.sample(possible_pairs, 1200)

    for candidate_id, job_id in selected_pairs:
        applied_date = START_DATE + timedelta(
            days=rng.randint(0, (END_DATE - START_DATE).days)
        )

        applications.append({
            "candidate_id": candidate_id,
            "job_id": job_id,
            "applied_at": applied_date.isoformat(),
            "shortlisted": rng.randint(0, 1)
        })

    return {
        "candidates": candidates,
        "jobs": jobs,
        "applications": applications
    }



def save_dataset(dataset, output_dir=None):
    if output_dir is None:
        project_root = Path(__file__).resolve().parents[2]
        output_dir = project_root / "data" / "synthetic"
    else:
        output_dir = Path(output_dir)

    output_dir.mkdir(parents=True, exist_ok=True)

    for name, records in dataset.items():
        output_file = output_dir / f"{name}.jsonl"

        with output_file.open(
            "w", encoding="utf-8", newline="\n"
        ) as file:
            for record in records:
                file.write(
                    json.dumps(
                        record,
                        ensure_ascii=False,
                        separators=(",", ":")
                    ) + "\n"
                )

        print(f"{name}: {len(records)} records saved")


if __name__ == "__main__":
    dataset = generate_dataset(seed=42)
    save_dataset(dataset)
    print("Synthetic dataset generation completed!")
