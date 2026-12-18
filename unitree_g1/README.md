# Unitree G1 Description (URDF, USD, and MJCF)

## Overview

This package includes a universal humanoid robot description (URDF & MJCF) for the [Unitree G1](https://www.unitree.com/g1/), developed by [Unitree Robotics](https://www.unitree.com/).

The subfolders contain:

- **meshes**: 3D mesh files referenced by the robot descriptions
- **mjcf**: MuJoCo XML files
- **rl_policies**: Pre-trained locomotion policies and a feedback policy for trampoline backflips
- **urdf**: Robot description format files
- **usd**: Flat USD files
- **usd_structured**: Structured USD layer files, converted from MuJoCo Menagerie MJCF

MJCF/URDF for the G1 robot:

| MJCF/URDF file name                      | `mode_machine` | Hip roll reduction ratio | Update status | dof#leg | dof#waist | dof#arm | dof#hand |
|------------------------------------------|:--------------:|:------------------------:|---------------|:-------:|:---------:|:-------:|:--------:|
| `g1_23dof_rev_1_0`                       |       4        |           22.5           | Up-to-date    |   6*2   |     1     |   5*2   |    0     |
| `g1_29dof_rev_1_0`                       |       5        |           22.5           | Up-to-date    |   6*2   |     3     |   7*2   |    0     |
| `g1_29dof_with_hand_rev_1_0`             |       5        |           22.5           | Up-to-date    |   6*2   |     3     |   7*2   |   7*2    |
| `g1_29dof_rev_1_0_with_inspire_hand_DFQ` |       5        |           22.5           | Up-to-date    |   6*2   |     3     |   7*2   |   12*2   |
| `g1_29dof_rev_1_0_with_inspire_hand_FTP` |       5        |           22.5           | Up-to-date    |   6*2   |     3     |   7*2   |   12*2   |
| `g1_29dof_lock_waist_rev_1_0`            |       6        |           22.5           | Up-to-date    |   6*2   |     1     |   7*2   |    0     |
| `g1_29dof_lock_waist_with_hand_rev_1_0`  |       6        |           22.5           | Up-to-date    |   6*2   |     1     |   7*2   |   7*2    |
| `g1_dual_arm`                            |       9        |           null           | Up-to-date    |    0    |     0     |   7*2   |    0     |
| ~~`g1_23dof`~~                           |       1        |           14.5           | Deprecated    |   6*2   |     1     |   5*2   |    0     |
| ~~`g1_29dof`~~                           |       2        |           14.5           | Deprecated    |   6*2   |     3     |   7*2   |    0     |
| ~~`g1_29dof_with_hand`~~                 |       2        |           14.5           | Deprecated    |   6*2   |     3     |   7*2   |   7*2    |
| ~~`g1_29dof_lock_waist`~~                |       3        |           14.5           | Deprecated    |   6*2   |     1     |   7*2   |    0     |

## Trampoline backflip policy

Newton's `g1_trampoline` example uses [g1_trampoline.npz](rl_policies/g1_trampoline.npz) to perform repeated backflips on a deformable mat.
The policy was trained in Newton with the Style3D solver and the [29-DoF G1, revision 1.0](urdf/g1_29dof_rev_1_0.urdf).
This model has fixed rubber palms and no actuated finger joints.

The archive contains a 189-frame reference motion (3.15 seconds at 60 Hz) and feedback weights.
The controller uses the first two bounces to adapt the takeoff. It updates 17 joint targets at 60 Hz and applies feedback corrections at 20 Hz.
The simulated drives limit torque based on motor speed at each 240 Hz physics step.

Training varied the initial pose and velocity, mat stiffness, contact parameters, and solver iteration counts.
The position and velocity gains were randomized independently, with one scale factor per gain shared across all joints in each simulation.
The motor torque-speed curves remained fixed.

The policy is intended for simulation and is distributed under the [Apache License 2.0](rl_policies/LICENSE).

## Visualization with [MuJoCo](https://github.com/google-deepmind/mujoco)

1. Open MuJoCo Viewer

   ```bash
   pip install mujoco
   python -m mujoco.viewer
   ```

2. Drag and drop the MJCF/URDF model file (`g1_XXX.xml`/`g1_XXX.urdf`) to the MuJoCo Viewer.
