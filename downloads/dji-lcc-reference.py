#!/usr/bin/env python3
"""
dji-lcc-reference.py - make a Capture One LCC reference DNG from any DJI drone DNG.

DJI drones store a lens correction map (a DNG "GainMap" opcode) inside every
DNG. Lightroom and Camera Raw apply it; Capture One ignores it, so DJI raws
open with dark corners and a green or magenta colour cast.

This script reads that correction map from one of your DJI DNGs and writes a
synthetic "flat field" DNG: a picture of a perfectly even white surface, as
your drone's lens would record it. Import that file into Capture One and use
Adjustments > Create LCC... on it. The resulting LCC removes the falloff and
the colour cast exactly the way DJI's own JPEG does - no white card needed.

Usage:
    pip install numpy tifffile
    python3 dji-lcc-reference.py DJI_0001.DNG
    python3 dji-lcc-reference.py DJI_0001.DNG -o "Mini 3 Pro 48MP LCC.DNG"

By default the output has the GPS position, the serial numbers, the XMP
block (DJI writes flight data and GPS there) and the maker notes removed, so
you can share it. Use --keep-metadata to skip that.

The input file is never modified. Needs an uncompressed DJI DNG (Mini 2,
Mini 3, Mini 3 Pro, Mini 4 Pro, Air 2S, Mavic 3 and most other DJI models
write these). Make one reference file per drone AND per photo mode: 12 MP and
48 MP files on the same drone have different correction maps.

Written by Jiri Komarek, https://jirikomarek.net/ - free to use and share.
"""

import argparse
import os
import shutil
import struct
import sys

try:
    import numpy as np
    import tifffile
except ImportError:
    sys.exit("This script needs numpy and tifffile:  pip install numpy tifffile")

# TIFF / DNG tag numbers used below
SUBIFDS, EXIF_IFD, GPS_IFD, XMP = 330, 34665, 34853, 700
MAKERNOTE, BODY_SERIAL, LENS_SERIAL = 37500, 42033, 42037
CAMERA_SERIAL, BLACK_LEVEL, BLACK_REPEAT, WHITE_LEVEL = 50735, 50714, 50713, 50717
AS_SHOT_NEUTRAL, OPCODES2, OPCODES3 = 50728, 51009, 51022
CFA_PATTERN = 33422
GAIN_MAP = 9

TYPE_SIZES = {1: 1, 2: 1, 3: 2, 4: 4, 5: 8, 6: 1, 7: 1, 8: 2, 9: 4, 10: 8,
              11: 4, 12: 8, 13: 4, 16: 8, 17: 8, 18: 8}


def fail(msg):
    sys.exit("Error: " + msg)


# ----------------------------------------------------------------- opcodes --
def parse_opcodes(data):
    """Return (id, payload) pairs from a DNG opcode list (always big-endian)."""
    count = struct.unpack(">I", data[:4])[0]
    pos, ops = 4, []
    for _ in range(count):
        op_id, _ver, _flags, size = struct.unpack(">IIII", data[pos:pos + 16])
        ops.append((op_id, data[pos + 16:pos + 16 + size]))
        pos += 16 + size
    return ops


def parse_gain_map(d):
    (top, left, bottom, right, plane, planes, row_pitch, col_pitch,
     points_v, points_h) = struct.unpack(">10I", d[:40])
    spacing_v, spacing_h, origin_v, origin_h = struct.unpack(">4d", d[40:72])
    map_planes = struct.unpack(">I", d[72:76])[0]
    gains = np.frombuffer(d[76:76 + 4 * points_v * points_h * map_planes], ">f4")
    gains = gains.reshape(points_v, points_h, map_planes).astype(np.float64)
    return dict(top=top, left=left, bottom=bottom, right=right, plane=plane,
                planes=planes, row_pitch=row_pitch, col_pitch=col_pitch,
                spacing_v=spacing_v, spacing_h=spacing_h,
                origin_v=origin_v, origin_h=origin_h, gains=gains)


def interpolate(gm, rows, cols, height, width, map_plane):
    """Bilinear gain for the given pixel rows/cols (DNG spec, relative coords)."""
    g = gm["gains"][..., map_plane]
    pv, ph = g.shape
    rv = (rows + 0.5) / height
    rh = (cols + 0.5) / width
    iv = np.clip((rv - gm["origin_v"]) / gm["spacing_v"], 0, pv - 1)
    ih = np.clip((rh - gm["origin_h"]) / gm["spacing_h"], 0, ph - 1)
    v0 = np.minimum(iv.astype(int), pv - 2) if pv > 1 else np.zeros_like(iv, int)
    h0 = np.minimum(ih.astype(int), ph - 2) if ph > 1 else np.zeros_like(ih, int)
    fv = (iv - v0)[:, None] if pv > 1 else np.zeros((len(rows), 1))
    fh = (ih - h0)[None, :] if ph > 1 else np.zeros((1, len(cols)))
    v1 = np.minimum(v0 + 1, pv - 1)
    h1 = np.minimum(h0 + 1, ph - 1)
    top = g[v0][:, h0] * (1 - fh) + g[v0][:, h1] * fh
    bot = g[v1][:, h0] * (1 - fh) + g[v1][:, h1] * fh
    return top * (1 - fv) + bot * fv


def gain_field(gain_maps, cfa, height, width, after_demosaic):
    """Total gain per raw pixel, as a float array of the raw image size."""
    field = np.ones((height, width))
    for gm in gain_maps:
        t, l, b, r = gm["top"], gm["left"], min(gm["bottom"], height), min(gm["right"], width)
        if after_demosaic:
            # OpcodeList3 maps are per colour plane (R, G, B). Apply each
            # plane's map to the raw pixels of that colour.
            for dy in (0, 1):
                for dx in (0, 1):
                    colour = cfa[dy * 2 + dx]
                    if not gm["plane"] <= colour < gm["plane"] + gm["planes"]:
                        continue
                    mp = min(colour - gm["plane"], gm["gains"].shape[2] - 1)
                    rows = np.arange(t + ((dy - t) % 2), b, 2)
                    cols = np.arange(l + ((dx - l) % 2), r, 2)
                    if len(rows) and len(cols):
                        field[np.ix_(rows, cols)] *= interpolate(
                            gm, rows - t, cols - l, b - t, r - l, mp)
        else:
            # OpcodeList2 maps work directly on the raw mosaic, usually one
            # map per CFA position (row/col pitch 2).
            rows = np.arange(t, b, gm["row_pitch"])
            cols = np.arange(l, r, gm["col_pitch"])
            if len(rows) and len(cols):
                field[np.ix_(rows, cols)] *= interpolate(
                    gm, rows - t, cols - l, b - t, r - l, 0)
    return field


# ------------------------------------------------------ metadata scrubbing --
class Tiff:
    """Minimal TIFF IFD walker for in-place edits."""

    def __init__(self, f):
        self.f = f
        f.seek(0)
        bo = f.read(2)
        if bo not in (b"II", b"MM"):
            fail("not a TIFF/DNG file")
        self.e = "<" if bo == b"II" else ">"

    def read(self, off, n):
        self.f.seek(off)
        return self.f.read(n)

    def u16(self, off):
        return struct.unpack(self.e + "H", self.read(off, 2))[0]

    def u32(self, off):
        return struct.unpack(self.e + "I", self.read(off, 4))[0]

    def entries(self, ifd):
        n = self.u16(ifd)
        for i in range(n):
            pos = ifd + 2 + 12 * i
            tag, typ = struct.unpack(self.e + "HH", self.read(pos, 4))
            count = self.u32(pos + 4)
            size = TYPE_SIZES.get(typ, 1) * count
            data_off = pos + 8 if size <= 4 else self.u32(pos + 8)
            yield dict(entry=pos, tag=tag, type=typ, count=count,
                       size=size, data=data_off)

    def offsets(self, e):
        raw = self.read(e["data"], e["size"])
        return struct.unpack(self.e + "%dI" % e["count"], raw)

    def zero(self, off, n):
        self.f.seek(off)
        self.f.write(b"\0" * n)


def scrub_metadata(path):
    """Blank GPS, serial numbers, XMP and maker notes in place. Returns a list
    of what was removed."""
    removed = []
    with open(path, "r+b") as f:
        t = Tiff(f)
        ifd0 = t.u32(4)
        todo = [ifd0]
        seen = set()
        while todo:
            ifd = todo.pop()
            if not ifd or ifd in seen:
                continue
            seen.add(ifd)
            for e in list(t.entries(ifd)):
                tag = e["tag"]
                if tag in (SUBIFDS, EXIF_IFD):
                    todo.extend(t.offsets(e))
                elif tag == GPS_IFD:
                    gps = t.offsets(e)[0]
                    for g in list(t.entries(gps)):
                        t.zero(g["data"], g["size"])
                    t.zero(gps, 2)          # zero entries: an empty GPS IFD
                    removed.append("GPS position")
                elif tag in (CAMERA_SERIAL, BODY_SERIAL, LENS_SERIAL):
                    t.zero(e["data"], e["size"])
                    removed.append("serial number")
                elif tag == MAKERNOTE:
                    t.zero(e["data"], e["size"])
                    removed.append("maker notes")
                elif tag == XMP:
                    blank = (b'<?xpacket begin="" id="W5M0MpCehiHzreSzNTczkc9d"?>'
                             b'<x:xmpmeta xmlns:x="adobe:ns:meta/"/>')
                    tail = b'<?xpacket end="w"?>'
                    if e["size"] >= len(blank) + len(tail):
                        pad = b" " * (e["size"] - len(blank) - len(tail))
                        f.seek(e["data"])
                        f.write(blank + pad + tail)
                    else:
                        t.zero(e["data"], e["size"])
                    removed.append("XMP (flight data)")
            next_ifd = t.u32(ifd + 2 + 12 * t.u16(ifd))
            todo.append(next_ifd)
    return sorted(set(removed))


# --------------------------------------------------------------------- main --
def find_raw_page(tf):
    for page in tf.pages:
        for p in [page] + list(page.pages or []):
            if p.tags.get(CFA_PATTERN) is not None or p.photometric == 32803:
                return p
    fail("no raw (CFA) image found in this DNG.")


def main():
    ap = argparse.ArgumentParser(
        description="Make a Capture One LCC reference DNG from a DJI DNG.")
    ap.add_argument("dng", help="a DJI DNG straight from the drone")
    ap.add_argument("-o", "--output", help="output file name "
                    "(default: <camera>_<width>x<height>_LCC_reference.DNG)")
    ap.add_argument("--keep-metadata", action="store_true",
                    help="keep GPS, serial numbers, XMP and maker notes")
    ap.add_argument("--level", type=float, default=0.55,
                    help="brightness of the flat field centre, 0-1 (default 0.55)")
    args = ap.parse_args()

    try:
        tf = tifffile.TiffFile(args.dng)
    except (OSError, tifffile.TiffFileError) as e:
        fail("cannot read %s as a DNG (%s)." % (args.dng, e))
    raw = find_raw_page(tf)
    ifd0 = tf.pages[0]
    model = ifd0.tags.get(50708) or ifd0.tags.get(272)
    model = str(model.value).strip() if model else "DJI"
    height, width = raw.shape[:2]

    if raw.compression != 1:
        fail("this DNG is compressed (compression %s). Only uncompressed DJI "
             "DNGs are supported." % raw.compression)
    if raw.dtype != np.uint16:
        fail("unexpected raw data type %s." % raw.dtype)
    if len(raw.dataoffsets) != 1 and any(
            raw.dataoffsets[i] + raw.databytecounts[i] != raw.dataoffsets[i + 1]
            for i in range(len(raw.dataoffsets) - 1)):
        fail("raw data is split into non-contiguous strips; not supported.")

    cfa = list(raw.tags[CFA_PATTERN].value)
    if len(cfa) != 4:
        fail("only 2x2 Bayer sensors are supported.")

    gain_maps2, gain_maps3 = [], []
    for tag, store in ((OPCODES2, gain_maps2), (OPCODES3, gain_maps3)):
        if raw.tags.get(tag) is not None:
            for op_id, payload in parse_opcodes(raw.tags[tag].value):
                if op_id == GAIN_MAP:
                    store.append(parse_gain_map(payload))
    if not gain_maps2 and not gain_maps3:
        fail("this DNG has no GainMap opcode, so there is no DJI lens "
             "correction to copy. Is it straight from the drone?")

    field = np.ones((height, width))
    if gain_maps2:
        field *= gain_field(gain_maps2, cfa, height, width, after_demosaic=False)
    if gain_maps3:
        field *= gain_field(gain_maps3, cfa, height, width, after_demosaic=True)

    # Black and white levels (black level may be given per CFA position)
    white = float(raw.tags[WHITE_LEVEL].value) if raw.tags.get(WHITE_LEVEL) else 65535.0
    black = np.zeros((2, 2))
    tag = raw.tags.get(BLACK_LEVEL)
    if tag is not None:
        vals = tag.value
        vals = [vals] if np.isscalar(vals) else list(vals)
        if int(tag.dtype) in (5, 10):          # RATIONAL: numerator, denominator
            vals = [vals[i] / vals[i + 1] for i in range(0, len(vals), 2)]
        vals = [float(v) for v in vals]
        if len(vals) >= 4:
            black = np.array(vals[:4]).reshape(2, 2)
        else:
            black[:] = vals[0]

    # Scale colours by the as-shot white balance, so the flat field looks
    # neutral grey in Capture One (it doesn't change the LCC result).
    neutral = np.ones(3)
    if ifd0.tags.get(AS_SHOT_NEUTRAL) is not None:
        v = ifd0.tags[AS_SHOT_NEUTRAL].value
        vals = [v[i] / v[i + 1] for i in range(0, len(v), 2)] if len(v) == 6 else list(v)
        neutral = np.array(vals[:3], dtype=float)
        neutral = neutral / neutral.max()

    flat = np.empty((height, width))
    for dy in (0, 1):
        for dx in (0, 1):
            c = cfa[dy * 2 + dx]
            level = args.level * (white - black[dy, dx]) * neutral[min(c, 2)]
            flat[dy::2, dx::2] = black[dy, dx] + level / field[dy::2, dx::2]
    endian = "<" if tf.byteorder == "<" else ">"
    data = np.clip(np.round(flat), 0, 65535).astype(endian + "u2").tobytes()
    tf.close()

    out = args.output or "%s_%dx%d_LCC_reference.DNG" % (
        model.replace(" ", "_"), width, height)
    if os.path.abspath(out) == os.path.abspath(args.dng):
        fail("the output must not overwrite the input file.")
    shutil.copyfile(args.dng, out)
    with open(out, "r+b") as f:
        f.seek(raw.dataoffsets[0])
        f.write(data)

    removed = [] if args.keep_metadata else scrub_metadata(out)

    corner = max(gm["gains"].max() for gm in gain_maps2 + gain_maps3)
    print("Camera:        %s, %d x %d" % (model, width, height))
    print("Correction:    %d gain map(s), up to %.1fx brighter in the corners"
          % (len(gain_maps2) + len(gain_maps3), corner))
    if removed:
        print("Removed:       " + ", ".join(removed))
    print("Written:       " + out)
    print("\nNext: import it into Capture One, select it and choose "
          "Adjustments > Create LCC...")


if __name__ == "__main__":
    main()
