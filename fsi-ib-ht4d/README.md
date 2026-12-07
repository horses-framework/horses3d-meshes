# fsi-ib-ht4d

- Geometry and mesh origin: TODO (provided with the horses3d test case; author and generation procedure to be documented)
- Number of elements: see Files
- Polynomial/geometrical order: see Files
- Mesh format: GMSH (.msh 4.1) volume mesh, STL surface for the immersed boundary
- HORSES3D test case using the mesh: `Solver/test/FSI/IB_HT4D (FSI.control)`
- Reference or source: TODO

## Files

  - `IB_HT4D.msh`: volume mesh, Gmsh 4.1 ASCII, 12264 hexahedra, geometrical order 1
  - `body.stl`: IBM body surface (cylinder with flexible bar), binary STL written by numpy-stl, 1034 triangles
  - `IB_HT4D.geo`: Gmsh script of the volume mesh
  - `CylinderBar.py`: numpy-stl script that writes body.stl

## Usage

From the horses3d test case directory:

```bash
mkdir -p MESH
cp "$HORSES3D_MESHES_DIR/fsi-ib-ht4d/IB_HT4D.msh" MESH/
cp "$HORSES3D_MESHES_DIR/fsi-ib-ht4d/body.stl" MESH/
```
