#!/usr/bin/env python3
"""Write a scaled and shifted copy of cylinder.stl (binary STL).

The x and y coordinates are scaled about the cylinder axis (0.5, 0.5) by
--scale and the axis is moved to (--xc, --yc); z and the normals are kept.
Defaults give the second body of the horses3d IBM_MovingBodies test:
diameter 0.5, axis at (4.0, 0.5).
"""
import argparse
import os
import struct


def main(argv=None):
    here = os.path.dirname(os.path.abspath(__file__))
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("-i", "--input", default=os.path.join(here, "cylinder.stl"))
    parser.add_argument("-o", "--output", default="smallcyl.stl")
    parser.add_argument("--scale", type=float, default=0.5)
    parser.add_argument("--xc", type=float, default=4.0)
    parser.add_argument("--yc", type=float, default=0.5)
    args = parser.parse_args(argv)

    data = bytearray(open(args.input, "rb").read())
    ntri = struct.unpack("<I", data[80:84])[0]
    for i in range(ntri):
        offset = 84 + 50 * i
        v = list(struct.unpack("<12f", data[offset:offset + 48]))
        for p in (3, 6, 9):
            v[p] = args.xc + (v[p] - 0.5) * args.scale
            v[p + 1] = args.yc + (v[p + 1] - 0.5) * args.scale
        data[offset:offset + 48] = struct.pack("<12f", *v)
    open(args.output, "wb").write(bytes(data))
    print(f"{ntri} triangles written to {args.output}")


if __name__ == "__main__":
    main()
