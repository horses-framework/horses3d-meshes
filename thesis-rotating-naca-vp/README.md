# thesis-rotating-naca-vp

- Geometry and mesh origin: TODO (provided with the horses3d test case; author and generation procedure to be documented)
- Number of elements: see Files
- Polynomial/geometrical order: see Files
- Mesh format: GMSH (.msh 4.1) volume mesh, STL surface for the immersed boundary
- HORSES3D test case using the mesh: `Solver/test/NavierStokes/RotatingNACAVP (rotatingnaca.control)`
- Reference or source: TODO

## Files

  - `rotnaca.msh`: volume mesh, Gmsh 4.1 ASCII, 20544 hexahedra, geometrical order 1
  - `rotnaca.stl`: IBM body surface (NACA aerofoil), binary STL created by Gmsh, 20678 triangles

## Usage

From the horses3d test case directory:

```bash
mkdir -p MESH
cp "$HORSES3D_MESHES_DIR/thesis-rotating-naca-vp/rotnaca.msh" MESH/
cp "$HORSES3D_MESHES_DIR/thesis-rotating-naca-vp/rotnaca.stl" MESH/
```
