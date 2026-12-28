"""Run the changed game routines on their own and check what they return.

usage: python3 test_code.py <expansion checkout> <output folder>
Needs: pip install unicorn
"""
import random
import struct
import sys
from pathlib import Path

from unicorn import Uc, UC_ARCH_ARM, UC_MODE_ARM, UC_HOOK_CODE
from unicorn.arm_const import *

sys.path.insert(0, str(Path(__file__).resolve().parent))
import usum

exp, out = Path(sys.argv[1]), Path(sys.argv[2])
CODE, STACK, STOP, BAG, IMPORTS = 0x100000, 0x8000000, 0x9000000, 0x600000, 0x9100000
random.seed(7)


def apply_ips(ips, code):
    code, i = bytearray(code), 5
    assert ips[:5] == b'PATCH'
    while ips[i:i + 3] != b'EOF':
        off, n = int.from_bytes(ips[i:i + 3], 'big'), int.from_bytes(ips[i + 3:i + 5], 'big')
        code[off:off + n] = ips[i + 5:i + 5 + n]
        i += 5 + n
    return bytes(code)


def machine(image, base):
    uc = Uc(UC_ARCH_ARM, UC_MODE_ARM)
    size = (len(image) + 0xFFFF) & ~0xFFF
    uc.mem_map(base, size)
    uc.mem_write(base, image)
    uc.mem_map(STACK - 0x10000, 0x20000)
    uc.mem_map(STOP, 0x1000)
    uc.mem_map(IMPORTS, 0x1000)
    return uc


def call(uc, addr, *args, stack=()):
    sp = STACK
    uc.reg_write(UC_ARM_REG_SP, sp)
    for k, v in enumerate(stack):
        uc.mem_write(sp + 4 * k, struct.pack('<I', v))
    for r, v in zip((UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_R2, UC_ARM_REG_R3), args):
        uc.reg_write(r, v)
    uc.reg_write(UC_ARM_REG_LR, STOP)
    uc.emu_start(addr, STOP, count=2000)
    assert uc.reg_read(UC_ARM_REG_PC) == STOP
    return uc.reg_read(UC_ARM_REG_R0)


# natures: +10% and -10% stat for each nature id, in the order Atk Def Spe SpA SpD
def nature_factor(nature, stat):           # stat: 1 Atk 2 Def 3 SpA 4 SpD 5 Spe
    order = {0: 1, 1: 2, 2: 5, 3: 3, 4: 4}
    up, down = order[nature // 5], order[nature % 5]
    return 1 if up == down or stat not in (up, down) else (1.1 if stat == up else 0.9)


for version in ('UltraSun_v1.0', 'UltraSun_v1.2', 'UltraMoon_v1.0', 'UltraMoon_v1.2'):
    code = (exp/version/'exefs/code.bin').read_bytes()
    new = apply_ips((out/version/'exefs/code.ips').read_bytes(), code)
    changed = [i for i in range(0, len(code), 4) if code[i:i + 4] != new[i:i + 4]]
    assert len(changed) == 12 and len(new) == len(code)
    before, after = machine(code, CODE), machine(new, CODE)
    starts = sorted({c for c in changed if c - 4 not in changed})
    hp_code = [s for s in starts if new[s:s + 4] == bytes.fromhex('8220a0e1')]
    stats = [s for s in starts if s not in hp_code]
    # which stat each formula handles, read from its "mov r2, #n"
    checked = 0
    for s in stats:
        which = code[s + 0x14]
        assert code[s + 0x14 + 3] == 0xE3 and 1 <= which <= 5
        for _ in range(400):
            level, base, iv, ev, nature = (random.randint(1, 100), random.randint(1, 255), random.randint(0, 31),
                                           random.randint(0, 252), random.randint(0, 24))
            got = call(after, CODE + s, level, base, iv, ev, stack=(nature,))
            same_as = call(before, CODE + s, level, base, 31, 0, stack=(nature,))
            f = nature_factor(nature, which)
            plain = (2 * base + 31) * level // 100 + 5
            want = plain * 110 // 100 if f > 1 else plain * 90 // 100 if f < 1 else plain
            assert got == same_as == want, (version, which, level, base, nature, got, same_as, want)
            checked += 1
    entry = CODE + hp_code[0] - 0x10          # ldr ip,[sp] / cmp r0,#292 / moveq / beq
    for _ in range(400):
        species, level, base = random.choice((1, 25, 143, 1000, 292)), random.randint(1, 100), random.randint(1, 255)
        iv, ev = random.randint(0, 31), random.randint(0, 252)
        got = call(after, entry, species, level, base, iv, stack=(ev,))
        want = 1 if species == 292 else (2 * base + 31) * level // 100 + level + 10
        assert got == want == call(before, entry, species, level, base, 31, stack=(0,))
        checked += 1
    print(version, 'stat formulas:', checked, 'random Pokemon, all as if 31 IVs and 0 EVs')

    # ---- item settings, read by the game's own routine -----------------
    items = usum.unpack((out/version/'romfs/a/0/1/9').read_bytes())
    old_items = usum.unpack((exp/version/'romfs/a/0/1/9').read_bytes())
    # cmp r1,#0x14 / ldrlo pc,[pc,r1,lsl #2], where case 1 is the price times ten
    head, price = struct.pack('<2I', 0xE3510014, 0x379FF101), struct.pack('<3I', 0xE1D000B0, 0xE0800100, 0xE1A00080)
    found, at = [], code.find(head)
    while at >= 0:
        case1 = struct.unpack_from('<I', code, at + 16)[0] - CODE
        if 0 < case1 < len(code) and code[case1:case1 + 12] == price:
            found.append(at)
        at = code.find(head, at + 4)
    at, = found

    def setting(row, n):
        after.mem_write(IMPORTS, row)
        return call(after, CODE + at, IMPORTS, n)
    KEPT, BATTLE_POCKET, BATTLE_USE = 18, 12, 14
    for i in (50, 44, 76, 77, 79, 645, 852, 889, 80, 107, 108, 849, 986):
        assert setting(items[i], KEPT) and not setting(old_items[i], KEPT), i
    for i in (17, 23, 24, 28, 55, 94, 149):   # ordinary Potions, Revives, X items and Berries still get used up
        assert not setting(items[i], KEPT), i
        assert items[i] == old_items[i]
    assert setting(old_items[852], BATTLE_POCKET) and not setting(items[852], BATTLE_POCKET)
    assert setting(old_items[852], BATTLE_USE) and not setting(items[852], BATTLE_USE)

    # ---- starter kit ----------------------------------------------------
    bag = bytearray((out/version/'romfs/Bag.cro').read_bytes())
    get_num, add, remove = IMPORTS + 0x100, IMPORTS + 0x200, 0xaa10
    struct.pack_into('<I', bag, 0x968 + 4, get_num)
    struct.pack_into('<I', bag, 0x8c8 + 4, add)
    kit = [50, 77, 852, 44, 645, 888, 889, 891]
    for owned in ({}, {50: 3, 889: 1}, {i: 1 for i in kit}):
        uc, bagful, calls = machine(bytes(bag), BAG), dict(owned), []
        uc.mem_write(IMPORTS + 0x800 + 0x3c, struct.pack('<I', 0xCAFE0000))

        def hook(uc, addr, size, _):
            if addr in (get_num, add):
                assert uc.reg_read(UC_ARM_REG_R0) == 0xCAFE0000 and uc.reg_read(UC_ARM_REG_SP) % 8 == 0
                item = uc.reg_read(UC_ARM_REG_R1)
                if addr == add:
                    bagful[item] = bagful.get(item, 0) + uc.reg_read(UC_ARM_REG_R2)
                    calls.append(item)
                    uc.reg_write(UC_ARM_REG_R0, 1)
                else:
                    uc.reg_write(UC_ARM_REG_R0, bagful.get(item, 0))
                for r in (UC_ARM_REG_R1, UC_ARM_REG_R2, UC_ARM_REG_R3, UC_ARM_REG_R12):
                    uc.reg_write(r, 0xDEADBEEF)          # a real call may trash these
                uc.reg_write(UC_ARM_REG_PC, uc.reg_read(UC_ARM_REG_LR))
        uc.hook_add(UC_HOOK_CODE, hook)
        saved = (UC_ARM_REG_R4, UC_ARM_REG_R6, UC_ARM_REG_R7, UC_ARM_REG_R8, UC_ARM_REG_R9, UC_ARM_REG_R10, UC_ARM_REG_R11)
        for k, r in enumerate(saved):
            uc.reg_write(r, IMPORTS + 0x800 if r == UC_ARM_REG_R4 else 0x1000 + k)
        uc.reg_write(UC_ARM_REG_R5, 77)
        uc.reg_write(UC_ARM_REG_SP, STACK)
        uc.emu_start(BAG + 0xd080, BAG + 0xd084, count=5000)
        assert uc.reg_read(UC_ARM_REG_PC) == BAG + 0xd084 and uc.reg_read(UC_ARM_REG_R5) == 0
        assert uc.reg_read(UC_ARM_REG_SP) == STACK
        assert [uc.reg_read(r) for r in saved] == [IMPORTS + 0x800] + [0x1000 + k for k in range(1, len(saved))]
        assert calls == [i for i in kit if i not in owned] and all(bagful[i] >= 1 for i in kit)
        assert all(bagful[i] == n for i, n in owned.items())
    # Ability Patch stays, Fresh-Start Mochi is still removed
    for item, removed in ((888, False), (890, True)):
        uc, seen = machine(bytes(bag), BAG), []
        uc.hook_add(UC_HOOK_CODE, lambda uc, a, s, _: a == BAG + remove and (seen.append(a), uc.emu_stop()))
        uc.reg_write(UC_ARM_REG_SP, STACK)
        uc.reg_write(UC_ARM_REG_R1, item)
        uc.emu_start(BAG + 0x17278, BAG + 0x1727c, count=50)
        assert bool(seen) == removed
    print(version, 'items and starter kit: ok')
print('all checks passed')
