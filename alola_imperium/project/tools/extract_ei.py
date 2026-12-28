"""Read Emerald Imperium's Pokemon data (already expanded by the C preprocessor)
and write it out as plain JSON keyed by species constant name.

usage: python3 -I extract_ei.py <emerald imperium source folder> <pokemon.i> <out.json>
"""
import json
import re
import sys
from pathlib import Path

root, expanded, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])


def defines(path, prefix):
    """name -> int for '#define PREFIX_X <number or expression of earlier names>'"""
    table = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        m = re.match(rf'#define\s+({prefix}\w+)\s+(.+?)\s*(?://.*)?$', line)
        if not m:
            continue
        expr = m.group(2)
        expr = re.sub(r'\b[A-Z]\w+\b', lambda w: str(table.get(w.group(0), 'None')), expr)
        if re.fullmatch(r'[\d\s()+\-*]+', expr):
            table[m.group(1)] = eval(expr, {'__builtins__': {}})
    return table


def fold(t):
    """evaluate an expression with no parentheses, including nested a ? b : c"""
    if '?' in t:
        cond, rest = t.split('?', 1)
        depth = 0
        for k, ch in enumerate(rest):
            if ch == '?':
                depth += 1
            elif ch == ':':
                if depth == 0:
                    break
                depth -= 1
        return fold(rest[:k]) if fold(cond) else fold(rest[k + 1:])
    t = t.replace('&&', ' and ').replace('||', ' or ').strip()
    return eval(t, {'__builtins__': {}}, {'TRUE': 1, 'FALSE': 0})


def c_expr(text):
    """Evaluate the small constant C expressions left by the preprocessor."""
    text = text.strip()
    if not re.fullmatch(r'[\w\s().,+\-*/%<>=!&|?:]+', text):
        raise ValueError(text[:80])
    while '(' in text:
        m = re.search(r'\(([^()]*)\)', text)
        text = f'{text[:m.start()]} {fold(m.group(1))} {text[m.end():]}'
    return int(fold(text))


def matching(text, i):
    """index just past the brace that closes text[i], skipping string literals"""
    depth, n = 0, len(text)
    while i < n:
        ch = text[i]
        if ch == '"':
            i += 1
            while text[i] != '"':
                i += 2 if text[i] == '\\' else 1
        elif ch == '{':
            depth += 1
        elif ch == '}':
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    raise ValueError('unbalanced braces')


text = expanded.read_text(encoding='utf-8', errors='replace')

species = defines(root/'include/constants/species.h', 'SPECIES_')
abilities = defines(root/'include/constants/abilities.h', 'ABILITY_')
moves = defines(root/'include/constants/moves.h', 'MOVE_')
items = defines(root/'include/constants/items.h', 'ITEM_')
dex_block = (root/'include/constants/pokedex.h').read_text(encoding='utf-8')
dex_names = re.findall(r'^\s+(NATIONAL_DEX_\w+)', dex_block, re.M)
dex = {}
for name in dex_names:
    dex.setdefault(name, len(dex))

by_id = {}
for name, value in species.items():
    by_id.setdefault(value, []).append(name)

# level-up learnsets
learnsets = {}
for m in re.finditer(r'static const struct LevelUpMove (\w+)\[\] = \{(.*?)\};', text, re.S):
    pairs = re.findall(r'\{\s*\.move = (\w+), \.level = (\d+)\s*\}', m.group(2))
    learnsets[m.group(1)] = [(int(a, 0), int(b)) for a, b in pairs if a.lower() not in ('0xffff', 'level_up_move_end')]

# evolution method enum order
evo_enum = {}
m = re.search(r'enum EvolutionMethods \{(.*?)\};', text, re.S)
if m:
    n = 0
    for part in m.group(1).split(','):
        part = part.strip()
        if not part:
            continue
        if '=' in part:
            part, value = [p.strip() for p in part.split('=')]
            n = int(value, 0)
        evo_enum[part] = n
        n += 1

start = text.index('const struct SpeciesInfo gSpeciesInfo[] =')
start = text.index('{', start)
end = matching(text, start)
body = text[start + 1:end - 1]

rows, pos = {}, 0
entry = re.compile(r'\[([^\]]+)\]\s*=\s*(?=\{)')
while True:
    m = entry.search(body, pos)
    if not m:
        break
    stop = matching(body, m.end())
    block = body[m.end():stop]
    pos = stop
    sid = c_expr(m.group(1))

    def grab(field, block=block):
        f = re.search(rf'\.{field}\s*=\s*', block)
        if not f:
            return None
        i = f.end()
        cast = re.compile(r'\(\s*(?:const\s+)?[A-Za-z][\w\s]*\[\]\s*\)\s*(?=\{)').match(block, i)
        if cast:
            i = cast.end()
        if block[i] == '{':
            return block[i:matching(block, i)]
        depth, j = 0, i
        while j < len(block):
            ch = block[j]
            if ch == '"':
                j += 1
                while block[j] != '"':
                    j += 2 if block[j] == '\\' else 1
            depth += (ch in '({') - (ch in ')}')
            if depth < 0 or (ch == ',' and depth == 0):
                break
            j += 1
        return block[i:j].strip()

    if grab('baseHP') is None:
        continue
    row = {'id': sid, 'names': by_id.get(sid, [])}
    for key in ('baseHP', 'baseAttack', 'baseDefense', 'baseSpeed', 'baseSpAttack', 'baseSpDefense', 'catchRate'):
        row[key] = c_expr(grab(key) or '0')
    for key in ('growthRate', 'friendship', 'expYield'):
        row[key] = c_expr(grab(key) or '0')
    row['natDex'] = dex.get(grab('natDexNum'), None) if not (grab('natDexNum') or '').isdigit() else int(grab('natDexNum'))
    row['types'] = [c_expr(x) for x in grab('types').strip('{} \n').split(',') if x.strip()]
    row['abilities'] = [c_expr(x) for x in (grab('abilities') or '{0}').strip('{} \n').split(',') if x.strip()]
    learn = grab('levelUpLearnset')
    row['learnset'] = learnsets.get(learn, None)
    evo = grab('evolutions')
    row['evolutions'] = []
    if evo:
        for quad in re.findall(r'\{([^{}]+)\}', evo):
            parts = [p.strip() for p in quad.split(',')]
            if len(parts) >= 3:
                row['evolutions'].append(parts)
    rows[str(sid)] = row

json.dump(dict(species=species, abilities=abilities, moves=moves, items=items, evo_enum=evo_enum, rows=rows),
          open(out, 'w'), indent=1)
print('species rows', len(rows), '| learnsets', len(learnsets), '| abilities', len(abilities),
      '| moves', len(moves), '| items', len(items), '| evo methods', len(evo_enum))
print('rows without dex number', sum(r['natDex'] is None for r in rows.values()),
      '| without learnset', sum(r['learnset'] is None for r in rows.values()))
