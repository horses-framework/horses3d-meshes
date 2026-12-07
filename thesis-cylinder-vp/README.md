# thesis-cylinder-vp

- Geometry and mesh origin: TODO (provided with the horses3d test case; author and generation procedure to be documented)
- Number of elements: see Files
- Polynomial/geometrical order: see Files
- Mesh format: GMSH (.msh 4.1) volume mesh, STL surface for the immersed boundary
- HORSES3D test case using the mesh: `Solver/test/NavierStokes/CylinderVP (cylinderIBM.control)`
- Reference or source: TODO

## Files

  - `IBMcylinder.msh`: volume mesh, Gmsh 4.1 ASCII, 15194 hexahedra, geometrical order 1
  - `cylinder.stl`: IBM body surface, binary STL, 28160 triangles

## Usage

From the horses3d test case directory:

```bash
mkdir -p MESH
cp "$HORSES3D_MESHES_DIR/thesis-cylinder-vp/IBMcylinder.msh" MESH/
cp "$HORSES3D_MESHES_DIR/thesis-cylinder-vp/cylinder.stl" MESH/
```

## Known issues

The control file asks for `MESH/IBMCylinder.msh` (capital C) while the file is `IBMcylinder.msh`; rename on copy or fix the control file.
