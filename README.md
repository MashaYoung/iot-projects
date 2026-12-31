# IoT-проекты на Python

Собрание автономных Python-симуляций IoT-устройств и сценариев автоматизации. Каждый проект запускается в Docker.

Проекты являются программными симуляциями логики устройств и не требуют подключения реального оборудования.

## Проекты

| Папка | Что делает | Запуск |
|---|---|---|
| [`smart-lock`](smart-lock/) | Кодовый замок: проверка последовательности кнопок, реле и светодиод | `docker build -t smart-lock ./smart-lock && docker run --rm smart-lock` |
| [`climate-control`](climate-control/) | Контроль температуры и влажности, светодиодная сигнализация и журнал | `docker build -t climate-control ./climate-control && docker run --rm climate-control` |
| [`refrigerator-pid`](refrigerator-pid/) | Модель холодильника с ПИД-регулятором мощности компрессора | `docker build -t refrigerator-pid ./refrigerator-pid && docker run --rm refrigerator-pid` |
| [`mqtt-lighting`](mqtt-lighting/) | MQTT-подписчик управления освещением и демонстрационный брокер | `cd mqtt-lighting && docker compose up --build` |
| [`lighting-automation`](lighting-automation/) | Автоматическая и ручная яркость по уровню освещённости | `docker build -t lighting-automation ./lighting-automation && docker run --rm lighting-automation` |
| [`telemetry-dashboard`](telemetry-dashboard/) | Сводка телеметрии: средние, минимумы, максимумы и пороги | `docker build -t telemetry-dashboard ./telemetry-dashboard && docker run --rm telemetry-dashboard` |

## Требования

- Docker
- Python 3.12+ для локального запуска без Docker

## Проверка

```bash
python -m unittest discover -s tests -v
```

CI автоматически запускает smoke-тесты и собирает все Docker-образы.

## Структура

```
iot-projects/
├── smart-lock/
├── climate-control/
├── refrigerator-pid/
├── mqtt-lighting/
├── lighting-automation/
└── telemetry-dashboard/
```

В каждой папке есть `README.md`, исходный код на Python и `Dockerfile`. Для `mqtt-lighting` дополнительно подготовлен `docker-compose.yml` с брокером Mosquitto и демонстрационным публикатором.
