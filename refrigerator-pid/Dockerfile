FROM python:3.12.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY refrigerator_pid.py /app/refrigerator_pid.py
RUN useradd --create-home --uid 10001 appuser
USER appuser

CMD ["python", "-u", "refrigerator_pid.py"]
