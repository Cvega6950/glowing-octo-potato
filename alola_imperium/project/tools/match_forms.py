"""Match Emerald Imperium's species constants to Ultra Sun personal rows.

Alternate forms are numbered differently in the two games, so each form is
matched on the plain (unmodified) stats, types and abilities it has in both.
usage: python3 -I match_forms.py <romfs/a> <docs/ids> <work folder>
"""
import json
import sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import usum

base, ids, work = map(Path, sys.argv[1:4])
personal = usum.load_personal((base/'0/1/7').read_bytes())
index = usum.personal_index(ids/'personal.csv')
types = {usum.norm(v): k for k, v in usum.names(ids/'types.csv').items()}
abil = {}
for k, v in usum.names(ids/'abilities.csv').items():
    abil.setdefault(usum.norm(v), k)
ei, plain = (json.load(open(work/f)) for f in ('ei.json', 'base.json'))
TYPE = {1: 'NORMAL', 2: 'FIGHTING', 3: 'FLYING', 4: 'POISON', 5: 'GROUND', 6: 'ROCK', 7: 'BUG', 8: 'GHOST', 9: 'STEEL',
        11: 'FIRE', 12: 'WATER', 13: 'GRASS', 14: 'ELECTRIC', 15: 'PSYCHIC', 16: 'ICE', 17: 'DRAGON', 18: 'DARK', 19: 'FAIRY'}
STATS = (('baseHP', 'hp'), ('baseAttack', 'attack'), ('baseDefense', 'defense'), ('baseSpeed', 'speed'),
         ('baseSpAttack', 'sp_attack'), ('baseSpDefense', 'sp_defense'))
plain_abil = {v: k for k, v in plain['abilities'].items()}


def ability_id(name):
    return abil.get(usum.norm(name.replace('ABILITY_', '')))


forms = defaultdict(list)
for i, sp, name, form in index:
    forms[sp].append((form, i))
first = {}
for r in plain['rows'].values():
    d = r['natDex']
    if d and (d not in first or r['id'] < first[d]['id']):
        first[d] = r

# Forms this mod doesn't have. Their numbers would otherwise land on a look-alike.
SKIP = ('_GMAX', '_TERA', '_STARTER', '_COSPLAY', '_ROCK_STAR', '_BELLE', '_POP_STAR', '_PHD', '_LIBRE')

result, problems = {}, []
for r in sorted(plain['rows'].values(), key=lambda r: r['id']):
    d = r['natDex']
    if not d or d not in forms or r['names'][0].endswith(SKIP):
        continue
    if r['id'] == first[d]['id']:
        rows = [i for f, i in forms[d] if f == 0]
    else:
        want_t = {types[TYPE[t]] for t in r['types'] if t in TYPE}
        want_a = {ability_id(plain_abil[a]) for a in r['abilities'] if plain_abil.get(a) not in (None, 'ABILITY_NONE')}
        scored = []
        for f, i in forms[d]:
            if f == 0:
                continue
            p = personal[i]
            diff = sum(abs(r[a] - p[b]) for a, b in STATS)
            t = {p['type1'], p['type2']} == want_t
            ab = len({p['ability1'], p['ability2'], p['hidden_ability']} ^ want_a)
            scored.append((diff + (0 if t else 40) + 2 * ab, i))
        if not scored:
            continue
        best = min(s for s, _ in scored)
        rows = [i for s, i in scored if s == best]
        if best > 30:
            problems.append((r['names'][0], d, best, rows))
            continue
    result[r['names'][0]] = rows
json.dump(result, open(work/'match.json', 'w'), indent=1)
print('matched', len(result), 'of', len(plain['rows']), '| not in Ultra Sun or no close match:', len(problems))
for p in problems:
    print('  ', p)
# which changed forms have no match at all
missing = [r['names'][0] for r in plain['rows'].values() if r['names'] and r['names'][0] not in result]
print(len(missing), 'plain rows without a target:', missing[:80])
