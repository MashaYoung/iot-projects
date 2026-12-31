FROM python:3.12.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY lighting_automation.py /app/lighting_automation.py
RUN useradd --create-home --uid 10001 appuser
USER appuser

CMD ["python", "-u", "lighting_automation.py"]
