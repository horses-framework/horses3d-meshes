# thesis-rotating-naca-bf

- Geometry and mesh origin: TODO (provided with the horses3d test case; author and generation procedure to be documented)
- Number of elements: see Files
- Polynomial/geometrical order: see Files
- Mesh format: GMSH (.msh 4.1) volume mesh
- HORSES3D test case using the mesh: `Solver/test/NavierStokes/RotatingNACABF (rotatingnaca.control)`
- Reference or source: TODO

## Files

  - `BFrotNACA.msh`: body-fitted volume mesh, Gmsh 4.1 ASCII, 8330 hexahedra, geometrical order 3

## Usage

From the horses3d test case directory:

```bash
mkdir -p MESH
cp "$HORSES3D_MESHES_DIR/thesis-rotating-naca-bf/BFrotNACA.msh" MESH/
```

## Known issues

The control file asks for `MESH/rotnaca.msh`; copy this file under that name or fix the control file.
