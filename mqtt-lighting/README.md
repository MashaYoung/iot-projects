# MQTT Lighting

Подписчик MQTT для управления освещением: команда `1` включает свет, команда `0` выключает.

## Быстрый запуск

```bash
docker compose up --build
```

Стек поднимает брокер Mosquitto, подписчик и демонстрационный публикатор. В логах появятся команды `1` и `0`.

Ручная отправка команды:

```bash
docker compose exec broker mosquitto_pub -h localhost -t lamp/cmd -m 1
docker compose exec broker mosquitto_pub -h localhost -t lamp/cmd -m 0
```

## Переменные окружения

- `MQTT_HOST`: адрес брокера, по умолчанию `broker` в compose.
- `MQTT_PORT`: порт брокера, по умолчанию `1883`.
- `MQTT_TOPIC`: топик команд, по умолчанию `lamp/cmd`.
- `MQTT_USER` и `MQTT_PASS`: логин и пароль при необходимости.

## Локальная проверка без брокера

```bash
python mqtt_lighting.py --demo
```
