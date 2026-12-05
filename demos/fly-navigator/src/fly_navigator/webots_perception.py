"""Registered-background foreground encoding for a stationary camera rig."""

import math
from dataclasses import dataclass
from time import perf_counter_ns

import numpy as np
from flybrain_models.escape import (
    EscapeCircuit,
    LoomingRateThreshold,
    ProximityThreshold,
)


@dataclass(frozen=True)
class Cue:
    left: float
    right: float
    bearing: float | None
    angular_width: float


def cue_from_image(image, reference, fov):
    # Clean reference from this camera with all trial objects outside the scene.
    foreground = np.max(np.abs(image - reference), axis=2) >= 32
    columns = np.flatnonzero(foreground.sum(axis=0) >= 3)
    if not len(columns):
        return Cue(0.0, 0.0, None, 0.0)

    runs = np.split(columns, np.flatnonzero(np.diff(columns) > 1) + 1)
    run = max(runs, key=lambda part: int(foreground[:, part].sum()))
    width = image.shape[1]
    focal = width / (2 * math.tan(fov / 2))
    left = math.atan((width / 2 - run[0]) / focal)
    right = math.atan((width / 2 - run[-1] - 1) / focal)
    bearing = (left + right) / 2
    angular_width = left - right
    strength = min(1.0, angular_width / (math.pi / 3))
    # Smooth the channel transition as a target crosses the camera's optical axis.
    balance = float(np.clip(bearing / 0.30, -1, 1))
    return Cue(
        strength * (1 + min(balance, 0)),
        strength * (1 - max(balance, 0)),
        bearing,
        angular_width,
    )


def make_detectors(seed):
    return {
        "connectome": EscapeCircuit.from_pack(),
        "rewired": EscapeCircuit.from_pack(variant="rewired", seed=seed),
        "random": EscapeCircuit.from_pack(variant="random", seed=seed),
        "proximity": ProximityThreshold(),
        "looming_rate": LoomingRateThreshold(),
    }


def evaluate(detectors, cue, dt):
    result = {}
    for name, model in detectors.items():
        start = perf_counter_ns()
        output = model.step(cue.left, cue.right, dt)
        row = {
            "trigger": output.trigger,
            "side": output.side,
            "drive": output.drive,
            "threshold": output.threshold,
            "step_ns": perf_counter_ns() - start,
        }
        if isinstance(model, EscapeCircuit):
            row["population_means"] = {
                key: float(values.mean())
                for key, values in model.activity.items()
                if values.size
            }
            row["giant_fiber"] = [output.gf_left, output.gf_right]
        result[name] = row
    return result
