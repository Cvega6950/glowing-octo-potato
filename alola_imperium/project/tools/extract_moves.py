"""List the move values Emerald Imperium changed compared with its base engine.

usage: python3 -I extract_moves.py <ei.i> <base.i> <ei.json> <base.json> <out.json>
"""
import json
import re
import sys
from pathlib import Path

ei_i, base_i, ei_j, base_j, out = map(Path, sys.argv[1:6])


def matching(text, i):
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
    raise ValueError('unbalanced')


def top_fields(block):
    """split '.a = x, .b = {..}, ...' into a dict, respecting nesting and strings"""
    fields, i, n = {}, 1, len(block) - 1
    while i < n:
        m = re.compile(r'\s*\.(\w+)\s*=\s*').match(block, i)
        if not m:
            i += 1
            continue
        j, depth = m.end(), 0
        while j < n:
            ch = block[j]
            if ch == '"':
                j += 1
                while block[j] != '"':
                    j += 2 if block[j] == '\\' else 1
            elif ch in '({[':
                depth += 1
            elif ch in ')}]':
                depth -= 1
            elif ch == ',' and depth == 0:
                break
            j += 1
        fields[m.group(1)] = re.sub(r'\s+', ' ', block[m.end():j].strip())
        i = j + 1
    return fields


def load(path):
    text = path.read_text(encoding='utf-8', errors='replace')
    m = re.search(r'const struct MoveInfo gMovesInfo\[[^\n]*\] =\s*\{', text)
    start = m.end() - 1
    body = text[start + 1:matching(text, start) - 1]
    rows, pos = {}, 0
    entry = re.compile(r'\[([^\]\n]+)\]\s*=\s*(?=\{)')
    while True:
        m = entry.search(body, pos)
        if not m:
            return rows
        stop = matching(body, m.end())
        key = m.group(1).strip()
        if re.fullmatch(r'[\d\s()+]+', key):
            rows[eval(key, {'__builtins__': {}})] = top_fields(body[m.end():stop])
        pos = stop


def value(expr):
    """constant-fold the integer expressions used in the table"""
    if expr is None:
        return None
    t = expr
    if not re.fullmatch(r'[\d\s()+\-*/%<>=!&|?:]+', t):
        return expr
    while '?' in t:
        m = re.search(r'\(([^()]*)\)', t)
        inner = m.group(1) if m else t
        if '?' in inner:
            cond, rest = inner.split('?', 1)
            # nested "a ? b : c ? d : e" is right associative
            depth, k = 0, 0
            for k, ch in enumerate(rest):
                if ch == '?':
                    depth += 1
                if ch == ':':
                    if depth == 0:
                        break
                    depth -= 1
            a, b = rest[:k], rest[k + 1:]
            pick = a if eval(cond.replace('&&', ' and ').replace('||', ' or ') or '0') else b
            new = pick.strip()
        else:
            new = str(int(eval(inner.replace('&&', ' and ').replace('||', ' or ').strip() or '0')))
        t = t[:m.start()] + ' ' + new + ' ' + t[m.end():] if m else new
    return int(eval(t.replace('&&', ' and ').replace('||', ' or ').strip()))


a, b = load(ei_i), load(base_i)
ei_names = {}
for k, v in json.load(open(ei_j))['moves'].items():
    ei_names.setdefault(v, k)
base_ids = json.load(open(base_j))['moves']
watch = ('power', 'accuracy', 'pp', 'type', 'category', 'priority', 'criticalHitStage', 'effect',
         'additionalEffects', 'target', 'strikeCount', 'argument', 'punchingMove', 'bitingMove', 'slicingMove',
         'soundMove', 'windMove', 'pulseMove', 'danceMove', 'makesContact', 'ignoresSubstitute')
changes, new = {}, {}
for mid, row in sorted(a.items()):
    name = ei_names.get(mid)
    if name is None:
        continue
    other = b.get(base_ids.get(name))
    if other is None:
        new[name] = row
        continue
    diff = {}
    for f in watch:
        x, y = value(other.get(f)), value(row.get(f))
        if (x or 0) != (y or 0):
            diff[f] = [x, y]
    if diff:
        changes[name] = diff
json.dump(dict(changes=changes, new=new), open(out, 'w'), indent=1)
print('moves read', len(a), len(b), '| changed', len(changes), '| only in Emerald Imperium', len(new))
from collections import Counter
print(Counter(f for d in changes.values() for f in d))
for n, d in changes.items():
    print(n, {k: (v if k not in ('additionalEffects',) else [str(x)[:90] for x in v]) for k, v in d.items()})
print('NEW', {n: {k: r.get(k) for k in ('power', 'type', 'accuracy', 'pp', 'category', 'effect')} for n, r in new.items()})
