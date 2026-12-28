"""Read and write the Ultra Sun / Ultra Moon data archives this hack edits.

The record layouts follow the Gen VII Expansion source by Aqua and the
Expansion team (CC BY-NC-SA 4.0), https://github.com/Aqua-0/Gen-Vii-Expansion-Source
"""
import csv
import struct
from pathlib import Path


# ---- archive container -------------------------------------------------

def u32(b, off):
    return struct.unpack_from('<I', b, off)[0]


def unpack(b):
    data, header = u32(b, 16), u32(b, 4)
    count = struct.unpack_from('<H', b, header + 8)[0]
    fat = header + 12 + 4 * count
    if b[:4] != b'CRAG' or b[fat:fat + 4] != b'BTAF':
        raise ValueError('not a supported archive')
    out = []
    for i in range(count):
        mask, start, end, n = struct.unpack_from('<4I', b, fat + 12 + 16 * i)
        if mask != 1 or not start + n <= end <= len(b) - data:
            raise ValueError('unexpected archive member')
        out.append(b[data + start:data + start + n])
    return out


def pack(rows, align=4):
    n = len(rows)
    data = 72 + 20 * n
    sizes = [len(r) for r in rows]
    padded = [s + (-s % align) for s in sizes]
    total = sum(padded)
    b = bytearray(struct.pack('<4sIHH6I', b'CRAG', 36, 0xfeff, 0x600, 4, data,
                              data + total, max(padded), max(sizes), align))
    b += struct.pack('<4sIHH', b'OTAF', 12 + 4 * n, n, 0xffff)
    for i in range(n):
        b += struct.pack('<I', 16 * i)
    b += struct.pack('<4sII', b'BTAF', 12 + 16 * n, n)
    pos = 0
    for s, p in zip(sizes, padded):
        b += struct.pack('<4I', 1, pos, pos + p, s)
        pos += p
    b += struct.pack('<4sII', b'BMIF', 12, total)
    for row, p in zip(rows, padded):
        b += row + b'\xff' * (p - len(row))
    return bytes(b)


# ---- personal (a/0/1/7): stats, types, abilities ------------------------

PERSONAL = ('hp attack defense speed sp_attack sp_defense type1 type2 catch_rate evolution_stage ev_yield '
            'item1 item2 item3 gender hatch_cycles friendship growth egg_group1 egg_group2 ability1 ability2 '
            'hidden_ability escape_rate form_index sprite_index form_count color base_exp height weight').split()
PERSONAL_FMT = '<10B4H10B2H2B3H'


def personal_read(b):
    row = dict(zip(PERSONAL, struct.unpack_from(PERSONAL_FMT, b), strict=True))
    for i, f in enumerate(('ability1', 'ability2', 'hidden_ability')):
        row[f] += ((b[83] >> i) & 1) << 8
    row['tail'] = b[40:83]
    row['extra_flags'] = b[83] & 0xf8
    return row


def personal_write(row):
    row, flags = dict(row), row['extra_flags']
    for i, f in enumerate(('ability1', 'ability2', 'hidden_ability')):
        if not 0 <= row[f] < 512:
            raise ValueError('ability out of range')
        flags |= (row[f] >> 8) << i
        row[f] &= 255
    return struct.pack(PERSONAL_FMT, *(row[f] for f in PERSONAL)) + row['tail'] + bytes([flags])


def load_personal(b):
    rows = unpack(b)
    joined = rows.pop()
    if joined != b''.join(rows):
        raise ValueError('personal table does not match its combined copy')
    return [personal_read(r) for r in rows]


def save_personal(rows):
    raw = [personal_write(r) for r in rows]
    return pack(raw + [b''.join(raw)])


# ---- moves (a/0/1/1) ----------------------------------------------------

MOVE = ('type quality category power accuracy pp priority hits inflict inflict_chance inflict_count turn_min '
        'turn_max crit_stage flinch effect_sequence recoil self_heal target stat1 stat2 stat3 stages1 stages2 '
        'stages3 chance1 chance2 chance3 field30 field32 flags').split()
MOVE_FMT = '<6BbBH6BHbb4B3b3BHI I'


def load_moves(b):
    m, = unpack(b)
    tag, n = struct.unpack_from('<2sH', m)
    offs = struct.unpack_from(f'<{n + 1}I', m, 4)
    if tag != b'WD' or list(offs) != list(range(8 + 4 * n, len(m) + 1, 40)):
        raise ValueError('unexpected move table')
    return [dict(zip(MOVE, struct.unpack(MOVE_FMT, m[o:o + 40]), strict=True)) for o in offs[:-1]]


def save_moves(rows):
    n = len(rows)
    raw = b''.join(struct.pack(MOVE_FMT, *(r[f] for f in MOVE)) for r in rows)
    return pack([struct.pack(f'<2sH{n + 1}I', b'WD', n, *[8 + 4 * n + 40 * i for i in range(n + 1)]) + raw])


# ---- level-up moves (a/0/1/3) and evolutions (a/0/1/4) -------------------

def load_levelup(b):
    out = []
    for r in unpack(b):
        if r[-4:] != b'\xff' * 4:
            raise ValueError('missing learnset terminator')
        out.append([tuple(x) for x in struct.iter_unpack('<HH', r[:-4])])
    return out


def save_levelup(rows):
    return pack([b''.join(struct.pack('<HH', *p) for p in r) + b'\xff' * 4 for r in rows])


def load_evolutions(b):
    out = []
    for r in unpack(b):
        routes = [tuple(x) for x in struct.iter_unpack('<HHHBB', r)]
        while routes and not any(routes[-1]):
            routes.pop()
        out.append(routes)
    return out


def save_evolutions(rows):
    raw = []
    for routes in rows:
        if len(routes) > 8:
            raise ValueError('more than eight evolution routes')
        raw.append(b''.join(struct.pack('<HHHBB', *t) for t in routes).ljust(64, b'\0'))
    return pack(raw)


# ---- names ---------------------------------------------------------------

def norm(text):
    """compare names regardless of case, spaces, accents and punctuation"""
    text = text.replace('é', 'e').replace('É', 'E')
    return ''.join(ch for ch in text.upper() if ch.isascii() and ch.isalnum())


def names(path):
    with open(path, encoding='utf-8', newline='') as f:
        return {int(r['id']): r['name'] for r in csv.DictReader(f)}


def personal_index(path):
    with open(path, encoding='utf-8', newline='') as f:
        return [(int(r['index']), int(r['species']), r['name'], int(r['form'])) for r in csv.DictReader(f)]
