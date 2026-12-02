# SPDX-FileCopyrightText: Copyright (c) 2026 The Newton Developers
# SPDX-License-Identifier: Apache-2.0

"""Keep the spherical harmonics of a 3D Gaussian Splatting PLY up to a degree, and every splat.

Usage: python reduce_ply.py <in.ply> <out.ply> [sh_degree=1]
"""

import sys
from pathlib import Path

import numpy as np


def main(source: Path, target: Path, degree: int) -> None:
    raw = source.read_bytes()
    end = raw.index(b"end_header\n") + len(b"end_header\n")
    names = [line.split()[-1] for line in raw[:end].decode("ascii").splitlines() if line.startswith("property")]
    data = np.frombuffer(raw[end:], dtype="<f4").reshape(-1, len(names))
    column = {name: i for i, name in enumerate(names)}
    rest_in = sum(name.startswith("f_rest_") for name in names) // 3
    rest_out = (degree + 1) ** 2 - 1
    if rest_out > rest_in:
        raise ValueError(f"{source} has spherical harmonics only up to degree {int(np.sqrt(rest_in + 1)) - 1}")

    out_names = ["x", "y", "z", "nx", "ny", "nz", "f_dc_0", "f_dc_1", "f_dc_2"]
    columns = [column[name] for name in out_names]
    # f_rest is channel-major: channel c, coefficient k is f_rest_{c * rest_in + k}.
    for c in range(3):
        for k in range(rest_out):
            columns.append(column[f"f_rest_{c * rest_in + k}"])
    out_names += [f"f_rest_{i}" for i in range(3 * rest_out)]
    tail = ["opacity", "scale_0", "scale_1", "scale_2", "rot_0", "rot_1", "rot_2", "rot_3"]
    columns += [column[name] for name in tail]
    out_names += tail

    header = (
        "ply\nformat binary_little_endian 1.0\n"
        + f"element vertex {len(data)}\n"
        + "".join(f"property float {name}\n" for name in out_names)
        + "end_header\n"
    )
    target.write_bytes(header.encode("ascii") + np.ascontiguousarray(data[:, columns]).astype("<f4").tobytes())
    print(f"{target}: {len(data)} splats, spherical harmonics to degree {degree}, {target.stat().st_size} bytes")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 1)
