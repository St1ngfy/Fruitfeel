"""Summarize complete trial recordings. Run with python -m fly_navigator.webots_metrics."""

import argparse
import json
import math
from collections import defaultdict
from pathlib import Path
from statistics import median


def summarize(path):
    trials = {}
    alerts = defaultdict(lambda: defaultdict(list))
    timings = defaultdict(list)
    last = None
    with Path(path).open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            last = row["type"]
            if last == "trial":
                trials[row["name"]] = row["contact_s"]
            if last != "frame":
                continue
            banks = row["sectors"]
            events = defaultdict(list)
            for bank in banks.values():
                cue = bank["cue"]
                for name, model in bank["models"].items():
                    timings[name].append(model["step_ns"])
                    if model["trigger"]:
                        yaw = bank.get("yaw", 0.0) + (cue["bearing"] or 0.0)
                        error = abs(
                            math.remainder(yaw - row["bearing_rad"], 2 * math.pi)
                        )
                        events[name].append(
                            (model["drive"] / model["threshold"], error)
                        )
            for name, options in events.items():
                alerts[name][row["trial"]].append((row["t"], max(options)[1]))
    if last != "complete":
        raise ValueError(f"Incomplete recording: {path}")
    results = {}
    for name, step_ns in timings.items():
        leads = []
        errors = []
        late = 0
        false_trials = 0
        for trial, contact in trials.items():
            triggered = alerts[name][trial]
            if contact is None:
                false_trials += bool(triggered)
                continue
            timely = [event for event in triggered if event[0] < contact]
            late += bool(triggered and not timely)
            if timely:
                first, error = timely[0]
                leads.append(contact - first)
                errors.append(math.degrees(error))
        positives = sum(contact is not None for contact in trials.values())
        results[name] = {
            "timely_detections": len(leads),
            "collision_trials": positives,
            "misses_including_late": positives - len(leads),
            "late_only_trials": late,
            "false_alarm_trials": false_trials,
            "negative_trials": len(trials) - positives,
            "median_lead_s": median(leads) if leads else None,
            "median_bearing_error_deg": median(errors) if errors else None,
            "median_sector_step_us": median(step_ns) / 1000,
        }
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recording", type=Path)
    args = parser.parse_args()
    print(json.dumps(summarize(args.recording), indent=2))


if __name__ == "__main__":
    main()
