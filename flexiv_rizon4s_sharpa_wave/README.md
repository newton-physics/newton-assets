# Flexiv Rizon 4s with Sharpa Wave Hand Simulation Assets

## Overview

This folder contains a [Flexiv](https://www.flexiv.com/) Rizon 4s arm with a [Sharpa](https://www.sharpa.com/) Wave hand, the geometry of the hand's fingertip tactile sensors, and a recorded peg insertion.

The subfolders contain:

- **usd_structured**: `rizon4s_sharpa_wave.usda`, the entry point of the robot as structured USD layers, with the physics, geometry and materials layers under `Payload/`. The robot has 44 bodies and 29 revolute joints (7 arm, 22 hand), with convex collision meshes and visual meshes. The fingertip surfaces have no collider in the USD; add the pads below to the `right_<digit>_elastomer` bodies. The hand is mounted on the arm's flange through an adapter plate with a mount arm (0.049 kg). See the [usd_structured README](usd_structured/README.md).
- **pads**: the fingertip tactile pads.
  - `thumb_mesh.npz` and `4f_mesh.npz`: pad colliders for the thumb and for the four fingers (1,000 triangles each), in the frame of the robot's `right_<digit>_elastomer` bodies.
  - `thumb.newton_sdf.npz` and `4f.newton_sdf.npz`: signed distance fields of the detailed pad surfaces, saved with `newton.SDF.save`.
  - `taxel_layouts.npz`: the 240×240 taxel layouts of the thumb and the four fingers, as taxel points and outward normals in the pad frame.
- **distals**: the convex colliders of the distal links under the pads, 8 parts each. The USD uses them as the colliders of the `right_<digit>_DP` bodies.
  - `thumb_parts.npz` and `4f_parts.npz`: `vertices` and `faces` of the parts, concatenated, with `part_vertex_counts` and `part_face_counts`; face indices are local to each part. In the frame of the `right_<digit>_DP` bodies, in metres.

- **objects**: `peg.usd` and `board.usd`, the peg and the board of the recorded insertion, one mesh each.
- **recordings**: `peg_insertion.npz`, a recorded peg insertion: joint positions at 30 Hz (209 frames), the contact force on each fingertip pad, and the peak depth and contact centroid of each tactile map.

## Sources

- **Arm:** the [Flexiv](https://www.flexiv.com/) Rizon 4s. Its joints, limits and collision meshes are identical to the Rizon 4s of [flexiv_description](https://github.com/flexivrobotics/flexiv_description/tree/2fc4f62329fa95e0280b7a1e45c4392397b401fb); the link masses and centers of mass are those of its [first version](https://github.com/flexivrobotics/flexiv_description/tree/b796755bc12c65988cd639ace1bf2a40f112a2c9).
- **Hand:** the [Sharpa](https://www.sharpa.com/) Wave. Its links, joints, limits, mass properties and collision meshes are identical to `wave_01/right_sharpa_wave` of [sharpa-urdf-usd-xml](https://github.com/sharpa-robotics/sharpa-urdf-usd-xml/tree/87de65dc893569ea638a69853ef6340008898eb1). The palm collider is a convex decomposition of its `right_hand_C_MC.STL` into 15 parts. The distal links use the distal colliders below, and the fingertip skins have no collider.
- **Visual meshes and hand texture:** created by NVIDIA. The arm uses the colors of the [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie/tree/fb36886b3023db08c198264e1e9956ab202c3e3b/flexiv_rizon4s) Rizon 4s.
- **Joint settings:** drive gains, armature and friction loss from the MuJoCo Menagerie [flexiv_rizon4s](https://github.com/google-deepmind/mujoco_menagerie/tree/fb36886b3023db08c198264e1e9956ab202c3e3b/flexiv_rizon4s) (arm) and Sharpa's [sharpa-urdf-usd-xml](https://github.com/sharpa-robotics/sharpa-urdf-usd-xml/tree/87de65dc893569ea638a69853ef6340008898eb1/wave_01) `wave_01` (hand); see the [usd_structured README](usd_structured/README.md).
- **Fingertip pads:** Sharpa's Wave 1.0 fingertip elastomer CAD, as simplified colliders and signed distance fields.
- **Distal colliders:** a convex decomposition of the rigid core of Sharpa's Wave 1.0 fingertip CAD. They replace the `DP_HB1` collision meshes of the source model.
- **Taxel layouts:** the `wave_01` maps of [sharpa-tactile-sensor-assets](https://github.com/sharpa-robotics/sharpa-tactile-sensor-assets) at e628d93, with points converted from millimetres to metres and invalid taxels dropped.
- **Peg and board:** a peg and an assembly board of the [Functional Manipulation Benchmark](https://functional-manipulation-benchmark.github.io/) (FMB) by Jianlan Luo, Charles Xu, Fangchen Liu, Liam Tan, Zipeng Lin, Jeffrey Wu, Pieter Abbeel and Sergey Levine, from its [CAD files](https://functional-manipulation-benchmark.github.io/files/index.html), converted to triangle meshes.

## License

These assets are released under the [Apache 2.0 License](LICENSE), except the peg and board meshes. [NOTICE](NOTICE) lists the copyright notices of the arm, the hand, the fingertip pads, the distal colliders and the taxel layouts.

The peg and board meshes in `objects/` are adapted from the Functional Manipulation Benchmark and are licensed under the [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0); see [objects/LICENSE.md](objects/LICENSE.md).

## Changelog

- The distal links collide through an 8-part convex decomposition of the fingertip's rigid core instead of a single hull, and the `elastomer_HB1` fingertip hulls are removed, so the pads in `pads/` are the only fingertip-surface colliders.
- Initial version. The wrist camera frame and the palm control frames of the source model are not included.
