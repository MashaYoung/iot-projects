FROM python:3.12.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY climate_control.py /app/climate_control.py
RUN useradd --create-home --uid 10001 appuser
USER appuser

CMD ["python", "-u", "climate_control.py"]
