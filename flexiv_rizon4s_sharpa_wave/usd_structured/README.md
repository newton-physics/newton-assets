# About Structured USD Robots

[This layer](./rizon4s_sharpa_wave.usda) is the main entrypoint for the asset, called the Asset Interface. Consuming users/code/applications should load this file to access the fully composed USD Robot. The interface is a lightweight plain text layer & the bulk of the robot is behind a Payload, enabling delayed-load access to the asset.

The pertinent simulation data is contained in the [Physics Layer](./Payload/Physics.usda) within the Payload. This is a plain text layer, for legibility & ease of editing. It includes all `UsdPhysics` and `NewtonPhysics` schemas & attributes, so tuning simulation values can be entirely accomplished by editing this layer alone.

Larger structural changes (e.g. adding new bodies or colliders) would require editing several layers & is best done with a USD aware application rather than by manual edits.

## Layers

The layers were split from one USD stage of the robot, without changing its bodies, joints or mass properties:

- `Payload/Physics.usda`: rigid bodies, mass properties, collision schemas and the joints.
- `Payload/Geometry.usda`: the body transforms and the mesh prims, which reference `Payload/GeometryLibrary.usdc`.
- `Payload/Materials.usda`: the materials, which reference `Payload/MaterialsLibrary.usdc`, and their bindings.

The body hierarchy is flat: every body is a child of `Geometry`, and the joints are under `Physics`.

## Fingertips

Each finger's distal link (`right_<digit>_DP`) collides through eight convex parts under `distal_coacd`, the rigid core under the fingertip skin (see `../distals`). The `right_<digit>_elastomer` bodies carry the skin's visual mesh but no collider; attach the pads of `../pads` to them, in their body frame, for fingertip contact.

## Joints

The 29 revolute joints carry their limits, an effort limit (`drive:angular:physics:maxForce`) and a velocity limit (`newton:velocityLimit`, in degrees per second), and the settings below. USD drive gains of angular joints are per degree; the table lists them per radian.

| Joint | Stiffness (N·m/rad) | Damping (N·m·s/rad) | Armature (kg·m²) | Friction loss (N·m) |
|---|---|---|---|---|
| `joint1` / `joint2` | 289 / 673 | 61 / 143 | 3.17 | – |
| `joint3` / `joint4` | 224 / 373 | 36 / 59 | 1.38 | – |
| `joint5` / `joint6` / `joint7` | 237 / 232 / 186 | 13 / 12 / 9.9 | 0.13 | – |
| Thumb `CMC_FE` / `CMC_AA` | 6.95 / 13.2 | 0.268 / 0.370 | 0.0032 | 0.132 |
| `MCP_FE` / `MCP_AA` (all digits) | 4.76 / 6.62 | 0.202 / 0.238 | 0.00265 | 0.07456 |
| `PIP`, thumb `IP` | 0.9 | 0.0418 | 0.0006 | 0.01276 |
| `DIP` | 0.9 | 0.0350 | 0.00042 | 0.00378738 |
| Pinky `CMC` | 1.38 | 0.0232 | 0.00012 | 0.012 |

- **Arm:** the position actuator gains and joint armature of the MuJoCo Menagerie [flexiv_rizon4s](https://github.com/google-deepmind/mujoco_menagerie/blob/fb36886b3023db08c198264e1e9956ab202c3e3b/flexiv_rizon4s/flexiv_rizon4s.xml).
- **Hand:** the position actuator gains, joint armature and friction loss of Sharpa's [right_sharpa_wave.xml](https://github.com/sharpa-robotics/sharpa-urdf-usd-xml/blob/87de65dc893569ea638a69853ef6340008898eb1/wave_01/right_sharpa_wave/right_sharpa_wave.xml). Its actuators give a damping ratio of 0.9; the damping here is `2 · 0.9 · sqrt(stiffness · armature)`.
- **Limits:** the hand's joint limits are those of Sharpa's `wave_01` model. The firmware soft limits in its [joint_soft_limits.py](https://github.com/sharpa-robotics/sharpa-urdf-usd-xml/blob/87de65dc893569ea638a69853ef6340008898eb1/wave_01/W01_firmware_joint_limits/joint_soft_limits.py) are up to 0.1 rad tighter and are not authored here.
- **Gravity compensation:** every body has `mjc:gravcomp = 1` and the seven arm joints have `mjc:actuatorgravcomp = 1`, so `SolverMuJoCo` cancels the weight of the arm and the hand through the arm's actuators, as the arm's controller does.

## Self-Collision

With self-collision enabled, the 15 convex parts of the palm and the 8 parts of each distal link produce many broad-phase pairs. At the default pose `SolverMuJoCo` reports 2,200 contacts, so its contact buffer (`nconmax`) must be larger; its default is large enough.
