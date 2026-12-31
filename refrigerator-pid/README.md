# Refrigerator PID

Симуляция холодильника с ПИД-регулятором мощности компрессора и тепловым балансом камеры.

## Логика

- Уставки: 1, 2, 5 и 8 C.
- ПИД-регулятор ограничивает мощность компрессора значением 70 Вт.
- Модель учитывает теплопередачу через стенки и открытую дверь.

## Запуск в Docker

```bash
docker build -t refrigerator-pid .
docker run --rm refrigerator-pid
```

Свои параметры:

```bash
docker run --rm refrigerator-pid python refrigerator_pid.py --setpoint 8 --door-open-step 30
```

## Локальный запуск

```bash
python refrigerator_pid.py --setpoint 5
```
