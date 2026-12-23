.PHONY: install lint test api frontend rank-candidates evaluate run-fairness-audit

install:
	python -m pip install -e ".[dev]"
	cd frontend && npm ci

lint:
	ruff check .
	ruff format --check .

test:
	pytest

api:
	flask --app api.main run --port 8000

frontend:
	cd frontend && npm run dev

rank-candidates:
	python scripts/rank_candidates.py

evaluate:
	python scripts/evaluate.py

run-fairness-audit:
	python scripts/run_fairness_audit.py
