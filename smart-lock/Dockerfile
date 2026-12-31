FROM python:3.12.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY smart_lock.py /app/smart_lock.py
RUN useradd --create-home --uid 10001 appuser
USER appuser

CMD ["python", "-u", "smart_lock.py"]
