"""Prove the reader/writer reproduces the mod's own files byte for byte."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import usum
base = Path(sys.argv[1])
for path, load, save in (('0/1/7', usum.load_personal, usum.save_personal), ('0/1/1', usum.load_moves, usum.save_moves),
                         ('0/1/3', usum.load_levelup, usum.save_levelup), ('0/1/4', usum.load_evolutions, usum.save_evolutions)):
    raw = (base/path).read_bytes()
    rows = load(raw)
    print('a/' + path, len(rows), 'rows', 'identical after rewrite' if save(rows) == raw else 'DIFFERENT')
lv = usum.load_levelup((base/'0/1/3').read_bytes())
print('longest learnset', max(map(len, lv)), '| most evolution routes', max(map(len, usum.load_evolutions((base/'0/1/4').read_bytes()))))
