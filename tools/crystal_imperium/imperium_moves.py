#!/usr/bin/env python3
"""Crystal Imperium: Emerald Imperium's move data (DECISIONS.md D74), from the official Emerald Imperium dex
(D45), the same saved copy of its page script that imperium_species.py reads.

Imperium follows Radical Red's move changes (its changelog fixes the ones it "missed from RR") and has a few of
its own. Its dex gives each move's type, power, accuracy, PP, category and flags; where they differ from Heart &
Soul's, this script writes them as designated overrides at the end of gMovesInfo:

  src/data/moves_info_imperium.h   included by src/data/moves_info.h when B_IMPERIUM_MOVE_DATA is on

and after them the effects that change with those numbers, which the dex doesn't hold: Radical Red's changelog
gives them and Imperium's dex shows their numbers and, for most, its description of them (EFFECTS below).

  python3 tools/crystal_imperium/imperium_moves.py --ei-dex PATH           # rewrite the file
  python3 tools/crystal_imperium/imperium_moves.py --ei-dex PATH --check   # exit 1 if out of date
  python3 tools/crystal_imperium/imperium_moves.py --ei-dex PATH --report  # what was left out, and why

Some differences only come from how each game writes a value, and are left alone: a move that can't miss has
accuracy 0 here and 999 in the dex, and a status move that doesn't check accuracy 0 here and 100 there; a move
whose power is worked out in battle (Return, Beat Up, Pika Papow...) has power 1 here and a number there.
The dex's descriptions are not copied (D2): the moves whose effect changes get descriptions written here.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ei_dex  # noqa: E402
import species_db  # noqa: E402
from imperium_species import constify  # noqa: E402

ROOT = species_db.ROOT
OUT = "src/data/moves_info_imperium.h"
CATEGORIES = {0: "DAMAGE_CATEGORY_PHYSICAL", 1: "DAMAGE_CATEGORY_SPECIAL", 2: "DAMAGE_CATEGORY_STATUS"}
# The dex's move flags ("properties") this engine has; its "kicking" (for Imperium's Striker) has no counterpart
FLAGS = {"contact": "makesContact", "punching": "punchingMove", "biting": "bitingMove", "slicing": "slicingMove",
         "sound": "soundMove", "pulse": "pulseMove", "wind": "windMove", "ballistic": "ballisticMove",
         "powder": "powderMove", "healing": "healingMove", "dance": "danceMove"}
# Dex names that don't spell this game's constant
ALIASES = {"G-Max Canonade": "MOVE_G_MAX_CANNONADE", "10,000,000 Volt Thunderbolt": "MOVE_10000000_VOLT_THUNDERBOLT"}
NEVER_MISSES = 999  # the dex's accuracy for a move that can't miss

RR_CHANGELOG = "PokéPorto, Radical Red changelog (https://www.pokeporto.com/pokemon-radical-red-changelog/)"
RR_CHANGES = "PokéPorto, Radical Red: all changes (https://www.pokeporto.com/pokemon-radical-red-all-pokemon-changes/)"
EI_CHANGELOG = "Imperium's changelog, 1.3 (https://pokemonemeraldimperium.com/changelog/)"

# The effects that change with the dex's numbers: (move, source, its fields). Each source's numbers are the dex's.
EFFECTS = [
    ("MOVE_FLASH", RR_CHANGELOG + ': a special Electric attack, 60 power, 100%, with a 50% chance to lower Attack; the dex:'
     ' Electric, special, 60, an Attack drop in its description', [
        ("effect", "EFFECT_HIT"),
        ("additionalEffects", "EFFECTS_ARR({ .moveEffect = MOVE_EFFECT_ATK_MINUS_1, .chance = 50 })"),
        ("numAdditionalEffects", "1"),
        ("magicCoatAffected", "FALSE"),
        ("zMove.powerOverride", "0"),
        ("description", 'COMPOUND_STRING("Looses a powerful blast of\\nlight. May lower Attack.")'),
    ]),
    ("MOVE_ROAR_OF_TIME", RR_CHANGES + ': a special Dragon Tail of 80 power and 100% accuracy, moving last and forcing the'
     ' target out when it hits; the dex: 80, 100%, 10 PP, Dragon Tail\'s description', [
        ("effect", "EFFECT_HIT_SWITCH_TARGET"),
        ("priority", "-6"),
        ("additionalEffects", "NULL"),
        ("numAdditionalEffects", "0"),
        ("copycatBanned", "TRUE"),
        ("assistBanned", "TRUE"),
        ("description", "sCircleThrowDescription"),
    ]),
    ("MOVE_JAW_LOCK", RR_CHANGELOG + ': it no longer traps its user, its power goes from 80 to 90 and its type from Dark'
     ' to Fighting; the dex: Fighting, 90, a description of the target kept from escaping', [
        ("additionalEffects", "EFFECTS_ARR({ .moveEffect = MOVE_EFFECT_PREVENT_ESCAPE })"),
        ("numAdditionalEffects", "1"),
        ("description", 'COMPOUND_STRING("Bites down to keep the\\nfoe from escaping.")'),
    ]),
    ("MOVE_ICE_HAMMER", RR_CHANGELOG + ': accuracy from 90 to 100% and no Speed drop for its user; the dex: 100%, a'
     ' description without the Speed drop', [
        ("additionalEffects", "NULL"),
        ("numAdditionalEffects", "0"),
        ("description", 'COMPOUND_STRING("Swings an icy fist down\\nhard on the foe.")'),
    ]),
    ("MOVE_ZIPPY_ZAP", RR_CHANGELOG + ': 50 power, 100%, 5 PP, +1 priority and always a critical hit; the dex: 50, 100%,'
     ' 5 PP, a description of a first strike that is a critical hit', [
        ("priority", "1"),
        ("additionalEffects", "NULL"),
        ("numAdditionalEffects", "0"),
    ]),
    ("MOVE_CHLOROBLAST", RR_CHANGELOG + ': a special Grass attack, 120 power, 100%, whose user takes a third of the'
     ' damage, like a special Wood Hammer; the dex: 120, 100%, 15 PP', [
        ("effect", "EFFECT_RECOIL"),
        ("argument", "{ .recoilPercentage = 33 }"),
    ]),
    ("MOVE_BITTER_MALICE", RR_CHANGELOG + ': a special Ghost attack, 60 power, 100%, with a 30% chance to freeze (frostbite'
     ' in Imperium) and double damage against a target with a status; the dex: 60, a description likening it to'
     ' Hex, with frostbite', [
        ("effect", "EFFECT_DOUBLE_POWER_ON_ARG_STATUS"),
        ("argument", "{ .status = STATUS1_ANY }"),
        ("additionalEffects", "EFFECTS_ARR({ .moveEffect = MOVE_EFFECT_FREEZE_OR_FROSTBITE, .chance = 30 })"),
        ("numAdditionalEffects", "1"),
        ("description", 'COMPOUND_STRING("Doubles if the foe has a\\nstatus. May cause frostbite.")'),
    ]),
    ("MOVE_BARB_BARRAGE", EI_CHANGELOG + ': double damage against a target with any status condition, as Hex does; '
     + RR_CHANGELOG + ': a 30% chance to poison; the dex: 15 PP', [
        ("argument", "{ .status = STATUS1_ANY }"),
        ("additionalEffects", "EFFECTS_ARR({ .moveEffect = MOVE_EFFECT_POISON, .chance = 30 })"),
        ("numAdditionalEffects", "1"),
        ("description", 'COMPOUND_STRING("May poison. Doubles if the\\nfoe has a status problem.")'),
    ]),
    ("MOVE_ROCK_SLIDE", RR_CHANGELOG + ': accuracy from 90 to 100%, flinch chance from 30 to 20%; the dex: 100%', [
        ("additionalEffects", "EFFECTS_ARR({ .moveEffect = MOVE_EFFECT_FLINCH, .chance = 20 })"),
        ("numAdditionalEffects", "1"),
    ]),
    ("MOVE_SPRINGTIDE_STORM", RR_CHANGELOG + ': it can\'t miss in rain, and its accuracy goes from 80 to 90%; the dex:'
     ' 90%', [
        ("alwaysHitsInRain", "TRUE"),
    ]),
]


def type_name(t):
    return t[len("TYPE_"):].capitalize()


def describe(field, value):
    """A field's value for the comment that says what it was."""
    if field == "type":
        return type_name(value)
    if field == "power":
        return f"{value} power"
    if field == "accuracy":
        return "never misses" if value == 0 else f"{value}%"
    if field == "pp":
        return f"{value} PP"
    if field == "category":
        return value[len("DAMAGE_CATEGORY_"):].lower()
    return field if value else f"not {field}"


def dex_moves(ei):
    """{MOVE_X: the dex's entry}."""
    consts = {}
    for mid, m in sorted(ei["moves"].items(), key=lambda kv: int(kv[0])):
        consts.setdefault(ALIASES.get(m["name"], constify(m["name"], "MOVE_")), m)
    return consts


def changes(ei, base):
    """[(MOVE_X, [(field, value, was)])] in gMovesInfo's order, and what was left alone: [(move, field, ours, dex's)]."""
    types = {int(k): "TYPE_" + v["typeName"].upper() for k, v in ei["types"].items()}
    dex = dex_moves(ei)
    out, alone = [], []
    for const, ours in base.items():
        m = dex.get(const)
        if not m:
            continue
        theirs = {"type": types[int(m["type"])], "category": CATEGORIES[m["cat"]], "power": m["power"],
                  "accuracy": m["acc"], "pp": m["pp"]}
        row = []
        for field in ("type", "category", "power", "accuracy", "pp"):
            v, was = theirs[field], ours[field]
            if v == was:
                continue
            if field == "accuracy" and (v == NEVER_MISSES and was == 0
                                        or was == 0 and ours["category"] == "DAMAGE_CATEGORY_STATUS"):
                alone.append((const, field, was, v))
                continue
            if field == "power" and was == 1:
                alone.append((const, field, was, v))
                continue
            row.append((field, v, was))
        dex_flags = {FLAGS[p] for p in m["properties"] if p in FLAGS}
        our_flags = {f for f in ours["flags"] if f in FLAGS.values()}
        for flag in sorted(dex_flags - our_flags):
            row.append((flag, True, False))
        for flag in sorted(our_flags - dex_flags):
            row.append((flag, False, True))
        if row:
            out.append((const, row))
    return out, alone


def c_value(field, value):
    if field in FLAGS.values():
        return "TRUE" if value else "FALSE"
    return str(value)


def render(rows, base):
    out = ["// Generated by tools/crystal_imperium/imperium_moves.py: Emerald Imperium's move data (its dex,",
           "// DECISIONS.md D74) where it differs from Heart & Soul's: Radical Red's changes, which Imperium follows,",
           "// and Imperium's own. Included at the end of gMovesInfo (src/data/moves_info.h) when",
           "// B_IMPERIUM_MOVE_DATA is on: each line replaces some fields of one move. Edit the script, not this file.",
           ""]
    for const, row in rows:
        sets = " ".join(f"[{const}].{field} = {c_value(field, value)}," for field, value, _ in row)
        was = ", ".join(describe(field, was) for field, _, was in row)
        out.append(f"    {sets} // was {was}")
    out += ["", "// The effects that change with these numbers; the dex holds only the numbers."]
    for const, source, fields in EFFECTS:
        if const not in base:
            sys.exit(f"{const} isn't in gMovesInfo")
        out.append(f"    // {source}")
        out.append("    " + " ".join(f"[{const}].{field} = {value}," for field, value in fields))
    return "\n".join(out) + "\n"


def base_moves():
    """Heart & Soul's moves: each gMovesInfo entry without the overrides after them."""
    return species_db.moves_table(species_db.preprocess("src/move.c", ["-DB_IMPERIUM_MOVE_DATA=0"]), overrides=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ei-dex", required=True, help="a saved copy of the Emerald Imperium dex's script (" + ei_dex.EI_DEX_URL + ")")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--report", action="store_true")
    args = ap.parse_args()
    ei, digest = ei_dex.load_ei(args.ei_dex)
    if digest != ei_dex.EI_DEX_SHA256:
        print(f"note: {args.ei_dex} has SHA-256 {digest}, not the {ei_dex.EI_DEX_SHA256} this file came from")
    base = base_moves()
    rows, alone = changes(ei, base)
    text = render(rows, base)
    if args.report:
        dex = dex_moves(ei)
        print(f"{len(rows)} moves change, {sum(len(r) for _, r in rows)} fields; {len(EFFECTS)} effects")
        print("the dex's moves this game doesn't have:", sorted(set(dex) - set(base)) or "none")
        print("left alone (written differently, not different):")
        for const, field, ours, theirs in alone:
            print(f"  {const}.{field}: {ours} here, {theirs} in the dex")
        return 0
    path = os.path.join(ROOT, OUT)
    if args.check:
        with open(path, encoding="utf-8") as f:
            if f.read() != text:
                print(f"{OUT} is out of date: run tools/crystal_imperium/imperium_moves.py --ei-dex PATH")
                return 1
        print(f"{OUT}: up to date ({len(rows)} moves, {len(EFFECTS)} effects)")
        return 0
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUT}: {len(rows)} moves, {sum(len(r) for _, r in rows)} fields, {len(EFFECTS)} effects")
    return 0


if __name__ == "__main__":
    sys.exit(main())
