# Fly Navigator V2 — Connectome-Driven LiDAR Reflexes and Adaptive Panoramic Visual Assistance

## 1. Existing project and development context

You are working within the Neuraffica FlyBrain repository:

https://github.com/Neuraffica/flybrain

I have already initialized the project using:

```bash
uv run flydeck new-demo fly-navigator
uv sync
```

The existing demo should be located within:

```text
demos/fly-navigator/
```

Webots is already installed on my laptop.

Inspect all existing project files, previous implementations, uncommitted changes, dependencies, and the installed Webots version before making modifications.

This prompt supersedes the previously proposed dual-camera architecture. Do not create an unrelated project or duplicate functionality that already exists.

The objective is to implement a scientifically grounded, connectome-driven visual assistance system for blind and visually impaired pedestrians using one LiDAR sensor, one high-resolution panoramic camera, and genuine fruit fly neural computation.

This is a time-constrained BioCompute hackathon. Prioritize functional simulation, actual biological neural processing, interactive visual demonstration, and experimental validity.

You are authorized to create and modify Webots world files, PROTO definitions, Python controllers, project configuration files, and application code within the project.

Do not merely provide pseudocode or an implementation plan. Execute the development tasks directly wherever local permissions permit.

## 2. Revised project objective

The proposed system consists of three principal components:

1. A continuously operating omnidirectional LiDAR sensor for rapid geometric environmental perception.
2. A high-quality 360-degree panoramic camera for selective semantic interpretation.
3. A central FlyBrain neural decision-making system using actual connectome-derived biological circuitry.

The system should represent a wearable mobility assistance device equipped on a simulated visually impaired pedestrian.

The pedestrian does not need to be a mechanically accurate humanoid. A human-shaped mobile platform or simplified pedestrian surrogate is acceptable, provided that its movement, sensing, reactions, and environmental interactions are physically understandable.

The simulated subject should move through a pedestrian environment and respond dynamically to approaching hazards.

The central innovation is that the FlyBrain acts as the primary computational decision-making system, determining when a hazard requires attention, where attention should be directed, whether movement should be interrupted, and when expensive semantic reasoning should be activated.

A large vision-language model should serve primarily as a supplementary semantic interpretation system rather than the primary autonomous decision-maker.

## 3. Mandatory biological relevance

The FlyBrain neural connectivity must directly and materially influence the system's behavior.

The project must not simply use conventional LiDAR threshold detection while displaying biological neural activations that have no influence on decisions.

The system must use the actual biological models provided in the Neuraffica repository.

Inspect the following repository components, verifying their exact locations and interfaces in the current checkout:

```text
README.md
pyproject.toml
uv.lock

docs/models.md
docs/adding-a-demo.md
docs/project-ideas.md

demos/fly-navigator/
demos/fly-escape/
demos/fly-pursuit/
demos/fly-compass/

packages/flybrain-models/
packages/flybrain-data/
packages/flybrain-edge/

packages/flybrain-models/src/flybrain_models/escape.py
packages/flybrain-models/src/flybrain_models/escape_params.json
packages/flybrain-models/src/flybrain_models/escape_benchmark.py

models/
sim/
```

Investigate the following biological components:

- Escape circuitry.
- LC4 neuronal populations.
- LPLC2 neuronal populations.
- Giant fibre escape pathways.
- Interneuronal populations.
- Descending motor-related neuronal populations.
- Connectome-based pursuit circuitry.
- Connectome-based compass and orientation circuitry.
- Biological connectivity matrices.
- Rewired connectivity variants.
- Randomized connectivity variants.
- Existing fitted neuronal parameters.

Use the original implementations and connectivity data wherever possible.

Do not invent biological models or repository interfaces.

If a proposed biological capability is not implemented in the repository, identify the limitation and implement an explicitly labeled engineering adapter rather than claiming that the functionality is biologically derived.

## 4. Central decision-making architecture

Implement a hierarchical biological decision-making system.

The intended allocation of computational responsibilities is:

| Function | Primary computational component |
|---|---|
| Environmental proximity sensing | LiDAR |
| Raw geometric observation processing | Lightweight sensory adapter |
| Approaching hazard response | FlyBrain escape circuitry |
| Neural threat activation | FlyBrain escape circuitry |
| Directional hazard prioritization | Biological outputs with minimal aggregation |
| Selective visual attention | FlyBrain-controlled attention system |
| Target tracking | FlyBrain pursuit circuitry, if compatible |
| Orientation maintenance | FlyBrain compass circuitry, if compatible |
| Immediate warning activation | FlyBrain neural output |
| Pedestrian movement interruption | FlyBrain neural output |
| Semantic model activation | FlyBrain neural output |
| Object identification | Vision-language model |
| Mechanical command execution | Conventional actuator interface |
| Emergency simulation safety constraints | Independently labeled safety controller |

The FlyBrain should influence as many meaningful decisions as its actual implemented neural capabilities permit.

Conventional software may perform sensor conversion, coordinate transformations, data serialization, motor actuation, scheduling, and safety constraints.

However, conventional software must not silently replace the biological decision-making mechanism.

The system should demonstrate a causal connection between biological connectivity, neuronal activation, and actual simulated behavior.

## 5. Development constraint: visual demonstration before formal data collection

This requirement is mandatory.

Before executing formal automated benchmarking, repeated experimental trials, or large-scale data collection, construct and launch the complete visually inspectable simulation environment.

I want to see the pedestrian, LiDAR, panoramic camera, hazards, neural responses, and corresponding pedestrian reactions directly within the Webots graphical interface.

Do not immediately launch headless experiments or generate final benchmark datasets.

The initial development sequence must be:

1. Construct the pedestrian environment.
2. Configure the simulated pedestrian and sensors.
3. Verify the environment visually inside Webots.
4. Integrate the actual FlyBrain neural model.
5. Demonstrate visible real-time reactions.
6. Demonstrate adaptive panoramic visual attention.
7. Display actual neural decision signals.
8. Present the working simulation for my inspection.
9. Stop and request my approval before beginning formal experimental data collection.

Temporary debugging logs and short integration smoke tests are permitted before approval.

Formal scientific benchmarking must remain disabled until the visual demonstration is approved.

Provide an explicit operating mode such as `interactive` for visualization and `benchmark` for later experimentation.

## 6. Environment 2 — Pedestrian Hazard Benchmark

Develop the previously proposed Environment 2 as the primary simulation environment.

Do not make a separate empty arena the main deliverable. A minimal internal smoke-test world is acceptable if necessary for debugging.

The primary world should resemble a realistic pedestrian walkway or urban sidewalk.

Create or adapt a Webots world such as:

```text
demos/fly-navigator/webots/worlds/pedestrian_hazard.wbt
```

Inspect the installed Webots sample environments and reusable assets before constructing the world.

Reuse existing road, sidewalk, pedestrian, vehicle, building, vegetation, and environmental PROTO assets wherever practical.

The environment should include:

- A continuous pedestrian walkway.
- Adjacent roads or bicycle paths.
- Pedestrian crossings.
- Buildings or urban boundaries.
- Parked vehicles.
- Stationary obstacles.
- Moving pedestrians.
- Moving bicycles or bicycle-like hazards.
- Moving vehicles.
- Environmental clutter.
- Objects approaching from different bearings.
- Nonthreatening moving objects.
- Configurable lighting.

The environment should be visually understandable rather than excessively complex.

Use deterministic scripted movement for the initial hazards if realistic autonomous pedestrian or vehicle controllers are unavailable.

Document which actors use kinematic movement and which use actual physics.

The environment must support both threatening and nonthreatening scenarios. An object being nearby does not automatically mean that it is dangerous.

## 7. Simulated visually impaired pedestrian

Create a clearly identifiable human-shaped pedestrian surrogate equipped with the proposed assistive sensing system.

The subject should be capable of:

- Standing stationary.
- Walking forward.
- Following a predefined pedestrian route.
- Turning.
- Slowing down.
- Stopping.
- Resuming movement.
- Executing limited avoidance behavior when appropriate.

Prioritize reliable movement and visible responses over detailed humanoid biomechanics.

Use realistic, configurable pedestrian movement speeds.

The system may initially follow a predefined nominal walking trajectory. Biological neural decisions should interrupt or modify that trajectory in response to hazards.

The subject must not receive privileged knowledge about surrounding hazards through its movement controller.

A Supervisor may know the positions of all objects for environmental management and later evaluation, but the biological decision-making system must rely on sensor observations.

Visually represent the LiDAR and panoramic camera on the subject.

Include a visible status indicator for the subject's current state:

- Walking normally.
- Monitoring surroundings.
- Hazard detected.
- Warning activated.
- Slowing.
- Stopped.
- Visual attention activated.
- Resuming movement.

Distinguish simulated pedestrian reactions from validated real-world human behavior.

## 8. Primary sensor — Omnidirectional LiDAR

Replace the original low-resolution camera subsystem with a simulated omnidirectional LiDAR.

Use one logical LiDAR sensor with approximately 360-degree horizontal coverage.

Inspect the installed Webots LiDAR implementation and configure a compatible sensor.

Suggested starting parameters, subject to compatibility and performance testing:

```text
Horizontal field of view: 360 degrees
Horizontal resolution: 720 samples
Number of layers: 1 initially
Minimum range: 0.10 meters
Maximum range: 12 meters
Target update frequency: 30 Hz
Sensor mounting height: configurable
Range noise: configurable
```

Support configurable resolution, sensor update period, scanning frequency, range, vertical coverage, noise, and dropout.

If the laptop cannot sustain the initial configuration, reduce computational demands while preserving omnidirectional sensing.

Do not assume a 30 Hz controller update necessarily produces 30 complete independent LiDAR scans per second.

Verify actual scan acquisition behavior.

Read the actual LiDAR range observations through the supported Webots API.

Enable point cloud generation if supported and computationally reasonable.

The sensor should detect:

- Nearby obstacles.
- Approaching objects.
- Receding objects.
- Laterally moving objects.
- Changes in relative distance.
- Hazard bearing.
- Multiple simultaneous objects.

Handle invalid ranges, infinite returns, occlusion, missing samples, and sensor noise.

Provide a visible representation of the LiDAR sensor rays or point cloud inside Webots.

The raw LiDAR scan and its derived sensory information must be available for real-time inspection.

Do not describe LiDAR as intrinsically low-power or low-latency without qualification. These properties depend on sensor hardware, scan frequency, processing requirements, and implementation.

## 9. LiDAR sensory encoding for FlyBrain

The existing FlyBrain EscapeCircuit may accept normalized proximity signals rather than raw LiDAR scans.

Inspect the actual model interface before implementing the sensory adapter.

Partition the LiDAR observation into configurable angular sectors.

Begin with approximately 12 sectors, each spanning 30 degrees, if computationally appropriate.

For each sector, estimate:

- Nearest reliable obstacle distance.
- Robust proximity measurement.
- Relative range change.
- Positive closing speed.
- Object bearing.
- Temporal observation consistency.
- Validity of the observation.

Use spatial filtering and temporal consistency checks to avoid unstable reactions to isolated noisy LiDAR samples.

Avoid using a heavy neural object detector as the primary LiDAR sensory encoder.

A normalized proximity representation may be defined as:

```text
p_i(t) = clip(
    (d_max - d_i(t)) / (d_max - d_min),
    0,
    1
)
```

Relative radial closing speed may be estimated as:

```text
v_closing_i(t) =
    max(0, (d_i(t - dt) - d_i(t)) / dt)
```

Use actual timestamps rather than assuming constant sampling periods.

Where possible, maintain temporal association between observed objects. A change in the minimum range of a sector does not necessarily correspond to the movement of the same object.

If the EscapeCircuit internally computes the positive derivative of proximity, avoid feeding differentiated measurements into a second derivative operation unintentionally.

Account for pedestrian ego-motion when interpreting environmental motion.

A stationary object can still be a collision hazard when the pedestrian is moving toward it.

Preserve a distinction between sensory preprocessing and biological decision-making.

The sensory adapter should generate neural inputs, not predetermine the final hazard decision.

## 10. Actual biological neural integration

Integrate the existing connectome-derived EscapeCircuit implementation.

Its interface may resemble:

```python
from flybrain_models.escape import EscapeCircuit

model = EscapeCircuit.from_pack(
    "escape",
    variant="connectome"
)

output = model.step(
    prox_left=left_input,
    prox_right=right_input,
    dt=elapsed_time
)
```

Verify these interfaces directly from the repository.

Preserve the original biological connectivity, neuronal parameters, activation dynamics, thresholds, and refractory behavior.

The model may be described approximately by the recurrent firing-rate dynamics:

```text
tau * dr/dt = -r + tanh(ReLU(Wr + b + u))
```

Use the repository's actual implementation rather than reconstructing it from this approximate equation.

Where:

```text
r = neuronal activation state
W = biological connectivity-derived weight matrix
b = neuronal bias vector
u = encoded sensory input
tau = neuronal time constant
```

For 360-degree environmental perception, determine a scientifically understandable mapping between the angular LiDAR sectors and the existing biological model's sensory channels.

Possible implementations include:

- Independent bilateral circuits covering multiple directional regions.
- Adjacent angular sector pairs.
- A documented bank of connectome-derived reflex circuits.

Choose a computationally efficient architecture and explain its limitations.

Replicating bilateral biological circuits around a panoramic sensor is an engineering extension, not a literal reconstruction of the fruit fly's complete nervous system.

Maintain independent persistent neural states where required.

Do not reset neural states on every LiDAR scan.

Reset them only when initializing an independent trial or explicitly restarting the simulation.

Retrieve and display actual:

- LC4 neuronal activation.
- LPLC2 neuronal activation.
- Giant fibre activation.
- Interneuron activation.
- Descending neuron activation.
- Neural hazard decision variable.
- Neural trigger threshold.
- Trigger events.
- Directional activation.
- Complete individual-neuron activation vectors, where available.

Do not generate artificial neuronal values or animations that are disconnected from the actual network.

## 11. Biological threat prioritization

The FlyBrain should determine which observed region deserves immediate attention.

For each angular region, derive an activation score from the actual biological circuit output.

Conceptually:

```text
a_i(t) = biological hazard activation of sector i
```

Select the most urgent valid sector:

```text
i_star(t) = argmax_i a_i(t)
```

The selected bearing should determine the direction of immediate hazard warnings and secondary panoramic visual attention.

Use minimal conventional aggregation to compare biological outputs.

Do not substitute a conventional distance threshold as the actual threat selection mechanism.

Support multiple simultaneous hazards.

If two regions produce competing neural activations, implement a documented attention arbitration mechanism.

Include configurable hysteresis and refractory handling to prevent unstable switching.

Investigate whether the existing pursuit circuit can contribute to directional target tracking.

If compatible, use actual connectome-derived pursuit outputs to maintain attention on moving objects.

Do not make optional pursuit or compass integration a blocker for the primary escape circuitry.

## 12. Secondary sensor — High-quality 360-degree panoramic camera

Replace the original directional high-resolution camera with one high-resolution panoramic camera.

Use Webots' supported panoramic, spherical, or cylindrical projection mode as appropriate for the installed version.

Suggested initial configuration:

```text
Horizontal field of view: approximately 360 degrees
Initial resolution: 1024 × 512
Optional resolution: 2048 × 1024
Target update frequency: 10–15 FPS
Camera mounting height: approximately head level
Projection: panoramic
```

Make the settings configurable.

Verify actual horizontal coverage and vertical field of view.

Avoid introducing additional independent camera devices unless technically necessary. If a multi-view implementation is required to emulate a single panoramic camera, document it clearly.

The primary sensing modality remains LiDAR.

The panoramic camera should provide semantic information when biologically determined attention is activated.

Because a panoramic camera already observes every horizontal direction, implement computational directional attention rather than unnecessary mechanical camera rotation.

Use the LiDAR-selected bearing to identify an angular region of interest within the panoramic image.

Implement:

- Bearing-to-image-coordinate transformation.
- Projection-aware angular region extraction.
- Panoramic seam handling.
- Perspective reprojection of selected regions when appropriate.
- Configurable attention-region width and height.
- Adaptive tracking of moving hazards.
- Image acquisition triggered by biological attention.

Display the entire panoramic image and the selected attention region.

The selected region should visibly move as the biological system changes its attention.

If the camera is inactive, preserve a clear distinction between unavailable images, cached images, and newly acquired observations.

## 13. Adaptive visual assistance and negative feedback

Implement a closed-loop visual attention mechanism.

The intended progression is:

```text
LiDAR observation
    → sensory encoding
    → biological neural activation
    → hazard prioritization
    → attention target
    → panoramic region extraction
    → updated LiDAR observation
    → updated biological neural state
    → updated visual attention
```

The selected attention region should dynamically follow an approaching or moving hazard.

Define a wrapped angular tracking error:

```text
e(t) = atan2(
    sin(target_bearing - attention_bearing),
    cos(target_bearing - attention_bearing)
)
```

Use a stable attention update mechanism, potentially:

```text
attention_rate = clip(
    Kp * e(t),
    -maximum_attention_rate,
    maximum_attention_rate
)
```

This creates actual negative feedback through reduction of angular attention error.

If the repository's pursuit model can provide suitable directional control, integrate it as the biological tracking mechanism.

Clearly distinguish direct geometric region selection from biologically controlled target selection.

The target bearing must originate from neural decision outputs and associated sensor observations, not Supervisor ground truth.

The visual attention system should adapt when:

- A hazard moves laterally.
- A hazard approaches from behind.
- A second hazard becomes more urgent.
- The original hazard recedes.
- The pedestrian rotates.
- The neural trigger becomes inactive.

## 14. FlyBrain-controlled pedestrian reactions

The central neural system should produce physically visible decisions.

Implement a simple operational decision state machine, with transitions driven by actual biological outputs wherever supported:

```text
NORMAL_MOVEMENT
MONITORING
HAZARD_DETECTED
WARNING_ACTIVE
SLOWING
STOPPED
ATTENTION_ACTIVE
RECOVERY
```

The biological escape trigger should be capable of causing an immediate pedestrian stop request or warning.

The severity and direction of neural activation should influence the simulated warning and attention target.

Implement configurable pedestrian deceleration and reaction execution delay.

Do not instantaneously teleport the pedestrian away from hazards.

Distinguish:

- Neural decision time.
- Motor command issuance time.
- Movement deceleration.
- Complete stopping time.
- Recovery and resumed movement.

Provide a separate hard emergency safety constraint for simulation purposes.

Log and visually distinguish emergency interventions from biological decisions.

A conventional emergency intervention must not be counted as a successful FlyBrain hazard response.

Do not allow a vision-language model to suppress, delay, or override an immediate biological safety alert.

## 15. Vision-language model integration

Implement a modular, configurable VLM interface.

The VLM receives the high-quality panoramic image region selected by the FlyBrain attention mechanism.

Its responsibilities are limited primarily to:

- Object identification.
- Environmental context description.
- Semantic interpretation.
- Possible hazard category.
- Concise supplementary assistance messages.
- Reporting uncertainty.

The VLM should not be the primary controller of pedestrian movement or emergency reactions.

The VLM should be activated only when the biological decision system requests semantic assistance.

Implement asynchronous inference so that a slow VLM response cannot interrupt LiDAR acquisition, neural updates, or immediate reactions.

Provide a configurable backend for a publicly available vision-language model.

Support a disabled-VLM mode and a clearly labeled development backend.

Do not fabricate semantic results.

Do not hardcode API credentials.

If a suitable public VLM is unavailable locally, complete the panoramic attention mechanism and display the actual selected image region first.

A working biological reflex and attention system is more important than an incomplete system waiting for external model access.

## 16. Mandatory Webots graphical visualization

Before formal experimentation, the simulation must provide an understandable and visually inspectable graphical demonstration.

I want to see the complete system operating inside the actual Webots application.

Configure the default world viewpoint to clearly display the pedestrian, surrounding walkway, approaching objects, and sensor equipment.

Provide additional viewpoints where appropriate:

- Third-person pedestrian view.
- Overhead environment view.
- First-person or sensor-level view.

Display the following in real time, using supported Webots visualization features, Display devices, Supervisor labels, or an integrated monitoring window where necessary.

### A. Physical simulation

- Pedestrian position and movement.
- Surrounding environment.
- Moving pedestrians and vehicles.
- Approaching hazards.
- Stationary obstacles.
- Sensor placement.
- Actual pedestrian reactions.

### B. LiDAR visualization

- LiDAR rays or point cloud.
- Approximate 360-degree sensing region.
- Detected obstacle geometry.
- Current sector divisions.
- Selected hazard sector.
- Estimated hazard distance.
- Estimated relative closing speed.
- Selected hazard bearing.

### C. Panoramic vision visualization

- Live panoramic camera feed.
- Current biologically selected attention region.
- Extracted high-resolution image region.
- Target bearing.
- Attention tracking status.
- VLM activation status, if enabled.

### D. Biological neural visualization

- Actual LC4 neuronal activity.
- Actual LPLC2 neuronal activity.
- Actual giant fibre activity.
- Neural activation per angular sector.
- Current neural decision variable.
- Trigger threshold.
- Biological hazard trigger.
- Actual directional neural output.
- Neuronal activity over time.

### E. Decision visualization

- Current pedestrian state.
- Current biologically selected hazard.
- Immediate warning status.
- Stop or slow-down command.
- Camera attention activation.
- Recovery state.
- Emergency intervention status.

Use real-time values produced by the simulation.

Do not display fabricated numerical metrics or neural activation values.

If a complete graphing dashboard cannot be embedded directly into the Webots interface, prioritize native Webots visualization for the world, sensors, selected hazard, and current decisions.

Provide an optional companion monitoring panel for additional neural plots.

The core simulation must remain understandable without depending on a separate dashboard.

## 17. Interactive demonstration scenarios

Implement a selectable set of interactive scenarios within the same pedestrian environment.

### Scenario A — Forward approaching hazard

The pedestrian walks forward while another object approaches directly.

Demonstrate:

- LiDAR detection.
- Increasing biological neural activation.
- Giant fibre trigger.
- Immediate pedestrian warning or stop.
- Panoramic attention toward the approaching object.

### Scenario B — Hazard approaching from behind

A bicycle-like object approaches the pedestrian from behind.

Demonstrate:

- Omnidirectional LiDAR awareness.
- Posterior biological sector activation.
- Directional warning.
- Panoramic attention toward the rear.

### Scenario C — Lateral crossing

An object crosses the pedestrian's path from one side.

Demonstrate:

- Directional activation.
- Changing relative geometry.
- Attention tracking.
- Appropriate reaction or absence of reaction.

### Scenario D — Nonthreatening nearby movement

A nearby pedestrian moves parallel to the subject without entering a collision trajectory.

Demonstrate whether the biological system can avoid unnecessary warnings.

Do not assume it will succeed. Expose false alarms honestly.

### Scenario E — Competing hazards

Two objects approach from different bearings.

Demonstrate:

- Multiple biological sector activations.
- Threat prioritization.
- Switching or maintaining panoramic attention.
- Corresponding pedestrian response.

### Scenario F — Recovery

An initially threatening object stops or moves away.

Demonstrate:

- Changing sensory inputs.
- Decaying neural activation.
- Warning deactivation.
- Attention release.
- Eventual pedestrian recovery.

Provide convenient mechanisms to reset or switch scenarios without manually reconstructing the Webots world.

Where practical, support keyboard controls or configurable interactive commands.

## 18. Reaction-time measurement architecture

Prepare instrumentation for measuring reaction time, but do not conduct formal benchmarking before my approval.

The system must distinguish different definitions of reaction time.

### Sensor detection delay

```text
T_sensor =
    first_relevant_sensor_observation
    - ground_truth_hazard_onset
```

### Biological neural response delay

```text
T_neural_response =
    biological_trigger_simulation_time
    - first_relevant_sensor_observation_time
```

### Actual neural computation time

```text
T_neural_compute =
    neural_step_wall_clock_end
    - neural_step_wall_clock_start
```

### Immediate warning latency

```text
T_warning =
    warning_activation_time
    - ground_truth_hazard_onset
```

### Movement execution latency

```text
T_actuation =
    movement_response_time
    - biological_trigger_time
```

### Complete stopping latency

```text
T_stop =
    complete_stopping_time
    - ground_truth_hazard_onset
```

### Selective visual attention latency

```text
T_attention =
    valid_attention_region_acquisition_time
    - biological_trigger_time
```

### Semantic response latency

```text
T_semantic =
    VLM_response_completion_time
    - VLM_request_start_time
```

### Hazard warning lead time

```text
T_lead =
    actual_or_counterfactual_collision_time
    - warning_activation_time
```

Only calculate warning lead time when a meaningful collision or counterfactual collision trajectory exists.

Use simulation timestamps for simulated physical event progression.

Use monotonic wall-clock timing for actual computational durations.

Never subtract timestamps belonging to different clock domains.

Log the simulation time step, sensor sampling periods, LiDAR scan frequency, actual controller execution time, and simulation real-time factor.

The selected simulation time step and sensor frequency must be considered when interpreting measured reaction times.

Do not claim sub-frame biological reaction measurements when the sensor sampling period or simulation time step cannot support such temporal resolution.

## 19. Prepare scientific comparison models

Prepare, but do not yet execute formal benchmark campaigns against, the following models:

1. Actual connectome-derived FlyBrain escape circuit.
2. Rewired connectivity control.
3. Randomized connectivity control.
4. Conventional LiDAR proximity threshold.
5. Conventional LiDAR closing-speed threshold.
6. Conventional time-to-collision detector.
7. Optional continuously operating VLM baseline.
8. Optional conventional event-triggered VLM baseline.

All models should receive equivalent sensor observations.

For open-loop comparisons, replay identical LiDAR observations into each model.

For closed-loop comparisons, execute separate trials with identical initial conditions and scenario seeds.

Do not allow the action of one model to alter the observations received by competing models within an open-loop comparison.

Preserve the distinction between biological performance, conventional baseline performance, and independent emergency interventions.

The experiment must allow investigation of whether biological connectivity provides a measurable advantage.

The outcome must not be predetermined.

## 20. Prepare future data collection infrastructure

Develop the data collection interfaces and schemas now, but leave formal experimental recording disabled by default.

After visual approval, the experiment framework should record:

### Environmental observations

- Scenario identifier.
- Subject position, orientation, and velocity.
- Hazard position and velocity.
- Relative distance and bearing.
- Ground-truth hazard onset.
- Collision trajectory.
- Ground-truth collision or closest-approach event.

### LiDAR observations

- Raw range scans.
- Point cloud observations, if enabled.
- Sensor timestamps.
- Scan frequency.
- Sector assignments.
- Normalized proximity inputs.
- Estimated closing speed.
- Invalid range indicators.
- Sensor noise configuration.

### Biological neuronal observations

- Individual neuronal activation vectors.
- Neural population activations.
- LC4 activity.
- LPLC2 activity.
- Giant fibre activity.
- Interneuron activity.
- Descending neuron activity.
- Decision variables.
- Trigger thresholds.
- Trigger events.
- Refractory state.
- Model variant.
- Processing sector.
- Connectivity identifier.

### Pedestrian behavior

- Current movement state.
- Neural warning event.
- Stop or slow-down request.
- Movement command timestamp.
- Actual movement response timestamp.
- Stopping distance.
- Recovery time.
- Emergency override event.

### Panoramic attention

- Selected hazard bearing.
- Current attention bearing.
- Angular attention error.
- Selected image region.
- Camera acquisition timestamp.
- Attention switching events.
- Attention tracking duration.
- Camera active duty cycle.

### Computational performance

- Sensor preprocessing latency.
- Neural computation latency.
- Decision aggregation latency.
- Attention extraction latency.
- VLM latency.
- CPU utilization.
- Process memory consumption.
- Effective simulation frame rate.
- Simulation real-time factor.
- VLM invocation count.

Prepare CSV, JSON, JSONL, and compressed NPZ exports where appropriate.

Record experimental configuration, random seeds, repository commit hash, biological data version, Webots version, sensor configuration, model parameters, and hardware metadata.

Do not begin formal dataset collection until explicitly instructed.

## 21. Future experimental objectives

Once the interactive simulation has been visually approved, support the following experiments:

### Experiment 1 — Biological reaction time

Measure whether actual connectome-derived neural circuitry produces useful hazard responses under various approach velocities and distances.

### Experiment 2 — Biological connectivity significance

Compare biological, rewired, and randomized neural connectivity under identical sensory observations.

### Experiment 3 — Conventional detection comparison

Compare the FlyBrain against conventional proximity, closing-speed, and time-to-collision detectors.

### Experiment 4 — LiDAR sensitivity

Vary scan frequency, angular resolution, range, noise, and sensor dropout.

Determine how sensor limitations affect biological hazard response.

### Experiment 5 — Adaptive panoramic attention

Measure the accuracy and speed of attention-region selection under stationary, moving, and competing hazards.

### Experiment 6 — Closed-loop pedestrian reaction

Measure collision avoidance, stopping distance, reaction latency, false alarms, and recovery behavior.

### Experiment 7 — Selective semantic processing

Compare continuous VLM inference against conventional and biologically triggered VLM inference.

Measure inference request reduction, semantic acquisition latency, and detection performance.

These experiments are future objectives. Implement the capability to execute them, but do not run full experimental sweeps yet.

## 22. Scientific accuracy requirements

The biological motivation is that fruit flies possess specialized visual and escape circuits capable of rapid responses to environmental threats.

The project is motivated by reported differences between biological neural reaction times and computationally expensive multimodal AI reasoning.

However:

- A software simulation of a fruit fly neural circuit is not equivalent to a living fruit fly.
- Biological visual reaction times are not automatically the reaction times of the implemented neural model.
- LiDAR sensing latency contributes to total system reaction time.
- High-frequency sensor measurements do not guarantee high-frequency independent environmental observations.
- Simulated computational latency must be measured separately from simulated physical reaction time.
- Physical energy savings cannot be established through simulation alone.
- The biological network is not guaranteed to outperform classical threshold or time-to-collision algorithms.
- Faster detection is not necessarily better if it increases false alarms.
- The current EscapeCircuit may not support unrestricted intelligent decision-making.
- LiDAR does not detect every mobility hazard, including some transparent surfaces, drop-offs, and objects outside its vertical sensing region.

Do not present hypothetical numbers as experimental findings.

Do not claim that the system reacts in 5–20 milliseconds unless appropriately measured.

Do not claim orders-of-magnitude superiority over VLMs without comparable experimental measurements.

This is an experimental visual assistance prototype, not a validated replacement for established mobility aids.

## 23. Development progression and acceptance gates

Execute the development in the following order.

### Phase A — Repository and simulator verification

- Inspect the existing fly-navigator template.
- Verify actual FlyBrain biological models.
- Inspect Webots installation and available assets.
- Verify Python environment compatibility.
- Execute a small neural integration smoke test.

Acceptance criterion: actual biological neural computation executes successfully.

### Phase B — Pedestrian environment

- Construct Environment 2.
- Add a visually identifiable pedestrian surrogate.
- Add moving hazards.
- Configure walking and obstacle trajectories.
- Configure the default graphical viewpoint.
- Launch the world in Webots.

Acceptance criterion: the environment is visible and interactively operational.

### Phase C — Sensor integration

- Install the simulated 360-degree LiDAR.
- Install the high-resolution panoramic camera.
- Acquire actual range and image data.
- Verify sensor coverage and coordinate conventions.
- Display LiDAR rays and panoramic camera imagery.

Acceptance criterion: both sensory modalities produce actual observable data.

### Phase D — Biological intelligence

- Encode LiDAR observations.
- Integrate the original biological EscapeCircuit.
- Implement persistent sector-specific neural states.
- Display real neural activations.
- Implement biologically controlled warnings and pedestrian reactions.

Acceptance criterion: approaching hazards produce observable biological activation and corresponding simulated behavior.

### Phase E — Adaptive visual attention

- Select hazard regions using biological decisions.
- Extract the corresponding panoramic image region.
- Implement dynamic attention tracking.
- Display the attention region and its updates.
- Add optional VLM integration.

Acceptance criterion: the selected visual region visibly follows biologically prioritized hazards.

### Phase F — Interactive validation

- Demonstrate the forward hazard.
- Demonstrate a rear hazard.
- Demonstrate lateral movement.
- Demonstrate competing hazards.
- Demonstrate recovery.
- Verify sensor, neural, and movement status displays.
- Correct integration errors.

Acceptance criterion: the complete system is visually inspectable within Webots and produces genuine biological decisions.

### Phase G — Await approval

Stop before formal experimental benchmarking.

Provide the exact path to the working Webots world.

Provide the exact command needed to launch it.

Explain the available interactive controls and how to switch scenarios.

Explain how to inspect the LiDAR, panoramic camera, neural activity, and biological decisions.

Report which features are implemented, which are verified, and which remain incomplete.

Allow me to inspect the simulation and request modifications.

Do not initiate automated scientific data collection until I explicitly approve the visual simulation.

### Phase H — Formal data collection

Only execute this phase after my approval.

Run reproducible experiments and produce quantitative scientific comparisons using the prepared instrumentation and experiment framework.

## 24. Required project files and deliverables

Respect the existing generated demo structure.

Create or adapt modules with responsibilities equivalent to:

```text
demos/fly-navigator/
├── README.md
├── pyproject.toml
├── src/
│   └── fly_navigator/
│       ├── config.py
│       ├── lidar_encoder.py
│       ├── neural_engine.py
│       ├── neural_monitor.py
│       ├── threat_manager.py
│       ├── pedestrian_controller.py
│       ├── panoramic_attention.py
│       ├── vlm_interface.py
│       ├── experiment_manager.py
│       ├── data_logger.py
│       ├── metrics.py
│       └── visualization.py
├── webots/
│   ├── worlds/
│   │   └── pedestrian_hazard.wbt
│   ├── controllers/
│   └── protos/
├── experiments/
├── tests/
└── results/
```

Avoid unnecessary duplication.

Maintain a working implementation after each development phase.

Use the existing uv-managed environment for dependencies.

Verify the exact Webots Python controller interpreter configuration.

Provide automated tests for sensory encoding, neural state preservation, angular coordinate conversion, panoramic seam handling, trigger logic, timing instrumentation, and decision execution.

If a feature cannot be tested, state that explicitly.

## 25. Final implementation instructions

Begin by inspecting the existing repository, fly-navigator template, and Webots installation.

Implement the actual simulation and biological integration directly.

Prioritize the Environment 2 pedestrian hazard world over separate demonstration environments.

Use one logical omnidirectional LiDAR and one high-resolution panoramic camera.

Make FlyBrain the central biological reflex, hazard prioritization, and selective attention decision system.

Make the pedestrian's reactions and camera attention visibly dependent on actual biological neural outputs.

Reuse existing assets and biological code rather than recreating unnecessary infrastructure.

Keep development focused on a working, interactive demonstration suitable for a one-day hackathon.

Do not spend excessive time on optional dashboards, environmental aesthetics, advanced biomechanics, or large benchmark campaigns before the simulation functions.

Do not stop after producing an architectural plan.

Continue until the simulation is visually operational, or report a concrete blocker with precise troubleshooting instructions.

The immediate deliverable is a functional, interactive Webots demonstration that I can personally inspect before beginning scientific experimentation.