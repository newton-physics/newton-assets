# Franka Emika Panda Simulation Assets

## Overview

This folder contains robot assets for the Franka Emika Panda developed by [Franka Robotics](https://franka.de/).

![Franka Emika Panda Robot Rendering](fep3.png)

## Sources

### URDF

The URDF and mesh files were retrieved from the [franka_description](https://github.com/frankarobotics/franka_description) repository at d9841cf.
The URDFs were generated using the script in the repository:
- The `--no-ee` option was used to generate URDFs without `franka_hand` in their name.

The mesh paths were updated to match the asset folder name.

### USD

The `usd` folder holds the Franka Emika Panda with its hand, collected from the Isaac Sim 5.1 Isaac Lab robot assets (`Isaac/IsaacLab/Robots/FrankaEmika/panda_instanceable.usd` with its `Props` and `Materials` layers). This is the Panda that Isaac Lab's Franka tasks, such as the cabinet task, use. Its materials are MDL `OmniPBR` shaders; their constant diffuse colors are what non-Omniverse renderers display.

## License

This model is released under the [Apache 2.0 License](LICENSE).
