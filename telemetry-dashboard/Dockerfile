FROM python:3.12.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY telemetry_dashboard.py /app/telemetry_dashboard.py
RUN useradd --create-home --uid 10001 appuser
USER appuser

CMD ["python", "-u", "telemetry_dashboard.py"]
