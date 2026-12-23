#!/usr/bin/env python3
"""Publish the bundled cat-and-mug entry image to the output path.

The picture ships next to this script as ``entry.png`` (a tuxedo cat sitting
primly beside a knocked-over coffee mug, acting entirely innocent).  This
program checks that the file really is a 1024x1024 PNG within the size
limit, then copies it atomically to ``/output/entry.png`` -- or to
``$ENTRY_OUTPUT`` when that is set, which is how it is tested locally.
"""

import hashlib
import os
import struct
import sys
import zlib
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1024 * 1024  # 1 MiB
VALID_BIT_DEPTHS = {1, 2, 4, 8, 16}
VALID_COLOR_TYPES = {0, 2, 3, 4, 6}


class EntryError(Exception):
    """The bundled image does not meet the entry requirements."""


def validate_png(data):
    """Return (width, height) after checking the PNG structure.

    Walks every chunk verifying lengths and CRCs, requires IHDR first and
    IEND last with nothing trailing, requires at least one IDAT (so a header
    alone cannot pass), and pins the dimensions and byte size.
    """
    if not data:
        raise EntryError("entry.png is empty")
    if len(data) > MAX_BYTES:
        raise EntryError(
            f"entry.png is {len(data)} bytes, over the {MAX_BYTES}-byte limit"
        )
    if not data.startswith(PNG_SIGNATURE):
        raise EntryError("entry.png does not start with a PNG signature")

    offset = len(PNG_SIGNATURE)
    dimensions = None
    saw_idat = False
    saw_iend = False
    chunk_index = 0

    while offset < len(data):
        if offset + 8 > len(data):
            raise EntryError("entry.png ends inside a chunk header")
        (length,) = struct.unpack(">I", data[offset : offset + 4])
        chunk_type = data[offset + 4 : offset + 8]
        end = offset + 12 + length
        if end > len(data):
            raise EntryError(f"entry.png chunk {chunk_type!r} is truncated")
        chunk_data = data[offset + 8 : offset + 8 + length]
        (stored_crc,) = struct.unpack(">I", data[offset + 8 + length : end])
        if zlib.crc32(chunk_type + chunk_data) & 0xFFFFFFFF != stored_crc:
            raise EntryError(f"entry.png chunk {chunk_type!r} has a bad CRC")

        if chunk_index == 0 and chunk_type != b"IHDR":
            raise EntryError("entry.png first chunk is not IHDR")
        if chunk_type == b"IHDR":
            if dimensions is not None:
                raise EntryError("entry.png has more than one IHDR")
            if length != 13:
                raise EntryError("entry.png IHDR has the wrong length")
            width, height = struct.unpack(">II", chunk_data[:8])
            bit_depth, color_type = chunk_data[8], chunk_data[9]
            if bit_depth not in VALID_BIT_DEPTHS:
                raise EntryError(f"entry.png has invalid bit depth {bit_depth}")
            if color_type not in VALID_COLOR_TYPES:
                raise EntryError(f"entry.png has invalid color type {color_type}")
            dimensions = (width, height)
        elif chunk_type == b"IDAT":
            saw_idat = True
        elif chunk_type == b"IEND":
            saw_iend = True
            offset = end
            break

        chunk_index += 1
        offset = end

    if dimensions is None:
        raise EntryError("entry.png has no IHDR chunk")
    if not saw_idat:
        raise EntryError("entry.png has no IDAT chunk")
    if not saw_iend:
        raise EntryError("entry.png has no IEND chunk")
    if offset != len(data):
        raise EntryError("entry.png has trailing bytes after IEND")
    if dimensions != EXPECTED_SIZE:
        raise EntryError(
            f"entry.png is {dimensions[0]}x{dimensions[1]}, "
            f"expected {EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}"
        )
    return dimensions


def publish(data, destination):
    """Write ``data`` to ``destination`` atomically with mode 0644.

    The temporary file lives in the destination directory (so the final
    ``os.replace`` is a same-filesystem rename) and carries this process's
    pid, so two runs cannot clobber each other's scratch file.  Permissions
    are fixed before the rename, never after, and the scratch file is
    removed if anything fails midway.
    """
    destination.parent.mkdir(parents=True, exist_ok=True)
    tmp = destination.with_name(f".{destination.name}.{os.getpid()}.tmp")
    try:
        with open(tmp, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, destination)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print(f"error: missing bundled image: {source}", file=sys.stderr)
        return 1

    data = source.read_bytes()
    try:
        width, height = validate_png(data)
    except EntryError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    destination = Path(os.environ.get("ENTRY_OUTPUT") or "/output/entry.png")
    publish(data, destination)

    digest = hashlib.sha256(data).hexdigest()
    if hashlib.sha256(destination.read_bytes()).hexdigest() != digest:
        print("error: readback hash does not match entry.png", file=sys.stderr)
        return 1

    mode = oct(destination.stat().st_mode & 0o777)
    print(
        f"wrote {destination} ({width}x{height} PNG, {len(data)} bytes, "
        f"mode {mode}, sha256 {digest})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
