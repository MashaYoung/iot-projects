"""Python simulation of an ESP32 code lock.

The lock accepts the button sequence 1, 2, 3, 4. A wrong button resets
the entered sequence. A correct sequence opens the relay for a short
while and blinks the status LED.
"""

from __future__ import annotations

import argparse


class SmartLock:
    CORRECT = (0, 1, 2, 3)
    BUTTON_COUNT = 4

    def __init__(self, open_seconds: int = 10, blink_period: float = 0.5) -> None:
        self.entered: list[int] = []
        self.door_open = False
        self.led_on = True
        self.open_seconds = open_seconds
        self.blink_period = blink_period

    def press(self, button: int) -> None:
        if not 1 <= button <= self.BUTTON_COUNT:
            print(f"Ignored unknown button: {button}")
            return

        index = button - 1
        self.entered.append(index)
        print(f"Pressed button {button} ({len(self.entered)}/{len(self.CORRECT)})")

        expected = self.CORRECT[len(self.entered) - 1]
        if index != expected:
            self.entered.clear()
            print("Wrong code. Sequence reset.")
            return

        if len(self.entered) == len(self.CORRECT):
            self.entered.clear()
            self.open_door()

    def open_door(self) -> None:
        self.door_open = True
        print(f"Code OK. Door open for {self.open_seconds} s.")

        blinks = int(self.open_seconds / self.blink_period)
        for _ in range(blinks):
            self.led_on = not self.led_on
        print(f"LED blinked {blinks} times while the door was open.")

        self.door_open = False
        self.led_on = True
        print("Door closed.")


def parse_buttons(raw: str) -> list[int]:
    return [int(part) for part in raw.replace(",", " ").split()]


def main() -> None:
    parser = argparse.ArgumentParser(description="ESP32 code lock simulation")
    parser.add_argument(
        "--keys",
        default="1 2 4 1 2 3 4",
        help="space-separated button presses, buttons are numbered 1..4",
    )
    parser.add_argument("--open-seconds", type=int, default=10)
    args = parser.parse_args()

    lock = SmartLock(open_seconds=args.open_seconds)
    print("Lock ready. Door closed.")
    for button in parse_buttons(args.keys):
        lock.press(button)


if __name__ == "__main__":
    main()
