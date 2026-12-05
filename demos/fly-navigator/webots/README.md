# Fly Navigator in Webots

Open the worlds in order in Webots R2025a. The stationary robot starts the experiment automatically. It exits Webots when the final record has been written, so open the experiment in a separate instance if you have other work open. The generated Flydeck command continues to run the original demo.

| World | Experiment |
| --- | --- |
| `neural_validation.wbt` | One 64×40 peripheral camera and a moving sphere. Four collision approaches and three negative trials. Set `width` and `height` on the `NavigatorPlatform` node to change resolution. |
| `hazard_benchmark.wbt` | Four overlapping 100° sectors, 13 trials, a crossing crate, lighting and image degradation, and a steerable 640×360 secondary camera. |
| `urban_demonstration.wbt` | Urban street assets from the R2025a city sample, four demonstration trials, and optional event-triggered image descriptions. |

## Launch and score

On Fedora, use the launcher with the Webots Flatpak. From the FlyBrain root:

```sh
./demos/fly-navigator/webots/run-fedora.sh neural_validation --gui
```

Omit `--gui` for a fast batch run. Pass `hazard_benchmark` or `urban_demonstration` to run the other worlds. With no arguments the launcher runs neural validation in batch mode.

The first run uses `uv` to install NumPy for the Flatpak's Python into `${XDG_CACHE_HOME:-$HOME/.cache}/fly-navigator`. Each run prints where it saved `recording.jsonl` and `summary.json` under `${XDG_STATE_HOME:-$HOME/.local/state}/fly-navigator`. The urban world fetches official R2025a PROTOs on first use if they are missing from the local installation.

### Native Webots

For a native Webots install, use a Python with NumPy available to the controller. Run these commands from the FlyBrain root with the repository environment activated and `webots` on PATH.

```sh
source .venv/bin/activate
export OPENBLAS_NUM_THREADS=1
export FLY_NAV_LOG="$PWD/neural-validation.jsonl"
webots --batch --mode=fast --no-rendering --stdout --stderr \
  "$PWD/demos/fly-navigator/webots/worlds/neural_validation.wbt"
uv run --no-sync python -m fly_navigator.webots_metrics "$FLY_NAV_LOG"
```

Use a fresh absolute `FLY_NAV_LOG` path for each native run.

## Trial configuration

`FLY_NAV_TRIALS` accepts an absolute path to a JSON array. The example below changes the target bearing and speed, dims the scene and adds seeded image noise. `yaw` is radians counterclockwise from front. `offset` is the lateral miss distance in meters and `speed` is meters per second. Set `approach: false` for a retreat or set its speed to zero for a stationary target. Noise is the per-channel standard deviation on a 0–255 pixel scale. Gain multiplies pixel values. `distractor` adds a scripted crossing crate in the multi-camera worlds. `FLY_NAV_SEED` seeds sensor noise and connectivity controls, defaulting to zero.

```json
[
  {"name": "rear_dim", "yaw": 3.141593, "offset": -0.32, "speed": 1.45,
   "light": 0.35, "noise": 3.0, "gain": 0.65, "distractor": true}
]
```

Set these environment variables before invoking the launcher. Set `FLY_NAV_VLM_MODEL` for the urban world to the ID of an image-capable model already installed in Ollama. The controller uses `http://127.0.0.1:11434/api/generate` by default. `FLY_NAV_VLM_URL` can specify another Ollama-compatible endpoint or an OpenAI-compatible vision endpoint ending in `/chat/completions`. For a local llama.cpp server with a multimodal GGUF model and its matching projector loaded, set the URL to `http://127.0.0.1:8080/v1/chat/completions` and the model to the server's model ID or alias. When a neural alarm selects a bearing, Webots aims the secondary camera, captures the next frame, and submits it asynchronously. The recorder logs responses, errors, and triggers skipped while the prior request is in flight.

## Interpretation

Each trial records a clean static reference with moving objects hidden. The encoder measures foreground angular width and maps it to the upstream model's left and right input channels. The existing EscapeCircuit computes LC4 and LPLC2 input from temporal expansion and apparent size. Every sector advances the shipped FlyWire connectome, rewired and random connectivity controls, and the original proximity and looming-rate baselines on the same camera cue and simulated time step. All use the shipped fits. The location reported with a trigger comes from camera direction and foreground bearing.

The scripted sphere's collision deadline is when its center crosses the 0.65 m horizontal clearance boundary. The recordings store Supervisor positions separately from perception. The CLI reports detections strictly before that deadline, late-only trials, false alarms on negative trials, lead time, angular error and model-only step timings. Post-contact frames remain in the log to expose late detections. Positive-trial counts indicate whether any alert preceded the deadline. Check the bearing error when judging whether a detector alerted on the intended hazard.

These experiments assume a stationary, calibrated rig, fixed lighting within each trial and a known clear scene at calibration time. A 13-trial benchmark with a single topology seed supports a comparison on these trajectories. It is insufficient for generalizing detection performance. Physical deployment still requires camera calibration, encoding robust to ego-motion, and independent real-world validation.


Alright, thats cool. I now want you to create a specific morphing handle that the blind person can hold and feel, which creates bumps or shrinks based on the availability of movement of that direction. I want it to scale the 360 of the person, meaning the person is able to detect obstacles in 360 by just feeling the handle instead of the current neural trigger. I want the perspective (lidar and camera) to be 360 detection now, and I also want there to be a halt based on the handle. i want to remap the neural trigger for the handle, which the person uses to stop. I want the handle to be displayed to us by a separate interface. I want it to puff up in the direction that the lidar and camera (flybrain) detects so the blind person gets the signal to stop, and dig down for the user to get the approval that its open. 

The flybrain is responsible for making decisions of which direction the devices detect obstacles, as well as controlling the handle. 

I also want the new simulation to have endless obstacles moving just like this one, in all different directions one at a time. I want the camera to be angled to the sky, where we are able to see how the humans move with a top perspetive. I also want the human to move from left to right ot left ot right continuously. 
