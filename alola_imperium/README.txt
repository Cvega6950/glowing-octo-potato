ALOLA IMPERIUM  (early build, version 0.1.1)
Emerald Imperium's features on Pokemon Ultra Sun and Ultra Moon.
The name is a placeholder. Change it if you like.


READ THIS FIRST
This is a mod, not a full game. It needs your own copy of Ultra Sun or
Ultra Moon to run, and that game is not included.
The changed code and data were checked piece by piece, but the hack has
not been played in a running game yet. Expect to find bugs.


WHAT WORKS IN THIS BUILD
- Pokemon from Gens 1-9, from the Gen VII Expansion mod this sits on.
- Emerald Imperium's balance: stats, types, abilities, level-up moves,
  move changes and easier evolutions. Lists are in the "changes" folder.
- Minimal Grinding Mode, always on: every Pokemon, yours and the
  opponents', battles as if it had perfect IVs and no EVs.
- A starter kit, handed over the first time you open the Bag.
  Nothing in it ever runs out:
     Rare Candy        level up whenever you want
     Max Repel         lasts about five times as long
     Big Malasada      the PokeVial: fully heals one Pokemon (not in battle)
     Sacred Ash        revives your whole team (not in battle)
     Nature Mint       change natures
     Ability Capsule   swap between regular Abilities
     Ability Patch     get the Hidden Ability
     Linking Cord      evolve trade Pokemon without trading
- Evolution stones never run out either.


NOT IN YET
- Harder trainer teams and Gens 8-9 Pokemon in the wild. Both need files
  out of the game itself. Until then the story plays with the original
  trainers and wild Pokemon.
- Level caps, smarter opponents and Sleep Clause.
- Emerald Imperium's 10 custom Abilities and its custom Mega Evolutions.
  Pokemon that had one of those Abilities keep their usual one.


INSTALLING IN AZAHAR ON WINDOWS
You need your own copy of Ultra Sun or Ultra Moon, already running in Azahar.
1. Download the Gen VII Expansion for your game and version:
   https://github.com/Aqua-0/PokemonUSUMExpansion/releases
   Pick 1.2 if you have the game's 1.2 update installed, otherwise 1.0.
   Release 2.0 fits this build. Don't unzip it.
2. Get the Expansion's separate Pokemon model file. Its release page or
   https://gamebanana.com/wips/102511 should say where. If it comes in an
   archive, extract it. You want the file named just "4".
3. Put both downloads in this folder, next to Install.bat.
4. Close Azahar and double-click Install.bat. It checks the files, keeps any
   mod folder you already had as a backup, and copies everything into place.
5. Start a new game. If you use an old save, back it up first.

BY HAND (Mac, Linux, or if the installer fails)
1. In Azahar, right-click the game and open its mods location. The folder is
   load/mods/00040000001B5000 for Ultra Sun, 00040000001B5100 for Ultra Moon.
2. Copy in the Expansion's "exefs" and "romfs" folders.
3. Put the model file at romfs/a/0/9/4.
4. From this download, open "install", then your game and version. Copy its
   "exefs" and "romfs" on top. Say yes to replacing files.

ON A REAL 3DS WITH LUMA3DS (not tested)
Follow the Expansion's Installation.md, then copy this mod's "romfs" on top
and put "code.ips" beside "code.bin" in luma/titles/<the folder above>.

FIRST THINGS TO TRY
Open the Bag and look for the starter kit. Use a Rare Candy. Fight a battle.
Save, close and load again. If the game crashes on startup, the version you
picked probably doesn't match your game. To undo, delete the new mod folder
and rename the backup to the original name.


CREDITS
- Emerald Imperium by iriv24 and contributors: all balance changes.
  https://github.com/iriv24/pokeemerald-expansion
- Gen VII Expansion by Aqua and the Expansion team (project lead Aqua,
  project management ScratchyMcdudster, move animations Matt, cries
  Mattyoukhana, models help Emandro, research ABZB, Omikaye and ZioruaS2,
  editing tools Kaphotics, SciresM and the pk3DS team).
  https://github.com/Aqua-0/PokemonUSUMExpansion
  Licensed under CC BY-NC-SA 4.0:
  https://creativecommons.org/licenses/by-nc-sa/4.0/
- pokeemerald-expansion by ROM Hacking Hideout.

This hack changes the Expansion's stats, types, abilities, learnsets,
evolutions, moves, items, English item descriptions, Bag and stat code.
It is shared under the same license: noncommercial, with credit, and any
version you share must use the same license.
Pokemon belongs to Nintendo, Creatures and Game Freak. This is a free fan
project with no connection to them.
