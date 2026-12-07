# fsi-ib-rigid-beam

- Geometry and mesh origin: TODO (provided with the horses3d test case; author and generation procedure to be documented)
- Number of elements: see Files
- Polynomial/geometrical order: see Files
- Mesh format: GMSH (.msh 4.1) volume mesh, STL surface for the immersed boundary
- HORSES3D test case using the mesh: `Solver/test/FSI/IB_RigidBeam (FSI.control)`
- Reference or source: TODO

## Files

  - `beamvivIB1_RefMedium.msh`: volume mesh, Gmsh 4.1 ASCII, 8633 hexahedra, geometrical order 1
  - `body.stl`: IBM body surface, binary STL written by numpy-stl, 398 triangles

## Usage

From the horses3d test case directory:

```bash
mkdir -p MESH
cp "$HORSES3D_MESHES_DIR/fsi-ib-rigid-beam/beamvivIB1_RefMedium.msh" MESH/
cp "$HORSES3D_MESHES_DIR/fsi-ib-rigid-beam/body.stl" MESH/
```
