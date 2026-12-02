# Lego 856 Bulldozer (Gaussian splats)

> **Non-commercial use only.** This asset is licensed under
> [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), not under the
> Apache License 2.0 that covers the rest of this repository. It was added by
> exception to the repository's permissive-license policy. Do not use it in
> commercial products or services.

## Overview

The Lego Technic bulldozer of the NeRF synthetic dataset, as 3D Gaussian splats:
the splat file used in MuJoCo Warp's Gaussian rendering
([google-deepmind/mujoco_warp#1585](https://github.com/google-deepmind/mujoco_warp/pull/1585)).
Newton uses it for the Gaussian camera benchmark.

### Files

- **`lego.ply`**: 242,002 Gaussian splats in the standard 3D Gaussian Splatting PLY layout
  (binary little-endian float32 per splat: `x y z`, `nx ny nz` (zero), `f_dc_0..2`,
  `f_rest_0..8` (spherical harmonics up to degree 1, channel-major), `opacity` (logit),
  `scale_0..2` (log), `rot_0..3` (quaternion, `wxyz`)). 25.2 MB.
  Load it with `newton.Gaussian.create_from_ply()`.
- **`lego.png`**: a held-out NeRF test view: `lego.ply` (left) and the NeRF ground-truth render (right).
- **`reduce_ply.py`**: the script that derived `lego.ply` from the original splat file.

### Frame and units

The NeRF synthetic scene frame: Z up, with the bulldozer centered near the origin.
Its 1st-99th percentile splat bounds are about x ∈ [-0.63, 0.63], y ∈ [-1.13, 1.14],
z ∈ [-0.35, 0.99]. The units are those of the NeRF scene, not meters, so scale the
shape when adding it to a model.

## Changelog

- `lego.ply` is derived from the original MuJoCo Warp splat file (242,002 splats, spherical
  harmonics up to degree 3, 60.0 MB, SHA-256
  `596a479e1968582e242ec8d5dc0dcd2cc5af64acfa7924bf2b1c8082b4c0f052`). Every splat is kept;
  only the spherical harmonics above degree 1 are dropped, to keep the file small:

  ```bash
  python reduce_ply.py original_lego.ply lego.ply 1
  ```

  On 25 of the 200 NeRF test views, composited on white, this changes the PSNR against the
  ground truth from 31.88 dB to 31.20 dB.

## Source

- **Original model:** "Lego 856 Bulldozer" by Heinzelnisse,
  [BlendSwap blend 11490](https://www.blendswap.com/blend/11490), CC BY-NC.
- **Renders:** the "lego" scene of the NeRF synthetic dataset
  ([bmild/nerf](https://github.com/bmild/nerf)), from B. Mildenhall et al.,
  "NeRF: Representing Scenes as Neural Radiance Fields for View Synthesis", ECCV 2020.
  The NeRF authors modified the BlendSwap model to render it.
- **Splats:** trained on those renders; the splat file of
  [google-deepmind/mujoco_warp#1585](https://github.com/google-deepmind/mujoco_warp/pull/1585).

## License

[Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/),
inherited from the original model, as its BlendSwap page links it. The model was
published there in 2014, when BlendSwap's CC-BY-NC may have meant version 3.0, which
other listings of the model give; both versions are non-commercial. The splats are an
adaptation of the model and keep its non-commercial restriction. See [LICENSE](LICENSE)
for the attribution notice and the full legal text.
