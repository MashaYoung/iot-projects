"""Python simulation of a DHT22 climate monitor.

The controller polls temperature and humidity, checks storage limits,
drives status LEDs and logs readings in a fixed-step superloop.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import time
from dataclasses import dataclass

TEMP_MIN = 10.0
TEMP_MAX = 30.0
HUMIDITY_MAX = 70.0


@dataclass
class Reading:
    temperature: float
    humidity: float


class ClimateMonitor:
    def __init__(self, scenario: str, seed: int) -> None:
        self.scenario = scenario
        self.rng = random.Random(seed)
        self.temperature = 22.0
        self.humidity = 45.0
        self.alarm = False
        self.led_state = ""

    def read_sensor(self, step: int) -> Reading:
        if self.scenario == "normal":
            self.temperature = 22.0 + 1.5 * math.sin(step / 5.0)
            self.humidity = 45.0 + 5.0 * math.sin(step / 4.0)
        elif self.scenario == "alarm":
            self.temperature = 31.5 if step >= 10 else 22.0
            self.humidity = 74.0 if step >= 15 else 48.0
        else:
            self.temperature = 22.0 + self.rng.uniform(-2.0, 2.0) + (9.0 if step >= 10 else 0.0)
            self.humidity = 45.0 + self.rng.uniform(-3.0, 3.0) + (28.0 if step >= 15 else 0.0)
        return Reading(round(self.temperature, 1), round(self.humidity, 1))

    def print_alarm(self, reading: Reading) -> None:
        print("!!! WARNING: CLIMATE ERROR !!!")
        if reading.temperature < TEMP_MIN or reading.temperature > TEMP_MAX:
            print(f"Critical T: {reading.temperature:.1f} C")
        if reading.humidity > HUMIDITY_MAX:
            print(f"Critical H: {reading.humidity:.1f} %")
        print("=" * 45)

    def update_led(self) -> None:
        state = "RED" if self.alarm else "GREEN"
        if state != self.led_state:
            self.led_state = state
            print(f"[LED] {state}")

    def run(self, steps: int, delay: float) -> None:
        print("START")
        print(f"Limits: T {TEMP_MIN:.1f}..{TEMP_MAX:.1f} C, humidity <= {HUMIDITY_MAX:.1f} %")
        reading = Reading(self.temperature, self.humidity)

        for step in range(1, steps + 1):
            if step % 5 == 0:
                reading = self.read_sensor(step)
                violation = (
                    reading.temperature < TEMP_MIN
                    or reading.temperature > TEMP_MAX
                    or reading.humidity > HUMIDITY_MAX
                )
                if violation and not self.alarm:
                    self.alarm = True
                    self.print_alarm(reading)
                elif not violation:
                    self.alarm = False

            self.update_led()

            if step % 10 == 0:
                payload = {
                    "step": step,
                    "temperature": reading.temperature,
                    "humidity": reading.humidity,
                    "alarm": self.alarm,
                }
                print(json.dumps(payload, ensure_ascii=False))

            if delay > 0:
                time.sleep(delay)

        print("Monitor finished.")


def main() -> None:
    parser = argparse.ArgumentParser(description="DHT22 climate monitor simulation")
    parser.add_argument("--steps", type=int, default=20)
    parser.add_argument("--scenario", choices=["normal", "alarm", "mixed"], default="mixed")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--delay", type=float, default=0.0, help="delay per step in seconds")
    args = parser.parse_args()

    ClimateMonitor(args.scenario, args.seed).run(args.steps, args.delay)


if __name__ == "__main__":
    main()
