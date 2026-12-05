"""Synchronous Webots trials, independent ground truth, and JSONL recordings."""

import json
import math
import os
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np

from .webots_perception import cue_from_image, evaluate, make_detectors
from .webots_semantics import SemanticWorker


@dataclass(frozen=True)
class Trial:
    name: str
    yaw: float
    offset: float
    speed: float
    approach: bool = True
    light: float = 1.0
    noise: float = 0.0
    gain: float = 1.0
    distractor: bool = False


VALIDATION = (
    Trial("on_axis", 0, 0, 1.65),
    Trial("left", 0, 0.35, 1.30),
    Trial("right", 0, -0.35, 1.30),
    Trial("slow", 0, 0, 0.85),
    Trial("near_miss", 0, 1.4, 1.30),
    Trial("recede", 0, 0, 1.30, False),
    Trial("static", 0, 0, 0, False),
)
BENCHMARK = VALIDATION + (
    Trial("from_left_with_crossing", math.pi / 2, 0.25, 1.6, distractor=True),
    Trial("from_rear_dim", math.pi, -0.32, 1.45, light=0.35, gain=0.65),
    Trial("from_right_noisy", -math.pi / 2, -0.2, 1.7, noise=7.0),
    Trial("overlap", math.pi / 4, 0, 1.55),
    Trial("near_miss_rear_noisy", math.pi, 1.1, 1.3, noise=7.0, distractor=True),
    Trial("recede_from_right_dim", -math.pi / 2, 0, 1.3, False, light=0.35),
)
URBAN = (BENCHMARK[2], BENCHMARK[8], BENCHMARK[9], BENCHMARK[11])
PROFILES = {"validation": VALIDATION, "benchmark": BENCHMARK, "urban": URBAN}
CAMERAS = {"front": 0.0, "left": math.pi / 2, "rear": math.pi, "right": -math.pi / 2}
CLEARANCE = 0.65  # 0.45 m sphere plus a 0.20 m observer envelope
HIDDEN = [0, 0, -20]


def read_camera(camera):
    image = camera.getImage()
    if image is None:
        raise RuntimeError(f"Missing camera frame from {camera.getName()}")
    return (
        np.frombuffer(image, dtype=np.uint8)
        .reshape(camera.getHeight(), camera.getWidth(), 4)[:, :, :3]
        .astype(np.int16)
    )


def position(trial, t):
    x = max(0.05, 5.0 - t * trial.speed) if trial.approach else 1.8 + t * trial.speed
    c, s = math.cos(trial.yaw), math.sin(trial.yaw)
    return [c * x - s * trial.offset, s * x + c * trial.offset, 1.25]


def deadline(trial):
    if not trial.approach or not trial.speed or abs(trial.offset) >= CLEARANCE:
        return None
    return (5.0 - math.sqrt(CLEARANCE**2 - trial.offset**2)) / trial.speed


def record(stream, **row):
    print(json.dumps(row, allow_nan=False), file=stream)


def advance(robot, step_ms):
    if robot.step(step_ms) == -1:
        raise RuntimeError("Webots stopped before the experiment finished")


def get_rotation(robot):
    return robot.getFromDef("SECONDARY").getField("rotation")


def run(robot, profile="validation"):
    step_ms = int(robot.getBasicTimeStep())
    dt = step_ms / 1000
    seed = int(os.environ.get("FLY_NAV_SEED", "0"))
    rng = np.random.default_rng(seed)
    output = Path(os.environ.get("FLY_NAV_LOG", "fly-navigator.jsonl")).resolve()
    config = os.environ.get("FLY_NAV_TRIALS")
    trials = PROFILES[profile]
    if config:
        with Path(config).open(encoding="utf-8") as stream:
            trials = tuple(Trial(**row) for row in json.load(stream))
    if not trials or len({trial.name for trial in trials}) != len(trials):
        raise ValueError("Provide at least one trial and use unique names")
    for trial in trials:
        if (
            not all(
                math.isfinite(value)
                for value in (
                    trial.yaw,
                    trial.offset,
                    trial.speed,
                    trial.light,
                    trial.noise,
                    trial.gain,
                )
            )
            or min(trial.speed, trial.light, trial.noise, trial.gain) < 0
        ):
            raise ValueError(f"Invalid parameters in {trial.name}")
        if trial.approach and trial.speed <= 0:
            raise ValueError(
                f"Approaching target requires positive speed in {trial.name}"
            )

    target = robot.getFromDef("TARGET")
    translation = target.getField("translation")
    light = robot.getFromDef("KEY_LIGHT").getField("intensity")
    cameras = {"front": robot.getDevice("front")}
    distractor = rotation = None
    if profile != "validation":
        cameras.update(
            {name: robot.getDevice(name) for name in CAMERAS if name != "front"}
        )
        distractor = robot.getFromDef("DISTRACTOR").getField("translation")
        rotation = get_rotation(robot)
    for camera in cameras.values():
        camera.enable(step_ms)
    banks = {name: make_detectors(seed) for name in cameras}
    model_name = os.environ.get("FLY_NAV_VLM_MODEL") if profile == "urban" else None
    endpoint = os.environ.get("FLY_NAV_VLM_URL", "http://127.0.0.1:11434/api/generate")
    worker = SemanticWorker(endpoint, model_name) if model_name else None
    secondary = robot.getDevice("secondary") if worker else None
    pending_capture = None
    with output.open("x", encoding="utf-8") as stream:
        record(
            stream,
            type="run",
            profile=profile,
            seed=seed,
            dt=dt,
            vlm_model=model_name,
            cameras={
                name: [c.getWidth(), c.getHeight(), c.getFov(), CAMERAS[name]]
                for name, c in cameras.items()
            },
            pack={
                name: [model.n_neurons, model.n_synapse_weights]
                for name, model in banks["front"].items()
                if hasattr(model, "pack")
            },
        )
        for trial in trials:
            if trial.distractor and distractor is None:
                raise ValueError("This world has no distractor")
            translation.setSFVec3f(HIDDEN)
            if pending_capture is not None:
                record(
                    stream,
                    type="semantic_skipped",
                    reason="trial ended",
                    **pending_capture,
                )
                secondary.disable()
                pending_capture = None
            if distractor is not None:
                distractor.setSFVec3f(HIDDEN)
                rotation.setSFRotation([0, 0, 1, 0])
            light.setSFFloat(trial.light)
            advance(robot, step_ms)
            references = {
                name: np.clip(read_camera(camera) * trial.gain, 0, 255)
                for name, camera in cameras.items()
            }
            for bank in banks.values():
                for model in bank.values():
                    model.reset()
            record(stream, type="trial", **asdict(trial), contact_s=deadline(trial))
            duration = (5.0 - 0.05) / trial.speed if trial.approach else 3.0
            for tick in range(round(duration / dt) + 1):
                t = tick * dt
                translation.setSFVec3f(position(trial, t))
                if trial.distractor:
                    distractor.setSFVec3f([2.8, -2.8 + 1.35 * t, 0.8])
                advance(robot, step_ms)
                if worker:
                    if result := worker.poll():
                        record(stream, type="semantic", **result)
                        if "description" in result:
                            print(
                                f"Fly Navigator description: {result['description']}",
                                flush=True,
                            )
                    if pending_capture is not None:
                        try:
                            worker.capture(secondary, pending_capture)
                        except (OSError, RuntimeError) as error:
                            record(
                                stream,
                                type="semantic",
                                error=str(error),
                                **pending_capture,
                            )
                        pending_capture = None
                        secondary.disable()
                sectors = {}
                directed = []
                for name, camera in cameras.items():
                    image = read_camera(camera) * trial.gain
                    if trial.noise:
                        image += rng.normal(0, trial.noise, image.shape)
                    cue = cue_from_image(
                        np.clip(image, 0, 255), references[name], camera.getFov()
                    )
                    models = evaluate(banks[name], cue, dt)
                    yaw = CAMERAS[name]
                    sectors[name] = {"yaw": yaw, "cue": asdict(cue), "models": models}
                    if models["connectome"]["trigger"] and cue.bearing is not None:
                        directed.append(
                            (models["connectome"]["drive"], yaw + cue.bearing)
                        )
                selected = None
                if rotation is not None and directed:
                    selected = math.remainder(max(directed)[1], math.tau)
                    rotation.setSFRotation([0, 0, 1, selected])
                    print(
                        f"Fly Navigator alert: {math.degrees(selected):+.0f} degrees",
                        flush=True,
                    )
                    if worker:
                        event = {"trial": trial.name, "trigger_s": t, "yaw": selected}
                        if worker.busy:
                            record(
                                stream,
                                type="semantic_skipped",
                                reason="worker busy",
                                **event,
                            )
                        else:
                            secondary.enable(step_ms)
                            pending_capture = event
                xyz = target.getPosition()
                record(
                    stream,
                    type="frame",
                    trial=trial.name,
                    t=t,
                    target=xyz,
                    distractor=distractor.getSFVec3f() if trial.distractor else None,
                    clearance_m=math.hypot(*xyz[:2]) - CLEARANCE,
                    bearing_rad=math.atan2(xyz[1], xyz[0]),
                    sectors=sectors,
                    selected_yaw=selected,
                )
        if worker:
            if pending_capture is not None:
                record(
                    stream,
                    type="semantic_skipped",
                    reason="experiment ended",
                    **pending_capture,
                )
                secondary.disable()
            if result := worker.poll(wait=True):
                record(stream, type="semantic", **result)
            worker.close()
        record(stream, type="complete")
    print(f"Fly Navigator completed {profile}: {output}", flush=True)
    robot.simulationQuit(0)
