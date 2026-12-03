"""
Generate the SRFBlade mesh (ring with a notch in its inner part) with the gmsh Python API.

The geometry and the structured meshing are defined in srf_blade.geo. The
boundary physical groups are rebuilt here from the position of each surface, so
they do not depend on the entity numbering of a particular gmsh version.

Usage (from the MESH directory):
    python3 srf_blade.py [-o srf_blade.msh]
"""
import argparse
import math
import os

import gmsh

here = os.path.dirname(os.path.abspath(__file__))

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("-o", "--output", default=os.path.join(here, "srf_blade.msh"),
                    help="output mesh file (default: srf_blade.msh next to this script)")
args = parser.parse_args()

gmsh.initialize()
gmsh.option.setNumber("General.Terminal", 1)
gmsh.open(os.path.join(here, "srf_blade.geo"))

#
# Boundary physical groups from the centre of each boundary surface:
# bottom and top are the planes z = zmin and z = zmax, outer_wall is the
# outer radius, and inner_wall is every other side surface (inner arcs and the notch)
#
def centre(tag):
    (u0, v0), (u1, v1) = gmsh.model.getParametrizationBounds(2, tag)
    return gmsh.model.getValue(2, tag, [0.5 * (u0 + u1), 0.5 * (v0 + v1)])

xmin, ymin, zmin, xmax, ymax, zmax = gmsh.model.getBoundingBox(-1, -1)
tol = 1.0e-6

surfaces = {tag: centre(tag) for (_, tag) in gmsh.model.getBoundary(gmsh.model.getEntities(3), oriented=False)}
sides = {tag: math.hypot(c[0], c[1]) for tag, c in surfaces.items()
         if abs(c[2] - zmin) > tol and abs(c[2] - zmax) > tol}
rmax = max(sides.values())

boundaries = {
    "bottom":     [tag for tag, c in surfaces.items() if abs(c[2] - zmin) < tol],
    "top":        [tag for tag, c in surfaces.items() if abs(c[2] - zmax) < tol],
    "inner_wall": [tag for tag, r in sides.items() if abs(r - rmax) > tol * rmax],
    "outer_wall": [tag for tag, r in sides.items() if abs(r - rmax) < tol * rmax],
}

#
# The physical tags are given explicitly: after removePhysicalGroups() gmsh keeps
# counting from the removed tags, and the $Entities section would then reference
# tags that do not match the ones in $PhysicalNames. The names of the groups of the
# .geo file are removed too: otherwise they stay attached to their old tags.
#
for dim, physTag in gmsh.model.getPhysicalGroups():
    gmsh.model.removePhysicalName(gmsh.model.getPhysicalName(dim, physTag))
gmsh.model.removePhysicalGroups()
for physTag, (name, tags) in enumerate(boundaries.items(), start=1):
    if not tags:
        raise RuntimeError(f"No surfaces found for boundary '{name}'")
    gmsh.model.addPhysicalGroup(2, tags, tag=physTag, name=name)
gmsh.model.addPhysicalGroup(3, [tag for (_, tag) in gmsh.model.getEntities(3)],
                            tag=len(boundaries) + 1, name="fluid")

gmsh.model.mesh.generate(3)
gmsh.option.setNumber("Mesh.MshFileVersion", 4.1)
gmsh.write(args.output)
gmsh.finalize()
