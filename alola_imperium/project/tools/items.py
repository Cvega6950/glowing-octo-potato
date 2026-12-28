"""Turn a few items into Emerald Imperium's convenience items, using item data only.

The game keeps a "not used up" setting in the high half of item byte 0x0E (the
Black and White Flutes have it). The Bag checks it before removing an item.

usage: python3 -I items.py <romfs/a in> <romfs/a out> <report folder>
"""
import csv
import struct
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import textbank as text
import usum

src, dst, rep = map(Path, sys.argv[1:4])
rows = [bytearray(r) for r in usum.unpack((src/'0/1/9').read_bytes())]
if any(len(r) != 36 for r in rows):
    raise ValueError('unexpected item table')

RARE_CANDY, SACRED_ASH, MAX_REPEL, REPEL, SUPER_REPEL = 50, 44, 77, 79, 76
ABILITY_CAPSULE, BIG_MALASADA, ABILITY_PATCH, LINKING_CORD, NATURE_MINT = 645, 852, 888, 889, 891
KEEP = 0x10                      # item byte 0x0E, "not used up"
log = []

# Everything whose Bag action is "use to evolve": one stone lasts the whole game.
stones = [i for i, r in enumerate(rows) if r[0x0A] == 6 and r[0x11] == 8]
for i in stones + [RARE_CANDY, SACRED_ASH, MAX_REPEL, REPEL, SUPER_REPEL, ABILITY_CAPSULE, BIG_MALASADA]:
    rows[i][0x0E] = rows[i][0x0E] & 0x0F | KEEP

# One Rare Candy now lasts forever, so it shouldn't sell for 5,000 as well.
struct.pack_into('<H', rows[RARE_CANDY], 0, 1)
struct.pack_into('<H', rows[LINKING_CORD], 0, 1)
struct.pack_into('<H', rows[SACRED_ASH], 0, 1)
rows[MAX_REPEL][3] = 255        # repel strength, in tens of steps

# Big Malasada becomes the PokeVial: full HP and status healing, but never in battle.
m = rows[BIG_MALASADA]
word = struct.unpack_from('<H', m, 8)[0]
struct.pack_into('<H', m, 8, word & 0x07FF)     # clear the battle pocket
m[0x0B] = 0                                     # no battle action
m[0x10] = 63                                    # cures every status problem
m[0x15] |= 4                                    # restores HP
m[0x1D] = 255                                   # all of it

(dst/'0/1').mkdir(parents=True, exist_ok=True)
(dst/'0/1/9').write_bytes(usum.pack([bytes(r) for r in rows]))

# the separate "can use in battle" list
battle, = usum.unpack((src/'0/2/0').read_bytes())
battle = bytearray(battle)
battle[BIG_MALASADA] = 0
(dst/'0/2').mkdir(parents=True, exist_ok=True)
(dst/'0/2/0').write_bytes(usum.pack([bytes(battle)]))

# English descriptions
WORDS = {
    RARE_CANDY: 'A candy that raises the level of a\nPokémon by one. This one never\nruns out.',
    MAX_REPEL: 'Keeps weak wild Pokémon away for a\nvery long time. This one never\nruns out.',
    SUPER_REPEL: 'Keeps weak wild Pokémon away for a\nwhile. This one never runs out.',
    REPEL: 'Keeps weak wild Pokémon away for a\nshort while. This one never runs out.',
    SACRED_ASH: 'Revives all of your fainted Pokémon\nwith full HP. It never runs out, but\nit can’t be used in battle.',
    BIG_MALASADA: 'Fully heals one Pokémon and cures any\nstatus condition. It never runs out,\nbut it can’t be used in battle.',
    ABILITY_CAPSULE: 'Switches a Pokémon between its two\nregular Abilities. It never runs out.',
    LINKING_CORD: 'Evolves Pokémon that normally need to\nbe traded. It never runs out.',
}
member = text.decode(usum.unpack((src/'0/3/2').read_bytes())[39])
print('old text for reference:', {i: member[0][i] for i in (RARE_CANDY, BIG_MALASADA, LINKING_CORD)})
longest = max(len(line) for t in member[0] for line in t.split('\n'))
for i, t in WORDS.items():
    if max(map(len, t.split('\n'))) > longest or t.count('\n') > max(x.count('\n') for x in member[0]):
        raise ValueError(('description too long', i))
all_text = usum.unpack((src/'0/3/2').read_bytes())
lines = list(member[0])
for i, t in WORDS.items():
    lines[i] = t
all_text[39] = text.encode(lines, member[1], member[2])
(dst/'0/3').mkdir(parents=True, exist_ok=True)
(dst/'0/3/2').write_bytes(usum.pack(all_text))

names = text.decode(usum.unpack((src/'0/3/2').read_bytes())[40])[0]
rep.mkdir(parents=True, exist_ok=True)
with open(rep/'items.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f)
    w.writerow(['Item', 'change'])
    for i in stones:
        w.writerow([names[i], 'never runs out'])
    for i in WORDS:
        if i not in stones:
            w.writerow([names[i], WORDS[i].replace('\n', ' ')])
print('evolution items that never run out:', len(stones), '| descriptions rewritten:', len(WORDS))
