"""Python simulation of a refrigerator with a PID controller."""

from __future__ import annotations

import argparse


P_MAX = 70.0
VOLUME_L = 20.0
C_TH = 1000.0
K_CLOSED = 0.5
K_OPEN = 8.0
TIME_SCALE = 10.0
SETPOINTS = (1.0, 2.0, 5.0, 8.0)
KP = 25.0
KI = 0.2
KD = 10.0


class RefrigeratorModel:
    def __init__(self, setpoint: float, ambient: float = 24.0, inside: float = 24.0) -> None:
        self.setpoint = setpoint
        self.ambient = ambient
        self.inside = inside
        self.power = 0.0
        self.integral = 0.0
        self.prev_error = 0.0

    def step(self, dt: float, door_open: bool) -> tuple[float, float]:
        error = self.inside - self.setpoint
        derivative = (error - self.prev_error) / dt
        self.prev_error = error

        new_integral = self.integral + error * dt
        output = KP * error + KI * new_integral + KD * derivative
        if output > P_MAX:
            output = P_MAX
        elif output < 0.0:
            output = 0.0
        else:
            self.integral = new_integral

        k = K_OPEN if door_open else K_CLOSED
        self.inside += (k * (self.ambient - self.inside) - output) / C_TH * dt
        self.power = output
        return self.inside, self.power


def main() -> None:
    parser = argparse.ArgumentParser(description="Refrigerator PID model")
    parser.add_argument("--setpoint", type=float, choices=SETPOINTS, default=5.0)
    parser.add_argument("--steps", type=int, default=60)
    parser.add_argument("--door-open-step", type=int, default=-1)
    parser.add_argument("--ambient", type=float, default=24.0)
    args = parser.parse_args()

    model = RefrigeratorModel(args.setpoint, ambient=args.ambient)
    dt = 0.1 * TIME_SCALE
    print(f"Fridge {VOLUME_L:.0f} L, max power {P_MAX:.0f} W, setpoint {args.setpoint:+.0f} C")
    print(f"Ambient {args.ambient:.1f} C, initial inside {model.inside:.2f} C")

    for step in range(1, args.steps + 1):
        door_open = step >= args.door_open_step >= 0
        inside, power = model.step(dt, door_open)
        if step == 1 or step % 10 == 0 or step == args.steps:
            door_state = "open" if door_open else "closed"
            print(
                f"step={step:03d} inside={inside:6.2f} C "
                f"power={power:5.1f} W ({power / P_MAX * 100:5.1f} %) door={door_state}"
            )

    print(f"Done: inside={model.inside:.2f} C, power={model.power:.1f} W")


if __name__ == "__main__":
    main()
