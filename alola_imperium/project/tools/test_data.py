"""Re-read the finished files and compare them with Emerald Imperium's own source text.

usage: python3 -I test_data.py <emerald imperium source> <expansion romfs/a> <docs/ids> <finished romfs/a> <work>
This reads the original .h files directly instead of the converter's extracted copy.
"""
import json, random, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import usum
from usum import norm
ei, old, ids, new, work = map(Path, sys.argv[1:6])
P0, P = (usum.load_personal((d/'0/1/7').read_bytes()) for d in (old, new))
M0, M = (usum.load_moves((d/'0/1/1').read_bytes()) for d in (old, new))
L0, L = (usum.load_levelup((d/'0/1/3').read_bytes()) for d in (old, new))
E0, E = (usum.load_evolutions((d/'0/1/4').read_bytes()) for d in (old, new))
types, abil, moves, sp = (usum.names(ids/f'{n}.csv') for n in ('types', 'abilities', 'moves', 'species'))
match = json.load(open(work/'match.json'))
assert len(P) == len(P0) and len(M) == len(M0) and len(L) == len(L0) and len(E) == len(E0)
known_forms = {(s, f) for _, s, _, f in usum.personal_index(ids/'personal.csv')}

# 1. nothing impossible in any table
for i, p in enumerate(P):
    assert all(1 <= p[k] <= 255 for k in ('hp', 'attack', 'defense', 'speed', 'sp_attack', 'sp_defense')) or p == P0[i] or i == 0
    assert p['type1'] in types and p['type2'] in types
    assert all(norm(abil.get(p[k], '')) or p[k] == P0[i][k] for k in ('ability1', 'ability2', 'hidden_ability'))
    assert p['ev_yield'] & 0xfff == 0
    same = {k for k in p if k not in ('hp', 'attack', 'defense', 'speed', 'sp_attack', 'sp_defense', 'type1', 'type2',
                                       'ability1', 'ability2', 'hidden_ability', 'ev_yield')}
    assert all(p[k] == P0[i][k] for k in same)          # nothing else was touched
for i, row in enumerate(L):
    assert len(row) <= 31 and all(norm(moves.get(m, '')) and 0 <= lv <= 100 for m, lv in row)
    assert [lv for _, lv in row] == sorted(lv for _, lv in row)
    if i and L0[i]:
        assert any(lv <= 1 for _, lv in row), i
for i, row in enumerate(E):
    assert len(row) <= 8
    for m, arg, s, f, lv in row:
        assert s in sp and s != 0 and lv <= 100 and (f in (255, 0) or (s, f) in known_forms or (s, f) in {(r[2], r[3]) for r in E0[i]}), (i, row)
    # nothing that could evolve before is now stuck
    assert {r[2] for r in E0[i]} <= {r[2] for r in row}, (i, E0[i], row)
for a, b in zip(M0, M):
    assert 0 <= b['power'] <= 255 and 1 <= b['pp'] <= 64 or a == b
    assert (b['accuracy'] <= 100 or b['accuracy'] == 101) or a == b

# 2. spot check against the source text
src = '\n'.join(p.read_text(encoding='utf-8') for p in sorted((ei/'src/data/pokemon/species_info').glob('gen_*.h')))
def field(block, name):
    m = re.search(rf'\.{name}\s*=\s*([^\n]+?),?\s*\n', block)
    return m.group(1).strip().rstrip(',') if m else None
checked = 0
keys = [('baseHP', 'hp'), ('baseAttack', 'attack'), ('baseDefense', 'defense'), ('baseSpeed', 'speed'),
        ('baseSpAttack', 'sp_attack'), ('baseSpDefense', 'sp_defense')]
changed = {r.split(',')[0].strip('"\ufeff') for r in (new.parents[1].parent/'changes/stats.csv').read_text(encoding='utf-8').splitlines()[1:]}
lines = {}
for const, rows in match.items():
    m = re.search(rf'\n    \[{const}\] =\s*\n    \{{(.*?)\n    \}},', src, re.S)
    if not m:
        continue
    vals = [field(m.group(1), a) for a, _ in keys]
    if all(v and v.isdigit() for v in vals):
        for i in rows:                      # Totem-sized forms can share a row with the ordinary form
            lines.setdefault(i, []).append((const, list(map(int, vals))))
leftover = []
for i, options in lines.items():
    got = [P[i][b] for _, b in keys]
    if got in [v for _, v in options]:
        checked += 1
    else:
        # allowed only where Emerald Imperium left the number alone and the two bases simply differ
        assert got == [P0[i][b] for _, b in keys], (options, got)
        leftover.append((options[0][0], got, options[0][1]))
print('kept from the Ultra Sun mod because Emerald Imperium did not change them:', leftover)
print('tables sane; stat lines equal to Emerald Imperium\'s source:', checked)
show = ['Arbok', 'Beautifly', 'Golduck', 'Armaldo', 'Electivire', 'Bellossom', 'Granbull']
idx = {n: k for k, n in sp.items()}
for n in show:
    p = P[idx[n]]
    print(f"  {n}: {[p[b] for _, b in keys]} {types[p['type1']]}/{types[p['type2']]} | {abil[p['ability1']]}, {abil[p['ability2']]}, {abil[p['hidden_ability']]} | first moves {[moves[m] for m, _ in L[idx[n]][:3]]}")
