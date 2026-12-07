# thesis-moving-naca-vp

- Geometry and mesh origin: TODO (provided with the horses3d test case; author and generation procedure to be documented)
- Number of elements: see Files
- Polynomial/geometrical order: see Files
- Mesh format: GMSH (.msh 4.1) volume mesh, STL surface for the immersed boundary
- HORSES3D test case using the mesh: `Solver/test/NavierStokes/MovingNACAVP (movingnaca.control)`
- Reference or source: TODO

## Files

  - `IBMMovingNACA.msh`: volume mesh, Gmsh 4.1 ASCII, 37824 hexahedra, geometrical order 1
  - `naca.stl`: IBM body surface (NACA aerofoil), binary STL created by Gmsh, 12486 triangles

## Usage

From the horses3d test case directory:

```bash
mkdir -p MESH
cp "$HORSES3D_MESHES_DIR/thesis-moving-naca-vp/IBMMovingNACA.msh" MESH/
cp "$HORSES3D_MESHES_DIR/thesis-moving-naca-vp/naca.stl" MESH/
```

## Known issues

The control file asks for `MESH/rotnaca.msh` and gives no `stl file name`; it does not match these files yet. The case ProblemFile does not compile either (horses3d bug log BUG-044).
