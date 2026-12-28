# Alola Imperium

A 3DS hack that puts Emerald Imperium's features on Pokémon Ultra Sun / Ultra Moon.
It is an overlay on Aqua's Gen VII Expansion mod (Gens 1–9), not a standalone game.
The owner is not a ROM developer and wants technical decisions made for them. They play
on a laptop in Azahar. They want 3DS, not GBA, and accept Alola instead of Hoenn.

Never download or ask for a pre-patched game. The owner supplies their own game files.

## Build

```sh
git clone https://github.com/Aqua-0/PokemonUSUMExpansion
git clone https://github.com/Aqua-0/Gen-Vii-Expansion-Source
sudo apt install binutils-arm-none-eabi && pip install unicorn capstone
bash build.sh PokemonUSUMExpansion Gen-Vii-Expansion-Source     # writes out/, runs the code checks
```

- `work/ei.json`, `work/base.json`, `work/move_changes.json`: Emerald Imperium 1.3.1 (`release`
  branch) and its base engine (pokeemerald-expansion 1.10.0), extracted from `cpp` output by
  `tools/extract_ei.py` and `tools/extract_moves.py`. Only differences between the two are carried over,
  except level-up moves, which are taken for every species.
- `tools/convert.py`: stats, types, abilities, learnsets, evolutions, moves.
- `tools/items.py`: items that never run out, the Big Malasada "PokéVial", English descriptions.
- `tools/patch_code.py` and `src/starter_kit.S`: Minimal Grinding Mode and the starter kit.
- `tools/test_code.py`: runs the patched routines in Unicorn. `tools/test_data.py`: checks tables.

## Facts worth keeping

- Offsets are into `code.bin` (load address 0x100000). For 1.2 / 1.0 the five stat formulas are at
  223f54, 223f84, 223fb4, 2240bc, 2240ec / 223830, 223860, 223890, 223998, 2239c8, and HP is at
  224094 / 223970. `patch_code.py` finds them by pattern. No published CRO has its own copy.
- Item byte 0x0E, high half, is "not used up" (item parameter 18). The Bag checks it before removing
  an item. Low half is something else, so keep it.
- `Bag.cro` imports keep their C++ names, which makes it a good map of the game's functions.
  Free space there: 0x16474–0x17000. The Expansion uses 0x15e00–0x162cc and 0x17000–0x17740.
- Azahar loads `exefs/code.bin` from the mods folder and then applies `exefs/code.ips` on top.
- Expansion release 2.0 and its later `main` (b22c66d) differ only in `code.bin` and `Battle.cro`; this
  build's files come out identical from either. Recheck when the Expansion updates.
- No relocation or import in `Bag.cro` lands on the changed code, and the starter kit is inside its code segment.
- `install.ps1` (run by `Install.bat`) merges the Expansion, its model file and this mod for Azahar. Its
  tests ran in PowerShell 7 on Linux, not yet in Windows PowerShell 5.
- Forms are numbered differently in the two games. `tools/match_forms.py` pairs them on plain stats.

## Next, in this order

1. **Play test** on the owner's own game: boot, open the Bag, check the kit, check a stat, evolve
   something with the Linking Cord. Nothing has been run in a full game yet.
2. **Wild Pokémon** and **trainer teams**. The Expansion does not include those archives, so they have
   to come from the owner's game. pk3DS lists them as a/0/8/2 or a/0/8/3 (encounters) and
   a/1/0/5–a/1/0/7 (trainer classes, trainers, teams); confirm before relying on that.
   Follow Emerald Imperium's style: full competitive teams for bosses, items on most Pokémon.
   Another tool reports that 45 species can freeze a battle when an opponent sends them out
   (https://github.com/Marpuchy/pokemanager/releases). Keep those off trainer teams until checked.
3. **Shops**, probably in `Shop.cro`.
4. **Level caps.** Emerald Imperium's run 15, 20, 25, 30, 32, 34, 44, 47, 56, 59, 64, 68, 71, 74, 76,
   80, 82, 84, 85 across its story, and Rare Candies respect them. They need mapping to Alola's trials.
5. Sleep Clause, smarter opponents, and the 10 custom Abilities (see `out/changes/not_carried_over.json`).
   The Expansion's source shows how battle code is added.

## License

The Expansion is CC BY-NC-SA 4.0. Anything shared must credit its team, stay noncommercial and use the
same license. Keep the credits in README.txt.
