"""MQTT lighting controller.

Subscribes to a command topic and switches a virtual lamp on for
payload "1" and off for payload "0".
"""

from __future__ import annotations

import argparse
import os
import sys
import time


class LightController:
    def __init__(self) -> None:
        self.is_on = False

    def handle_command(self, raw_payload: str) -> bool:
        command = str(raw_payload).strip()
        print(f"Command received: {command}")
        if command == "1":
            self.is_on = True
            print("Status: LIGHT ON")
            return True
        if command == "0":
            self.is_on = False
            print("Status: LIGHT OFF")
            return True
        print(f"Unknown command: {command}")
        return False


def run_demo(controller: LightController, commands: list[str]) -> None:
    print("Demo mode: local command simulation")
    for command in commands:
        controller.handle_command(command)


def run_mqtt(
    controller: LightController,
    host: str,
    port: int,
    topic: str,
    username: str,
    password: str,
) -> None:
    try:
        import paho.mqtt.client as mqtt
    except ImportError:
        sys.exit("paho-mqtt is not installed. Install dependencies from requirements.txt")

    try:
        client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    except AttributeError:
        client = mqtt.Client()

    def on_connect(client, userdata, flags, reason_code, properties=None):
        code = int(reason_code) if not hasattr(reason_code, "value") else int(reason_code.value)
        if code == 0:
            print(f"Connected to {host}:{port}")
            client.subscribe(topic)
            print(f"Subscribed to {topic}")
        else:
            print(f"Connection failed: {reason_code}")

    def on_message(client, userdata, message):
        controller.handle_command(message.payload.decode("utf-8", errors="replace"))

    client.on_connect = on_connect
    client.on_message = on_message
    if username:
        client.username_pw_set(username, password)

    delay = 1.0
    for attempt in range(1, 31):
        try:
            client.connect(host, port, 60)
            break
        except OSError as exc:
            if attempt == 30:
                sys.exit(f"Cannot connect to broker {host}:{port}: {exc}")
            print(f"Broker is not ready, retry {attempt}/30")
            time.sleep(delay)

    print("Waiting for commands. Press Ctrl+C to stop.")
    client.loop_forever()


def main() -> None:
    parser = argparse.ArgumentParser(description="MQTT lighting node")
    parser.add_argument("--demo", action="store_true", help="run local command simulation")
    parser.add_argument("--host", default=os.getenv("MQTT_HOST", "mqtt-broker"))
    parser.add_argument("--port", type=int, default=int(os.getenv("MQTT_PORT", "1883")))
    parser.add_argument("--topic", default=os.getenv("MQTT_TOPIC", "lamp/cmd"))
    parser.add_argument("--username", default=os.getenv("MQTT_USER", ""))
    parser.add_argument("--password", default=os.getenv("MQTT_PASS", ""))
    args = parser.parse_args()

    controller = LightController()
    print("Dynamic lighting controller")
    if args.demo:
        run_demo(controller, ["1", "0", "2"])
        return

    print(f"Command topic: {args.topic}")
    run_mqtt(controller, args.host, args.port, args.topic, args.username, args.password)


if __name__ == "__main__":
    main()
