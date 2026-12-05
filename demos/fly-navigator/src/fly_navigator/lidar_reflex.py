"""Wearable LiDAR adapter. Positive bearing points left of the walking direction."""
import math

import numpy as np
from flybrain_models.escape import EscapeCircuit
from flybrain_models.pursuit import PursuitCircuit


from .tactile_handle import displacement


class Reflex:
    def __init__(self, count=12):
        if not 4 <= count <= 72:
            raise ValueError("handle sector count must be 4 to 72")
        self.count = count
        self.surface = [0.0] * count
        self.sectors = [EscapeCircuit.from_pack() for _ in range(self.count)]
        self.retreat = [EscapeCircuit.from_pack() for _ in range(count)]
        self.pursuit = PursuitCircuit.from_pack()
        self.heading = 0.0
        self.hold = 0.0
        self.selected = 0

    def step(self, scan, dt, fresh=True, visual=None):
        ranges = np.asarray(scan, dtype=float) if fresh and scan is not None else np.empty(0)
        angles = math.pi - (np.arange(len(ranges)) + 0.5) * math.tau / len(ranges)
        sectors = ((angles / (math.tau / self.count) + 0.5) // 1).astype(int) % self.count
        corroborated = []
        bearings = []
        outputs = []
        for index, circuit in enumerate(self.sectors):
            rays = np.flatnonzero((sectors == index) & np.isfinite(ranges) & (ranges > 0))
            center = math.remainder(index * math.tau / self.count, math.tau)
            proximity = 0.0
            bearing = center
            observed = len(rays) > 0
            if observed:
                ray = rays[np.argmin(ranges[rays])]
                bearing = float(angles[ray])
                # Smooth inverse-depth transition across a three-metre approach envelope.
                proximity = float(np.clip((1 / ranges[ray] - 1 / 4.0) / (1 / 1.55 - 1 / 4.0), 0, 1))
            # A marked obstacle's panoramic angular occupancy augments range input.
            vision = float(visual[index]) if visual is not None and fresh else 0.0
            corroborated.append(proximity > 0 and vision > 0)
            strength = 1 - (1 - proximity) * (1 - vision)
            balance = np.clip(math.remainder(bearing - center, math.tau) / (math.pi / self.count), -1, 1)
            outputs.append(circuit.step(strength * (1 + min(balance, 0)),
                                        strength * (1 - max(balance, 0)), dt))
            complete = len(rays) > 0 and len(rays) == np.count_nonzero(sectors == index)
            self.surface[index] = displacement(strength, outputs[-1].drive, observed or vision > 0, complete and strength == 0)
            bearings.append(bearing)
        # Fixed motor projection onto the opposite half of the grip. A diagonal
        # offset lets the wearer leave a head-on trajectory while retreating.
        # The source sector and left/right bias both come from escape neurons.
        clear = [value < 0 for value in self.surface]
        retreat_drive = []
        excitation_by_pad = [0.0] * self.count
        diagonal = max(1, round(self.count / 12))
        for source, output in enumerate(outputs):
            if not corroborated[source]:
                continue
            side = output.side or 1  # fixed motor asymmetry for a centered threat
            destination = (source + round(self.count / 2) + side * diagonal) % self.count
            excitation_by_pad[destination] = max(excitation_by_pad[destination], output.drive)
        for i, circuit in enumerate(self.retreat):
            threat = excitation_by_pad[i]
            excitation = min(1.0, threat) if clear[i] else 0.0
            decision = circuit.step(excitation, excitation, dt)
            retreat_drive.append(decision.drive if clear[i] else 0.0)
        winner = int(np.argmax(retreat_drive))
        if retreat_drive[winner] >= 1.0:
            self.surface[winner] = -1.0
        fired = [i for i, output in enumerate(outputs) if output.trigger]
        self.hold = max(0.0, self.hold - dt)
        if fired:
            self.selected = max(fired, key=lambda i: outputs[i].drive)
            self.hold = 1.6
            self.heading = bearings[self.selected]
        elif self.hold:
            self.selected = max(range(self.count), key=lambda i: outputs[i].drive)
        target = bearings[self.selected]
        error = math.remainder(target - self.heading, math.tau) if self.hold else None
        pursuit = self.pursuit.step(error, dt)
        if self.hold:
            self.heading = math.remainder(self.heading + dt * np.clip(pursuit.turn, -2, 2), math.tau)
        return outputs, bool(fired), pursuit
