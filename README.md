# HORSES3D Meshes

Mesh repository for [HORSES3D](https://github.com/horses-framework/horses3d).

This repository contains meshes used for verification, validation, tutorials,
benchmarks, and regression tests of HORSES3D.

## Mesh formats

HORSES3D supports curvilinear hexahedral meshes in formats including:

- HDF5 / HOPR
- GMSH
- SpecMesh / HOHQMesh

## Repository structure

Each directory corresponds to a HORSES3D test or validation case and contains
the meshes required to reproduce the case. The directory names should mirror
HORSES3D test-case names whenever possible.

Whenever possible, each case should include information about:

- Geometry and mesh origin
- Number of elements
- Polynomial/geometrical order
- Mesh format
- HORSES3D test case using the mesh
- Reference or source, when applicable

## Git LFS

Binary HDF5 meshes, Gmsh `.msh` meshes and STL surfaces should be stored with Git LFS to keep repository history
manageable as the mesh collection grows.

## Initial layout

- `cartesian-band-hanging-nodes/`
- `cartesian-box/`
- `channel-flow/`
- `circle-sliding/`
- `cylinder/`
- `flat-plate/`
- `isentropic-vortex/`
- `lid-driven-cavity/`
- `naca0012/`
- `rotary-periodic/`
- `srf-blade/`
- `taylor-green-vortex/`
- `fsi-ib-ht4d/`
- `fsi-ib-rigid-beam/`
- `ibm-cylinder/`
- `thesis-cylinder-vp/`
- `thesis-moving-naca-vp/`
- `thesis-rotating-naca-bf/`
- `thesis-rotating-naca-vp/`

Each case directory currently includes a small `README.md` checklist template
with `TODO` placeholders for provenance and mesh generation details.

## License

See `LICENSE`.
