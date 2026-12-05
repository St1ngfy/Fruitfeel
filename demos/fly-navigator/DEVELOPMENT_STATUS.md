# Fly Navigator V2 development status

## Current stage — grip-directed retreat

Purple is the deepest inward pad and directs a step toward that side. Teal indicates observed clearance only. The wearer reads the same pad vector displayed by GTK and applied to the physical mesh. It halts, allows 96 ms to react, then takes a stride of up to 0.75 m, cancelling if the pad ceases to indicate open space. Hazard trajectories are anchored in world coordinates at encounter start. They cannot follow the wearer during an evasive step.

Each sector sends its upstream escape drive and LC4/LPLC2 side readout through a fixed diagonal opponent projection into another copy of the actual escape connectome. A retreat input requires concurrent positive LiDAR proximity and panoramic orange occupancy above the empty-scene baseline in the source sector. Only observed open destination pads accept retreat input. The strongest destination GF output above its shipped normalized threshold produces purple. With 12 pads the projection is 150° from the source, leaving a lateral component on a frontal approach. Centered input has a fixed asymmetry. The sector projection, sensory encoding, clearance mask and pad mapping are engineering choices. The retreat pathway is an application of the escape circuit to a new task, not an experimentally established fly motor pathway.

Checks exercised all 12 threat bearings, restricted destinations and stale frames. A single graphical cart collision-course check yielded 0.54 m minimum clearance using a horizontal rectangular cart footprint and 0.21 m pedestrian radius. The straight walking reference overlapped that footprint. This smoke check is not a real pedestrian or a formal performance evaluation. Unmarked or poorly visible obstacles may produce a stop without a purple cue.

Modified lidar_reflex.py, tactile_handle.py, pedestrian_v2.py, handle_window.py and this status file. Formal benchmarking still awaits approval.

## Previous stage — continuous panoramic tactile simulation

Launch `~/flybrain/demos/fly-navigator/webots/run-fedora.sh pedestrian_v2`. The Fedora launcher opens Webots and a separate GTK 3 handle window. The viewer needs system Python with PyGObject, GTK 3 and cairo. The two windows exchange only the latest live pad commands through a local Unix socket.

The observer looks down on the path while the pedestrian walks left to right. One orange cart, drum or ball passes at a time. Encounter headings advance 150° per pass, visiting all 12 directions. Each object begins and ends beyond LiDAR range. The walker wraps to the left between passes. Press N for the next encounter or R to restart the current one.

LiDAR, panoramic image and attention crop are visible together in Webots. The 720-ray LiDAR and 1024×512 spherical camera update every 32 ms. Across each body-relative sector the visual encoder measures orange angular occupancy in an equatorial band. It combines this cue with LiDAR inverse depth using 1 − (1 − visual)(1 − proximity). Visual detection is specific to the marked simulated hazards. The escape circuit uses the combined input and temporal change. Its normalized giant-fiber drive sets outward deformation and selects urgency. The independently observed, fully sampled clear sector can retract when neural drive is quiet. A sector without sufficient evidence stays neutral. Thus evidence for clearance, angular coordinates and movement actuation are conventional engineering. The measured-connectivity circuit supplies obstacle salience and urgency.

Any urgent tactile pad commands a halt. Walking resumes when no pad is urgent. The enlarged viewer and the physical model consume the same values. GTK is a live simulated readout. This stage does not establish safe passage or validate physical tactile guidance.

A graphical smoke check confirmed a pad-driven halt, real panoramic obstacle pixels, the restored overlays and an automatic transition to the second obstacle. No formal benchmark data was collected.

## Previous stage — handheld tactile surface

Launch the world and its handle overlay together with `~/flybrain/demos/fly-navigator/webots/run-fedora.sh pedestrian_v2`. Click the scene and press **1**, **2**, **3** or **R** to select a left pass, right pass, rear pass or replay. The overlay enlarges the radial pads on the walker’s right-hand grip. Front is up. The white circle marks the neutral radius.

The default ring has 12 independent wedges. Edit WALKER.customData in pedestrian_v2.wbt to select 4–72 sectors. Each sector retains one original FlyBrain escape model. LiDAR inverse depth supplies proximity. Measured FlyWire connectivity and fitted dynamics produce the normalized giant-fiber drive. Within 4 m, a finite return creates an outward pad whose amplitude grows with proximity and neural drive. Drive ≥1 produces a strong outward pad. Walking pauses while any urgent sector center is within 45° of forward. Rear and side pads remain active while walking. Camera attention retains its separate neural event timer and pursuit circuit.

A fully observed sector whose finite returns are all at least 4 m away depresses. Missing or incomplete clearance evidence is neutral, including infinite readings which can be ambiguous in Webots. A valid close return still raises a pad when other rays are missing. The simulator supplies a fresh scan on each 32 ms synchronized step. The adapter accepts an explicit stale flag for other acquisition rates. Clearance applies only at the horizontal scan height. Surface geometry, thresholds and gait response are simulation design choices. No human tactile perception or real pedestrian guidance has been validated.

Implementation touches lidar_reflex.py, tactile_handle.py, pedestrian_v2.py, pedestrian_v2.wbt and its .wbproj overlay layout. Directional checks exercised all bins with 8, 12 and 16 sectors, observed clearance and stale input. A GUI smoke check showed the first urgent forward pad at 2.46 simulated seconds, with the walking command held and subsequent side bumps visible. Formal experimental collection remains pending approval.

## Earlier interactive pedestrian stage

From the FlyBrain root, run `./demos/fly-navigator/webots/run-fedora.sh pedestrian_v2`. Click the 3D view. Press **1** for a cart passing on the left, **2** for the right, **3** for an overtaking cart and **R** to replay. The walker holds at the end of the route. The GUI stays open. This world creates no trial recordings. Formal data collection requires explicit user approval.

## Implemented mechanics and computation

The scene uses Webots R2025a's urban PROTOs, a human-shaped kinematic walker and a kinematic delivery cart. The walking command advances the surrogate at 0.65 m/s. A fixed lateral separation allows inspection of close passes without contact. These scripted paths do not model human gait, balance, contact avoidance or injury.

One cylindrical 720-ray LiDAR scans a horizontal plane at 1.78 m every 32 ms, with a 12 m maximum range. Each of eight body-relative sectors supplies the nearest finite positive range and its ray bearing to one persistent upstream EscapeCircuit. Coordinates are positive left. Input strength is clipped normalized inverse depth, zero at 4 m and saturated at 1.55 m. The signed within-sector bearing attenuates the opposite channel. This mapping and the replicated sectors are engineering assumptions. Sector changes can excite the model as an object moves laterally.

The FlyWire escape pack provides 351 neurons and 2,212 nonzero connections per copy. Upstream signed synapse counts, fitted presynaptic gains, biases and leaky firing-rate dynamics propagate size-like input through LPLC2 and its positive derivative through LC4 to DNp01. The shipped giant-fiber threshold crossing triggers a warning, a 1.6 s stop and a camera request. Subsequent neural triggers renew the stop. Peak normalized GF drive prioritizes competing sectors. Range thresholds alone never issue motor commands.

A single spherical 1024×512 camera acquires imagery during attention. The selected ray initializes the ROI bearing. The pursuit circuit receives the wrapped bearing error. Its LC10a → AOTU019/AOTU025 → DNa02 pathway supplies the turn rate used to update the ROI, capped at 2 rad/s. A wrapped 240×120 pixel crop follows the selected direction. It is an equatorial image strip. The last crop stays visible after capture ends. The HUD shows actual giant-fiber and DNa02 activity, drive, walking state and attention bearing. The small scan display draws every eighth ray with a finite return.

The upstream compass uses EPG, PEN, PEG and Delta7 signed recurrent connectivity and decodes EPG population-vector heading. The walker holds a fixed yaw in this stage, so no compass estimate is needed. Visual recognition, VLM calls, noise/dropout sweeps and benchmark comparisons are deferred. The next dependency is user inspection of scene readability, stopping behavior and attention tracking.

## Files and verification

The attached master reference is preserved verbatim in PROJECT_SPEC.md. New V2 implementation files are webots/worlds/pedestrian_v2.wbt, webots/worlds/.pedestrian_v2.wbproj, webots/controllers/pedestrian_v2/pedestrian_v2.py and src/fly_navigator/lidar_reflex.py. The Fedora launcher adds a graphical V2 mode. The V1 worlds and upstream neural implementations retain their original files.

All 60 upstream escape, pursuit and compass model tests passed. A short graphical integration check observed a first trigger at 2.50 simulated seconds. The walker remained at x = −1.38 m across successive triggers while selected bearings shifted from +23° to +161°. The active Webots camera returned a 1024×512 BGRA buffer, and the controller extracted a crop. This is an interactive smoke check. Detection reliability, exact bearing accuracy and real-world mobility performance remain unevaluated.
