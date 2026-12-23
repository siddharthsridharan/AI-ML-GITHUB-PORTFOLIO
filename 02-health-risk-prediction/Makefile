.PHONY: install lint test api frontend download-data train evaluate build-rag-index

install:
	python -m pip install -e ".[dev]"

lint:
	ruff check .
	ruff format --check .

test:
	pytest

api:
	uvicorn api.main:app --reload

frontend:
	streamlit run frontend/streamlit_app.py

download-data:
	python scripts/download_data.py

train:
	python scripts/train.py

evaluate:
	python scripts/evaluate.py

build-rag-index:
	python scripts/build_rag_index.py
