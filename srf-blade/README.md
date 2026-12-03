# srf-blade

Structured hexahedral mesh of a ring with a notch in its inner part, one
element thick, for a blade in a single rotating reference frame (SRF). No
mesh files are stored in this directory; they are generated on the fly by the
Python script.

- Geometry and mesh origin: the ring `1 <= r <= 4` in the plane `z = 0`, with
  the inner part `1 <= r <= 2` removed between `-15 deg` and `+15 deg` (the
  notch), extruded to `z = 0.2`. Defined in `srf_blade.geo` (Gmsh, built-in
  kernel) with transfinite, recombined surfaces extruded with one layer.
- Number of elements: `1853` hexahedra.
- Polynomial/geometrical order: 1 (linear, straight-sided hexahedra).
- Mesh format: GMSH, MSH 4.1 (`.msh`).
- HORSES3D test case using the mesh: `NavierStokes/SRFBlade`.
- Reference or source: none (simple analytical geometry).

## Boundary names

| Physical group | Location                                         | Dimension |
| -------------- | ------------------------------------------------ | --------- |
| `bottom`       | `z = 0`                                          | 2         |
| `top`          | `z = 0.2`                                        | 2         |
| `inner_wall`   | `r = 1` and the three faces of the notch         | 2         |
| `outer_wall`   | `r = 4`                                          | 2         |
| `fluid`        | domain                                           | 3         |

## Generating the mesh

Requirements: Python 3 and the Gmsh Python API (`pip install gmsh`).

```bash
python3 srf_blade.py [-o srf_blade.msh]
```

Use the Python script rather than meshing the `.geo` file directly. The
script rebuilds the boundary physical groups from the position of each
surface (the `z` planes and the outer radius), so they do not depend on the
entity numbering of the Gmsh version.
