# Runs the API only. Mount the trained model: -v ./artifacts:/app/artifacts
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt pyproject.toml README.md ./
RUN pip install --no-cache-dir -r requirements.txt
COPY src ./src
COPY api ./api
COPY configs ./configs
COPY reports ./reports
RUN pip install --no-cache-dir --no-deps -e .
RUN useradd --create-home appuser
USER appuser
EXPOSE 8000
CMD ["python", "-m", "waitress", "--listen=0.0.0.0:8000", "api.main:app"]
