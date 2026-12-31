# Lighting Automation

Симуляция автоматического управления яркостью по уровню освещённости: обратная формула `100 - lux` и ручной режим.

## Логика

- В автоматическом режиме яркость равна `100 - lux`.
- При отключении автоматического режима сохраняется ручная яркость.
- Генератор освещённости выдаёт целые значения от 0 до 100.

## Запуск в Docker

```bash
docker build -t lighting-automation .
docker run --rm lighting-automation
```

Свои параметры:

```bash
docker run --rm lighting-automation python lighting_automation.py --steps 10 --manual-step 5
```

## Локальный запуск

```bash
python lighting_automation.py
```
