# ibm-cylinder

STL surfaces of the immersed bodies used by the horses3d IBM tests on the
Cartesian background mesh of `cartesian-box`.

- Geometry and mesh origin: `cylinder.stl` is the surface used by the horses3d
  test `Solver/test/NavierStokes/IBM_Cylinder` (`MESH/cylinder.stl`, author and
  generation procedure to be documented). `smallcyl.stl` is generated from it
  by `small_cylinder.py`.
- Number of elements: 796 triangles each.
- Polynomial/geometrical order: 1 (flat triangles).
- Mesh format: binary STL.
- HORSES3D test cases using the files:
  - `NavierStokes/IBM_Cylinder_Monitors`, `IBM_Cylinder_SemiImplicit`,
    `IBM_Cylinder_WallFunction`, `IBM_Cylinder_BDF`, `IBM_Cylinder_SA`,
    `IncompressibleNS/IBM_Cylinder`, `Multiphase/IBM_Cylinder`: `cylinder.stl`.
  - `NavierStokes/IBM_MovingBodies`: `cylinder.stl` and `smallcyl.stl`.
- Reference or source: none.

## Files

- `cylinder.stl`: unit-diameter cylinder, axis along z through (0.5, 0.5),
  z from 0 to 13. The tests use a thin slab mesh in z and clip the STL with
  `clip axis = 3`.
- `small_cylinder.py`: writes a scaled and shifted copy of `cylinder.stl`.
  The defaults (`--scale 0.5 --xc 4.0 --yc 0.5`) give `smallcyl.stl`: diameter
  0.5, axis through (4.0, 0.5).

## Usage

From the horses3d test case directory:

```bash
mkdir -p MESH
cp "$HORSES3D_MESHES_DIR/ibm-cylinder/cylinder.stl" MESH/
python3 "$HORSES3D_MESHES_DIR/ibm-cylinder/small_cylinder.py" -o MESH/smallcyl.stl   # IBM_MovingBodies only
```

The background mesh is generated with `cartesian-box`:

```bash
python3 "$HORSES3D_MESHES_DIR/cartesian-box/generate_cartesian_box_mesh.py" 36 30 1 \
        --xlim -3.5 8.5 --ylim -4.5 5.5 --zlim 0.001 0.102 -o MESH/IBMCylinderBox.msh
```
