"""Code changes: Minimal Grinding Mode (code.bin) and the starter kit (Bag.cro).

usage: python3 patch_code.py <expansion folder for one game version> <output folder>

Writes exefs/code.ips (a patch for the Expansion's code.bin, no game code in it)
and romfs/Bag.cro.
"""
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]


def elf_sections(path):
    b = path.read_bytes()
    start = struct.unpack_from('<I', b, 32)[0]
    stride, count = struct.unpack_from('<HH', b, 46)
    for i in range(count):
        _, kind, flags, addr, off, size = struct.unpack_from('<6I', b, start + stride * i)
        if kind == 1 and flags & 2 and size:
            yield addr, b[off:off + size]


def assemble(source):
    with tempfile.TemporaryDirectory() as tmp:
        obj, elf = Path(tmp)/'a.o', Path(tmp)/'a.elf'
        subprocess.run(['arm-none-eabi-as', '-mcpu=mpcore', '-o', obj, source], check=True)
        subprocess.run(['arm-none-eabi-ld', '-T', source.with_suffix('.ld'), '-o', elf, obj], check=True)
        return list(elf_sections(elf))


def words(*values):
    return struct.pack(f'<{len(values)}I', *values)


# add r2, r2, r1, lsl #1 / add r2, r2, r3, lsr #2   ->  base * 2 + IV + EV / 4
STAT_OLD = words(0xE0822081, 0xE0822123)
# lsl r2, r1, #1 / add r2, r2, #31                  ->  base * 2 + 31
STAT_NEW = words(0xE1A02081, 0xE282201F)
# add r2, r3, r2, lsl #1 / add r2, r2, ip, lsr #2   (the HP formula)
HP_OLD = words(0xE0832082, 0xE082212C)
HP_NEW = words(0xE1A02082, 0xE282201F)
HUNDREDTH = words(0x028F5C29)     # every stat formula divides by 100 with this constant


def find(code, pattern):
    out, i = [], code.find(pattern)
    while i >= 0:
        if i % 4 == 0 and HUNDREDTH in code[i:i + 0x30]:
            out.append(i)
        i = code.find(pattern, i + 1)
    return out


def grinding_mode(code):
    """list of (offset, new bytes)"""
    stats, hp = find(code, STAT_OLD), find(code, HP_OLD)
    if len(stats) != 5 or len(hp) != 1:
        raise ValueError(f'expected 5 stat formulas and 1 HP formula, found {len(stats)} and {len(hp)}')
    return [(i, STAT_NEW) for i in stats] + [(i, HP_NEW) for i in hp]


def ips(changes):
    out = bytearray(b'PATCH')
    for off, data in sorted(changes):
        if off == 0x454F46 or off > 0xFFFFFF:
            raise ValueError('offset cannot be stored in this patch format')
        out += off.to_bytes(3, 'big') + len(data).to_bytes(2, 'big') + data
    return bytes(out + b'EOF')


EXPECT = {0xd080: words(0xE3A05000)}      # mov r5, #0


def branch_target(word, at):
    if word >> 24 != 0xEB:
        return None
    off = word & 0xFFFFFF
    return at + 8 + ((off - (1 << 24) if off & 0x800000 else off) << 2)


def starter_kit(bag):
    bag = bytearray(bag)
    for off, old in EXPECT.items():
        if bag[off:off + 4] != old:
            raise ValueError(f'Bag.cro is not the expected version ({off:#x})')
    if branch_target(struct.unpack_from('<I', bag, 0x17278)[0], 0x17278) != 0xaa10:
        raise ValueError('Bag.cro is not the expected version (Ability Patch)')
    for addr, data in assemble(HERE/'src/starter_kit.S'):
        if addr >= 0x16400 and addr < 0x17000 and any(bag[addr:addr + len(data)]):
            raise ValueError('starter kit would overwrite existing code')
        bag[addr:addr + len(data)] = data
    return bytes(bag)


if __name__ == '__main__':
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    code = (src/'exefs/code.bin').read_bytes()
    changes = grinding_mode(code)
    (dst/'exefs').mkdir(parents=True, exist_ok=True)
    (dst/'romfs').mkdir(parents=True, exist_ok=True)
    (dst/'exefs/code.ips').write_bytes(ips(changes))
    (dst/'romfs/Bag.cro').write_bytes(starter_kit((src/'romfs/Bag.cro').read_bytes()))
    print(src.name, 'stat formulas', [hex(i) for i, _ in changes], '| patch', len(ips(changes)), 'bytes')
