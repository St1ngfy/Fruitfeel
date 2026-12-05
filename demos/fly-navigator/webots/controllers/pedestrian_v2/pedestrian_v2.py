"""Interactive Webots controller. Keyboard shortcuts are active in the 3D view."""
import math
import os
import json
import socket
import sys
from pathlib import Path

from controller import Supervisor

demo = Path(__file__).resolve().parents[3]
repo = demo.parents[1]
sys.path[:0] = [str(demo / "src"), *(str(repo / "packages" / p / "src")
                                      for p in ("flybrain-models", "flybrain-data"))]
from fly_navigator.tactile_handle import HandleView
import numpy as np
from fly_navigator.lidar_reflex import Reflex


def camera_frame(camera):
    image = np.frombuffer(camera.getImage(), np.uint8).reshape(camera.getHeight(), camera.getWidth(), 4)
    return image


def show_crop(display, image, bearing):
    height, width = image.shape[:2]
    center = round(width * (0.5 - bearing / math.tau)) % width
    columns = (center + np.arange(-120, 120)) % width
    crop = image[height // 2 - 60:height // 2 + 60, columns]
    ref = display.imageNew(crop.tobytes(), display.BGRA, 240, 120)
    display.imagePaste(ref, 0, 0, False)
    display.imageDelete(ref)


def orange_occupancy(image, bins, widths, count):
    # Angular width of the obstacles' high-visibility orange finish near eye height.
    band = image[image.shape[0]//2-20:image.shape[0]//2+21:4, ::4, :3].astype(float)
    blue, green, red = band.transpose(2, 0, 1)
    marked = (red > 65) & (red > 1.35 * green) & (green > 1.35 * blue)
    return np.bincount(bins, weights=marked.mean(axis=0), minlength=count) / widths


def main():
    robot = Supervisor()
    ms = int(robot.getBasicTimeStep())
    dt = ms / 1000
    lidar = robot.getDevice("scan")
    camera = robot.getDevice("panorama")
    display = robot.getDevice("Attention crop")
    lidar.enable(ms)
    lidar.enablePointCloud()
    radar = robot.getDevice("LiDAR")
    keyboard = robot.getKeyboard()
    keyboard.enable(ms)
    walker = robot.getSelf().getField("translation")
    hazards = [robot.getFromDef(name).getField("translation") for name in ("CART", "DRUM", "BALL")]
    count = int(robot.getCustomData())
    handle = HandleView(robot, count)
    endpoint = os.environ.get("FLY_HANDLE_SOCKET")
    channel = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM)
    channel.setblocking(False)
    camera.enable(ms)
    # Equirectangular image, optical axis in the middle, positive bearings to the left.
    columns = np.arange(0, camera.getWidth(), 4)
    angles = math.pi - (columns + 0.5) * math.tau / camera.getWidth()
    bins = np.floor(angles * count/math.tau + 0.5).astype(int) % count
    widths = np.bincount(bins, minlength=count)
    encounter = -1
    x = -5.0
    elapsed = 10.0
    while robot.step(ms) != -1:
        key = keyboard.getKey()
        if elapsed >= 9.6 or key in (ord("R"), ord("N")):
            if key != ord("R") or encounter < 0:
                encounter += 1
            if x > 1.5:
                x = -5.0
            elapsed = 0.0
            y = 0.0
            path_origin = x + 0.65 * 4.8
            previous_cue = None
            reaction_time = 0.0
            stride_left = 0.0
            reflex = Reflex(count)
            heading = ((encounter * 5) % 12) * math.tau / 12
            for hazard in hazards:
                hazard.setSFVec3f([0, 0, -50])
            index = encounter % len(hazards)
            walker.setSFVec3f([x, 0, 0])
            # Flush the old frame when changing the scene.
            if robot.step(ms * 3) == -1:
                break
            background = orange_occupancy(camera_frame(camera), bins, widths, count)
        image = camera_frame(camera)
        visual = np.maximum(0.0, orange_occupancy(image, bins, widths, count) - background)
        scan = lidar.getRangeImage()
        radar.setColor(0x101820)
        radar.fillRectangle(0, 0, 96, 96)
        radar.setColor(0x62DFC6)
        for ray in range(0, len(scan), 8):
            if math.isfinite(scan[ray]):
                angle = math.pi - (ray + 0.5) * math.tau / len(scan)
                radius = 46 * scan[ray] / lidar.getMaxRange()
                radar.drawLine(48, 48, round(48 - radius * math.sin(angle)),
                               round(48 - radius * math.cos(angle)))
        outputs, fired, pursuit = reflex.step(scan, dt, visual=visual)
        if reflex.hold <= 0:
            best = max(range(count), key=lambda i: outputs[i].drive)
            if outputs[best].drive > 0:
                reflex.heading = math.remainder(best * math.tau/count, math.tau)
        show_crop(display, image, reflex.heading)
        handle.draw(reflex.surface)
        stopped = max(reflex.surface) >= 1
        # The simulated wearer reads the grip alone, in body coordinates.
        cue = reflex.surface.index(-1.0) if -1.0 in reflex.surface else None
        if previous_cue is not None and reflex.surface[previous_cue] >= 0:
            previous_cue = None
            stride_left = 0.0
        if stride_left <= 0:
            previous_cue = cue
            if cue is not None:
                reaction_time = 0.096
                stride_left = 0.60
        if previous_cue is not None:
            status = "HALT • feeling purple pad"
            if reaction_time > 0:
                reaction_time -= dt
            else:
                angle = previous_cue * math.tau / count
                step = 1.25 * min(stride_left, dt)
                x += step * math.cos(angle)
                y += step * math.sin(angle)
                stride_left -= dt
                status = "DODGE • following purple pad"
        else:
            status = "HALT • urgent tactile pad" if stopped else "Walking"
            if not stopped:
                x += 0.65 * dt
        if endpoint:
            packet = json.dumps({"pads": reflex.surface, "status": status}).encode()
            try:
                channel.sendto(packet, endpoint)
            except (BlockingIOError, FileNotFoundError, ConnectionRefusedError):
                pass
        walker.setSFVec3f([x, y, 0])
        # Fixed world trajectory independent of the pedestrian response, outside LiDAR range at both ends.
        along = 2.0 * math.sinh((4.8 - elapsed) * 0.80)
        lateral = 0.40
        c, s = math.cos(heading), math.sin(heading)
        hazards[index].setSFVec3f([path_origin + c*along - s*lateral, s*along + c*lateral, (0,1,1)[index]])
        best = max(range(count), key=lambda i: outputs[i].drive)
        robot.setLabel(0, f"{status}    |    Pass {encounter+1}    |    GF drive {outputs[best].drive:.2f}\n"
                       "N  next pass      R  replay", 0.025, 0.85, 0.055, 0xffffff, 0, "Arial")
        elapsed += dt


if __name__ == "__main__":
    main()
