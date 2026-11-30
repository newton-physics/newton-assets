# Sektion Cabinet Simulation Assets

## Overview

This folder contains the Sektion kitchen cabinet used by Isaac Lab's Franka cabinet (drawer-opening) task. It has two drawers with handles and two doors with knobs, all articulated.

![Sektion Cabinet Rendering](sektion_cabinet.png)

## Sources

### USD

The USD model was collected from the Isaac Sim 5.1 assets that Isaac Lab's `FrankaCabinetEnvCfg` references:

- `Isaac/Props/Sektion_Cabinet/sektion_cabinet_instanceable.usd`
- `Isaac/Props/Sektion_Cabinet/sektion_cabinet_visuals.usd`
- `Isaac/Props/Sektion_Cabinet/sektion_cabinet_collisions.usd`
- `Isaac/Props/Sektion_Cabinet/configurations/cabinet_default_physics.usd`
- `Isaac/Props/Sektion_Cabinet/configurations/cabinet_lab.usd`

The model originates from the `sektion_cabinet_model` URDF in [IsaacGymEnvs](https://github.com/isaac-sim/IsaacGymEnvs/tree/main/assets/urdf/sektion_cabinet_model).

For changes made to the model for simulation in Newton, please refer to the Git commit history of this folder.

## License

This model is released under the [BSD-3-Clause License](LICENSE) of IsaacGymEnvs.
