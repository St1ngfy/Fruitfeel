"""Webots entry point. Resolve demo and first-party workspace packages from source."""

import os
import sys
import traceback
from pathlib import Path

from controller import Supervisor


def main():
    demo = Path(__file__).resolve().parents[3]
    repo = demo.parents[1]
    sys.path[:0] = [
        str(demo / "src"),
        str(repo / "packages/flybrain-data/src"),
        str(repo / "packages/flybrain-models/src"),
    ]
    robot = Supervisor()
    try:
        from fly_navigator.webots_experiment import run

        run(robot, *sys.argv[1:])
    except Exception:
        traceback.print_exc()
        log = Path(os.environ.get("FLY_NAV_LOG", "fly-navigator.jsonl"))
        try:
            log.with_suffix(log.suffix + ".error").write_text(
                traceback.format_exc(), encoding="utf-8"
            )
        finally:
            sys.stderr.flush()
            robot.simulationQuit(1)
        raise


if __name__ == "__main__":
    main()
