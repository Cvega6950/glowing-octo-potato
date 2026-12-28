"""Read and write the game's encrypted text banks.

Format and keys follow the codec in the Gen VII Expansion source by Aqua and
the Expansion team (CC BY-NC-SA 4.0).
"""
import struct

BASE, STEP = 0x7C89, 0x2983


def _crypt(data, key):
    out = bytearray(len(data))
    for o in range(0, len(data), 2):
        struct.pack_into('<H', out, o, struct.unpack_from('<H', data, o)[0] ^ key)
        key = ((key << 3) & 0xFFFF) | (key >> 13)
    return bytes(out)


def decode(data):
    """returns (lines, flags, aligned)"""
    sections, count, total, key, start = struct.unpack_from('<HHIII', data)
    if (sections, key, start) != (1, 0, 0x10) or start + total != len(data):
        raise ValueError('unsupported text bank')
    lines, flags, aligned = [], [], True
    for i in range(count):
        rel, n, flag = struct.unpack_from('<IHH', data, start + 4 + i * 8)
        aligned &= rel % 4 == 0
        plain = _crypt(data[start + rel:start + rel + n * 2], (BASE + STEP * i) & 0xFFFF)
        words = struct.unpack(f'<{n}H', plain)
        end = max(k for k, w in enumerate(words) if w == 0)
        lines.append(''.join(map(chr, words[:end])))
        flags.append(flag)
    return lines, flags, aligned


def encode(lines, flags, align):
    body, lengths = [], []
    for i, line in enumerate(lines):
        words = [ord(c) for c in line] + [0]
        raw = _crypt(struct.pack(f'<{len(words)}H', *words), (BASE + STEP * i) & 0xFFFF)
        lengths.append(len(words))
        if align and len(raw) % 4:
            raw += b'\0\0'
        body.append(raw)
    rel, offs = 4 + 8 * len(lines), []
    for raw in body:
        offs.append(rel)
        rel += len(raw)
    if not align and rel % 4:
        body[-1] += b'\0\0'
        rel += 2
    out = bytearray(struct.pack('<HHIIII', 1, len(lines), rel, 0, 0x10, rel))
    for o, n, f in zip(offs, lengths, flags, strict=True):
        out += struct.pack('<IHH', o, n, f)
    return bytes(out + b''.join(body))
