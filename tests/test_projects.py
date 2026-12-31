from __future__ import annotations

import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def run_script(project: str, script: str, *args: str) -> subprocess.CompletedProcess[str]:
    command = [sys.executable, str(ROOT / project / script), *args]
    return subprocess.run(command, capture_output=True, text=True, timeout=20, check=False)


class ProjectSmokeTests(unittest.TestCase):
    def assert_ok(self, result: subprocess.CompletedProcess[str]) -> None:
        self.assertEqual(result.returncode, 0, msg=result.stderr or result.stdout)

    def test_smart_lock_accepts_valid_code(self) -> None:
        result = run_script("smart-lock", "smart_lock.py", "--keys", "1 2 3 4")
        self.assert_ok(result)
        self.assertIn("Code OK", result.stdout)
        self.assertIn("Door closed", result.stdout)

    def test_smart_lock_resets_wrong_code(self) -> None:
        result = run_script("smart-lock", "smart_lock.py", "--keys", "1 2 4 1 2 3 4")
        self.assert_ok(result)
        self.assertIn("Wrong code", result.stdout)
        self.assertIn("Code OK", result.stdout)

    def test_climate_control_alarm(self) -> None:
        result = run_script(
            "climate-control", "climate_control.py", "--steps", "20", "--scenario", "alarm"
        )
        self.assert_ok(result)
        self.assertIn("WARNING: CLIMATE ERROR", result.stdout)
        self.assertIn("[LED] RED", result.stdout)

    def test_refrigerator_pid_runs(self) -> None:
        result = run_script("refrigerator-pid", "refrigerator_pid.py", "--steps", "20")
        self.assert_ok(result)
        self.assertIn("Fridge 20 L", result.stdout)
        self.assertIn("Done:", result.stdout)

    def test_mqtt_lighting_demo(self) -> None:
        result = run_script("mqtt-lighting", "mqtt_lighting.py", "--demo")
        self.assert_ok(result)
        self.assertIn("Status: LIGHT ON", result.stdout)
        self.assertIn("Status: LIGHT OFF", result.stdout)
        self.assertIn("Unknown command", result.stdout)

    def test_lighting_automation_manual_mode(self) -> None:
        result = run_script("lighting-automation", "lighting_automation.py", "--steps", "8")
        self.assert_ok(result)
        self.assertIn("Auto mode: OFF", result.stdout)
        self.assertIn("manual", result.stdout)
        self.assertIn("88 %", result.stdout)

    def test_telemetry_dashboard_summary(self) -> None:
        result = run_script(
            "telemetry-dashboard", "telemetry_dashboard.py", "--samples", "10"
        )
        self.assert_ok(result)
        self.assertIn("temperature", result.stdout)
        self.assertIn("humidity", result.stdout)
        self.assertIn("Threshold alerts:", result.stdout)


if __name__ == "__main__":
    unittest.main()
