import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from matcher.data_gen import (
    generate_candidates,
    generate_jobs,
    generate_outcomes,
    generate_dataset,
)


def test_candidate_count():
    candidates = generate_candidates()
    assert len(candidates) == 300


def test_job_count():
    jobs = generate_jobs()
    assert len(jobs) == 60


def test_outcome_count():
    candidates = generate_candidates()
    jobs = generate_jobs()
    outcomes = generate_outcomes(candidates, jobs)
    assert len(outcomes) == 1200


def test_dataset_counts():
    candidates, jobs, outcomes = generate_dataset()
    assert len(candidates) == 300
    assert len(jobs) == 60
    assert len(outcomes) == 1200


def test_dataset_determinism():
    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=42)
    assert run1 == run2


def test_generate_candidates_determinism():
    assert generate_candidates() == generate_candidates()


def test_generate_jobs_determinism():
    assert generate_jobs() == generate_jobs()


def test_candidate_fields_and_unique_ids():
    candidates = generate_candidates()
    required = {"candidate_id", "city", "years_exp", "raw_skills", "resume_text"}
    ids = set()
    for c in candidates:
        assert required.issubset(c.keys())
        assert isinstance(c["raw_skills"], list)
        assert isinstance(c["resume_text"], str) and c["resume_text"]
        ids.add(c["candidate_id"])
    assert len(ids) == len(candidates)


def test_job_fields_and_unique_ids():
    jobs = generate_jobs()
    required = {"job_id", "title", "required_skills", "preferred_skills", "created_at"}
    ids = set()
    for j in jobs:
        assert required.issubset(j.keys())
        assert isinstance(j["required_skills"], list)
        assert isinstance(j["preferred_skills"], list)
        ids.add(j["job_id"])
    assert len(ids) == len(jobs)


def test_outcome_fields():
    candidates = generate_candidates()
    jobs = generate_jobs()
    outcomes = generate_outcomes(candidates, jobs)
    required = {"candidate_id", "job_id", "applied_at", "shortlisted"}
    for o in outcomes:
        assert required.issubset(o.keys())
        assert o["shortlisted"] in (0, 1)
