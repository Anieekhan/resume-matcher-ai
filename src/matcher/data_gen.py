import json
import os
import random
from datetime import datetime, timedelta

_CITIES = ["Lahore", "Karachi", "Islamabad", "Faisalabad", "Rawalpindi"]

_SKILLS_VARIANTS = [
    "Python", "python ", "NodeJS", "Node.js", "ML", "Machine Learning",
    "JavaScript", "React", "SQL", "AWS", "Docker", "Kubernetes",
    "Java", "C++", "Go", "Ruby", "TypeScript", "Vue.js",
]

_JOB_TITLES = [
    "Software Engineer", "Data Scientist", "DevOps Engineer",
    "Frontend Developer", "Backend Developer", "ML Engineer",
]

_COMPANIES = [
    "TechSolutions", "DataSystems", "CloudWorks", "NetCore",
    "WebBuilders", "AppLabs", "SecureIT", "DevHub",
]

_EDUCATION_LEVELS = ["High School", "Bachelors", "Masters", "PhD"]


def _build_resume_text(rng, years_exp, raw_skills):
    skill_line = ", ".join(raw_skills)
    if years_exp <= 1:
        summary = "Recent graduate with foundational knowledge and academic projects."
    else:
        summary = f"{years_exp} years of experience building software systems."
    return f"{summary} Skills: {skill_line}. Education: {rng.choice(_EDUCATION_LEVELS)}."


def _generate_candidates(rng, n=300):
    candidates = []
    for i in range(n):
        candidate_id = f"C{i + 1:04d}"
        city = rng.choice(_CITIES)
        if rng.random() < 0.15:
            years_exp = rng.randint(0, 1)
            raw_skills = rng.sample(_SKILLS_VARIANTS, rng.randint(1, 2))
        else:
            years_exp = rng.randint(0, 15)
            raw_skills = rng.sample(_SKILLS_VARIANTS, rng.randint(2, 6))
        resume_text = _build_resume_text(rng, years_exp, raw_skills)
        candidates.append({
            "candidate_id": candidate_id,
            "city": city,
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": resume_text,
        })
    return candidates


def _generate_jobs(rng, n=60):
    jobs = []
    start = datetime(2024, 1, 1)
    for i in range(n):
        job_id = f"J{i + 1:03d}"
        title = rng.choice(_JOB_TITLES)
        required_skills = rng.sample(_SKILLS_VARIANTS, rng.randint(2, 5))
        preferred_skills = rng.sample(_SKILLS_VARIANTS, rng.randint(1, 4))
        created_at = (start + timedelta(days=rng.randint(0, 365))).isoformat()
        jobs.append({
            "job_id": job_id,
            "title": title,
            "required_skills": required_skills,
            "preferred_skills": preferred_skills,
            "created_at": created_at,
        })
    return jobs


def _generate_outcomes(rng, candidates, jobs, n=1200):
    candidate_ids = [c["candidate_id"] for c in candidates]
    job_ids = [j["job_id"] for j in jobs]
    start = datetime(2024, 1, 1)
    end = start + timedelta(days=180)
    delta = (end - start).days
    outcomes = []
    for _ in range(n):
        applied_at = (start + timedelta(days=rng.randint(0, delta))).isoformat()
        outcomes.append({
            "candidate_id": rng.choice(candidate_ids),
            "job_id": rng.choice(job_ids),
            "applied_at": applied_at,
            "shortlisted": rng.randint(0, 1),
        })
    return outcomes


def generate_dataset(seed=42):
    rng = random.Random(seed)
    candidates = _generate_candidates(rng, 300)
    jobs = _generate_jobs(rng, 60)
    outcomes = _generate_outcomes(rng, candidates, jobs, 1200)
    return candidates, jobs, outcomes


def generate_candidates(n=300):
    rng = random.Random(42)
    return _generate_candidates(rng, n)


def generate_jobs(n=60):
    rng = random.Random(42)
    return _generate_jobs(rng, n)


def generate_outcomes(candidates, jobs, n=1200):
    rng = random.Random(42)
    return _generate_outcomes(rng, candidates, jobs, n)


def _write_jsonl(path, records):
    with open(path, "w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record, sort_keys=True) + "\n")


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    data_dir = os.path.join(base_dir, "data", "synthetic")
    os.makedirs(data_dir, exist_ok=True)

    candidates, jobs, outcomes = generate_dataset()

    _write_jsonl(os.path.join(data_dir, "candidates.jsonl"), candidates)
    _write_jsonl(os.path.join(data_dir, "jobs.jsonl"), jobs)
    _write_jsonl(os.path.join(data_dir, "outcomes.jsonl"), outcomes)

    print(
        f"Wrote {len(candidates)} candidates, {len(jobs)} jobs, "
        f"{len(outcomes)} outcomes to {data_dir}"
    )
