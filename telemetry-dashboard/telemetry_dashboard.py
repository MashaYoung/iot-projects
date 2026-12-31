"""Python simulation of an IoT telemetry dashboard.

Generates temperature and humidity samples and calculates the same
summary values that are shown in Grafana panels backed by InfluxDB.
"""

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass
class Sample:
    time: datetime
    temperature: float
    humidity: float


def generate_samples(count: int, seed: int, window_minutes: int) -> list[Sample]:
    rng = random.Random(seed)
    start = datetime.now() - timedelta(minutes=window_minutes)
    samples = []
    for index in range(count):
        timestamp = start + timedelta(minutes=window_minutes * index / max(1, count - 1))
        temperature = round(21.0 + 8.0 * rng.random(), 2)
        humidity = round(42.0 + 30.0 * rng.random(), 2)
        samples.append(Sample(timestamp, temperature, humidity))
    return samples


def mean(values: list[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def main() -> None:
    parser = argparse.ArgumentParser(description="Telemetry dashboard simulation")
    parser.add_argument("--samples", type=int, default=20)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--window-minutes", type=int, default=60)
    args = parser.parse_args()

    samples = generate_samples(args.samples, args.seed, args.window_minutes)
    temperatures = [sample.temperature for sample in samples]
    humidities = [sample.humidity for sample in samples]

    print(f"Dashboard window: last {args.window_minutes} minutes")
    print(f"Samples: {len(samples)}")
    print("measurement | mean | min | max")
    print("------------+------+-----+----")
    print(
        f"temperature | {mean(temperatures):6.2f} | "
        f"{min(temperatures):5.2f} | {max(temperatures):5.2f} C"
    )
    print(
        f"humidity    | {mean(humidities):6.2f} | "
        f"{min(humidities):5.2f} | {max(humidities):5.2f} %"
    )

    alerts = [
        sample
        for sample in samples
        if sample.temperature < 10.0 or sample.temperature > 30.0 or sample.humidity > 70.0
    ]
    print(f"Threshold alerts: {len(alerts)}")


if __name__ == "__main__":
    main()
