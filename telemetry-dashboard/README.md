# Telemetry Dashboard

Симуляция облачного дашборда телеметрии: генерация температуры и влажности, средние значения, минимумы, максимумы и проверка порогов.

## Логика

- Генерируется временной ряд температуры и влажности за указанное окно.
- Выводятся среднее, минимальное и максимальное значения по каждому измерению.
- Подсчитываются превышения порогов: температура вне 10..30 C и влажность выше 70 %.

## Запуск в Docker

```bash
docker build -t telemetry-dashboard .
docker run --rm telemetry-dashboard
```

Свои параметры:

```bash
docker run --rm telemetry-dashboard python telemetry_dashboard.py --samples 50 --window-minutes 120
```

## Локальный запуск

```bash
python telemetry_dashboard.py
```
