# ---------- Stage 1: builder ----------
FROM python:3.13-slim AS builder
WORKDIR /build
COPY requirements.txt .
COPY etl_framework/dist/*.whl ./wheels/
RUN python -m venv /opt/venv \
 && /opt/venv/bin/pip install --no-cache-dir -r requirements.txt ./wheels/*.whl

# ---------- Stage 2: prod ----------
FROM python:3.13-slim AS prod
RUN useradd --create-home --uid 10001 etl
COPY --from=builder /opt/venv /opt/venv
COPY jobs/sample_job/job.py /app/job.py
ENV PATH="/opt/venv/bin:$PATH" PYTHONUNBUFFERED=1
USER 10001
ENTRYPOINT ["python", "/app/job.py"]