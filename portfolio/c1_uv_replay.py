"""Check Libre Solar BMS C1 undervoltage protection from offline evidence."""
import argparse
import json
import math
from pathlib import Path
import sys


UV_FLAG = 1 << 0  # BMS_ERR_CELL_UNDERVOLTAGE


def voltage(value):
    if type(value) not in (int, float) or not math.isfinite(value) or value <= 0:
        raise ValueError("active cell voltages and thresholds must be finite positive numbers")
    return value


def replay(record):
    trip, reset = voltage(record["trip_v"]), voltage(record["reset_v"])
    active = record["active_cells"]
    if not trip < reset or type(active) is not int or not 1 <= active <= 16:
        raise ValueError("expected ordered thresholds and a valid active cell count")
    rows = record["samples"]
    if [row["stage"] for row in rows] != ["baseline", "low", "hysteresis", "recovered"]:
        raise ValueError("expected baseline, low, hysteresis and recovered records in order")
    samples = []
    latched = False
    previous_ms = -1
    for row in rows:
        ms, observed = row["ms"], row["discharge_observed"]
        if type(ms) is not int or ms <= previous_ms or type(observed) is not bool:
            raise ValueError("expected increasing integer ms and boolean discharge observation")
        previous_ms = ms
        status, _, body = row["reply"].partition(" ")
        if status != ":85":
            raise ValueError(f"expected ThingSet :85 content, got {status!r}")
        meas = json.loads(body)
        cells, flags = meas["rCellVoltages_V"], meas["rErrorFlags"]
        if (not isinstance(cells, list) or not active <= len(cells) <= 16
                or type(flags) is not int or not 0 <= flags <= 0xffffffff):
            raise ValueError("invalid ThingSet cell voltages or flags")
        minimum = min(voltage(value) for value in cells[:active])
        in_window = {
            "baseline": minimum > reset, "low": minimum <= trip,
            "hysteresis": trip < minimum <= reset, "recovered": minimum > reset,
        }
        latched = minimum <= trip or (latched and minimum <= reset)
        issues = []
        if not in_window[row["stage"]]:
            issues.append("stage_voltage_outside_window")
        if bool(flags & UV_FLAG) != latched:
            issues.append("uv_flag_mismatch")
        if flags & ~UV_FLAG:
            issues.append("other_fault_flags_present")
        elif observed != (not latched):
            issues.append("discharge_observation_mismatch")
        samples.append({"ms": ms, "stage": row["stage"], "minimum_cell_v": minimum,
                        "expected_uv_latched": latched, "error_flags": flags,
                        "discharge_observed": observed, "issues": issues})
    return {"samples": samples, "passed": all(not row["issues"] for row in samples)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    args = parser.parse_args()
    try:
        report = replay(json.loads(args.record.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(error, file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return int(not report["passed"])


if __name__ == "__main__":
    raise SystemExit(main())
