"""Combine independently designed PNGs into a multi-resolution Windows ICO.

Uses the ICO directory format with each original PNG embedded byte-for-byte.
No resampling, image editing, or third-party dependencies are required.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import struct
import sys
import zlib

SIZES = (16, 32, 48, 256)
PNG_SIGNATURE = b'\x89PNG\r\n\x1a\n'
MAX_FILE_SIZE = 16 * 1024 * 1024


def validate_png(path: Path, expected: int) -> bytes:
    if not path.is_file():
        raise ValueError(f'Missing file: {path.name} (put it in {path.parent})')
    data = path.read_bytes()
    if len(data) > MAX_FILE_SIZE:
        raise ValueError(f'{path}: PNG is too large (over 16 MiB)')
    if len(data) < 45 or not data.startswith(PNG_SIGNATURE):
        raise ValueError(f'{path}: not a valid PNG signature')
    pos = 8
    saw_ihdr = False
    saw_iend = False
    while pos + 12 <= len(data):
        length = struct.unpack_from('>I', data, pos)[0]
        kind = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if end > len(data):
            raise ValueError(f'{path}: truncated PNG chunk')
        payload = data[pos + 8:pos + 8 + length]
        checksum = struct.unpack_from('>I', data, pos + 8 + length)[0]
        if zlib.crc32(kind + payload) & 0xffffffff != checksum:
            raise ValueError(f'{path}: invalid PNG chunk CRC')
        if pos == 8:
            if kind != b'IHDR' or length != 13:
                raise ValueError(f'{path}: missing PNG IHDR')
            width, height, depth, color_type, compression, filtering, interlace = struct.unpack('>IIBBBBB', payload)
            if (width, height) != (expected, expected):
                raise ValueError(f'{path}: expected {expected}x{expected}, got {width}x{height}')
            if depth not in (8, 16) or color_type not in (2, 6):
                raise ValueError(f'{path}: use RGB or RGBA PNG (8 or 16 bit)')
            if compression != 0 or filtering != 0 or interlace not in (0, 1):
                raise ValueError(f'{path}: unsupported PNG settings')
            saw_ihdr = True
        if kind == b'IEND':
            if length != 0 or end != len(data):
                raise ValueError(f'{path}: malformed PNG ending')
            saw_iend = True
            break
        pos = end
    if not (saw_ihdr and saw_iend):
        raise ValueError(f'{path}: incomplete PNG')
    return data


def build_icon(assets: Path, output: Path) -> None:
    payloads = [validate_png(assets / f'icon_{size}.png', size) for size in SIZES]
    offset = 6 + len(SIZES) * 16
    directory = bytearray(struct.pack('<HHH', 0, 1, len(SIZES)))
    for size, payload in zip(SIZES, payloads):
        dimension = 0 if size == 256 else size
        directory += struct.pack('<BBBBHHII', dimension, dimension, 0, 0, 1, 32, len(payload), offset)
        offset += len(payload)
    output.parent.mkdir(parents=True, exist_ok=True)
    tmp = output.with_suffix('.ico.tmp')
    tmp.write_bytes(bytes(directory) + b''.join(payloads))
    tmp.replace(output)
    print(f'[OK] {output} ({len(SIZES)} independently designed PNG images, no resizing)')


def main() -> int:
    parser = argparse.ArgumentParser(description='Merge icon_16.png, icon_32.png, icon_48.png and icon_256.png into app.ico')
    parser.add_argument('--assets', type=Path, default=Path(__file__).resolve().parent.parent / 'assets')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    try:
        build_icon(args.assets, args.output or args.assets / 'app.ico')
    except (OSError, ValueError) as exc:
        print(f'[ERROR] {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
