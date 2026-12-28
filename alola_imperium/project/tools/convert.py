"""Carry Emerald Imperium's Pokemon balance over to the Ultra Sun / Ultra Moon Expansion.

Only values Emerald Imperium deliberately changed from its base engine are
applied, except level-up moves, which are taken from it for every species.

usage: python3 -I convert.py <romfs/a in> <docs/ids> <work folder> <romfs/a out> <report folder>
"""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import usum
from usum import norm

src, ids, work, dst, rep = map(Path, sys.argv[1:6])
ei, plain = (json.load(open(work/f)) for f in ('ei.json', 'base.json'))
match = json.load(open(work/'match.json'))
move_changes = json.load(open(work/'move_changes.json'))['changes']

personal = usum.load_personal((src/'0/1/7').read_bytes())
moves = usum.load_moves((src/'0/1/1').read_bytes())
levelup = usum.load_levelup((src/'0/1/3').read_bytes())
evolutions = usum.load_evolutions((src/'0/1/4').read_bytes())
index = {i: (sp, name, form) for i, sp, name, form in usum.personal_index(ids/'personal.csv')}

type_name = usum.names(ids/'types.csv')
type_id = {norm(v): k for k, v in type_name.items()}
abil_name = usum.names(ids/'abilities.csv')
move_name = usum.names(ids/'moves.csv')
item_name = usum.names(ids/'items.csv')


def by_name(table):
    out = {}
    for k, v in sorted(table.items()):
        if norm(v):
            out.setdefault(norm(v), k)
    return out


abil_id, move_id, item_id = map(by_name, (abil_name, move_name, item_name))
# spelling differences between the two projects
move_alias = {'VISEGRIP': 'VICEGRIP', 'HIGHJUMPKICK': 'HIGHJUMPKICK', 'FAINTATTACK': 'FEINTATTACK'}
item_alias = {'UPGRADE': 'UPGRADE', 'BLACKGLASSES': 'BLACKGLASSES'}
EI_TYPE = {1: 'NORMAL', 2: 'FIGHTING', 3: 'FLYING', 4: 'POISON', 5: 'GROUND', 6: 'ROCK', 7: 'BUG', 8: 'GHOST',
           9: 'STEEL', 11: 'FIRE', 12: 'WATER', 13: 'GRASS', 14: 'ELECTRIC', 15: 'PSYCHIC', 16: 'ICE', 17: 'DRAGON',
           18: 'DARK', 19: 'FAIRY'}
STATS = (('baseHP', 'hp'), ('baseAttack', 'attack'), ('baseDefense', 'defense'), ('baseSpeed', 'speed'),
         ('baseSpAttack', 'sp_attack'), ('baseSpDefense', 'sp_defense'))


def invert(table):
    out = {}
    for k, v in table.items():
        out.setdefault(v, k)
    return out


ei_abil, pl_abil = invert(ei['abilities']), invert(plain['abilities'])
ei_move, ei_item, ei_species = invert(ei['moves']), invert(ei['items']), invert(ei['species'])
pl_move = invert(plain['moves'])
ei_row = {r['names'][0]: r for r in ei['rows'].values() if r['names']}
pl_row = {r['names'][0]: r for r in plain['rows'].values() if r['names']}
log = defaultdict(list)          # category -> rows for the report
skipped = defaultdict(Counter)   # what could not be carried over


def label(i):
    sp, name, form = index[i]
    return name + (f' (form {form})' if form else '')


def find_move(const):
    n = norm(const.replace('MOVE_', ''))
    return move_id.get(n) or move_id.get(move_alias.get(n, ''))


def find_item(const):
    n = norm(const.replace('ITEM_', ''))
    return item_id.get(n) or item_id.get(item_alias.get(n, ''))


# ---- stats, types, abilities ---------------------------------------------
touched = {}
for name, rows in match.items():
    a, b = ei_row.get(name), pl_row.get(name)
    if not a or not b:
        continue
    change = {}
    if any(a[x] != b[x] for x, _ in STATS):
        change['stats'] = [a[x] for x, _ in STATS]
    if a['types'] != b['types']:
        t = [type_id[EI_TYPE[x]] for x in a['types']]
        change['types'] = (t + t)[:2]
    want = [ei_abil.get(x, 'ABILITY_NONE') for x in a['abilities']] + ['ABILITY_NONE'] * 3
    had = [pl_abil.get(x, 'ABILITY_NONE') for x in b['abilities']] + ['ABILITY_NONE'] * 3
    if want[:3] != had[:3]:
        change['abilities'] = want[:3]
    if not change:
        continue
    for i in rows:
        if i in touched and touched[i] != change:
            skipped['two different edits aimed at one form'][label(i)] += 1
            continue
        touched[i] = change
        p, before = personal[i], dict(personal[i])
        if 'stats' in change:
            for (_, f), v in zip(STATS, change['stats']):
                if not 1 <= v <= 255:
                    raise ValueError((name, v))
                p[f] = v
            if any(before[f] != p[f] for _, f in STATS):
                log['stats'].append([label(i), *[before[f] for _, f in STATS], *[p[f] for _, f in STATS]])
        if 'types' in change:
            p['type1'], p['type2'] = change['types']
            if (before['type1'], before['type2']) != (p['type1'], p['type2']):
                def show(q):
                    return '/'.join(dict.fromkeys((type_name[q['type1']], type_name[q['type2']])))
                log['types'].append([label(i), show(before), show(p)])
        if 'abilities' in change:
            slots = ('ability1', 'ability2', 'hidden_ability')
            got = []
            for s, const in enumerate(change['abilities']):
                if const == 'ABILITY_NONE':
                    got.append(None)
                    continue
                n = abil_id.get(norm(const.replace('ABILITY_', '')))
                if n is None:
                    skipped['ability made for Emerald Imperium'][const.replace('ABILITY_', '')] += 1
                    n = before[slots[s]]
                got.append(n)
            first = got[0] if got[0] is not None else before['ability1']
            p['ability1'] = first
            p['ability2'] = got[1] if got[1] is not None else first
            p['hidden_ability'] = got[2] if got[2] is not None else first
            if any(before[s] != p[s] for s in slots):
                log['abilities'].append([label(i), *[abil_name[before[s]] for s in slots], *[abil_name[p[s]] for s in slots]])

# Aegislash kept its older, stronger stats in the Ultra Sun mod. Match Emerald Imperium there too.
for name in ('SPECIES_AEGISLASH_SHIELD', 'SPECIES_AEGISLASH_BLADE'):
    for i in match[name]:
        before = [personal[i][f] for _, f in STATS]
        for x, f in STATS:
            personal[i][f] = ei_row[name][x]
        log['stats'].append([label(i), *before, *[personal[i][f] for _, f in STATS]])

# No Pokemon gives effort values any more, the first half of Minimal Grinding Mode.
for p in personal:
    p['ev_yield'] &= ~0xfff

# ---- level-up moves -------------------------------------------------------
LIMIT = max(map(len, levelup))
done = {}
for name, rows in match.items():
    a = ei_row.get(name)
    if not a or not a['learnset']:
        continue
    out = []
    for m, lv in a['learnset']:
        const = ei_move.get(m)
        n = find_move(const) if const else None
        if n is None:
            skipped['move not in the Ultra Sun mod'][(const or str(m)).replace('MOVE_', '')] += 1
            continue
        if (n, lv) not in out:
            out.append((n, lv))
    if not out or not any(lv <= 1 for _, lv in out):
        # every Pokemon needs something it knows from the start
        keep = [x for x in levelup[rows[0]] if x[1] == 1][:2]
        out = keep + out
    out.sort(key=lambda x: x[1])
    if len(out) > LIMIT:
        raise ValueError((name, len(out)))
    for i in rows:
        if i in done:
            continue
        done[i] = True
        if levelup[i] != out:
            log['learnsets'].append([label(i), len(levelup[i]), len(out)])
            levelup[i] = out

# ---- evolutions -----------------------------------------------------------
LEVEL = {'EVO_LEVEL': 4, 'EVO_LEVEL_DAY': 32, 'EVO_LEVEL_NIGHT': 33, 'EVO_LEVEL_DUSK': 40, 'EVO_LEVEL_MALE': 23,
         'EVO_LEVEL_FEMALE': 24}
METHOD = {int(r['method']): r['trigger'] for r in csv.DictReader(open(ids/'methods.csv', encoding='utf-8'))}


def describe(route):
    m, arg, sp, form, lv = route
    what = METHOD.get(m, str(m))
    if m in (6, 8, 17, 18, 19, 20, 42):
        what = f'{what} {item_name[arg]}'
    elif m in (21, 51, 58) and arg:
        what = f'{what} {move_name[arg]}'
    if lv:
        what += f' Lv. {lv}'
    names = [n for i, (s, n, f) in index.items() if s == sp and f == 0]
    return f'{names[0]}{"" if form in (0, 255) else f" (form {form})"}: {what}'


def evo_key(e, inv):
    return e[0], e[1], inv.get(int(e[2]), e[2]) if e[2].isdigit() else e[2]


pl_species = invert(plain['species'])
handled = set()
# Items whose Bag action is "use to evolve". Anything else needs the Linking Cord instead.
with open(ids/'item_fields.csv', encoding='utf-8', newline='') as f:
    USABLE = {int(r['item']) for r in csv.DictReader(f) if r['p8'] == '6' and r['p15'] == '8'}
CORD = 889
for name, rows in match.items():
    a, b = ei_row.get(name), pl_row.get(name)
    if not a or not b:
        continue

    def readable(row, items, mv, sp):
        out = []
        for m, arg, to in (e[:3] for e in row['evolutions']):
            if m == 'EVO_NONE':
                continue
            if arg.isdigit() and 'ITEM' in m and m != 'EVO_ITEM_COUNT_999':
                arg = items.get(int(arg), arg)
            elif arg.isdigit() and m == 'EVO_MOVE':
                arg = mv.get(int(arg), arg)
            out.append((m, arg, sp.get(int(to), to) if to.isdigit() else to))
        return out

    new = readable(a, ei_item, ei_move, ei_species)
    old = readable(b, invert(plain['items']), pl_move, pl_species)
    if new == old:
        continue
    for i in rows:
        if i in handled:
            continue
        handled.add(i)
        current = evolutions[i]
        if index[i][0] in (133, 744, 868):
            continue     # Eevee, Rockruff and Milcery already have friendlier or form-aware rules here
        routes, seen = [], set()
        for m, arg, to in new:
            target = match.get(to)
            if target is None:       # cosmetic forms share their base form's data here
                dexno = ei_row[to]['natDex']
                target = [k for k, (s, _, f) in index.items() if s == dexno and f == 0]
            sp, _, form = index[target[0]]
            same = [r for r in current if r[2] == sp and (r[3] == form or r[3] == 255 and form == 0)]
            if m == 'EVO_LEVEL_FEMALE' and any(x[0] == 34 and x[2] == sp for x in current):
                routes.append((34, 0, sp, next(x[3] for x in current if x[0] == 34), int(arg)))   # Espurr
                continue
            if m in LEVEL:
                r = (LEVEL[m], 0, sp, None, int(arg))
            elif m == 'EVO_ITEM' and find_item(arg):
                item = find_item(arg)
                if item not in USABLE:
                    stone = [x for x in same if x[0] == 8]
                    item = stone[0][1] if stone else CORD
                r = (8, item, sp, None, 0)
            elif m == 'EVO_MOVE' and find_move(arg):
                r = (21, find_move(arg), sp, None, 0)
            elif m in ('EVO_TRADE', 'EVO_TRADE_ITEM', 'EVO_TRADE_SPECIFIC_MON') and any(x[2] == sp for x in new) and \
                    any(x[0] == 'EVO_ITEM' and x[2] == to for x in new):
                continue             # an item route to the same Pokemon replaces the trade
            else:
                for r in same:
                    if r not in routes:
                        routes.append(r)
                if not same:
                    skipped['evolution rule with no Ultra Sun equivalent'][f'{label(i)}: {m} {arg}'] += 1
                continue
            keep = [x[3] for x in same]
            f = keep[0] if keep else (form if form else 255)
            # name a form outright whenever this species can branch into several
            if len({x[2] for x in new}) != len(new) or any(match.get(x[2]) and index[match[x[2]][0]][2] for x in new):
                f = form
            r = r[:3] + (f, r[4])
            if (r[0], r[1], sp, f) in seen:
                continue
            seen.add((r[0], r[1], sp, f))
            routes.append(r)
        if not routes:
            continue
        # anything the Ultra Sun mod can evolve into must stay reachable
        for r in current:
            if not any(r[2] == q[2] and (r[3] in (0, 255)) == (q[3] in (0, 255)) for q in routes):
                routes.append(r)
        if routes != current:
            if len(routes) > 8:
                raise ValueError((name, routes))
            log['evolutions'].append([label(i), '; '.join(map(describe, current)) or '-', '; '.join(map(describe, routes))])
            evolutions[i] = routes

# Everything else that still needs a trade, a held item or a special place gets the
# simple route Emerald Imperium offers, next to the original one.
SPECIAL = {5, 6, 7, 16, 19, 20, 25, 26, 27, 28, 39}
for name, rows in match.items():
    a = ei_row.get(name)
    if not a:
        continue
    for i in rows:
        before, routes = list(evolutions[i]), list(evolutions[i])
        for m, arg, to in (e[:3] for e in a['evolutions']):
            to = ei_species.get(int(to), to) if to.isdigit() else to
            if m not in ('EVO_ITEM', 'EVO_LEVEL', 'EVO_TRADE', 'EVO_TRADE_ITEM', 'EVO_TRADE_SPECIFIC_MON') or to not in match:
                continue
            sp, _, form = index[match[to][0]]
            same = [r for r in routes if r[2] == sp and (r[3] == form or r[3] == 255 and form == 0)]
            if not same or any(r[0] in (4, 8) for r in same) or not all(r[0] in SPECIAL for r in same):
                continue
            if m == 'EVO_LEVEL':
                r = (4, 0, sp, same[0][3], int(arg))
            else:
                item = find_item(ei_item.get(int(arg), arg)) if m == 'EVO_ITEM' and arg.isdigit() else None
                r = (8, item if item in USABLE else CORD, sp, same[0][3], 0)
            if any(q[:2] == r[:2] and q[2:4] != r[2:4] for q in routes):
                skipped['evolution rule with no Ultra Sun equivalent'][f'{label(i)} to {to}'] += 1
                continue
            if len(routes) == 8:
                routes[routes.index(same[0])] = r     # Eevee is full, so the stone replaces the rock
            else:
                routes.append(r)
        if routes != before:
            log['evolutions'].append([label(i), '; '.join(map(describe, before)), '; '.join(map(describe, routes))])
            evolutions[i] = routes

# ---- moves ----------------------------------------------------------------
CATEGORY = {0: 1, 1: 2, 2: 0}        # physical, special, status
# These work differently in Emerald Imperium, so copying the numbers alone would unbalance them here.
KEEP = {'MOVE_BEAT_UP', 'MOVE_ROAR_OF_TIME', 'MOVE_SNAP_TRAP', 'MOVE_JAW_LOCK', 'MOVE_BITTER_MALICE',
        'MOVE_BARB_BARRAGE', 'MOVE_FLASH', 'MOVE_SAND_ATTACK'}
for const, d in move_changes.items():
    n = find_move(const)
    if n is None:
        skipped['move not in the Ultra Sun mod'][const.replace('MOVE_', '')] += 1
        continue
    if const in KEEP:
        skipped['move that works differently in Emerald Imperium'][move_name[n]] += 1
        continue
    row, before = moves[n], dict(moves[n])
    if 'power' in d and isinstance(d['power'][1], int):
        row['power'] = d['power'][1]
    if 'accuracy' in d:
        row['accuracy'] = d['accuracy'][1] or 101
    if 'pp' in d:
        row['pp'] = d['pp'][1]
    if 'type' in d:
        row['type'] = type_id[EI_TYPE[d['type'][1]]]
    if 'category' in d:
        row['category'] = CATEGORY[d['category'][1]]
    if 'criticalHitStage' in d:
        row['crit_stage'] = d['criticalHitStage'][1] or 0
    if 'effect' in d:
        skipped['move that works differently in Emerald Imperium'][move_name[n] + ' (numbers copied)'] += 1
    # side effects that are plain numbers in the move table
    if const == 'MOVE_ROCK_SLIDE':
        row['flinch'] = 20
    elif const == 'MOVE_DRAGON_RUSH':
        row['flinch'] = 30
    elif const == 'MOVE_CHARGE_BEAM' and row['stat1'] == 3:
        row['chance1'] = 100
    elif const in ('MOVE_MUD_SLAP', 'MOVE_OCTAZOOKA', 'MOVE_MUD_BOMB', 'MOVE_LEAF_TORNADO', 'MOVE_NIGHT_DAZE') and row['stat1'] == 6:
        row.update(quality=0, stat1=0, stages1=0, chance1=0)          # no more accuracy drops
    elif const == 'MOVE_RAZOR_SHELL' and row['stat1'] == 2:
        row.update(quality=0, stat1=0, stages1=0, chance1=0)
    elif const == 'MOVE_MUDDY_WATER' and row['stat1'] == 6:
        row.update(stat1=3, stages1=-1, chance1=40)
    elif const == 'MOVE_ICE_HAMMER' and row['stat1'] == 5:
        row.update(quality=0, stat1=0, stages1=0, chance1=0)
    if row != before:
        seen = [f'{k.replace("_", " ")} {type_name[before[k]] if k == "type" else before[k]} to '
                f'{type_name[row[k]] if k == "type" else row[k]}' for k in row if row[k] != before[k]]
        log['moves'].append([move_name[n], '; '.join(seen)])

# ---- write everything -----------------------------------------------------
(dst/'0/1').mkdir(parents=True, exist_ok=True)
for path, data in (('0/1/7', usum.save_personal(personal)), ('0/1/1', usum.save_moves(moves)),
                   ('0/1/3', usum.save_levelup(levelup)), ('0/1/4', usum.save_evolutions(evolutions))):
    (dst/path).write_bytes(data)
rep.mkdir(parents=True, exist_ok=True)
stat_names = ['HP', 'Attack', 'Defense', 'Speed', 'Sp. Atk', 'Sp. Def']
heads = {'stats': ['Pokemon', *[f'{s} before' for s in stat_names], *[f'{s} now' for s in stat_names]],
         'types': ['Pokemon', 'before', 'now'],
         'abilities': ['Pokemon', 'ability 1 before', 'ability 2 before', 'hidden before', 'ability 1 now',
                       'ability 2 now', 'hidden now'],
         'learnsets': ['Pokemon', 'moves before', 'moves now'],
         'evolutions': ['Pokemon', 'before', 'now'], 'moves': ['Move', 'change']}
for k, head in heads.items():
    with open(rep/f'{k}.csv', 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(log[k])
json.dump({k: dict(v.most_common()) for k, v in skipped.items()}, open(rep/'not_carried_over.json', 'w'), indent=1,
          ensure_ascii=False)
print({k: len(v) for k, v in log.items()})
for k, v in skipped.items():
    print('--', k, sum(v.values()), v.most_common(40))
