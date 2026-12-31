# Climate Control

Симуляция измерителя микроклимата на ESP32 и DHT22: контроль температуры и влажности, светодиоды, журнал измерений.

## Логика

- Допустимая температура: от 10.0 до 30.0 C.
- Допустимая влажность: не выше 70.0 %.
- Аварийный режим включает красный светодиод и выводит сообщение о превышении лимитов.

## Запуск в Docker

```bash
docker build -t climate-control .
docker run --rm climate-control
```

Выбор сценария:

```bash
docker run --rm climate-control python climate_control.py --scenario alarm
```

## Локальный запуск

```bash
python climate_control.py --scenario mixed
```
