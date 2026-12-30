# Resume Matcher AI

AI-powered resume matching pipeline that generates synthetic candidate and job
data for matching and scoring.

## Local Setup

1. Create a virtual environment: `python -m venv .venv` then activate it: `.venv\Scripts\activate`
2. Install dependencies: `pip install -r requirements.txt`
3. Generate data and run tests: `python src/matcher/data_gen.py` and `python -m pytest -q`

## Sample Output

Running the generator writes JSONL files to `data/synthetic/`:
- `candidates.jsonl` — 300 records
- `jobs.jsonl` — 60 records
- `outcomes.jsonl` — 1200 records
