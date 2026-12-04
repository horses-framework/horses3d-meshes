# flat-plate

Structured hexahedral meshes of the 2D zero-pressure-gradient turbulent flat plate,
generated on the fly by `generate_flat_plate_mesh.py`. No mesh files are stored in
this directory.

- Geometry and mesh origin: domain of the NASA Turbulence Modeling Resource flat plate,
  `x in [-1/3, 2]`, `y in [0, 1]` (`y` is wall normal), one element in `z`
  (span `0.01` by default). The no-slip plate starts at `x = 0`; upstream of it the
  bottom boundary is a symmetry plane. Elements are stretched geometrically towards the
  wall and towards the leading edge. This is a mesh *generated in the spirit* of the
  coarsest TMR grid (35 x 25 points, 34 x 24 elements) used by Lodares et al. (2022),
  not the TMR grid itself.
- Number of elements: `(n_upstream + n_plate) x n_normal x 1`, by default
  `(8 + 26) x 24 = 816`.
- Polynomial/geometrical order: 1 (straight-sided hexahedra).
- Mesh format: SpecMesh (`.mesh`), ASCII.
- HORSES3D test cases using the mesh: `NavierStokes/FlatPlateSA_Validation`
  (wall-resolved vs. wall-modeled Spalart-Allmaras).
- Reference or source: NASA TMR, 2D zero pressure gradient flat plate,
  https://turbmodels.larc.nasa.gov/flatplate.html; D. Lodares, J. Manzanero, E. Ferrer,
  E. Valero, *An entropy-stable discontinuous Galerkin approximation of the
  Spalart-Allmaras turbulence model for the compressible Reynolds Averaged Navier-Stokes
  equations*, J. Comput. Phys. 455 (2022) 110998.

## Boundary names

| Boundary              | Location              |
| --------------------- | --------------------- |
| `NoSlipAdiabaticWall` | `y = 0`, `x >= 0`     |
| `ReflectiveWall`      | `y = 0`, `x < 0`      |
| `Inlet`               | `x = -1/3`            |
| `Outlet`              | `x = 2`               |
| `Top`                 | `y = 1`               |
| `Front`               | `z = 0`               |
| `Back`                | `z = dz`              |

## Wall-normal resolution

The first cell height is set directly or from a target `y+`, estimated with the
turbulent flat-plate correlation `cf = 0.0592 Re_x^(-1/5)` at `x = --x-ref`:

- `--yplus-lgl Y --order N`: `y+ = Y` at the **first Legendre-Gauss-Lobatto node** above
  the wall for polynomial order `N` (for wall-resolved meshes; for `N = 4` the first node
  is at `0.1727` of the element height).
- `--yplus-cell Y`: `y+ = Y` at the top of the first cell, where the wall model takes
  its matching state (for wall-modeled meshes).

The script prints the estimated `y+` along the plate. Check it on the converged solution.

## Generating the meshes

Requirements: Python 3 (standard library only).

```bash
# wall-resolved (y+ ~ 1 at the first LGL node for N = 4)
python3 generate_flat_plate_mesh.py -o FlatPlateResolved.mesh --n-normal 24 --yplus-lgl 1 --order 4

# wall-modeled (matching point at y+ ~ 100 around x = 1)
python3 generate_flat_plate_mesh.py -o FlatPlateModeled.mesh --n-normal 14 --yplus-cell 100 --x-ref 0.97008
```

| Option          | Description                                        | Default         |
| --------------- | -------------------------------------------------- | --------------- |
| `-o`            | output file                                        | `flatplate.mesh` |
| `--n-upstream`  | elements upstream of the plate                     | `8`             |
| `--n-plate`     | elements along the plate                           | `26`            |
| `--n-normal`    | elements in the wall-normal direction              | `24`            |
| `--dx-le`       | element size at the leading edge                   | `2e-3`          |
| `--dy-wall`     | first cell height (alternative to the `y+` options) | -              |
| `--yplus-lgl`   | target `y+` at the first LGL node (with `--order`)  | -              |
| `--yplus-cell`  | target `y+` at the top of the first cell            | -              |
| `--order`       | polynomial order for `--yplus-lgl`                 | `4`             |
| `--re`          | Reynolds number per unit length                    | `5e6`           |
| `--x-ref`       | `x` where the target `y+` is met                   | `0.1`           |
| `--dz`          | span                                               | `0.01`          |
