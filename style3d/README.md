# Style3D USD Format Specification

This directory contains [garments](garments/) and a [reference avatar](avatars/Female.usd)
exported from [Style3D Studio](https://style3d.com). See the [asset license](LICENSE).

A garment has a 3D surface and a flat 2D sewing pattern. Sewing can join two pattern
vertices at one 3D point. **Match the two representations by face corner** so that
each side of a seam keeps its own pattern coordinates. The [Python example](#read-a-garment-with-python)
reads the bundled garments and also supports older exports.

<p align="center">
  <img src="doc/style3d-newton.jpg" alt="A triangulated Style3D dress on an avatar in Newton" width="720"/>
</p>

## Where to find the pattern

| Export | 2D pattern coordinates | Units |
| --- | --- | --- |
| The bundled garments and other files with cloth primvars | `primvars:style3d:panelPosition` | Meters |
| Legacy exports known to store patterns in `st` | `primvars:st` with `primvars:st:indices` | Millimeters |

Use `primvars:style3d:panelPosition` whenever present. In general, `primvars:st`
holds texture UVs, as it does on the [avatar](avatars/Female.usd). Only convert
`st` from millimeters to meters for known legacy pattern data.

### Bundled garments

The five [garments](garments/) retain their original 3D meshes and millimeter
`st` values for compatibility with existing readers. Their indexed
`faceVarying` pattern coordinates are also available in meters as
`panelPosition`, with the same corner indices as `st`. This index correspondence
is specific to these assets.

All five use the cloth mesh parameters from Newton's `example_cloth_style3d.py`.
Each property is a `constant` primvar with one value.

| Property | Value | Example parameter |
| --- | --- | --- |
| `density` | 0.3 kg/m² | `density` |
| `collisionThickness` | 0.005 m | `particle_radius` |
| `stretchStiffness` | (100, 100, 10) N/m | `tri_aniso_ke` |
| `bendingStiffness` | (2e-5, 1e-5, 5e-6) N·m | `edge_aniso_ke` |

Each garment has one `Mesh` of cloth triangles. Its `points` supply the initial
positions. The optional `isCloth` and `initialPosition` primvars are omitted.
The original files contain no separate elastic or fold constraints, so both
groups are absent.

## Mesh topology and units

All indices are zero-based and local to a mesh. Let `V` be the number of points,
`F` the number of faces, and `C = sum(faceVertexCounts)` the number of face corners.

| Mesh attribute | USD type | Length | Meaning |
| --- | --- | --- | --- |
| `points` | `point3f[]` | `V` | 3D positions in mesh-local coordinates |
| `faceVertexCounts` | `int[]` | `F` | Number of corners in each face, three for each cloth triangle |
| `faceVertexIndices` | `int[]` | `C` | Indices into `points`, in face order and winding order within each face |

Read the stage's `metersPerUnit` and `upAxis` for 3D geometry. For world positions,
apply the mesh's local-to-world transform before converting stage units to meters.
`panelPosition`, `collisionThickness`, and `restLength` are already in meters,
independent of `metersPerUnit`.

### Primvar interpolation and indexing

| `interpolation` | One value per | Logical length |
| --- | --- | --- |
| `constant` | Mesh | `1` |
| `uniform` | Face | `F` |
| `vertex` | 3D point | `V` |
| `faceVarying` | Face corner | `C` |

An unindexed primvar stores values in this order. An indexed primvar stores a
value table and a separate `int[]` attribute ending in `:indices`. The index
array has the logical length shown above. Pass the primvar name without
`primvars:` to `UsdGeom.PrimvarsAPI.GetPrimvar()`. Calling `ComputeFlattened()`
on the result resolves the indices. A `constant` array still has one entry after
flattening.

### Cloth surface and pattern

| Mesh primvar | USD type | Interpolation | Meaning |
| --- | --- | --- | --- |
| `primvars:style3d:isCloth` | `bool[]` | `uniform` | Selects the front faces of the cloth in a mixed mesh |
| `primvars:style3d:initialPosition` | `point3f[]` | `vertex` | Initial cloth midsurface positions in the same order, space, and units as `points` |
| `primvars:style3d:panelPosition` | `float2[]` | `vertex` or indexed `faceVarying` | 2D rest pattern coordinates in meters |
| `primvars:st` | `texCoord2f[]` | `faceVarying`, optionally indexed | Texture UVs or retained legacy pattern coordinates in the bundled garments |

On a mesh with `panelPosition`, a missing `isCloth` means all faces are cloth.
When the mask is present, skip faces marked `false`, such as back surfaces,
side walls, or topstitching. Their pattern and material entries are placeholders.
Apply the face mask to both the 3D and 2D indices in the same order.

Use `initialPosition` when the rendered surface is offset from the cloth
midsurface. If it is absent, use `points`.

For face corner `c`, the 3D point index is `v = faceVertexIndices[c]`.
Read the pattern coordinate according to the interpolation of `panelPosition`.

- **`vertex`** — Each 3D point has one pattern coordinate. Use `panelPosition[v]`.
- **`faceVarying`** — A welded point can have several pattern coordinates. Use
  `panelPosition[panelIndices[c]]`, where `panelIndices` is
  `primvars:style3d:panelPosition:indices`.

For example, in [Female_T_Shirt.usd](garments/Female_T_Shirt.usd), corners
`1755` and `114631` both reference 3D point `348`. At those same corners,
`primvars:style3d:panelPosition:indices` contains `348` and `19643`.
Reusing the 3D indices would lose the second pattern coordinate.

## Fabric properties and collision thickness

| Mesh primvar | USD type | Interpolation | Components and units |
| --- | --- | --- | --- |
| `primvars:style3d:stretchStiffness` | `float3[]` | `constant` or indexed `uniform` | Weft stretch, warp stretch, shear (N/m) |
| `primvars:style3d:bendingStiffness` | `float3[]` | `constant` or indexed `uniform` | Weft, warp, bias bending (N·m) |
| `primvars:style3d:density` | `float[]` | `constant` or indexed `uniform` | Mass per unit area (kg/m²) |
| `primvars:style3d:collisionThickness` | `float[]` | `constant` or `vertex` | One-sided distance from the cloth midsurface to its contact surface (m) |

Read each primvar's interpolation independently. Two fabrics can share a
`constant` density while their stretch stiffness varies by face. For indexed
`uniform` values, entry `f` of the corresponding `:indices` array selects the
fabric value for face `f`. Bending stiffness is a fabric property assigned by
face. The [fold attributes](#folds) describe individual hinges.

`collisionThickness` gives the cloth's own contribution to contact separation.
It excludes the other surface's thickness and any detection margin. Each point
uses the smaller of its front and back distances. A welded point uses the
minimum across its source points. Points unused by cloth faces have a value of zero.

## Edge constraints

Elastic and fold constraints use custom USD attributes without the `primvars:`
prefix. Read them directly with `prim.GetAttribute("style3d:elastic:restLength")`
or the corresponding name below. Each group contains parallel arrays of equal
length. Entry `i` in every array in a group describes the same constraint.
Empty groups are omitted. Vertex indices refer to the exported 3D `points`.

### Elastic edges and turned seams

| Attribute | USD type | Meaning |
| --- | --- | --- |
| `style3d:elastic:vertexIndices` | `int2[]` | Endpoint indices `(v0, v1)`. The points need not share a mesh edge. |
| `style3d:elastic:restLength` | `float[]` | Target distance between endpoints (m) |
| `style3d:elastic:stiffness` | `float[]` | Spring stiffness (N/m) for extensible edges |
| `style3d:elastic:inextensible` | `bool[]` | Whether the endpoints must stay at the target distance |

An elastic edge has `inextensible = false`. Each stitch pair in a turned seam
has `inextensible = true` and must stay at `restLength`. Its `stiffness` of zero
is a placeholder. The target distance is the mean of the two fabrics' physical
thicknesses, with a minimum of `1e-10` m.

The exporter skips turned seams when welding vertices. It omits a stitch pair
if either endpoint is missing from the export or if other seams weld both
endpoints to the same point. Duplicate pairs with the same target distance
are stored once.

The two endpoints' **exported meshes** determine where to find the four arrays.
Both layouts can occur in one file.

| Endpoints | Location of the arrays | How to read `(v0, v1)` |
| --- | --- | --- |
| Same mesh | On the `Mesh` prim | Both indices refer to that mesh's `points`. |
| Different meshes | In a `Style3DElastic_*` child `Scope` of the first mesh, one scope per mesh pair | Follow the scope's `mesh0` and `mesh1` relationships. `v0` indexes `points` on `mesh0` and `v1` indexes `points` on `mesh1`. |

### Folds

| Mesh attribute | USD type | Meaning |
| --- | --- | --- |
| `style3d:fold:vertexIndices` | `int4[]` | Opposite vertices followed by the hinge endpoints `(o0, o1, v0, v1)` |
| `style3d:fold:restAngle` | `float[]` | Target angle in radians, with π for a flat fold |
| `style3d:fold:strength` | `float[]` | Fold strength on the Style3D scale |

The hinge runs from `v0` to `v1`. The two triangles use vertex orders
`(v0, v1, o0)` and `(v1, v0, o1)`. Preserve this order to retain the fold
direction. All four indices in a fold are distinct. A non-manifold edge can
have multiple folds on the same hinge. Keep each pair of opposite vertices with
its own angle and strength.

## Read a garment with Python

Run this example from the `style3d` directory with NumPy and `usd-core` installed.
It returns separate 3D and 2D vertex arrays in meters and their triangle indices.
For each triangle `t` and corner `c`, `xyz[faces[t, c]]` and
`xy[panel_faces[t, c]]` describe the same corner. The 3D vertices stay in
mesh-local space.

```python
import numpy as np
from pxr import Usd, UsdGeom


def read_cloth(mesh, *, legacy_st_mm=False):
    api = UsdGeom.PrimvarsAPI(mesh)
    panel = api.GetPrimvar("style3d:panelPosition")
    if panel:
        xy = np.asarray(panel.Get())
    elif legacy_st_mm and api.HasPrimvar("st"):
        panel = api.GetPrimvar("st")
        xy = np.asarray(panel.Get()) * 0.001
    else:
        raise ValueError(f"No pattern coordinates on {mesh.GetPath()}")

    initial = api.GetPrimvar("style3d:initialPosition")
    points = initial.Get() if initial else mesh.GetPointsAttr().Get()
    xyz = np.asarray(points) * UsdGeom.GetStageMetersPerUnit(mesh.GetPrim().GetStage())

    counts = np.asarray(mesh.GetFaceVertexCountsAttr().Get())
    point_ids = np.asarray(mesh.GetFaceVertexIndicesAttr().Get())
    mask = api.GetPrimvar("style3d:isCloth")
    cloth = np.asarray(mask.Get()) if mask else np.ones(len(counts), dtype=bool)
    if np.any(counts[cloth] != 3):
        raise ValueError("Expected triangular cloth faces")
    keep = np.repeat(cloth, counts)

    if panel.GetInterpolation() == UsdGeom.Tokens.vertex:
        panel_ids = point_ids
    elif panel.GetInterpolation() == UsdGeom.Tokens.faceVarying:
        panel_ids = np.asarray(panel.GetIndices()) if panel.IsIndexed() else np.arange(len(point_ids))
    else:
        raise ValueError("Unsupported pattern interpolation")

    return xyz, point_ids[keep].reshape(-1, 3), xy, panel_ids[keep].reshape(-1, 3)


stage = Usd.Stage.Open("garments/Female_T_Shirt.usd")
mesh = UsdGeom.Mesh.Get(stage, "/Root/Female_T_Shirt/Root_Garment")
xyz, faces, xy, panel_faces = read_cloth(mesh)
print(xyz.shape, faces.shape, xy.shape, panel_faces.shape)
```

Use `read_cloth(mesh, legacy_st_mm=True)` only for older files known to store
millimeter patterns in `st`. In a scene with multiple meshes, identify cloth
with `UsdGeom.PrimvarsAPI(prim).HasPrimvar("style3d:panelPosition")`.

To reproduce the example's particle masses exactly, use its Python density
`0.3`. USD stores density as a 32-bit float. For these garments, converting
the stored value to its shortest round-trip decimal before using it in Python
recovers `0.3`. Directly promoting it to double precision can change the last
bit of a particle mass.

```python
density = UsdGeom.PrimvarsAPI(mesh).GetPrimvar("style3d:density")
example_density = float(str(np.asarray(density.Get())[0]))
```

## Export from Style3D Studio

Open **File > Export > USD**. To reproduce the single-mesh layout of the
bundled garments, select **Thin** and **Combine All Meshs**, then enable
**Merge Vertexs by Sewing** as shown below. Check the exported primvars to
identify the pattern coordinates and their units.

**Combine All Meshs** puts the garment in one mesh even when vertex welding
is off. **Separate Meshs** keeps pattern pieces in separate meshes.
**Combine by Fabrics and Trims** can place two pieces in the same mesh or in
different meshes. For [turned seams](#elastic-edges-and-turned-seams), check
which mesh contains each endpoint.

<p align="center">
  <img src="doc/export_usd.jpg" alt="USD export settings for a thin garment with meshes combined and seam vertices merged" width="620"/>
</p>
