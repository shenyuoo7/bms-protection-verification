import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class BmsTests(unittest.TestCase):
    def replay(self, early_clear=False, fault=1):
        fixture = [
            ("baseline", 3.1, 0, True),
            ("low", 2.7, fault, False),
            ("hysteresis", 2.9, 0 if early_clear else 1, early_clear),
            ("recovered", 3.1, 0, True),
        ]
        rows = []
        for ms, (stage, voltage, flags, switch_on) in enumerate(fixture):
            values = {"rCellVoltages_V": [voltage, 3.2, 3.2, 3.2] + [0] * 12, "rErrorFlags": flags}
            rows.append({"ms": ms, "stage": stage, "reply": ":85 " + json.dumps(values),
                         "discharge_observed": switch_on})
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "bms.json"
            source.write_text(json.dumps({"trip_v": 2.8, "reset_v": 3.0,
                                          "active_cells": 4, "samples": rows}))
            return subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("c1_uv_replay.py")),
                                   str(source)], capture_output=True, text=True)

    def test_replay_ignores_inactive_channels_and_checks_hysteresis(self):
        result = self.replay()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["samples"][0]["minimum_cell_v"], 3.1)

    def test_overvoltage_is_not_confused_with_undervoltage(self):
        result = self.replay(fault=2)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(json.loads(result.stdout)["samples"][1]["issues"],
                         ["uv_flag_mismatch", "other_fault_flags_present"])

    def test_premature_recovery_flags_both_evidence_paths(self):
        result = self.replay(early_clear=True)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(json.loads(result.stdout)["samples"][2]["issues"],
                         ["uv_flag_mismatch", "discharge_observation_mismatch"])


if __name__ == "__main__":
    unittest.main()
