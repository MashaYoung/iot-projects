"""Publish demo commands to the MQTT lighting controller."""

from __future__ import annotations

import os
import sys
import time

try:
    import paho.mqtt.client as mqtt
except ImportError:
    sys.exit("paho-mqtt is not installed. Install dependencies from requirements.txt")


def main() -> None:
    host = os.getenv("MQTT_HOST", "broker")
    port = int(os.getenv("MQTT_PORT", "1883"))
    topic = os.getenv("MQTT_TOPIC", "lamp/cmd")
    username = os.getenv("MQTT_USER", "")
    password = os.getenv("MQTT_PASS", "")

    try:
        client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    except AttributeError:
        client = mqtt.Client()
    if username:
        client.username_pw_set(username, password)

    for attempt in range(1, 31):
        try:
            client.connect(host, port, 60)
            client.loop_start()
            break
        except OSError as exc:
            if attempt == 30:
                sys.exit(f"Cannot connect to broker {host}:{port}: {exc}")
            time.sleep(1.0)

    for command in ("1", "0"):
        time.sleep(2.0)
        result = client.publish(topic, command)
        result.wait_for_publish()
        print(f"Published {command} to {topic}")

    client.loop_stop()
    client.disconnect()


if __name__ == "__main__":
    main()
