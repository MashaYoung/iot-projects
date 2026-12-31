"""Python port of the Node-RED lighting automation flow.

A simulated illuminance sensor produces values from 0 to 100 lux.
In automatic mode brightness is calculated as 100 - lux. In manual
mode brightness keeps the value set by the operator.
"""

from __future__ import annotations

import argparse
import random


class LightingController:
    def __init__(self, manual_brightness: int = 88) -> None:
        self.auto_mode = True
        self.brightness = 0
        self.manual_brightness = manual_brightness

    def set_auto_mode(self, enabled: bool) -> None:
        self.auto_mode = bool(enabled)
        print(f"Auto mode: {'ON' if self.auto_mode else 'OFF'}")

    def set_manual_brightness(self, value: int) -> None:
        self.manual_brightness = max(0, min(100, int(value)))

    def process_lux(self, lux: int) -> int | None:
        if self.auto_mode:
            self.brightness = 100 - max(0, min(100, int(lux)))
            return self.brightness
        self.brightness = self.manual_brightness
        return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Lighting automation simulation")
    parser.add_argument("--steps", type=int, default=12)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--manual-step", type=int, default=6)
    parser.add_argument("--manual-brightness", type=int, default=88)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    controller = LightingController(manual_brightness=args.manual_brightness)
    print("Eco-monitoring and lighting control")
    print("step | lux | mode | brightness")
    print("-----+-----+------+-----------")

    for step in range(1, args.steps + 1):
        if step == args.manual_step:
            controller.set_auto_mode(False)
            controller.set_manual_brightness(args.manual_brightness)
        lux = rng.randint(0, 100)
        controller.process_lux(lux)
        mode = "auto" if controller.auto_mode else "manual"
        print(f"{step:4d} | {lux:3d} | {mode:6s} | {controller.brightness:3d} %")


if __name__ == "__main__":
    main()
