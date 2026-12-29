# Crystal Imperium: architecture decisions

Short records of decisions that shape the project. Newest last.

## D1. Foundation: Pokémon Heart & Soul 2.0.6

- **Base:** `PokemonHnS-Development/pokehns-expansion`, tag `2.0.6`, commit
  `167aa6d537b109bb229c231ddce4616974c4da71` (2026-09-16). The full upstream history is
  preserved; the remote is configured as `upstream`.
- **Why:** HnS already has the whole Johto story, the Kanto postgame, Red, day/night, HGSS music
  and a modern pokeemerald-expansion battle engine. Re-creating that on another base would cost
  far more than adding Imperium-style gameplay on top of it.
- **Build target:** `make hns` → `pokehns.gba`, copied to `CrystalImperium.gba` by
  `tools/crystal_imperium/build.sh` and CI.
- **No engine migration:** we do not merge newer RHH or Emerald Imperium engine code into HnS.
  Gameplay changes are made as HnS data and small, isolated engine hooks.

## D2. Emerald Imperium is a design reference, not a code source

- `iriv24/pokeemerald-expansion` (`release` branch, commit `2576d0f3`, 2025-09-01) has no
  license file. Its original assets (24 custom Megas, sprites, rebalanced species data) carry
  no grant to reuse them.
- Imperium is also built on an older expansion version, so its files do not drop into HnS.
- **Decision:** we re-implement Imperium *behaviours* (Minimal Grinding Mode, sleep clause,
  competitive trainers, cheap team-building items) as original code and data. We copy no
  Imperium source or assets unless the authors grant permission, which is tracked as a blocker
  in [FEATURE_MATRIX.md](FEATURE_MATRIX.md).
- Lists of facts about the game are design data, not code or assets: its TM list (D22), and
  since 0.11.0, at the user's request, which abilities and moves each species has (D35), taken
  from the public Radical Red dex that Imperium's own documentation follows; since 0.13.0 also
  which TM and tutor moves they learn, and Radical Red's six moves of its own, written anew from
  the dex's numbers and the effects its change lists give (D39). Since 0.15.1, also at the
  user's request, the base stats, from Imperium's official dex like the rest (D50). Sprites and
  Imperium's own Megas, moves and abilities stay out, except the trainer battle sprites iriv24
  released himself for use with credit on Team Aqua's Asset Repo (0.14.0, D41). Since 0.16.0, at
  the user's request, Imperium's 24 Megas are in too (D58): their numbers from its official dex,
  the sprites of the eight it had drawn from iriv24's release on the same repository with credit
  to their artists, the other 16 drawn with the engine's Gigantamax sprites.

## D3. Minimal Grinding Mode is symmetric

- When on, `CalculateMonStats` treats **every** Pokémon (player, trainer and wild) as having
  31 IVs and 0 EVs. Stored IVs/EVs are untouched, so Hidden Power types still vary and turning
  the mode off restores normal stats.
- This matches Emerald Imperium's mode, which ignores EVs in its stat formula, and means boss
  stats don't depend on the player grinding.
- Turning it on in the menu also selects HnS's existing options for max player IVs, no EV gain,
  NORMAL level caps and ×1.5 EXP. Each one stays individually adjustable.
- **Save compatibility:** the flag uses spare bits of an existing `ChallengeSettings` byte
  (`SaveBlock3` layout and size unchanged). Older HnS saves load fine and read the mode as OFF.
  These saves can enable it from the in-game settings PC.

## D4. Sleep Clause is always on

`B_SLEEP_CLAUSE TRUE`. Bosses use Hypnosis/Sleep Powder; without the clause a single sleep move
can decide a fight. This applies to both sides, like Emerald Imperium.

## D5. Boss AI baseline

- Gym Leaders and mini-bosses: `Smart Trainer / Ace Pokemon / HP Aware`. Smart Trainer is
  omniscient, switches smartly and avoids PP stalling.
- Red and Heart & Soul's postgame rematch teams also get `Prediction` (D20 explains why the
  rest don't; D27).
- Ordinary trainers keep HnS's cheaper AI. AI time per turn matters on hardware and on phones.
- Since 0.18.0 (D60) every trainer on NORMAL and HARD plays with Emerald Imperium's boss AI on top of
  these party-data flags, without `Ace Pokemon`, `HP Aware` and Smart Trainer's random switch-ins,
  PP-stall rule and Smart Tera; `Prediction` stays (D27). EASY uses the party-data flags as they
  are.

## D6. Level caps stay tied to Gym aces

HnS's NORMAL cap table (`src/caps.c`) equaled the next Gym Leader's highest level. Reworked
leaders keep their ace at that cap, so the player can always match the ace's level.
`tools/crystal_imperium/validate.py` enforces this. Since 0.7.0 every boss Pokémon is at the
cap, and since 0.7.1 at the player's own cap table, HARD caps included (D21); nothing else the
player meets is above the cap (D28). Since 0.8.0 the tables themselves are Emerald
Imperium-style (D29).

## D7. ROM budget

- The baseline ROM uses 94.5% of the 32 MB GBA address space, and EWRAM is at 94.6%.
- All Gen 1–9 species are already compiled in, but HnS disables Mega Evolution. Every new asset
  (Mega sprites, new maps) competes for about 1.7 MB.
- Measurements are recorded in [FEATURE_MATRIX.md](FEATURE_MATRIX.md) before enabling anything large.

## D8. Distribution

- This repository is public, so the built ROM (which contains Nintendo's copyrighted assets) is
  **not** published from it.
- CI uploads `CrystalImperium.gba` as a run artifact only when the repository is private.
- Public releases should be patches plus build-from-source instructions, never ROM files.
- Building from source needs no Nintendo ROM; the decomp tool chain produces the ROM itself.

## D9. Mega Evolution: classic set, progression-gated

- Measured ROM use: no Megas 94.5%; classic set (47 stone Megas plus Rayquaza) **98.75%**; adding
  the 48 Z-A Megas 99.19%. We enable the classic set and keep `P_GEN_9_MEGA_EVOLUTIONS`
  off, which leaves about 410 KB for later data work.
- **Fixed in 0.12.0:** the shop also sold Staraptite. Mega Staraptor is a Z-A Mega: its species
  data is behind `P_GEN_9_MEGA_EVOLUTIONS`, but pokeemerald-expansion put its form change behind
  `P_MEGA_EVOLUTIONS`, so a Staraptor holding Staraptite could Mega Evolve into a species that
  isn't in the ROM. The form change now has the species data's guard, and Staraptite is out of
  the shop: 47 stones.
- The player gets the **Mega Ring** from a Mega Specialist on Goldenrod Dept. Store 5F after
  the 3rd badge (`FLAG_RECEIVED_MEGA_RING`, formerly the unused flag 0x307). Older saves have
  it clear.
- The same NPC sells stones for ₽10,000. Stock grows with progress so Megas don't outpace the
  level-cap curve: badge 3 (early-route Megas), badge 6 (starters and most Gen 1–3 Megas),
  badge 8 (pseudo-legendaries, Gyarados, Lucario), Johto Champion (Mewtwo X/Y, Latias, Latios,
  Diancie).
- Since 0.16.0 he sells Emerald Imperium's 23 stones too, by the same tiers (D58): 20 stones
  with 3 badges, 56 with 6, 65 with 8 and 70 for the Johto Champion.
- **Trigger button:** HnS uses START for move info, which blocked the Mega trigger. The
  trigger is now on R (`B_GIMMICK_TRIGGER_BUTTON` in `include/config/battle.h`).
- Bosses: one signature Mega each (the engine allows one Mega per trainer per battle).
  Lance has Gyarados, his rematch has Salamence and his postgame team has Charizard X. Red's
  teams have Charizard Y. Gym Leaders get Megas as they are reworked.

## D10. Team-building key items from the first step

- A new game starts with five key items: **Rare Candy Box** (999 Rare Candies whenever used,
  capped by the level cap; used several at a time since 0.9.0, D33), **Infinite Repel** (a switch), **Pokémon Box Link** (the PC
  anywhere), **Training Kit** (nature and ability changes, and IVs and EVs since 0.10.0) and
  **PokéVial** (full party heal outside battle, unlimited). The **DexNav** is in the start menu
  from the same moment (in the L menu since 0.10.0, with the other tools, D34).
- They are handed out by `GiveQoLKeyItems()` on New Game and again on every Continue, which
  adds only what the bag is missing. Saves from older builds therefore get new items without a
  new game. `FLAG_RECEIVED_QOL_KEY_ITEMS` (0x305) is still set but no longer read; it stays
  reserved because older saves have it set.
- With a Nuzlocke running, the PokéVial does not revive fainted Pokémon (the Pokémon Center
  behaviour is kept for the Center).

## D11. Difficulty selection

- Challenge menu > Difficulty > **DIFFICULTY**: EASY / NORMAL / HARD, stored in two spare
  `ChallengeSettings` bits with 0 meaning NORMAL (older saves stay NORMAL).
- `GetCurrentDifficultyLevel()` returns it, so the engine's per-difficulty trainer parties are
  used where they exist. Trainers without one keep their NORMAL party at 90% (EASY) or 110%
  (HARD) of its levels, never above the player's level cap (D28). EASY also turns trainer
  items off; HARD selects HARD level caps. (Since 0.15.2 no trainer's level is scaled: every
  trainer is at the player's level cap on every difficulty, D56.)
- Since 0.7.1 bosses aren't scaled: they are at the player's level cap on every difficulty
  (D21). On HARD that is the HARD cap; before, HARD's 10% was added on top of the NORMAL cap
  and put Falkner at 12 against a cap of 8.
- Mid-game the setting can only be made easier (the menu's one-way lock).

## D12. Easy Catch is on by default

- The user asked for every Pokémon to be a 100% catch. **EASY CATCH** (Features tab) makes
  `ComputeCaptureOdds` return a guaranteed capture, like a Master Ball. Nuzlocke and
  species-clause rules still decide whether a ball may be thrown at all.
- Stored inverted (`tx_Features_EasyCatchOff`), so 0 is ON for new games and for older saves.

## D13. DexNav configuration

- `DEXNAV_ENABLED`, with the free extended flags 79–81 and the free vars 0x40C2/0x40C9.
  Detector mode (finding hidden Pokémon while walking) is on from the start.
- R in the overworld searches for the registered Pokémon. In HnS, R only switches bike
  gears, and only while riding, so off the bike R was unused.
- Search levels (which raise the chances of egg moves, Hidden Abilities and items) need one
  byte per entry. Indexed by species they would overflow `SaveBlock3` by one byte, so they are
  indexed by National Dex number (forms share one) and placed **last** in `SaveBlock3`: older
  saves load with every level at 0 (the save writer zero-fills the unused part of a sector).
  `SaveBlock3` is now 1,132 of 1,624 bytes.
- The search flag is saved, but a search's state is not, so Continue clears the flag. Without
  that, a game saved mid-search would dereference a NULL search on the next warp.
- Upstream DexNav picks the target tile at random among nearby grass tiles (about 6% each) and
  gives up when none is picked, which happens in small patches of grass. A random suitable
  tile is now used when the weighted pick finds none.

## D14. Every Gen 1–9 Pokémon on every route: Wild Variety and the DexNav list

The user wants every Gen 1–9 Pokémon available on every route. Fitting ~1,000 species into
12-slot tables is impossible, so the routes keep their tables and two systems sit on top:

- **Wild Variety** (Features tab: OFF / 15% / 30% / 60%, default 30%, stored so that 0 is 30%
  for older saves): that share of land, surfing and fishing encounters is replaced by a
  Pokémon from the variety pool, at the encounter's own level. Surfing and fishing draw
  Water-type Pokémon. Since 0.5.1 the replacement comes from the area's set for the day,
  which DexNav lists (D24); before, it was any Pokémon of the pool. Rock Smash and hidden encounters are left alone, and so are the
  Bug-Catching Contest, the Battle Pike and the Battle Pyramid, which keep their own Pokémon.
- **The pool** (`src/wild_variety.c`) is built once at run time from the species data: every
  species with no pre-evolution, in its main form or a regional form, excluding battle-only and
  cosmetic forms (`randomizerMode == MON_RANDOMIZER_INVALID`, Megas, Gigantamax, Totems). That
  is 445 Pokémon. Legendary, Mythical, Ultra Beast and Paradox Pokémon (122 more) join after
  becoming Champion; before that, variety never produces them.
- **Level-appropriate evolution:** a variety Pokémon is evolved as far as the area's highest
  level allows (its own level before 0.5.1).
  Level-up evolutions use their level. Friendship and other condition-only level-ups use 18
  (from a base form) or 35. Stones, trades and special methods use 30 or 40.
- **Targeted hunting:** a random draw from 445 Pokémon can't be relied on to find one in
  particular, so SELECT in DexNav lists **every** Pokémon: all 1,074 National Dex entries
  (every evolution stage, HnS's regional-form entries, Legendaries), from the start of the
  game, in National Dex order. The user asked for DexNav to show all species (or offer a
  cheat). A searches for the chosen Pokémon in the current area right away; START registers it
  for R; LEFT/RIGHT jump 100 entries. DexNav finds it at the area's levels: on the water if it is
  Water-type and the area has water encounters, otherwise in the grass. The species is used as
  chosen (an evolved Pokémon can appear at a low level).
- **Cheat menu:** HnS's debug menu is compiled in (`DEBUG_OVERWORLD_MENU`): hold R and press
  START in the overworld. It can give any Pokémon or item and set Pokédex flags. It is HnS's own
  tool and can also change story flags, so it is documented as a cheat, not a feature.

## D15. Hidden Pokémon fill the gaps

- `tools/crystal_imperium/gen_hidden_encounters.py` writes `hidden_mons` tables (3 slots,
  weights 50/35/15) into `src/data/wild_encounters.json` for 249 map tables. They hold the 258
  non-legendary evolution families that had no wild, gift or scripted source.
- Families are matched to the area by type: Water and Ice on water, Rock, Ground, Steel, Ghost,
  Dark and Dragon in caves, the rest in grass. They are dealt out round-robin, so each family
  appears in several places, and a map's Day and Night tables differ. Levels follow the
  area's own Pokémon.
- DexNav lists them in its HIDDEN row. Detector mode finds them while walking (DexNav's
  15% hidden-table share of detections).
- The validator now reads the National Dex from `pokedex.h`. HnS numbers some forms (Megas)
  below 1025, which made the old count report Megas as missing families. Result: 449 of 571
  families have a source in the encounter and script data. The other 122 are all legendary,
  mythical, Ultra Beast or Paradox: the DexNav list has them from the start, Wild Variety's
  random encounters after the Champion, besides HnS's own legendary events.

## D16. Milestone care packages

- On the first step on a route or in a town after each Gym Badge (16) and after becoming
  Champion, a care package from Prof. Elm arrives (`src/care_packages.c`,
  `data/scripts/care_packages.inc`, counter `VAR_CARE_PACKAGES` = 0x40CA). Several missed
  milestones are caught up one package per step.
- **Battle gear, Emerald Imperium-style (0.7.0).** The user asked for "a ton of useful held items
  and stuff for battle like PP Maxes, just like Emerald Imperium". Emerald Imperium hands out
  competitive tools cheaply (Ability Capsules and Patches for 100 at Slateport, the type-resist
  Berries free, a Scope Lens gift, a stat editor and IV perfecter). The 17 packages (287 entries)
  now carry, besides balls, medicine and evolution items:
  - Competitive held items, the staples several times over the game: Leftovers 7, Focus Sash 8,
    Life Orb 5, Assault Vest 5, Heavy-Duty Boots 5, Choice Band and Specs 3 each and Choice Scarf
    4, Rocky Helmet 3, Weakness Policy 3, Booster Energy 4, Eviolite 3, Air Balloon 6, White Herb
    4; and Expert Belt, Muscle Band, Wise Glasses, Scope Lens, the Orbs, Light Clay, Black Sludge,
    the Herbs, Red Card, Eject Button and Pack, Safety Goggles, Covert Cloak, Clear Amulet,
    Protective Pads, Loaded Dice, Punching Glove, Throat Spray, Blunder Policy, Room Service,
    Utility Umbrella, Ability Shield, Adrenaline Orb, the weather Rocks, the Terrain Seeds and
    Extender, the species items (Light Ball, Thick Club, Leek, ...) and more.
  - All 18 type-boosting items (Charcoal to Fairy Feather), spread over packages 1–6.
  - All 18 type-resist Berries (two each, packages 2–4), the pinch Berries (Liechi to Custap,
    Jaboca to Maranga), 35 Sitrus and 19 Lum Berries.
  - **93 PP Max** and 8 PP Up (PP Max from the first package on: 3, then 5 a package, 10 for the
    Champion and the 16th badge), X items, Max Elixirs, Elixirs and Max Ethers.
  - No Mints or Ability Capsules beyond the Ability Patches already there: the Training Kit and
    the Goldenrod Flower Shop cover natures and abilities (D10).
- The table is in `tools/crystal_imperium/care_packages.py`, which writes the script (CI runs
  it with `--check`). A package shows its contents in one message, wrapped to the message box
  with the game's own font widths (two lines a page), then adds the items without a message each:
  with `giveitem` the bigger packages would take forty message boxes. An item whose Bag pocket is
  full goes to the PC instead (`addpcitem`), and the player is told. The Bag has room: 236 item
  slots, 92 medicine, 66 Berries.
- **Saves from before 0.7.0 get the gear too.** Their packages came with the earlier contents
  (the same in every release that had them, `EARLIER` in the generator). `VAR_CARE_PACKAGE_GEAR`
  (0x40E5, never referenced before) counts the packages whose gear has arrived; while it is behind
  `VAR_CARE_PACKAGES`, each step on a route or in a town brings one package's missing gear ("PROF.
  ELM sent the battle gear an earlier package didn't have!") before any new package. A package
  received since 0.7.0 brings its gear itself and moves both counters.
- **Stacks (0.11.0).** The user wanted "more gifted items after each badge, like 10x charcoal etc
  like emerald imperium". Imperium's own badge rewards aren't documented (its documented battle
  rewards are single items: [battle rewards](https://pokemonemeraldimperium.com/battle-rewards/)),
  so the packages follow the user's example: every item now comes at least `STACKS` times in
  the generator. 10 of each type-boosting item, 5 of each type-resist Berry, 10 Sitrus and Lum
  Berries, 5 of each pinch Berry (3 Starf, 3 Lansat); 5 of each held item that is used up or
  that a team wants several of (Focus Sash, Eviolite, Air Balloon, the Herbs, Red Card, Eject
  Button and Pack, Weakness Policy, Booster Energy, the Terrain Seeds, ...), 3 of each staple
  (Leftovers, Life Orb, Assault Vest, Rocky Helmet, Heavy-Duty Boots, Expert Belt, the Orbs and
  Rocks, ...), 2 of each Choice item and of the rarer ones; 20 Poké Balls of a kind, 10 PP Max a
  package, 5 of each X item. The packages hold 2,541 items now (1,650 before): after the eighth
  badge the Bag has 10 Charcoal, 9 Leftovers, 10 Focus Sashes and 20 Sitrus Berries.
- **Saves from before 0.11.0 get the stacks too.** `VAR_CARE_PACKAGE_BULK` (0x40F7, never
  referenced before) counts the packages whose stacks have arrived; while it is behind
  `VAR_CARE_PACKAGES`, each step on a route or in a town brings the rest of one package ("PROF.
  ELM sent more of the gear from an earlier package!"), after the 0.7.0 gear (which a save from
  before 0.7.0 gets first) and before any new package. `GEAR_PACKAGES` in the generator keeps what
  the packages held from 0.7.0 to 0.10.x.
- The evolution items found nowhere else in HnS stay where they were: Linking Cord, Upgrade,
  Sachet, Whipped Dream, Prism Scale, Sun Stone, Sweet/Tart/Syrupy Apple, the Alcremie Sweets,
  Cracked/Chipped Pot, both Teacups, Leader's Crest, both Armors, Metal Alloy, 999 Gimmighoul
  Coins and, for the Champion, both Scrolls. (Since 0.15.0 the evolutions are Emerald Imperium's,
  and the items none of them uses are out of the packages: D44.)
- All 30 trade evolutions also have a non-trade method in the data, so no evolution needs a
  link cable. (Since 0.15.0 they take a Linking Cord, Radical Red's Link Cable: D44.)
- **Emerald Imperium's care packages (0.12.0).** The user found the packages "lackluster" and
  asked for them to match Emerald Imperium. Imperium's care packages are Radical Red's: its
  cheat-code doc says "SO2Toxic and Woyaopp (Rare Candies and Item Care Packages from Radical Red)
  are enabled by default" ([Imperium docs](https://drive.google.com/drive/folders/1auRPBg8Ts50NByIskMy6b2XHnmNqIKtV)).
  Radical Red 4.1's sixteen packages give 10 of nearly every item otherwise found only by
  grinding or stealing, and big stacks of a few: 153 Quick Balls on Route 2, 50 Heal Balls, 306
  Ability Pills, 50 Dream Balls, 153 PP Max in Fuchsia, 100 Beast Balls
  ([list](https://www.emulatorhacks.com/2026/02/pokemon-radical-red-v41-z-crystals-and.html)).
  Imperium's changelog adds a starting package from PROF. BIRCH with the Shiny Charm and the
  type-boosting items ("Starting Care Package Pixie Plate and Iron Plate replaced with Fairy
  Feather and Steel Feather"), and packages waiting in places along the story ("Damp Rocks, Icy
  Rocks, and Smooth Rocks given as part of Granite Cave care package", "Light Clay added to care
  package given on Route 110") ([changelog](https://pokemonemeraldimperium.com/changelog/),
  [features](https://pokemonemeraldimperium.com/features/)). Its exact lists aren't published.
  Now (`tools/crystal_imperium/care_packages.py`):
  - **The starting package** (package 0) arrives on the first step on a route or in a town once
    the player has a Pokémon: the Shiny Charm, 153 Quick Balls, 10 of every type-boosting item
    and every type-resist Berry, the staple held items (Leftovers, Focus Sash, Eviolite, Expert
    Belt, Muscle Band, Wise Glasses, Scope Lens), the status Berries, Sitrus and Lum, and the rest
    of Radical Red's Route 2 and Viridian Forest packages, 10 of each.
  - **The badge and Champion packages** (1–17) are Radical Red's story-point packages in their
    order, 10 of each item: Pewter, Route 3 and Route 4 after the first badge (50 Heal Balls,
    the vitamins, Lucky Eggs), Nugget Bridge and Cerulean after the second (153 Ability Capsules
    and 153 Ability Patches for the 306 Ability Pills), Vermilion and Lt. Surge after the third
    (50 Dream Balls, the Choice items), Route 9 and Lavender, Celadon, then Fuchsia after the
    sixth (153 PP Max), Blaine, and Clair and the post-game for the Champion (100 Beast Balls,
    the Master Ball, more Choice items). The Kanto packages bring big stacks for the post-game
    and every other Poké Ball.
  - **Nine location packages** wait along the story, each a themed set (another session's
    0.12.0-experimental design, kept and raised to 10 of each): Union Cave (the four weather
    Rocks, Utility Umbrella, Safety Goggles), Ilex Forest (Light Clay and the Herbs), the National
    Park (the Choice items, Life Orb, Weakness Policy, Booster Energy), the Burned Tower (the
    Orbs, Rocky Helmet, Assault Vest, Heavy-Duty Boots, Air Balloon), the Lighthouse (the pivoting
    items), Mt. Mortar (the Paldea items), the Lake of Rage (the Terrain Seeds and Extender), the
    Ice Path and Victory Road (20 Full Restores, Max Revives and Max Elixirs). One arrives on the
    first step in its place, or on a step outside once the player has the badges to be past it.
  - About 6,500 items of 275 kinds in all (0.11.0: about 2,500 of 183), and by every badge at
    least as many of each item as 0.11.0 gave. The Bag's items pocket has 236 slots; all the
    packages together use 172 of them.
  - The items pocket keeps 20 slots free for the story's one-time gifts (the Plates, given with
    `giveitem` and no second chance): while the PC has room, a new kind of item from a package (or
    the MEGA code, D37) goes there instead (`AddItemToBagOrPC`), and only with the PC full does it
    take those slots.
  - The contents live in a C table (`src/data/care_packages.h`, generated with their messages)
    that `src/care_packages.c` adds to the Bag, instead of a script of `additem`s, which saves
    about 23 KB of ROM. An item whose pocket is full goes to the PC. If the PC is full too, the
    package stops, says so, and the rest arrives once the player is on another map
    (`VAR_CARE_PACKAGE_RESUME`, 0x40FA).
  - The messages list the contents with the game's font widths: a run of three or more items with
    the same quantity reads "×10 each: A, B, C", names that end in the same word merge ("OCCA,
    PASSHO and RINDO BERRIES"), and the full sets read "every type-boosting item" and "every
    type-resist BERRY". The longest, the starting package's, is seven pages.
  - Saves: `VAR_CARE_PACKAGE_PLACES` (0x40F8) has a bit for each location package and bit 15 for
    the starting package, as in 0.12.0-experimental. `FLAG_RECEIVED_STARTING_CARE_PACKAGE`
    marks the new starting package, so a save that got the experimental one gets the new one as
    "a bigger version". `VAR_CARE_PACKAGE_IMPERIUM` (0x40F9) counts the milestone packages whose
    0.12.0 contents have arrived: a save from before 0.12.0 gets each package it received again,
    in full, one per step. That replaces the 0.7.0 and 0.11.0 catch-ups
    (`VAR_CARE_PACKAGE_GEAR` and `_BULK` stay level with `VAR_CARE_PACKAGES` but aren't read).
- Evidence: `care_packages` (the starting package, one package per milestone with the big stacks
  and ten of each item after the eight Johto badges and the Champion, a full Berries pocket sending
  the Berries to the PC, 20 free slots in the items pocket kept by sending the held items to the
  PC, a full Bag and PC stopping a package until another map, and a save from before 0.12.0
  getting its three packages again), `care_packages_start` (the starting package, the
  Union Cave package on the first step inside, four location packages for a save with four badges,
  and an experimental save's bigger starting package), `story_opening` (the starting package on
  the real story path) and `old_save_test.sh` (a Heart & Soul 2.0.6 save gets it on its first
  step on Route 29).

## D17. Delta compatibility is tested on VBA-M

- Delta's GBA core (`rileytestut/GBADeltaCore`) is VBA-M, pinned to commit `453fa0de`. It
  reads `vba-over.ini` by game code. This ROM keeps `BPEE`, whose entry gives RTC on and
  128 KB Flash. The ROM contains the `FLASH1M_V103` signature that VBA-M's save detection
  looks for.
- The play-test harness has a libretro backend. `tools/emurun/build_vbam_core.sh` builds
  VBA-M's libretro core at that same commit, and `tools/emurun/run_all.sh vbam` runs every
  play test on it.
- What this covers: the same CPU, video, Flash save and RTC emulation code as Delta, driven
  through the whole test suite. What it does not cover: Delta's iOS front end (touch
  controls, its own save-file handling, app suspension), which still needs a device.

## D18. DexNav reveals every Pokémon

- Upstream DexNav draws a Pokémon the player has not seen as a question mark, hides its name
  and types, and refuses to register or search for it. On a new game that makes every area
  a row of question marks. The user reported exactly that ("it's just showing question
  marks") after asking for DexNav to show all species.
- Now the area lists (land, water, hidden) draw every Pokémon's icon with its name and types,
  and any of them can be registered or searched for. A revealed search shows the name and the
  normal icon (no whited-out silhouette).
- Two things still depend on the Pokédex: the Hidden Ability line says "Capture first!" until
  the Pokémon is caught, and DexNav only gives Hidden Abilities to Pokémon caught before
  (upstream rules that reward catching).
- A hidden Pokémon detected while walking (detector mode) still starts as ???; R or getting
  close reveals it. That is the detector's surprise, not a seen rule.

## D19. DexNav needs no sneaking

- Upstream DexNav ends a search with "The Pokémon got away! Try moving more slowly." when the
  player walks normally within 2 tiles of the Pokémon (sneaking means holding A) or runs or
  bikes within 4 tiles. With Auto Run on, the player runs by default, and holding A doesn't
  sneak (the run takes precedence in the movement code), so searches always failed. The user
  reported it.
- Both rules are removed: walking, running and biking all reach the Pokémon, and holding A
  still sneaks for those who like it. The search ends only when the player moves more than
  20 tiles away or after `DEXNAV_TIMEOUT`, raised from 15 to 30 seconds.
- In caves and on water the Pokémon still moved away up to twice when the player got close at
  low search levels (upstream behaviour) until 0.8.1; since then it stays on its tile there too
  (D31).

## D20. Smart AI for every trainer

- Since 0.18.0 the AI is D60's (Emerald Imperium's boss AI and behaviours, without `HP Aware`,
  `Random Switch-ins`, `PP Stall Prevention` and `Ace Pokemon`); what follows is how it got there.
- Heart & Soul gives most ordinary trainers `Check Bad Move` only (427 of 651), which picks at
  random among moves that don't fail; 193 more use `Basic Trainer`. The user asked for a much
  smarter AI, as in Emerald Imperium.
- On NORMAL and HARD, `GetAiFlags()` (`src/battle_ai_main.c`) now adds the expansion's
  `Smart Trainer` and `HP Aware` to every trainer from the trainer data: it knows the
  player's Pokémon, moves, abilities and items, compares damage to pick the best move, goes
  for KOs, switches out of bad match-ups and picks its next Pokémon for the match-up, avoids
  PP stalling, and plays around HP (no setup at low HP, no healing at high HP). Trainers keep
  their own extra flags (Ace Pokémon and so on). EASY keeps each ordinary trainer's Heart & Soul
  AI (the bosses' and, since D47, the Ace Trainers' teams have the smart AI in their party data).
  This replaces D5's "ordinary trainers keep HnS's cheaper AI".
- `Prediction` is not added. It makes the AI guess, half the time, that the player will
  switch whenever the AI would switch in the player's place, and then aim at the expected
  switch-in. Against a player who stays in, that wastes the turn: the battle autopilot (which
  never switches) beat Whitney 8 of 12 times with it and 3 of 12 without, and Bugsy 4 of 5
  against 3 of 5. Emerald Imperium predates the prediction flags.
- Cost: none measurable. In `gym_trainers_m2` a turn takes 562 frames on average against 568
  before (most of a turn is animation and text).
- Measured again for 0.17.0 (D59), on 0.16.0's teams before the redesign, against two more of the
  engine's AI flags: in the 126 battles of
  the Ace Trainer, Cooltrainer and rematch tests (`ace_trainers_johto`, `ace_trainers_kanto`,
  `cooltrainers`, `boss_rematches`, mGBA), the prepared six won 61 against these two flags, 61 with
  `Try To 2HKO` added, 71 with `Predict Move` and 64 with both. Neither is added.

## D21. Imperium-style boss teams

- `tools/crystal_imperium/boss_teams.py` holds the reworked bosses and writes them into
  `src/data/trainers_hns.party`, keeping each trainer's header. Rules:
  - **Every Pokémon is at the player's level cap** (since 0.7.0; before, only the ace was, and
    the others were one or two levels below). The user asked for every boss's and Gym Leader's
    Pokémon to be at the level cap, to make the game harder. Each boss has a *stage*, the
    earliest point in the game its battle can happen (a badge count, the Johto League won or the
    Kanto League won). The party file holds that stage's NORMAL cap from `src/caps.c` (15, 24,
    33, 42, 50, 58, 66, 75, 85, then 90 and 100 since 0.8.0, D29). With the Rare Candy Box the
    player can always be at the cap.
  - **The battle sets the level from the player's cap table** (0.7.1). `CreateNPCTrainerParty`
    (`src/battle_main.c`) puts every Pokémon of a boss at `GetBossLevel` (`src/caps.c`): the cap
    at the boss's stage or the player's, whichever is later, from the HARD table when the LEVEL
    CAP option is HARD (the HARD preset picks it) and the NORMAL table otherwise (also with the
    cap OFF). The bosses and their stages are generated into `src/data/level_cap_bosses.h`.
    - In 0.7.0 the battle used the NORMAL table whatever the setting, and EASY and HARD scaled
      the result to 90% and 110%. A player on HARD met Falkner at 12 with a cap of 8, and
      reported that the level cap didn't match the bosses' levels. Bosses now aren't scaled by
      the difficulty: on HARD caps Falkner is at 12, on NORMAL caps at 15 (8 and 11 in 0.7.1),
      on every difficulty.
    - A boss fought later than its stage is raised to the player's cap then. This covers the
      battles whose badge count varies: the Rocket Hideout (the Lake of Rage needs Surf, so four
      to six badges: 50, 58 or 66 on NORMAL caps), Eusine in Cianwood, and the battles that are
      also rematches after the Kanto League (the Kanto Gym teams in the Fighting Dojo, the Johto
      leaders' and the Elite Four's `_2` teams before the Sinjoh story, the rival at the Indigo
      Plateau): at 100 then.
    - Other trainers' Heart & Soul levels are mapped onto the cap curve (D29) and scaled by EASY
      and HARD, and are never above the player's cap (D28): `boss_levels` checks a Grunt's
      level-20 Koffing, at 31 with six badges and at the cap (15, or 12 on HARD caps) with none.
      (Since 0.15.2 every trainer is at the player's cap, D56: the Koffing is at 66 with six.)
  - Heart & Soul's own teams for the other bosses keep their Pokémon and only get the levels
    (`LEVEL_ONLY` in `boss_teams.py`): Li and the first rival battle; the rival on Mt. Moon and
    at the Indigo Plateau, the Fighting Dojo rematches and the Kanto League (90); and every
    rematch after it (`_POSTOBC`: 100). Falkner, Bugsy, Whitney and Eusine had Heart & Soul's
    teams until 0.8.0 (D29, D30). The bonus storylines'
    trainers (New Sinjoh, Samson Oak, Steven, Giovanni) are at or above the cap where they can
    first be fought and keep their levels; the unused and debug-only teams too.
  - Every Pokémon has a held item, a nature, an ability chosen for the set and four moves its
    species or a pre-evolution can learn (`validate.py` checks abilities, moves, that every
    boss is at its stage's cap and that no boss trainer is missing from the list).
  - Six Pokémon for every Gym Leader, the rival from his second battle, Proton, Petrel, Ariana,
    Archer, Eusine, the Elite Four, Lance, Blue and Red (since 0.8.0, D30; before, 3–4 for the
    early story bosses and 5 for Morty and a 5th Gym). Li keeps three, the first rival battle his
    starter, and each Kimono Girl her one Eeveelution.
  - From the 5th Gym on, each boss has one Mega Evolution with a stone from the Mega shop's
    tiers (D9). The stone isn't always on sale before the boss who uses it: Steelixite and
    Abomasite come with the 6th badge, and Jasmine or Pryce can be the 5th Gym. Morty has none
    (the player's Mega Ring arrives only one badge earlier). Since D59 the bosses Mega Evolve from
    the 3rd badge's stage: the rival's Mega Absol in the Burned Tower first, then Morty's Mega
    Gengar (Absolite and Gengarite, like Steelixite and Abomasite, go on sale with the 6th badge).
  - Chuck, Jasmine and Pryce have three versions each, picked by how many of the three the
    player has beaten (HnS's `_1`, `_1_2`, `_1_3`): caps 50, 58 and 66.
  - The Kanto leaders and Blue are at 90 (the cap for all of Kanto). Red, with no cap left, was
    at 86–90; since 0.6.0 he is the hardest battle, and since 0.7.0 all six are at 100 (D27).
- Done: Proton (Slowpoke Well and Radio Tower), Petrel and Ariana (Rocket Hideout and Radio
  Tower), Archer; the rival's 2nd–5th battles (Azalea, Burned Tower, Goldenrod Underground,
  Victory Road; all three starter versions); Morty, Chuck, Jasmine, Pryce, Clair; the five
  Kimono Girls; Will, Koga, Bruno, Karen, Lance; the eight Kanto leaders, Blue and Red.
- Megas: Chuck's Heracross, Jasmine's Steelix, Pryce's Abomasnow, Clair's Altaria, Archer's
  Houndoom, the rival's Tyranitar (Victory Road), Will's Alakazam, Koga's Beedrill, Bruno's
  Lucario, Karen's Absol, Lance's Gyarados; Brock's Aerodactyl, Misty's Blastoise, Lt. Surge's
  Manectric, Erika's Venusaur, Janine's Gengar, Sabrina's Metagross, Blaine's Camerupt, Blue's
  Pidgeot, Red's Charizard (Y).
- Evidence (since 0.7.0 the player's test teams hold items from the care packages the player
  has by then, D16; `boss_levels` checks the bosses at the player's NORMAL and HARD caps and the
  raise to the cap, `difficulty` that EASY and HARD leave bosses at the cap, `validate.py` every
  level in the party file):
  - `bosses_m3`: the naive play-test team (3–5 Pokémon at the cap with their default moves)
    loses every one of these battles. A prepared six at the cap (good natures and moves, items
    from the first three packages, one move per Pokémon, never switching) wins at least once
    against Morty and Jasmine in eight tries and Clair in sixteen (Clair: 8 and 6 of 16). With
    every boss Pokémon at the cap it beat Pryce once in 16 with items (twice with a game plan
    too) and Chuck 1 to 5 times in 8, so Chuck and Pryce face sixes built for them, played with a
    game plan (16 of 16 against Chuck; 13 of 16 and 16 of 16 against Pryce), in eight tries.
    Every boss Mega Evolution happens.
  - `bosses_m4`: every Rocket executive, rival and Kimono Girl battle plays to a result against
    the prepared six at the cap. Archer's and the rival's Megas, on their aces, are checked
    with the six at level 100: at the cap the six lost to Archer before Houndoom came out.
  - `bosses_e4`: at cap 56. In 0.5.0 the prepared six beat Will 2 and 1 times in six
    (mGBA, VBA-M) and Koga 5 and 5 times; sixes built for them beat Bruno 2 and 3 times, Karen
    2 and 1 times and Lance 2 and 1 times. Those naive samples turned out too unreliable to
    require a win (Will about 1 try in 20 over 60 tries), so since 0.6.0 Will, Bruno, Karen and
    Lance face sixes played with a game plan, in 8, 6, 8 and 24 tries (D27). With every boss
    Pokémon at the cap (0.7.0) and no items, Will beat the planned six in all 8 tries on mGBA;
    holding items from the first eight packages the sixes beat Will 9 and 7 times in 16, Bruno
    10 and 9, and Lance 6 and 9 times in 24. Bruno and Karen now get 12 tries. Every Mega
    Evolution happens.
  - `bosses_m5`: at cap 70 the prepared six won one try each against Lt. Surge and Erika on
    both emulators, Sabrina on mGBA and Blaine on VBA-M, and lost the others; a six built for
    Blue beat him 2 and 1 times in 3 (0.5.0; since 0.6.0 it plays a game plan, 10 of 12). With
    the prepared six at level 100 every Kanto leader's and Blue's Mega Evolution happens. Red,
    reworked as the hardest battle in 0.6.0, has his own test (`red`, D27).
- The naive autopilot never switches and uses one move per Pokémon, and the game-plan mode
  only switches to a counter, so these are lower bounds; a player who switches, heals and reads
  the opponent does better. Each boss was checked to be beatable by some team (before 0.7.0
  without items); the ones it couldn't beat were changed:
  - Lance first had three Dragon Dance users, and the all-round six lost all six tries. With
    only Dragonite setting up, his Roosting Charizard and two Full Restores still beat three
    different sixes built for him in all nine tries on VBA-M. Now Mega Gyarados has Thunder
    Wave, Salamence Dual Wingbeat, and Charizard Dragon Pulse instead of Roost.
  - Blue's and Bruno's Machamp have Close Combat instead of No Guard Dynamic Punch (a
    guaranteed confusion every turn): Blue had beaten every team in all six tries.
- Still Heart & Soul teams (with the smart AI), now at the cap too: Gym Leader and Elite Four
  rematches and the other postgame battles.

## D22. Emerald Imperium's TM list

- The user asked for the same TMs as Emerald Imperium. Its official TM guide lists TM001–TM174
  ([pokemonemeraldimperium.com](https://pokemonemeraldimperium.com/all-tms-and-hms-location-guide/)).
  Two of them teach moves Imperium made itself, "Dark Hole" (TM161) and "Draco Barrage"
  (TM171), which the engine doesn't have and D2 keeps out (Radical Red's moves, in fact; since
  0.13.0 the engine has them, as postgame tutor moves, D39). Crystal Imperium has the other 172,
  in Imperium's order, as TM01–TM172; from Imperium's TM162 on the numbers are one lower here,
  and from its TM172 on two lower. A list of move names is design data, not Imperium code or
  assets.
- TM173–TM198 are the 26 Heart & Soul TMs Imperium's list lacks (Hail, Hyper Beam, Safeguard,
  Frustration, Double Team, Shock Wave, Torment, Secret Power, Attract, Skill Swap, Snatch,
  False Swipe, Brine, Fling, Endure, Embargo, Payback, Recycle, Giga Impact, Rock Climb,
  Avalanche, Psych Up, Captivate, Natural Gift, Dream Eater, Swagger), so every TM the story
  hands out still exists. `tools/crystal_imperium/tm_list.py` holds both lists and writes the
  TM list, the item data and the shop lists.
- Imperium numbers many TMs as Gen 4 did, so 64 of Heart & Soul's 92 TMs keep their number.
  28 move, for example TM03 Water Pulse → TM160, TM41 Torment → TM179, TM70 Rock Climb →
  TM192, TM92 Trick Room → TM106. The two script texts that named a moved number now give the
  new one. TM101–TM198 are new item ids after the last item, so item ids in older saves keep
  their meaning.
- Each TM's description is its move's description, re-wrapped by glyph width (read from the
  game's font tables) to fit the bag's 3-line box; nine long ones use the small font.
- **The TM case.** 206 machines don't fit SaveBlock1's 160 TM slots, and SaveBlock1 has no room
  to grow (15,760 of 15,872 bytes). The case now lives in EWRAM (208 slots) and is saved in
  SaveBlock3 as one count per machine plus a version byte (SaveBlock3: 1,548 of 1,624 bytes).
  Its quantities aren't XOR-encrypted like the other pockets, since no save block holds it.
- **Older saves** (Heart & Soul 2.0.6 and earlier Crystal Imperium builds) have version 0
  there. When one loads, its TMs move from SaveBlock1 into the counts, converted by move: Heart
  & Soul's TM70 Rock Climb becomes TM192 Rock Climb, not TM70 Triple Axel. TMs stored in the
  item PC or held by Pokémon in the party, the boxes and the Day-Care are renumbered the same
  way. HMs are unchanged.
- **Where to get them.** Imperium's TM locations are on its Hoenn map, so they can't be
  copied. Heart & Soul's own TM gifts and item balls are unchanged (same moves as before), and
  the Goldenrod Dept. Store 5F sells every TM, more with each badge tier:
  - from the start: status moves and moves below 70 power, plus Heart & Soul's own 5F stock
    (71 TMs; 69 since 0.25.0, D74);
  - 3 badges: strong setup and hazard moves, multi-hit and variable-power moves, 70–89 power
    (155);
  - 6 badges: 90–109 power (178);
  - 8 badges: the rest, 110+ power and Explosion (198).

  The badges are counted (Gyms 5–7 come in any order, so a badge flag alone wouldn't do).
  Since 0.11.0 the shop has a list for every badge count and every Poké Mart has a TM clerk with
  the same lists (D36).
  Every TM costs ¥100 since 0.9.0, Emerald Imperium's price (its TM vendors and Game Corner
  counter: [PokéMarts guide](https://pokemonemeraldimperium.com/pokemarts-guide/)); before,
  ₽1,500 / 3,000 / 5,000 / 8,000 by tier, and Heart & Soul charged ₽10,000 for its 5F TMs.
- **Early TMs (0.9.0).** The user found few TMs after the first badge (two), where Emerald
  Imperium has many: its first vendors, Dewford Town's outdoor clerks after its first Gym, sell
  seven TMs at $100, and four more are free before its second Gym (Bullet Seed from a man on
  Route 104, Bulldoze from Roxanne, Bug Bite and Stomping Tantrum on the ground: [TM
  guide](https://pokemonemeraldimperium.com/all-tms-and-hms-location-guide/)). A second clerk
  in the Violet City Mart, at (2,2) behind the counter, sells those seven (Electroweb, Icy Wind,
  Aerial Ace, Low Kick, Pluck, Snarl, Smack Down) from the Zephyr Badge on, and the first time
  gives the four (`FLAG_RECEIVED_VIOLET_TMS`). A clerk reaches saves that already have the first
  badge, which a TM in the first care package wouldn't. Same numbers as Imperium's, as the
  list is in its order. Shop lists show each TM's move next to its number ("TM03 FLIP TURN"), as the bag does;
  with up to 198 entries, numbers alone weren't usable. The Mega Stone shop's 6-badge tier now counts badges the same way (it read Jasmine's
  badge flag).
- TMs stay reusable (Heart & Soul's REUSABLE TMS option, on by default).

## D23. HMs work without teaching them

- Heart & Soul already let a Pokémon that *can learn* an HM move use it while the player
  carries the HM. In its challenge runs (Nuzlocke, Mirror, random moves, party limit, one
  type) carrying the HM was enough for any Pokémon. The user asked to use HMs without teaching
  them, so that rule (`HMsOverwriteOptionActive`) is now always on. Each field move still
  needs its badge.
- Cut, Rock Smash, Strength and Waterfall use the first Pokémon in the party that isn't an
  Egg; Surf works when facing water; Fly and Flash appear in the lead Pokémon's party menu (a
  lead that could learn Fly keeps the entry it had without HM02). Rock Climb, a TM here, works
  the same way through the same code.
- Evidence: `hm_field_moves`. A Magikarp, which can learn none of these moves, cuts the Route 29
  tree, opens the Fly map from its party menu and surfs, with only the HMs and badges. In
  `dexnav_caves` a Cyndaquil uses Flash from its party menu with HM05 and the Zephyr Badge; since
  0.8.1 Flash lights the whole cave (D31).

## D24. DexNav lists the Pokémon you meet

The user found that the Pokémon DexNav lists didn't match the ones met in the wild. Three
things caused it in 0.5.0:

- Wild Variety (D14) replaced 30% of encounters with a random pick from about 445 Pokémon,
  which no list can show. On Route 29 at night, DexNav listed Hoothoot and Rattata while 6 of
  12 test battles were other Pokémon.
- With Heart & Soul's randomizer on for wild Pokémon, DexNav listed the unrandomized Pokémon:
  12 of 12 battles were unlisted.
- A mass outbreak's Pokémon wasn't listed.

Now one function, `WildVariety_GetAreaList` (`src/wild_variety.c`), makes the list that
DexNav shows and that wild encounters draw from:

- **The area's own Pokémon** as encounters turn them out. With the randomizer on for wild
  Pokémon and MAP SEEDED on, each encounter slot always gives the same randomized Pokémon, and
  DexNav lists those (one per slot, so the land row is often full).
- **A mass outbreak's Pokémon**, in the grass.
- **The day's Wild Variety set** (since 0.14.1 the area's set, the same every day, and the
  area's own Pokémon those of every time of day: D42) in the free slots of DexNav's row (12 in
  the grass, 5 on the water): up to six Pokémon in the grass and three Water-type ones on the
  water. The set is
  drawn from the variety pool with a seed made of the map, the area, the RTC day counter (real
  clock or Heart & Soul's fake clock) and the trainer ID, and evolved for the area's highest
  level. It stays the same all day, changes at midnight, and differs between saves. A Wild
  Variety encounter is one of the set: each of its Pokémon is (WILD VARIETY share) / 6 of grass
  encounters (5% each at 30%) and / 3 on the water. About one land table in five has 7 or
  more of its own Pokémon (12 at most); there the set is smaller and variety rarer, rather
  than unlisted.
- **Legends after becoming Champion:** a quarter of the day's sets (rolled per area and day)
  end with a Legendary, Mythical, Ultra Beast or Paradox Pokémon, Water-type ones on the
  water. The rest of the set stays as it was before becoming Champion. In 0.5.0, 3% of variety
  encounters everywhere were legendary; the average is similar (about 1.25% of grass
  encounters), but now DexNav shows where one is.
- Fishing gives the area's fishing Pokémon, or a Pokémon of the water set (DexNav has no
  fishing row, as in the expansion's DexNav). The detector finds what an encounter would turn
  up (randomizer and Wild Variety included). The caught-all marks count the listed Pokémon.
- A listed Pokémon is searched for with A like any other; Wild Variety and randomized ones are
  found at the area's levels.
- **Not listable:** with the randomizer's MAP SEEDED off, or CHAOS on, every encounter is a new
  random Pokémon, so DexNav lists the area's own Pokémon. Roaming Pokémon aren't listed (as in
  the main games). The Bug-Catching Contest, the Battle Pike and the Battle Pyramid have no
  Wild Variety, and DexNav lists none there.
- Evidence: `dexnav_wild_match` (Route 29: the two own Pokémon and six Wild Variety ones
  listed, 12 battles all listed, 6 of them Wild Variety; the next day's set is new and its
  battles are listed; the first day's set comes back unchanged; a Wild Variety Pokémon picked
  in DexNav is searched for and battled; an outbreak's Pikachu is listed and met),
  `dexnav_water_match` (New Bark Town: Tentacool and three Water-type Wild Variety Pokémon
  listed; 12 surfing battles all listed; 7 bites in 10 casts on mGBA, 6 on VBA-M, all the town's
  fishing Pokémon or listed ones), `dexnav_randomizer` (randomized Route 29: 12 Pokémon listed, 12 battles all
  listed) and `wild_variety` (OFF: only the route's own Pokémon listed and met). On the 0.5.0
  ROM the same checks found 6 of 12 and 12 of 12 battles unlisted. Over 16 days after becoming
  Champion, 4 of Route 29's sets had a legend.

## D25. HARD plays by Emerald Imperium's and Radical Red's rules

- The user asked for HARD to match Emerald Imperium's or Radical Red's settings, with no
  "Will you switch Pokémon?" prompt. Emerald Imperium's main mode forces the SET battle style
  and disables the Bag in trainer battles (its Easy mode allows both)
  ([difficulty modes](https://pkmnemeraldimperium.com/difficulty-mode/)); Radical Red's
  Hardcore mode is described the same way by its community wiki. Radical Red's restrictions on
  the player's own moves and abilities are left out: the user asked for the battle settings.
- On HARD, `ClearSetBScriptingStruct` sets `gBattleScripting.battleStyle` to SET whatever the
  option says (the fainted-Pokémon script reads it before asking), and `IsAllowedToUseBag`
  refuses the Bag in trainer battles with the engine's "Items can't be used now." Wild battles
  keep the Bag (Poké Balls, healing). The options menu shows BATTLE STYLE as SET and grayed
  out on HARD.
- HARD keeps +10% trainer levels and HARD level caps (D11). EASY and NORMAL are unchanged.
- Since 0.18.0 (D60) HARD also gives the player's Pokémon no Gym Badge stat boosts, as in Emerald
  Imperium (they stopped in Gen 4); NORMAL and EASY keep Heart & Soul's Gen 3 +10%
  (`ShouldGetStatBadgeBoost`, `test/battle/badge_boost_imperium.c`).
- Evidence: `hard_mode_rules` (HARD: a trainer battle and a wild battle play SET; BAG in the
  trainer battle is refused and the battle continues; in the wild battle the Bag opens; a
  NORMAL wild battle keeps the option's SHIFT).

## D26. A Gen 5 look: BW battle interface and BW summary screen

- The user asked for the screens to have a Gen 5-and-up feel, like Radical Red. Two community
  feature branches for pokeemerald-expansion give the two most-used screens a Black/White
  look, and their authors allow use with credit (README credits):
  - **BW Battle UI** by mudskip (`mudskipper13/pokeemerald`, branch `feature/bwBattleUI`, on
    expansion 1.15.3, ours is 1.15.2): healthboxes, text box, the FIGHT / BAG / POKÉMON / RUN
    box, the move box with types, PP and effectiveness, party-ball bars, ability pop-ups,
    outlined fonts.
  - **BW Summary Screen** by RavePossum (`ravepossum/pokeemerald-expansion`, branch
    `bw_summary_screen_expansion`, on expansion 1.14.0) and the contributors it credits.
- Porting: the branches' changes were applied over Heart & Soul's code by hand where they
  conflicted. Their `INCGFX` graphics (a newer build-system feature) became `INCBIN` with
  explicit `graphics_file_rules.mk` rules. The summary screen was adapted to expansion 1.15's
  APIs (stats, Poké Ball sprites, Pokérus, the naming screen, the move relearner), and the
  vanilla summary entry points forward to it, so every caller (party menu, PC, evolution,
  move learning, relearner, trades) opens the BW screen. Pokémon opened from the PC show no
  relearner prompt (the PC has its own).
- Settings: IVs and EVs show as exact numbers on the skills page (Heart & Soul showed them);
  move info moved from START to L, which the BW move box labels; Gen 4+ move order in battle
  (`B_MOVE_REARRANGEMENT_IN_BATTLE`), which the BW interface requires. Heart & Soul's BATTLE UI
  option (GEN 3 / GEN 4 healthboxes) is removed and `UseGen4BattleUI()` returns FALSE.
- Cost: about 180 KB of ROM (98.82% → 99.37% of 32 MB, about 208 KB left). The BW battle
  windows (the move box, the action box, the move-name windows) take about 8 KB more heap
  during a battle; with Heart & Soul's heap, battles that decompress big graphics mid-battle
  ran out of memory (Blaine's Drought lead, Will's Farigiraf, Archer and Proton in the play
  tests). The heap is 8 KB larger (0x1E500), and the Wild Variety pool was cut to the 567
  Pokémon it holds, so EWRAM is 99.12% used (about 2.3 KB free).
- Not changed: the party menu, bag, start menu and Pokédex keep Heart & Soul's look. A
  Gen 5-style party menu exists for vanilla pokeemerald (Archie's), but its colors and tiles
  don't match Heart & Soul's party graphics or the BW screens.
- Evidence: `bw_ui` (the BW summary screen opens from the party menu and shows IVs; the battle
  action box is the BW one; FIGHT opens the BW move box), the whole suite on both emulators,
  and screenshots of every page.
- Fix (0.10.1): the battle health box clears all 7 tiles a Pokémon's name can take (the BW
  battle UI cleared 6, so a shorter name kept the end of a longer one after a switch, e.g.
  "LARVITAR -|" after FERALIGATR). None of the four health boxes (singles and doubles, player
  and opponent) has art there; the Safari box, which has, doesn't print a name. Evidence:
  `battle_healthbox_names` (ONIX's name strip, after switching to FERALIGATR and back, matches
  the first one pixel for pixel; 8 pixels differ on the 0.10.0 ROM).

## D27. Red is the hardest battle in the game

- **Since 0.24.0 (D73)**, on NORMAL and HARD every trainer keeps its EVs under Minimal Grinding, is trained to a
  full spread and has the prediction AI; what follows about Red alone keeping his EVs and predicting holds on
  EASY. Red keeps his four Full Restores, his sets, the Psychic Terrain and Tailwind (D70).
- The user asked for the battle with Red to be the hardest in the game. Red's two parties
  (`TRAINER_RED_HNS`, and `TRAINER_RED_POSTOBC_HNS` after the Sinjoh story) are the strongest in
  the game, and `validate.py` keeps them so:
  - All six at level 100, in both battles (since 0.7.0; 96–100 in 0.6.0). With every boss at
    the level cap (D21) the rematches after the Kanto League are at 100 too, so what sets Red
    apart is below: no other trainer keeps EVs, carries four Full Restores or has his sets.
  - Competitive EVs on all six, and Red's are the only Pokémon whose EVs Minimal Grinding keeps
    (`IsRedsPokemon` in `CalculateMonStats`, `src/pokemon.c`). Everyone else, the player
    included, battles at 31 IVs and 0 EVs when it is on (the default). His lead Pikachu has 306
    Speed instead of 237.
  - The boss AI with `Prediction` (it predicts switches and moves and punishes them), Ace
    Pokémon and HP Aware (since 0.18.0, on NORMAL and HARD: Emerald Imperium's boss AI with
    `Prediction`, without Ace Pokémon and HP Aware, D60), and four Full Restores (other bosses
    carry two at most).
  - A sun team: Mega Charizard Y's Drought powers Venusaur's Chlorophyll and Growth and
    Charizard's Solar Beam; Light Ball Pikachu leads with Fake Out; Magic Bounce Espeon, a
    Curse/Rest Snorlax and a White Herb Shell Smash Blastoise.
- **Red battles only the Kanto Champion.** Oak opens Mt. Silver and the Kanto League at the
  same time (16 badges), and the level cap stays at 90 (70 before 0.8.0) until the Kanto League
  is won; at the cap a level-100 team with EVs is out of reach. Before the Kanto League Red
  now stays silent ("RED seems to be waiting for the KANTO CHAMPION."), so he is the last
  battle and the player can bring a level-100 team. Heart & Soul let him be fought after 16
  badges.
- **How hard, and is he beatable?** The battle autopilot can't prove a person's chances, but
  its numbers bound them (BALANCE.md has the details):
  - Played naively (one move per Pokémon, no switching, no items) every team at level 100
    lost all 30 tries, legendary Dragons included. Against the other bosses naive teams win
    some tries at those bosses' caps.
  - With a game plan (a counter for each of Red's Pokémon, switched in when needed) and no
    held items it lost 12 of 12. With held items and a Mega, as a player would bring, it won
    4 of 12 (`red` requires at least one win in 12 tries).
  - Two Full Restores instead of four, or no prediction AI, still lost every try; without
    the EVs naive and planned teams won some. The EVs are the biggest single factor.
- The autopilot's game-plan mode (`plan=` in emurun's autobattle, `plan` in `emu.py`) was
  written for this and is now also used for the hardest Elite Four battles and Blue, whose
  naive samples were too unreliable to require a win (Will was beaten about 1 try in 20).
  Expansion's own AI-vs-AI mode (`B_FLAG_AI_VS_AI_BATTLE`) was tried first; in this build
  the player's side stops after its first Pokémon faints, so it isn't used.
- Evidence: `red` (no battle before the Kanto League; the summit battle is `TRAINER_RED_HNS`
  and after the Sinjoh story `TRAINER_RED_POSTOBC_HNS`; Pikachu's EV Speed; the game-plan win;
  Mega Charizard Y); `validate.py` (no trainer with a higher average level, EVs on all six,
  prediction AI, more Full Restores than any other trainer).

## D28. Nothing above the level cap

- With a level cap on (LEVEL CAP NORMAL or HARD), no Pokémon the player meets or is given is
  above it (0.7.1). A player reported catching a level-12 Turtwig with DexNav at a cap of 8:
  DexNav adds a fifth of the DexNav chain to the area's level, and in 4% of searches 10 more,
  and nothing checked the cap. The player can't level past the cap, so a Pokémon above it
  could only be caught, not raised, and gave a head start the cap is meant to prevent.
- `src/caps.c`: `GetLevelWithinCap` holds a level at `GetCurrentLevelCap()` (no change with the
  cap OFF). Levels are only lowered, never raised.
- Battles where catching is off (`FLAG_NO_WILD_CATCHING`) are held at the cap too: the player
  asked for the bosses to match the level cap, and those are wild boss battles. They are Route
  41's level-100 Tentacruel (a joke for poking it three times; it heals the party after), the
  post-game wild bosses (Alola's totems at 60, the Hisuian Pokémon such as Kleavor and
  Ursaluna at 75–80, the Sinjoh Ruins' Arceus at 80 and 100: held only when met before the Kanto
  League, at 90) and the Saffron Fighting Dojo's level-1 training battles (below every cap).
- Where it applies:
  - Random encounters, fishing, Rock Smash, mass outbreaks, Wild Variety and the randomizer's
    Pokémon: `CreateWildMon` (`src/wild_encounter.c`).
  - DexNav: the search's level (shown in the search window) and the battle
    (`DexNavTryGenerateMonLevel`, `src/dexnav.c`).
  - Scripted wild battles (`setwildbattle`, berry trees, the Bug-Catching Contest's area) and
    legendaries and other event Pokémon (`seteventmon`): `src/script_pokemon_util.c` and
    `CreateEnemyEventMon` (`src/pokemon.c`). E.g. Zapdos (50) is met at 15 with no badges.
  - Roaming Pokémon (`CreateRoamerMonInstance`, `src/roamer.c`). A roamer keeps its own level
    and HP between meetings; met below its level it has at most that level's max HP, and if it
    is left unhurt its stored HP doesn't drop (`UpdateRoamerHPStatus`).
  - Gift Pokémon from `givemon` (e.g. the Cianwood Pokémon Center fisher's level-25 Tentacool,
    Mt. Mortar's Tyrogue, the revived fossils). The debug menu's Give Pokémon isn't held, so the
    play tests can still give any level.
  - Trainers (D11, D21): bosses are at the cap; other trainers' levels, after EASY's or HARD's
    scaling, are held at the cap. This also holds Steven at Sinjoh Ruins (77–79, 92–93 on the
    0.8.0 cap curve) at 90 when he is fought before the Kanto League (KNOWN_ISSUES #34).
- In-game trades keep the level of the player's Pokémon traded away, which is within the cap.
- Evidence: `level_cap_wild` (DexNav with a chain of 100, a level-50 outbreak with catching on
  and off, Zapdos, the Tentacool gift; 15 on NORMAL caps and 12 on HARD caps), `boss_levels` and
  `difficulty` for trainers.

## D29. Emerald Imperium-style level caps

- The user asked for higher level caps, as in Emerald Imperium, where the highest cap before
  the Elite Four is first beaten is 85. Heart & Soul's caps topped out at 56 for the Elite Four
  and 70 for Kanto. Emerald Imperium publishes no cap table (its site lists built-in level caps
  and a nurse that sets Pokémon to the cap), so the curve ends at that 85 and climbs to it in
  steps of 8–10 levels a badge:

  | Stage | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 (Elite Four) | Johto League won (Kanto) | Kanto League won |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | NORMAL | 15 | 24 | 33 | 42 | 50 | 58 | 66 | 75 | 85 | 90 | none (100) |
  | HARD | 12 | 21 | 30 | 39 | 47 | 55 | 63 | 72 | 85 | 90 | none (100) |
  | Heart & Soul | 11 | 16 | 21 | 25 | 31 | 36 | 38 | 45 | 56 | 70 | none |

  - The Elite Four's cap is 85 on HARD caps too: the user plays with them and asked for 85.
    Before it, HARD stays 3 levels lower. Lower caps are harder although the bosses are at the
    cap as well, because a boss's moves and evolutions don't depend on its level and the
    player's do.
  - Kanto is at 90: above the Johto League, below Red's 100 (D27). As in Heart & Soul, the Kanto
    badges don't raise it; winning the Kanto League removes the cap.
- **Bosses** are at the cap (D21), so they move with the table: `boss_teams.py` reads it from
  `src/caps.c` and writes every boss's levels.
- **Other trainers** keep their Heart & Soul party data. Their levels were made a few levels
  under Heart & Soul's caps, so at battle time `GetLevelOnCapCurve` (`src/caps.c`) maps a level
  linearly between the caps of the stages around it onto the player's table: a trainer half
  way between the 1- and 2-badge caps (16 and 21) stays half way (24 and 33). E.g. Route 30's
  2–4 stay 2–5, the Azalea Gym's 12–14 become 17–20, a Rocket Grunt's 20 becomes 31, Routes
  26–27's 42–50 become 71–80. EASY and HARD then scale them by 10%, and the cap holds them
  (D28). Without the mapping the regular trainers late in Johto would have been up to 35 levels
  below the bosses and the player. Phone rematches pick their team by Heart & Soul's levels and badges
  (`sRematchLevelCeilingByBadges`), so they come at the same points of the game as before.
  Prize money uses the party data's levels (KNOWN_ISSUES #39).
- **Wild Pokémon** keep Heart & Soul's levels, as Emerald Imperium's do: the player catches
  them low and brings them up with the Rare Candy Box or, since 0.20.0, the PC's RAISE TO LV. CAP
  (D63; Emerald Imperium has a nurse that sets a party Pokémon, and since its 1.3 every unmarked
  Pokémon in the party and PC, to the cap). They are never above the cap (D28).
- Early bosses with Heart & Soul's own teams fell behind at the higher caps. Their teams kept
  their early moves while the player's level-up moves got stronger:
  - Bugsy got an Imperium-style team (BALANCE.md): the naive test line had beaten Heart & Soul's
    team 19 times in 20.
  - Whitney keeps Heart & Soul's team and moves, now with held items: without them the same
    line won 13 of 20.
  - Li and the first rival keep Heart & Soul's teams; Falkner and Eusine got six-Pokémon
    teams with the other bosses (D30).

## D30. Six-Pokémon bosses and route mini-bosses

- The user asked for most big boss battles, especially the Gym Leaders, to have six Pokémon, and
  for strong trainers with competitive teams on the routes, as in Emerald Imperium (its route
  mini-bosses).
- **Six Pokémon** (`boss_teams.py`) for every Gym Leader (Falkner, Bugsy, Whitney and Morty
  were at 3, 4, 4 and 5; Chuck, Jasmine and Pryce as the 5th Gym at 5), the rival from his
  second battle on (4–5 before), the Rocket executives in all their battles (Proton at the
  Slowpoke Well 3, Petrel and Ariana 4–5) and Eusine (3).
  - Falkner keeps Heart & Soul's Pidgey, Rookidee and Noctowl and adds Magic Bounce Natu, Gale Wings
    Fletchling and Prankster Murkrow; Bugsy adds Butterfree and Yanma, his Spinarak now an Ariados,
    with new sets (BALANCE.md); Whitney Furret and Girafarig; Morty Mimikyu; Proton Golbat, Grimer
    and Raticate; the rival Haunter and Magneton (Azalea), Haunter (Burned Tower), Alakazam
    (Goldenrod Underground); Petrel Golbat and Houndoom, then Toxapex; Ariana Liepard and Gyarados,
    then Skuntank; Proton at the Radio Tower Toxicroak. Eusine has a rain team (Drizzle Politoed,
    Thunder from Electrode and Lanturn) instead of Heart & Soul's three with 2 IVs.
  - Unchanged: Li (three, before the first Gym), the first rival battle (his starter, just after
    the player gets theirs) and the Kimono Girls (one Eeveelution each, five battles in a row).
- **Route mini-bosses** (`ROUTE_BOSSES` in `boss_teams.py`): 28 existing route trainers, 16 in
  Johto and 12 in Kanto, have competitive teams like the bosses': a held item, nature, ability
  and four chosen moves on every Pokémon, themed by the trainer's class (a Hiker's Rock and
  Ground types, a Swimmer's rain team, a Psychic's Psychic types), with the boss AI.
  - They are bosses for the level code (D21): at the level cap. Their stage is the earliest
    point their route can be reached, set low where it isn't certain (Route 26 and 27 can be
    reached with Surf before the 8th badge), so a mini-boss is never above the player's cap and
    is raised to it when met later.
  - Team size grows with the stage: 3 before the first badge (Routes 30 and 32), 4 on Routes 34
    to 39, 5 in the rest of Johto, 6 on Routes 26, 27 and 45 and in Kanto.
  - Chosen from trainers without phone rematches (whose later teams would still be Heart &
    Soul's) and without double battles, one per route: Route 30 Mikey, 32 Roland, 34 Kate, 35
    Bryan, 37 Greg, 38 Valerie, 39 Eugene, 40 Simon, 41 George, 42 Benjamin, 43 Ben, 44 Cybil, 45
    Kelly, 47 Devin, 26 Jake, 27 Blake; in Kanto Route 1 Quinn, 3 Otis, 8 Dwayne, 9 Tim, 10
    Robert, 11 Herman, 12 Stephen, 13 Bret, 15 Colette, 18 Boris, 20 Lori, 25 Kevin.
  - Their names, places and lines are Heart & Soul's; only the teams changed.
- `validate.py` checks them like the bosses (moves, abilities, levels at the stage's cap); it now
  reads a form's learnset from its base species when the form has none of its own (Mimikyu).
- Evidence: `route_bosses` (every mini-boss's team size, its lead's and ace's levels at the cap,
  and a battle against the prepared six to a result), `boss_levels`, `bosses_m3`, `bosses_m4`,
  `bugsy` and `whitney` for the six-Pokémon bosses.

## D31. DexNav in caves and on water

- The user reported two DexNav problems in caves:
  - In Dark Cave DexNav said "It's too dark to search for a Pokémon!" even after Flash. DexNav
    doesn't search while the flash level is above 0, and Flash only brought it down to 1, the
    widest lit circle (Heart & Soul kept Emerald's Flash). Dark Cave's two maps are the only
    ones that need Flash.
  - In a lit cave the Pokémon "ran away": the expansion's DexNav moves it to another tile, up to
    twice, when the player comes within 2 to 4 tiles in a cave or on water.
- **Flash lights the whole cave**, as in Gold, Silver and Crystal. The Flash script animates to
  flash level 0, full brightness (the light spreads 4 pixels a step, so it takes about as long
  as the old circle), and a cave entered while Flash is in use is fully lit
  (`SetDefaultFlashLevel`).
  - Relaxing DexNav's check instead wasn't enough: outside the lit circle only text boxes are
    drawn, so DexNav's icons and the rustling spot would have been hidden.
  - A save made in Dark Cave after Flash with 0.8.0 or earlier holds flash level 1; it continues
    fully lit (`CB2_ContinueSavedGame`).
  - DexNav's detector for hidden Pokémon has the same darkness check, so it works after Flash
    too (not play-tested). Battles in Dark Cave after Flash open with the cave transition, not
    the dark one.
- **The Pokémon stays on its tile** in caves and on water, as in grass: the move is removed
  (D19 removed the sneaking rules).
- Evidence:
  - `dexnav_caves`, in Dark Cave: DexNav is too dark before Flash. Flash from a Cyndaquil's
    party menu brings the flash level to 0, and DexNav searches. A save made there with flash
    level 1 continues at 0, and DexNav searches.
  - `dexnav_caves`, in Union Cave 1F: the DexNav Geodude stays put, the battle starts, and it is
    caught.
  - `dexnav_surf`: in New Bark Town the DexNav Tentacool stays put while the player surfs up to
    it.
  - On the 0.8.0 ROM both tests fail at those steps: DexNav is too dark after Flash, and the
    Geodude and the Tentacool move away.
- The play tests' path finding (`walkto ... path`) now follows the target's elevation, so a walk
  on a cave floor doesn't route through water.

## D32. Fast Egg hatching

- The user asked for fast Egg hatching. An Egg cycle now passes every 8 steps
  (`P_EGG_CYCLE_STEPS`, `src/daycare.c`) instead of every 256 (Heart & Soul, as Gen 3): 32 times
  faster. An Egg hatches after its species' egg cycles plus one: a Togepi Egg (10 cycles) in
  about 90 steps, a starter's (20) in about 170, a Dratini's (40) in about 330. Flame Body,
  Magma Armor and Steam Engine still halve that.
- The Day-Care still makes Eggs at Heart & Soul's pace (a chance every 256 steps).
- Evidence: `egg_hatch` (a Togepi Egg from the debug menu hatches during a 126-step walk; 97
  steps here; with 256 steps a cycle, on the 0.8.0 ROM, the same walk doesn't hatch it).

## D33. Rare Candies several at a time

- The user found giving Rare Candies clunky, and the music stopped every time: each candy played
  the level-up fanfare, which pauses the map music, then waited for it, and showed two stat
  pages. Emerald Imperium 1.3 removed the stat pages after its Infinite Candy "so less mashing
  of A is required" ([changelog](https://pokemonemeraldimperium.com/changelog/)); the user
  pointed to Radical Red, whose exact Rare Candy behaviour no source documents, so this follows
  the user's description (faster, music on) and the later games' "how many?" choice.
- With `I_QUICK_RARE_CANDY` (`include/config/item.h`, `src/party_menu.c`):
  - After the Pokémon is chosen, the party menu asks "How many will you use?" with the count
    ("×010") beside it: at first all the candies up to the level cap (or the bag's count, if
    lower); UP/DOWN change it by 1, LEFT/RIGHT by 10, A uses them, B goes back to choosing a
    Pokémon. With one level left there's no question.
  - They are used at once: one message ("... was elevated to Lv. N."), a short sound
    (`SE_EXP_MAX`) instead of the fanfare, so the map music goes on, and no stat pages.
  - The moves of every level passed are still offered in order, then the Pokémon evolves; the
    party menu stays open for the next Pokémon. At the cap a candy gives no level, but a
    Pokémon that can evolve still does (Heart & Soul's behaviour), so a second stage needs one
    more candy.
  - Exp. Candies get the same message, sound and missing stat pages, one at a time.
- Evidence: `rare_candy` (Magikarp: 10 at first, 9 with DOWN, used at once with no fanfare,
  then one more with no question; B uses none; Caterpie: 10 at once, Bug Bite on the way,
  Metapod, then Butterfree with one more candy at the cap), `qol_items` (the cap stops them).

## D34. The L menu, and a start menu that fits

- The user's start menu ran off the bottom of the screen. With the Pokédex and the Pokégear it
  had nine entries (POKéDEX, DEXNAV, POKéMON, BAG, POKéGEAR, the player, SAVE, OPTION, EXIT);
  the window starts on the second tile row and takes two rows an entry plus its frame, so the
  20-row screen has room for eight, and EXIT and the frame's bottom were off it. The DexNav
  entry (D13) was the ninth. The user asked for Emerald Imperium's L button menu instead, "with
  all the options available without having to go in the bag".
- What Imperium's L menu has, from its guides and changelog: the DexNav, the Infinite Repel and
  the PokéVial are "accessed by pressing the L button", and it can "access your PC instantly,
  change the time of day, set yourself to always run, or change the Pokémon you have following
  you" ([Retro Dodo](https://retrododo.com/pokemon-emerald-imperium-cheats/)); 1.3 made the whole
  PC available from the L menu's "PC" and added a NuzVial, and in 1.2 L or START cancels a
  DexNav search "which will not break a DexNav chain"
  ([changelog](https://pokemonemeraldimperium.com/changelog/)); its Stat Editor edits EVs and
  IVs, and with Minimal Grinding on it "can only change IVs" and "cannot change EVs"
  ([features](https://pokemonemeraldimperium.com/features/)). The user's screenshot showed
  PokéVial, PC, DexNav, Time and Stats, then Repel, Follower and Auto Run in green. As with
  everything from Imperium (D2), this is our own code.
- **L in the field** opens it (`src/l_menu.c`): on the left POKéVIAL, PC, DEXNAV, TIME, STATS,
  BOSSES (since 0.21.0, D65), then the REPEL, FOLLOWER and AUTO RUN switches with ON or OFF, green
  when on; nine entries, which fill the screen; at the top right
  the clock and the time of day. B or L closes it. It opens once you have a Pokémon, not where
  the start menu is cut down (link rooms, the Safari Zone, the Bug Catching Contest, the Battle
  Pike and Pyramid), and not with BUTTON MODE L=A, where L is the A button.
  - POKéVIAL heals the party like the key item (fainted Pokémon stay fainted in a Nuzlocke, so
    there is no separate NuzVial).
  - PC is a Pokémon Center's whole PC (SOMEONE'S PC, the player's PC with item storage,
    CHALLENGES, and the HALL OF FAME after the League), with nothing on the map to light up.
  - DEXNAV is the DexNav, gone from the start menu; B in it comes back to the L menu, and on a
    map without wild Pokémon it says so. Pressing L during a search ends it, as START does, and
    keeps the DexNav chain.
  - TIME asks for MORNING, DAY, EVENING or NIGHT and moves the clock **forward** to 8:00 AM,
    12:00 PM, 6:30 PM or 8:00 PM: the same day if that time is still ahead, otherwise the next
    day. Those are the times each one shows best (`UpdateTimeOfDay` blends night into morning
    until 8:00, and the hour before evening and night). The clock never goes back, so berry
    trees and daily events only see time pass; Imperium documents its time changer no further.
    Choosing the time of day it already is changes nothing. Then the map reloads where the player
    stands (as the debug menu's time change does), surfing or biking as before, so its light,
    the Pokémon seen by day or by night (`FLAG_DAY_POKEMON` / `FLAG_NIGHT_POKEMON`) and the
    time-based people and events follow at once. The DexNav chain is kept; anything else a map
    reset resets on re-entering (moved boulders, temporary flags) resets too.
  - STATS is the Training Kit's menu, now NATURE, ABILITY and **IVs & EVs**, Imperium's Stat
    Editor: a window with the IV, EV and stat of each of the six, the nature's raised and
    lowered stats in red and blue, Hidden Power's type, and the EVs used. The d-pad picks an IV
    or an EV; A changes it (UP/DOWN by 1, going round, LEFT/RIGHT by 10), A keeps it, B puts it
    back; START sets every IV to 31; B leaves. EVs stay within 252 a stat and 510 in all, and
    editing an IV clears that stat's Hyper Training. With Minimal Grinding on (the default, D3)
    every Pokémon battles at 31 IVs and 0 EVs anyway, so, as in Imperium, the EVs are locked
    (grayed, LEFT/RIGHT stay on the IVs) and the IVs only set Hidden Power's type. Like the
    other tools it is there from the start (D10); the Training Kit in the bag opens the same menu.
  - REPEL is the Infinite Repel, FOLLOWER the setting of the party menu's FOLLOWER (and the
    options' follower setting), AUTO RUN that of OPTION > AUTORUN.
- **The start menu** keeps Heart & Soul's entries without DEXNAV: eight at most, which fit.
- Not included: a Rare Candy entry (Imperium keeps its Infinite Candy in the bag too).
- Save compatibility: nothing new is saved. Saves from older builds get the key items when
  they are loaded (D10), so their L menu is complete.
- Evidence: `l_menu` (eight start menu entries without DEXNAV; the L menu's entries and
  switches, B and L close it, no menu with L=A; the PokéVial heals and cures; the PC opens the
  Pokémon Storage System; AUTO RUN changes walking into running), `l_menu_time` (the clock
  moves forward, the same day or the next; light, time of day and day/night Pokémon follow; the
  DexNav chain is kept; still surfing on the same tile), `stat_editor` (with Minimal Grinding off:
  IV and EV changes in the stats, going round, undo, the 510 limit), `stat_editor_mgm` (EVs
  locked, the IVs in battle), `dexnav` (L ends a search and keeps the chain; every DexNav test
  opens it from the L menu), `old_save_test.sh` (the L menu complete on a Heart & Soul save).

## D35. Emerald Imperium's abilities and movesets

- The user asked to "mirror the movesets and abilities from emerald imperium". Imperium takes its
  Pokémon data from Radical Red: its documentation sends players to the Radical Red dex for
  Pokémon information, and its list of changes is written as "Differences from Radical Red", "as
  this game is heavily inspired by it" ([New Mega Evolutions](https://pokemonemeraldimperium.com/new-mega-evolutions/)).
  So Crystal Imperium mirrors Radical Red's abilities and moves, with Imperium's documented
  changes on top.
- **Source.** The Radical Red dex's data file ([JwowSquared/Radical-Red-Pokedex](https://github.com/JwowSquared/Radical-Red-Pokedex)
  `data.js`, SHA-256 `04c9dc94…5596df9`), read by `tools/crystal_imperium/imperium_species.py`.
  The file isn't kept in this repository; what the script writes is. It is design data (D2):
  which abilities and moves each species has, not code or assets.
- **What it writes**, for the 1,244 species and forms both games have:
  - every species' three ability slots (`species_info/imperium_abilities.h`: 491 species whose
    abilities change; the others already had Radical Red's ability for each slot, or their
    lists differ only where the game falls back to another slot, as a Mega's empty slots do);
  - the level-up moves, evolution moves included (`level_up_learnsets/imperium.h`: 1,098
    learnsets; Heart & Soul's Gen 7 ones, `gen_7.h`, for the rest);
  - the Egg Moves (`egg_moves_imperium.h`: 415 lists).
  `P_IMPERIUM_SPECIES_DATA` in `include/config/pokemon.h` switches them on. The ability lines
  override the species table at its end (`-Woverride-init` is silenced for it). ROM: +896 bytes.
- The data file lists the hidden ability first: Bulbasaur is "Chlorophyll, Overgrow, —" and
  Geodude "Sand Veil, Rock Head, Sturdy". Every species checked fits [hidden, 1st, 2nd].
- **Radical Red's own content isn't in this engine:**
  - 11 abilities it made (Feline Prowess, Striker, Fatal Precision, Sage Power, Bone Zone, Bull
    Rush, Quill Rush, Self Sufficient, Blazing Soul, Phoenix Down, Bad Company). That slot keeps
    one of the species' Heart & Soul abilities not already in its list: Typhlosion has Flash
    Fire and Blaze for Radical Red's Flash Fire and Blazing Soul.
  - 6 moves it made (Aqua Fang, Draco Barrage, Soul Robbery, Forbidden Spell, Sonic Slash, Dark
    Hole) are left out of the learnsets. Since 0.13.0 the engine has them (D39).
  - 43 forms it made (its Sevii forms, the Megas of Butterfree, Machamp, Kingler, Lapras, Snorlax
    and other Gigantamax Pokémon, Primal Dialga, Surfing and Flying Pikachu, Chillet). Emerald
    Imperium's own Megas are in since 0.16.0 (D58).
  - Names cut to its 12 letters are matched to the full ones: Disarm Cry (Disarming Voice),
    Drain Kiss, Crafty Guard, Flower Guard, Prism Laser, Inferno Parade, Neutralize Gas,
    Wandering Soul, WaterCompaction, ThermalExchange, Electromrphosis, SupremeOverlord,
    OrichalcumPulse. Abilities that share a Radical Red ID work the same there, so they map to
    the official one; its Valiant Shield ("Raises Defense on entry") is Dauntless Shield.
- **Imperium's changes**, from its list: Torchic, Combusken and Blaziken get Blaze and Early
  Bird without Speed Boost (its third, Striker, isn't in the engine, so they have no hidden
  ability rather than Speed Boost); Blaziken learns Thunderous Kick at 64; Latios and Latias
  learn Memento and Healing Wish at 71, not 61; Urshifu learns Wicked Blow or Surging Strikes
  on evolving; Alolan Marowak has Battle Armor instead of Bone Zone. Its TM-only changes
  (Jirachi's Moonblast, Dragapult's Shadow Claw, Galarian Moltres's Trick Room) don't apply
  (they do since 0.13.0, D39, as does "Dusclops/Dusknoir get access to Amnesia", missed here).
- **Kept:** an ability a form change needs stays (`form_change_tables.h`). Radical Red gives
  Silvally Battle Armor, but here its Memories change its type only with RKS System, so all
  Silvally keep their abilities. Gigantamax and cosmetic forms that had their base form's
  abilities and level-up moves follow its new ones (Unown's letters, Vivillon's patterns).
- **Not mirrored:** TM and tutor compatibility (Crystal Imperium's TM list is its own, D22, and
  Radical Red's has 128 TMs; mirrored since 0.13.0, D39), base stats and types (not asked for). Engine limits: a level-up
  list holds 40 moves and an Egg Move list 19 (the Day-Care's buffer), so Farfetch'd keeps 19 of
  its 20 Egg Moves.
- **Trainers.** Fifty trainer Pokémon had an ability their species no longer has, which the
  engine would silently swap for slot 0 (`validate.py` checks this). Each now has the ability in
  the slot its old one had, which is what happens to a player's Pokémon: Falkner's Pidgey goes
  from Big Pecks to No Guard, the rival's Golbat from Inner Focus to Infiltrator, Blaine's
  postgame Blaziken from Speed Boost to Blaze. `boss_teams.py` has the same changes. Bosses list
  their moves; other trainers get the last moves of their new learnsets.
- **Save compatibility.** A Pokémon keeps its ability slot, so a saved Pokémon has its species'
  new ability for that slot (a Pidgey with Keen Eye now has Frisk). Known moves stay, and new
  ones come from the new learnsets.
- Evidence: the built ROM's species table read back (Pidgey "Frisk, —, No Guard" with Radical
  Red's moves; Cyndaquil "Blaze, —, Flash Fire" with Fury Swipes first among its Egg Moves);
  `validate.py`; `imperium_species.py --check`; the whole play-test suite on both emulators.

## D36. A TM clerk in every Poké Mart

- The user asked to "add someone to every pokemart that you can buy progressive tms from".
  Emerald Imperium sells TMs at $100 from vendors in its towns, stronger ones further on: seven
  in Dewford after its first Gym, then the Mauville Game Corner's 23, then Lavaridge's Ice Beam,
  Thunderbolt, Flamethrower, Sludge Bomb, Energy Ball, Dark Pulse and Hyper Voice after its third
  Gym ([PokéMarts guide](https://pokemonemeraldimperium.com/pokemarts-guide/)).
- **Where.** Every Poké Mart (Cherrygrove, Violet, Azalea, Ecruteak, Olivine, Blackthorn,
  Viridian, Pewter, Cerulean, Vermilion, Lavender, Saffron, Fuchsia) has a TM clerk at (2,2),
  behind the counter next to the clerk, talked to across it. The Indigo Plateau's shop has one at
  (11,10). The Goldenrod Dept. Store 5F and Celadon's 3F TM counter sell the same lists. Violet's
  clerk (D22) now sells them too, from the start, and still gives its four TMs once with the
  Zephyr Badge. Mahogany's shop has no clerk: it sells evolution items and has no free spot
  behind its counter.
- **What.** One shop (`EventScript_TMShop`, written by `tools/crystal_imperium/tm_list.py`)
  with a list for every badge count. From the start come status moves and moves below 70 power,
  with Heart & Soul's own 5F stock (71 TMs; since 0.25.0's move power, D74, 69 and 113 with the 1st). Then one band a badge: multi-hit and variable-power
  moves and 70–79 power with the 1st (115); strong setup and hazard moves and 80–89 with the 2nd
  (155); 90–99 with the 3rd, as Imperium's Lavaridge vendor (173); then 100–109 (178),
  110–119 (181), 120–129 (191), 130 and more (196), and Explosion and Misty Explosion with the
  8th (all 198). That is earlier than D22's tiers (3, 6 and 8 badges): Thunderbolt at 3 badges
  instead of 6, Close Combat at 6 instead of 8. ¥100 each, as before.
- A TM the player has shows OWNED instead of its price. SOLD OUT ran into the longest names
  ("TM01 FOCUS PUNCH"). (Until 0.14.2: since then such a TM isn't on the list at all, D43.)
- Evidence: `tm_clerks` (Cherrygrove with no badges 71, Azalea with two 155, Pewter with eight
  198 and a purchase, Indigo Plateau 198), `tm_shop` (Goldenrod 5F: 71, 115, 173, 191, 198, the
  badge count deciding), `tm_clerk` (Violet: 71 before the badge, then the gift once and 115).

## D37. Emerald Imperium's cheat codes at the NES

- The user asked for Imperium's codes: "I could also punch codes into the nes and get things
  like MEGA gets you all the mega stones". In Emerald Imperium, "cheat codes can be entered by
  talking to the GameCube in either the Player's house or the Rival's house": DexAll, CaughtAll,
  EZCatch, Mega, ShinyS, MaxMoney, Mono and ShinyR, with the aliases Dxa, Cal, Ezc, Shs, Mmy and
  Shr ([Imperium docs](https://drive.google.com/drive/folders/1auRPBg8Ts50NByIskMy6b2XHnmNqIKtV),
  "Cheat Codes"). Imperium's code isn't used (D2); the codes and what they do come from its docs.
- **Where.** The NES in the player's room in New Bark Town (`data/scripts/cheat_codes.inc`):
  "{PLAYER} turned on the NES. Enter a code?" YES opens the pokeemerald-expansion code naming
  screen (`special EnterCode`, 11 characters). NO keeps the NES's old line ("…Okay! It's time
  to go!"). Case and spaces don't matter; anything else is "Nothing happened…".
- **The codes** (`src/cheat_codes.c`):
  - **MEGA**: the Mega Ring if the player hasn't got it (from the third badge, the Goldenrod Mega
    Specialist then goes straight to his shop), and one of each of the 47 Mega Stones whose Megas
    this game has (70 since 0.16.0, D58; D9: the Specialist's full stock), only those not already
    in the Bag or the PC.
    If the Bag and PC are full, it says how many didn't fit, and entering MEGA again brings them.
  - **MAXMONEY** / MMY: money to the maximum (¥9,999,999).
  - **CAUGHTALL** / CAL: every Pokémon seen and caught in the Pokédex, and the National Pokédex
    on, so they show.
  - **EZCATCH** / EZC: switches EASY CATCH (D12's option, on by default) off or on.
  - **SHINYS** / SHS: switches shiny starters. PROF. ELM's three Poké Balls then all hold shiny
    Pokémon (the starter preview's shiny roll, `ScrCmd_showmonpic`, always comes up shiny).
    Before the first Pokémon only.
  - **MONO**: a menu of 15 types (or OFF). PROF. ELM's three Poké Balls then hold that type's
    Pokémon, Imperium's lists from its 1.3 changelog: Fighting Mankey, Machop, Timburr; Flying
    Hoppip, Fletchling, Rookidee; Poison Budew, Venipede, Koffing; Ground Trapinch, Geodude,
    Wooper (Imperium has Tympole, which is Water only until Palpitoad here); Rock Rolycoly, Alolan Geodude, Nacli; Bug Grubbin, Blipbug, Scatterbug; Ghost
    Gastly, Litwick, Duskull; Steel Tinkatink, Honedge, Klink; Electric Pichu, Shinx, Mareep;
    Psychic Hatenna, Solosis, Gothita; Ice Snover, Swinub, Spheal; Dragon Bagon, Gible, Dratini;
    Dark Pawniard, Galarian Zigzagoon, Sandile; Normal Whismur, Lillipup, Smoliv; Fairy Cottonee,
    Igglybuff, Impidimp (Fire, Water and Grass have no list there either). Before the first
    Pokémon only. The rival keeps the Johto starters (as with the generations of D61, which MONO
    overrides).
  - **SHINYR** / SHR: the roaming Pokémon shiny, those roaming now and those to come.
  - **DEXALL** / DXA: Imperium's switch for showing every Pokémon in the DexNav. Here the DexNav
    always does (D18), so the NES says so.
- Imperium's other two default codes, SO2Toxic (the care packages, D16) and Woyaopp (Rare
  Candies: the Rare Candy Box, D10), are on from the start here too.
- **Saves.** `FLAG_CODE_SHINY_STARTERS` and `FLAG_CODE_SHINY_ROAMERS` (extended content flags
  84 and 85) and `VAR_MONO_STARTER_TYPE` (0x40FB), all unreferenced before.
- **Bag space.** The 47 Mega Stones take 47 of the items pocket's 236 slots (70 since 0.16.0,
  D58), beside the care packages' 172 kinds (D16). Like the packages, MEGA leaves 20 of them free
  for the story's gifts while the PC (50 slots) has room, and nothing is lost: what fits nowhere
  comes with the next MEGA.
- Evidence: `cheat_codes` (types each code on the keyboard: a wrong code, MEGA twice (47 stones,
  70 since 0.16.0, then none), MMY, CAL, EZCATCH and EZC, SHINYR, DXA, NO; MONO and SHS refused
  once the player has a Pokémon; then SHINYS and MONO with Dragon, and PROF. ELM's middle Poké Ball
  holds a shiny Gible).

## D38. Faster battles

- The user: "the battling feels a little clunky, can you speed it up a bit". Emerald Imperium
  documents no battle-speed feature (its text one is "Hold R to speed through NPC dialogue",
  [Imperium features](https://pokemonemeraldimperium.com/features/)). The Archipelago Emerald
  build is a precedent for the kind of change: battle pauses "shorter by 62.5%" and the opening
  slide "at double speed"
  ([Archipelago rom changes](https://git.hollymcfarland.com/monorail/Archipelago/src/commit/e33ea0147bd19bcf4b03bb2cd25ff1d18aaa89f8/worlds/pokemon_emerald/docs/rom%20changes.md)).
- **Measured first** (the new `trace` command of `tools/emurun` prints the battle's main function,
  each battler's controller and the battle script's position on every frame they change). In
  0.12.0, a trainer battle against one Lv 4 Pokémon, pressing A whenever the game waited, took
  1,518 frames (25 s), 704 of them before the first menu:
  - FAST INTRO (Heart & Soul's option to skip the slide-in) was off: 152 frames of slide.
  - The Pokémon sent out plays its own animation and the intro waits for it: TYPHLOSION's took
    129 frames. The intro also waited for its cry to end.
  - The battle script ran one command a frame: about 15% of a turn was bookkeeping with nothing
    on screen.
  - A hit Pokémon blinks for 32 frames; after a knockout the battle waits for the winner's own
    animation (68 frames for TYPHLOSION); a trainer slides in at 2 pixels a frame.
  - FAST BATTLES (on by default) already skipped the pauses after messages, but a message ending
    in a prompt ("fainted!", "gained Exp. Points!", "You got ¥… for winning!", "You are challenged
    by…") stopped the battle until a button was pressed.
- **Always** (no visual change; `src/battle_main.c`, `src/battle_controllers.c` and the player's and
  opponent's controllers):
  - The battle script's commands run back to back while each finishes at once. A command that
    waits (for a controller, a message or a pause) still ends the frame, as does one that ends the
    action, the turn or the battle.
  - The intro and the switch-ins no longer wait for the cry to end: a task turns the music back up
    when it does, as Game Freak's code already did for the player's switch-ins.
  - **The battle's menus.** The game stood still while it drew them. Measured with the play-time
    counter (it counts the frames whose work the main loop finished) and a CPU profiler added to
    `tools/emurun` for this (`profile`, `profile.py`): 8 frames after FIGHT, 4 before each turn's
    action menu, 5 after B from the moves. The BW battle UI's action box and move boxes were
    copied pixel by pixel (`BlitBitmapRect4Bit`, 40% of the time after FIGHT), and the moves'
    screen decompressed the whole text box tilemap each time. Rectangles of whole tiles are now
    copied a tile row (8 pixels, one word) at a time (`src/blit.c`, for every screen): the same
    pixels as Game Freak's routine on 2,000,000 random rectangles, and the menus' screenshots are
    identical. The move box copies the tilemap from an uncompressed copy (4 KB of ROM). The moves
    take input 5 frames after FIGHT (10 before), each turn's action menu comes 4 frames sooner,
    B from the moves pauses 1 frame; what remains is printing the moves' names and PP.
- **With FAST BATTLES on** (`IsFastBattleOn`; HnS's option, on by default):
  - The intro (Poké Balls thrown, Pokémon sent out), battle animations (moves, stat changes,
    status, Poké Balls) and the Pokémon's own animations (sent out, after a knockout) play at
    double speed: `BattleMainCB2` runs a second step of the battle, its sprites and its tasks,
    without the frame's button presses (the rest of the frame, its text printers and tasks, still
    gets them: D40). Not while the player chooses an action: a Pokémon's own
    animation can outlast its switch-in, and the menu (its cursor, the bouncing health box, the
    input handler) keeps the usual speed. Text prints at the TEXT SPEED chosen, and palettes fade
    at their usual speed: a hardware fade counts its end in a one-bit field cleared at VBlank,
    and a second `UpdatePaletteFade` in a frame wrapped it to zero, so the fade never ended (the
    first build hung on Tailwind's sky; `falkner` found it).
  - A hit Pokémon blinks twice instead of four times (16 frames), the HP bar moves two steps a
    frame, and trainers slide in and away twice as fast.
  - **From choosing a move to the Pokémon moving** (the user's follow-up: "It's more so when you
    pick a move and the Pokemon move that it's more clunky in battle"). "X used Y!" is printed
    at once instead of letter by letter, and stays up during the animation (`src/battle_message.c`,
    `STRINGID_USEDMOVE` only; it fits the box's two lines, so it never has a prompt to wait at).
    A move's animation no longer waits for the last sound effect to end (`IsBattleSEPlaying`, up to
    30 steps in 0.12.0, typically between one Pokémon's hit and the next one's move); the
    animation's own sounds take over. Nor does an animation's end (`Cmd_end`, `src/battle_anim.c`,
    which waited up to 90 frames for the animation's last sound): with its pictures at double
    speed, a stat change's sound outlasted its arrows by 27 frames, and the battle waited for it
    before "fell!". The sound plays on under the next message; contests keep the wait. Traced on mGBA (TYPHLOSION's Swift against Whitney's first
    Pokémon, which used Charm): from the frame the move is chosen to its animation, 15 frames
    (0.12.0: 46); from the opponent's "used" message to its animation, 7 frames (0.12.0: 45).
    The 15 left were the turn's own steps (each battler's choice confirmed, the turn order, the
    move's first checks), a frame or so each: D40 runs them in 3.
  - A battle message's prompt goes on by itself after 49 frames (`NUM_FRAMES_AUTO_SCROLL_DELAY`);
    A or B goes on at once, as before. A trainer's words (win and lose texts, the speeches before
    a last Pokémon) still wait for the player, and so do the Bag and party menus opened from the
    battle (`gTextFlags.autoContinuePrompt`, battle screen only).
  - The option's descriptions say so ("No pauses after messages, and battle animations at double
    speed").
- **FAST INTRO** is on for a new game. Saves from before 0.13.0 get FAST INTRO and FAST BATTLES
  turned on once (save version 6, `src/save.c`); both can be turned off again in START > OPTION >
  BATTLE.
- Link and recorded battles keep Game Freak's timing (one command a frame, single steps, cries
  waited for, prompts waiting), as does pokeemerald-expansion's test runner.
- Not changed: sounds and cries play in real time; every other message prints at the TEXT SPEED
  chosen (FASTER is nearly instant). The opponent's AI (D20) thinks once a turn, before the
  action menu: about 9 frames against a trainer with six Pokémon, most of it working out the
  damage of each move its party could use (pokeemerald-expansion's design; the profile shows no
  single slow step to cut). BATTLE SCENE OFF (START > OPTION, first page) skips move animations
  altogether.
- Results (mGBA): the trainer battle above takes 968 frames, 36% less (first menu after 440
  frames, 0.12.0: 704); with no button pressed, the battle now runs from "Try Battle" to the
  trainer's defeat text by itself. A turn against Whitney (Swift, then Charm, back to the action
  menu) takes 254 frames from choosing the move (0.12.0: 489); Charm's stat drop takes 46 of
  them (74 while its animation still waited for its sound).
- Evidence: `battle_speed` (new game defaults; the first menu with no button pressed; the battle
  runs to the defeat text, which waits for A; with FAST BATTLES off the intro's message waits
  again), `battle_anims` (every move from 1 to the last, Z-Moves and Max Moves aside, used once at
  double speed: each gets back to the action menu or ends the battle), the old-save test (both
  options on after Continue), and the rest of the play tests at the new speed.
- **Tests.** The harness's soft walks let go of the d-pad when a battle starts (they kept walking
  into the battle's menu once the intro stopped waiting for A), and tests that pressed A through
  the intro wait for the action menu instead (`wait_action_menu`).

## D39. Emerald Imperium's and Radical Red's move pools

- The user: "Also make the move pool and learnsets for the Pokemon like emerald imperium and
  radical red". Level-up moves and Egg Moves are Radical Red's since 0.11.0 (D35). The rest of a
  move pool is the TM and tutor moves a species learns, and Radical Red has six moves of its own.
  Emerald Imperium sends players to the Radical Red dex for Pokémon information
  ([Imperium documentation](https://pokemonemeraldimperium.com/documentation/)), has "Move-tutor
  moves converted to TMs" ([Imperium features](https://pokemonemeraldimperium.com/features/)),
  and lists its differences from Radical Red
  ([New Mega Evolutions](https://pokemonemeraldimperium.com/new-mega-evolutions/)).
- **TM and tutor compatibility.** `imperium_species.py` also writes
  `src/data/pokemon/imperium_teachables.json`: the 182 moves Radical Red teaches by TM or tutor,
  and the ones each species learns there, for 1,100 teachable learnsets. As for level-up moves, a
  list takes the data of the first species using it that Radical Red has: Deoxys-Normal's list is
  Radical Red's "Deoxys", and Terapagos's (shared by its forms) the Terastal Form's, the only one
  Radical Red has; only white-striped Basculin isn't in it. A form whose Radical Red list differs
  from its base form's needs a list of its own: female Basculegion has one now (Radical Red
  teaches it five moves fewer), and `make_teachables.py` gives a form without official data its
  base species'. The forms that share a list but that Radical Red teaches a few more moves (Rotom's
  appliance forms: Hydro Pump for Rotom-Wash...; Origin Dialga and Palkia; the Cosplay Pikachus)
  can't be obtained in this game, where nothing gives their items; `--report` lists them.
  `make_teachables.py`, which writes the teachable learnsets at build time, applies it with
  `P_IMPERIUM_SPECIES_DATA`:
  - For a move Radical Red teaches by TM or tutor, Radical Red decides. TYPHLOSION gains Aura
    Sphere and Mystical Fire, and loses Body Slam, Fire Fang, Iron Head, Shadow Ball and Zen
    Headbutt, which Scarlet and Violet's TMs teach it (and Gen 3's tutors Body Slam).
  - The other TMs and tutor moves (61: Hyper Beam, Frustration, Heart & Soul's tutors...) follow
    the official rule as before: a species learns one if it does in any official game.
  - An HM move stays teachable to a species that learns it in an official game too: Radical Red's
    HM lists leave out 136 such cases, mostly newer forms (Alolan Geodude's Rock Smash, Galarian
    Slowking's Strength). Using HMs in the field doesn't depend on it (D23).
  - Radical Red's TM and tutor moves that are neither TMs nor tutor moves here become tutor moves,
    which the move relearner teaches: Celebrate, Cosmic Power, Dark Hole, Draco Barrage, Hone
    Claws, Toxic Spikes and Uproar (67 tutor moves, 60 before). The tutor list is now written
    for the build's own TM list (`--build`, as the teachable learnsets are).
  - **Dark Hole and Draco Barrage wait for the postgame.** They are Imperium's TM161 ("Post game")
    and TM171 ("Post game Mart at the Battle Frontier"), per its
    [TM guide](https://pokemonemeraldimperium.com/all-tms-and-hms-location-guide/), and the
    relearner offers every tutor move from the start: a 100-power move with a 40% chance of sleep
    would come a whole game early. The relearner lists them once `FLAG_SYS_GAME_CLEAR` is set
    (the first Hall of Fame). As tutor moves rather than TMs they keep the TM numbers of D22. The
    Pokémon that learn them by level (Darkrai 81, Hydreigon 85...) do so at any time.
  - Imperium's changes: Jirachi learns Moonblast, Dragapult Shadow Claw and Galarian Moltres
    Trick Room. "Dusclops/Dusknoir get access to Amnesia": no TM or tutor teaches Amnesia in
    either game, so it is a level 1 move, which the relearner teaches at any time.
  - 1,059 of the 1,100 teachable learnsets change; 60,692 entries become 60,996.
- **Radical Red's own moves**, after the official ones (`include/constants/moves.h`: no saved
  move number changes, and Metronome, which calls official moves only, doesn't call them), with
  the dex's type, power, accuracy and PP and the effects its change lists give
  ([PokéPorto: all Pokémon changes](https://www.pokeporto.com/pokemon-radical-red-all-pokemon-changes/),
  [PokéPorto: changelog](https://www.pokeporto.com/pokemon-radical-red-changelog/)):
  - **Aqua Fang**: Water, physical, 80, 100%, 10 PP, a biting move (Strong Jaw). Level-up:
    Gyarados 30, Basculin 42, Feraligatr 45, Bruxish 48, Huntail 50, Drednaw 72, Sharpedo 75.
  - **Dark Hole**: Dark, special, 100, 100%, 5 PP, a 40% chance of sleep, through Substitute.
    Darkrai 81, and a Radical Red tutor move (58 species).
  - **Soul Robbery**: Psychic, special, 100, 100%, 5 PP; steals the target's stat boosts, then
    attacks (Spectral Thief's effect). Mewtwo 100.
  - **Sonic Slash**: Flying, physical, 100%, 10 PP; 140 power at 3 times the target's Speed or
    more, 120 at twice, 80 below (`EFFECT_SONIC_SLASH`). Ninjask 54.
  - **Draco Barrage**: Dragon, 100, 100%, 5 PP; physical or special, whichever of the user's
    Attack and Sp. Atk is higher (as Photon Geyser); hits Fairy-types (neutral damage); recoil of
    a third of the damage dealt (Radical Red 3.0). Tropius 52, Kommo-o and Guzzlord 77, Hydreigon
    85, and a Radical Red TM (111 species), a tutor move here.
  - **Forbidden Spell**: Dark, status; calls Shell Smash, Healing Wish, Dark Hole, Tail Glow, Roar
    of Time, Quiver Dance, No Retreat or Soul Robbery, one time in eight each
    (`EFFECT_FORBIDDEN_SPELL`, through Metronome's code). Unown 34, Chimecho 50. 1 PP, as in the
    dex; the change list that names the eight moves gave it 5.
  - Each borrows an official move's animation: Fishious Rend, Dark Void, Spectral Thief, Aerial
    Ace, Draco Meteor and Nasty Plot. Dark Void's hits both foes: Dark Hole plays a copy for its
    target alone, the user's partner too, with Dark Void's black holes (`gBattleAnimMove_DarkHole`;
    the 0.13.0 reviews found it showed Destiny Bond's white shadows and slid the other foe away in a
    double battle, then that a partner it was aimed at got no black hole).
  - Imperium hasn't added Draco Barrage and Soul Robbery ("not yet added", its list); Radical Red
    has them, and the user asked for both games' move pools.
  - With them, and "Soupercell Slam" matched to Supercell Slam (Radical Red's spelling), no Radical
    Red move is left out any more: 18 more level-up moves (Feraligatr's Aqua Fang...).
- **Fix: the move relearner listed at most 60 moves** (`MAX_RELEARNER_MOVES`, set upstream so Mew
  could see all of Emerald's TMs), and its lists didn't stop there. TM MOVES lists every TM and
  HM in the Bag the Pokémon learns: up to 206 here (D22), so with most TMs bought, opening it for
  MEW (or any Pokémon that learns more than 60 of them) overran the list. The build before this
  fix stopped on an "INVALID MOVE" assertion in `move_pools`. The limit is 250, checked against
  the number of machines when compiling, and every list stops at it.
- Trainers keep their moves. Five boss moves aren't teachable to a player's Pokémon of the same
  species any more: Chuck's Primeape's Drain Punch (his three versions) and the rival's
  Meganium's Earth Power (two battles). Trainer Pokémon can know any move; `validate.py` checks
  boss moves against the official games, as before.
- Players' Pokémon keep the moves they know. ROM: +1,792 bytes (with the relearner fix).
- Evidence: `move_pools` (new), on mGBA and VBA-M. In the party menu's relearner, with every TM
  and HM in the Bag: TYPHLOSION's TM list has Aura Sphere and Mystical Fire and not Shadow Ball,
  its tutor list Blast Burn and not Body Slam; MEW's TM list has all 206 TMs and HMs, its tutor
  list 61 moves, then 63 with Dark Hole and Draco Barrage once the game is cleared; DRAGONITE
  then learns Draco Barrage from its tutor list, and in battle knocks out Whitney's CLEFAIRY (99
  HP, Eviolite) with it in one hit and takes 32 HP of recoil. A special Draco Barrage would do
  79–93 damage, and without the Fairy rule none. `battle_anims` uses the six new moves with the
  rest. `hm_field_moves`: MAGIKARP's party menu now has LEARN MOVES (Celebrate) above FLY.
  `imperium_species.py --check`.

## D40. A chosen move starts at once

- The user, again: "It's more so when you pick a move and the Pokemon move that it's more clunky
  in battle". After D38, 15 frames still passed between A on a move and its animation, and 10
  between one Pokémon's HP bar and the next one's "used" message, with nothing changing on
  screen. Three sweeps measured where each frame went (traces of the battle's functions, the
  script, the controllers and the play-time counter, a screenshot a frame, CPU profiles; TYPHLOSION's
  Swift against Whitney's lead, which used Charm), and the animation sweep tried its two changes
  on patched copies of the ROM before anything was built.
- **The bookkeeping shares frames** (always, outside link and recorded battles and the expansion's
  test runner: `IsBattleBatchOn`, the gate D38's batching already had; nothing is drawn
  differently, the same steps run in the same order):
  - The choice is confirmed in the frame it is read (`HandleTurnActionSelectionState` falls through
    its three states; each took a frame), then the turn order is set and the first action starts
    in that frame. A Quick Claw or Quick Draw message, a gimmick (Mega Evolution, Dynamax,
    Terastallization) or a Focus Punch-like move's script ends it there, where Game Freak's frame
    ended.
  - The turn's actions run on while each one moves on at once (`RunTurnActionsFunctions`, at most 8
    a frame): a move's script ends, the next battler's move is set up, and its checks run up to its
    "used" message, which gets the next frame to itself (printing it is the most expensive step of
    a move, about 40% of a frame). A controller at work, a battle script started (a fainted
    Pokémon, a gimmick, the end of the turn) or an action that waits ends the frame, as before.
    The turn's state is reset in the frame its last action ends (`HandleEndTurn_ContinueBattle`);
    the end of the turn's effects (`BattleTurnPassed`) has the next frame.
  - Commands that work through a list of their own (the checks before a move, a move's additional
    effects, the steps after it: `attackcanceler`, `setpreattackadditionaleffect`,
    `setadditionaleffects`, `moveend`) return after some of its entries and are called again; an
    entry done now counts as progress in D38's batching, like a command that moved on.
  - Commands that every controller finishes in the call (a write to the party, a sprite shown or
    hidden, a sound effect, the end of the action menu's bounce) are handled at once
    (`TryRunInstantControllerCommands`), instead of ending the frame for the controllers' turn.
  - An animation's background is cleared in one go: Game Freak's fill went entry by entry, about a
    frame of CPU, and the frame it fell in (every stat change) was dropped.
- **With FAST BATTLES on:**
  - "X used Y!", printed whole (D38), is done in the frame it's printed; the move's animation
    starts in the frame its command arrives and the controller is done in the frame it ends. A
    Pokémon behind a substitute still waits for it to move aside.
  - An animation's palette fades (a background change, a colour blend, a status's pulse) run at
    the animations' double speed: `BattleMainCB2` gives the fade a second step
    (`UpdatePaletteFadeSecondStep`). Normal and hardware fades only, and a hardware fade's finish
    is left to VBlank (D38's Tailwind hang). This also fixes a bug of D38's mixed speeds: an
    animation's second fade could be refused while its first, slower one still ran, so Ice Shard
    left the foe tinted blue (Shadow Force and Magical Torque left background palettes changed).
  - The animation doesn't wait for a cry to end (Growl 119 frames, now 26; Parting Shot, Disarming
    Voice): the cry plays on under the next message, with the music kept down until it ends (the
    animation's end turned it back up at once, under the cry, until the review found it:
    `Cmd_end` leaves it to the cry's own task). Contests keep the wait.
  - A battle message's prompt goes on after 24 frames, not 49 ("fainted!", "gained Exp. Points!"),
    and the Exp. bar fills as its sound starts (it waited 13 frames). The sound still plays at least
    8 frames, both rises of its chirp: a gain under 1/16 of a level, or none at the level cap, fills
    the bar at once, and stopping the sound there cut it to a click until the review found it.
  - A Pokémon sent out during the battle plays at double speed, as the intro already did (D38):
    the party's balls before a trainer's next Pokémon (47 frames, not 94), the ball (33, not 64)
    and the health box sliding in (12, not 23) (`BtlController_IsSwitchInPlaying` in
    `IsBattleAnimationPlaying`). The Pokémon's own animation was already at double speed.
- **Fixed by the review** (from D38, with FAST BATTLES on):
  - The second step took the frame's button presses away from the text printers and tasks too, not
    only from its own run of the battle: A or B didn't answer the intro's message, which waited for
    its auto-continue, and QUICK RUN with B (START > OPTION > BATTLE) never ran from a wild battle,
    since the prompt went on by itself after B was let go. The second step now runs without the
    presses and gives them back for the rest of the frame (`BattleMainCB2`), so the battle and the
    text printers each see a press once, as in Game Freak's frame.
  - A prompt's auto-continue counted the printer's runs, and at TEXT SPEED FASTER the printers run
    up to 12 times a frame: "fainted!" or "gained Exp. Points!" stayed up 2 frames. It counts
    frames now (`TextPrinterWaitWithDownArrow`).
  - `battle_prompts` (new) checks both: it fails on the first 0.13.0 build and passes on this one.
- **Results** (mGBA, the same turn as D38): from A on Swift to its animation, 3 frames (D38: 15;
  0.12.0: 46; VBA-M, the core Delta uses, 4); from the end of Swift's HP bar to Charm's animation,
  3 frames (D38: 16; VBA-M 4); the turn,
  from A to the next action menu, 211 frames (D38: 253; 0.12.0: 489). With FAST BATTLES off the
  same turn takes 487 frames (D38: 520). A knockout of Whitney's lead to the next action menu, her
  next Pokémon sent out on the way: 402 frames (D38: 585; "fainted!" and "gained Exp. Points!" 57 and
  59 frames instead of 82 and 84, then the Exp. sound's 8). `battle_anims` uses every move once in
  190,844 frames (D38: 285,972), 851 of 851 back at the menu or the battle's end.
- **The same battles.** In ordinary battles the random number generator also steps once a frame
  (at VBlank), so a battle that takes fewer frames draws other numbers, with the same odds. With
  that step switched off in two experiment builds, the code before and after D40 played 32
  battles against Morty and 32 against Pryce turn for turn the same (moves, HP, results), once the
  test autopilot's A nudge was kept off the menus (TESTING.md: it can skip a planned switch, and
  timing decides when). With the step on, 80 battles against Morty (19 and 18 wins, before and
  after D40) and 127 against Pryce (101 and 83; 98 and 83 with the nudge kept off the menus; 72
  and 65 of the 95 after the first sample) show no clear difference: the first sample of 32, which
  raised the question, was the outlier. Two of `bosses_m3`'s samples were too small for this:
  the prepared six beat Morty about 1 time in 5, so 8 tries found no win about 18% of the time
  (the first D40 build's did); Morty now gets 24 tries and Jasmine 16.
- Not changed: the animations' own choreography (already at double speed), the hit blink (16
  frames, D38), messages typed at the TEXT SPEED chosen, the stat change's blend and hold, the
  held-item animation, and the opponent's AI's think time (D38; KNOWN_ISSUES #67). Link and
  recorded battles keep Game Freak's timing.
- Evidence: `battle_turn_flow` (new: the animation within 6 frames of A, the opposing Pokémon's
  within 6 of the HP bar; it needs `within8/16/32`, a new `tools/emurun` command that checks timing
  to the frame), `battle_prompts` (new), `battle_anims`, `battle_speed`, the Gym Leaders' and
  bosses' autobattles, `mega_evolution` and the rest of the play tests.

## D41. Side battles: newer Gym Leaders, and the postgame before Red

- The user: "So throughout emerald imperium you battle newer gym leaders as side battles and they
  give you items, can you add that in there? And maybe add some cooler characters to battle in the
  post game leading up to the final battle with red". Their answers to our questions: the
  postgame's characters scattered around the region, not a climb; Red as before (beating them is
  optional); Kanto's eight from newer regions; only the characters' real sprites, no stand-ins;
  one battle each.
- Emerald Imperium (1.3.1) has Sinnoh's eight Gym Leaders as side battles in Hoenn: each at a set
  place from a set badge, a YES/NO, one battle and a bundle of TMs, held items and Mega Stones.
  Here the same idea is written anew (D2): `tools/crystal_imperium/side_battles.py` holds the
  table and writes the trainer IDs, the party headers, the rewards, the scripts and the map objects.
- **Who and where** (25 battles: 26 trainer IDs, 653-678, after Heart & Soul's own so its saved
  defeat flags keep their meaning; since 0.21.0 Volkner, Paldea's eight and the postgame's nine as in
  D64):
  - Johto, Sinnoh's eight, one per badge stage: Candice (no badges, Violet City's Trainer School),
    Gardenia (2, Ilex Forest by the Route 34 gate; a stronger team from 4 badges), Fantina (3,
    Ecruteak City), Maylene (4, Cianwood City), Wake (5, Lake of Rage), Byron (6, Olivine City by
    the lighthouse), Roark (7, Route 44 by the Ice Path), Volkner (8, Indigo Plateau; Blackthorn City
    since 0.21.0, D64).
  - Kanto, Paldea's eight, after the Johto League: Katy (Pewter City), Larry (Viridian City),
    Brassius (Route 25), Kofu (Vermilion City's pier), Iono (Lavender Town, by the Radio Tower),
    Ryme (Celadon City), Tulip (Saffron City), Grusha (Cinnabar Island). Paldea is the only newer
    region whose eight Gym Leaders have original GBA sprites free to use.
  - The postgame, after the Kanto League (when Red battles too): Cynthia (Ruins of Alph), Iris
    (Blackthorn City), Geeta (Route 28, on the way to Mt. Silver), N (National Park), Cyrus
    (Mahogany Town), Wallace (Cherrygrove City), Maxie (Fuchsia City), Archie (Cerulean City) and
    Wally (Pallet Town).
- **A side battle:** they stand on their map from the start (the postgame's nine only once the Kanto
  League is won, since 0.21.0: D64). Talking to one before its badges or
  flag gets a line about when to come back; after it, a YES/NO. NO: they wait. YES: the battle
  (`trainerbattle_no_intro`); a loss is the usual whiteout, and they wait for another try. A win
  gives the reward once: `src/side_battles.c` puts it whole in the Bag, or in the PC when a pocket
  is full or the item would take the items pocket's gift room (`AddItemToBagOrPC`, D16); a key
  item the player has is skipped. If neither has room for all of it, nothing is given (what was
  added is taken back) and talking to them again tries once more. One battle each: the trainer's
  defeat flag; the reward's flag (`FLAG_SIDE_REWARD_*`, unused flags of Heart & Soul's).
- **Teams** (`boss_teams.py`): every one is a boss at its stage's level cap (D21: raised to the
  player's cap when fought later), six Pokémon, the bag items of the stage's own Gym Leaders, and
  from the 5th Gym's stage one Mega Evolution (not Geeta and N, whose teams have none; since D59
  from the 3rd badge's, Fantina's on). The
  Johto eight use none of their stage's Johto leaders' Pokémon. The postgame's nine are at level
  100 like Red, who stays the hardest battle (D27): no EVs, no prediction AI, three Full Restores
  to his four (`validate.py` checks). Rotom-Wash's Hydro Pump is allowed: the Rotom Catalog
  teaches it (`validate.py`).
- **Music** (from the trainer class): Sinnoh's eight battle to Johto's Gym Leader theme, Paldea's
  eight to Kanto's (Heart & Soul's Kanto Gym Leader class, which changes nothing else), the
  postgame's nine to the Champion theme, except Maxie and Archie: Emerald's Team Magma and Team
  Aqua leader theme.
- **Rewards:** ten Gems of the trainer's type (nothing else gives Gems), TMs before the TM shops
  sell them (D36), Mega Stones before Goldenrod's Mega shop stocks them, an evolution item for
  the trainer's own Pokémon, and items nothing else gives: Volkner's Rotom Catalog, Larry's Exp.
  Charm, Iono's Catching Charm. The postgame gives a Master Ball, Ability Patches and Capsule, the
  Oval Charm and PP Maxes. Since 0.16.0 Fantina, Maylene, Wake and Byron also give Emerald
  Imperium's stones of their Pokémon, as in Imperium: Dusknoirite, Machampite, Drednawite and
  Laprasite, Copperajite (D58). `side_battles.py` checks that a TM or Mega Stone isn't on sale at
  the trainer's stage. Gracidea, the Adamant Crystal and the Lustrous Globe were planned and
  dropped: Shaymin, Dialga and Palkia can't be caught here.
- **Places:** `side_battles.py` checks that the player can walk up to the tile in front of each
  trainer (from the map's warps, doors included, and connections, with the game's elevation
  rule), that neither tile is water, and that the trainer cuts no path off, on every layout of
  the map (the Lake of Rage's low tide). It caught Gardenia's first spot in Ilex Forest's treetops
  and Byron facing a wall; the water rule, added before the release, caught Grusha and Archie
  standing in the sea off Cinnabar Island and in Cerulean City's river.
- **Sprites** (CREDITS.md): their artists' free releases. Sinnoh's battle sprites are iriv24's
  (Emerald Imperium's author), who released them himself on Team Aqua's Asset Repo for use with
  credit; with Iris's (Kasen) and Cyrus's (Galaxeeh) they are 64x64 versions of the DS games'
  sprites, like Heart & Soul's own Gym Leaders. Every overworld sprite and the Paldea, Geeta and N
  sprites are original GBA art (PurrfectDoodle, RHcks commissioned by darklight177, Kasen,
  PurpleZaffre). Their terms were read on the artists' own pages. Raihan was left out (his
  overworld sprite is RPG Maker-sized, 27 colours), and Leon (no terms found for his overworld
  sprite). Wallace, Maxie, Archie and Wally use Emerald's sprites; Steven, Giovanni and the
  Frontier Brains are battles in Heart & Soul already.
  - `tools/crystal_imperium/side_sprites.py` checks the PNGs (64x64 pictures; one row of 3 or 9
    frames of 16x32 or 32x32; 16 colours, index 0 transparent) and keeps a marked block in each
    file that lists trainer pictures and overworld sprites. A 3-frame sheet reuses its standing
    frames for walking, as Emerald's Roxanne does: these trainers never walk.
  - The conversion moved each background to palette index 0; Brassius's picture had six
    near-duplicate shades merged to fit 16 colours; Geeta's transparent background was given a
    colour of its own, since her art uses black.
  - Trainer picture IDs are one byte (`TrainerPicID`): 21 new ones leave room for 10 more, which
    `side_sprites.py` checks. The 21 overworld sprites move `OBJ_EVENT_GFX_VARS` up
    (KNOWN_ISSUES #69).
- ROM: D41 takes about 89 KB (99.47% to 99.74%).
- Evidence: `side_battles` (new): Candice (NO; YES; her six at the cap of no badges, to Johto's
  Gym Leader theme; the reward once; a full Bag and PC, then the reward later), Gardenia (no
  battle with one badge; her first team with two, her second with four), Iono (no battle before
  the Johto League; her six at 90, to Kanto's Gym Leader theme, and the reward), Cynthia (no
  battle before the Kanto League; her six at 100, to the Champion theme), and screenshots of the
  sprites; `validate.py`, and the generators' `--check` modes. Before the release, a scratch run
  (mGBA, every badge and both Leagues) walked up to all 25 from a door of their maps, said YES and
  checked each battle's trainer and six Pokémon, with a screenshot of each on the map and in
  battle: every spot, sprite and battle picture as intended.

## D42. The DexNav list is the same all day

- The user: "Just found this out, when you leave a route and walk back into the same route, the
  Pokemon on the dexnav are different". Their save uses the real clock (CLOCK TYPE: RTC). Asked
  what DexNav should show when they come back to a route, they chose "Same list all day": each
  route uses one list (its day and night Pokémon together) at all hours, and the wild Pokémon
  match it.
- What changed the list: Heart & Soul's time-of-day tables (Route 29 at night: Hoothoot and
  Rattata; by day Pidgey, Sentret, Hoppip, Rattata and Hoothoot) and D24's Wild Variety set,
  new every day. Coming straight back on the same day and at the same time of day gave the same
  list (checked through a gate, a warp and the walk in from Cherrygrove City).
- **One list per area.** `GetWildMonsInfos` (`src/wild_encounter.c`) gives an area's tables of
  every time of day. DexNav's rows, its hidden row, its search levels and caught-all marks, and
  the Pokédex area map (whichever time it shows) use all of them. `GetTimeOfDayForEncounters`
  picks one of them at random for each lookup (a step's encounter, fishing, Rock Smash, Sweet
  Scent, the detector), so every listed Pokémon can turn up at any hour. The pick uses the
  second RNG (battle animations' only other use), so the game's own random numbers come out as
  before. The time of day still sets the light and the day and night events.
- A table only joins while the area's Pokémon still fit DexNav's row (12 in the grass, 5 on the
  water, 3 hidden). Sinjoh Ruins' night table would make 14, so its night Pokémon (Houndour,
  Mismagius, Haunter, Duskull, Shuppet, Houndoom, all found elsewhere) are left out there. With
  the map-based randomizer, which makes each table's slots other Pokémon, the first table alone
  counts.
- **The Wild Variety set is the area's own.** Its seed is the map, the area and the trainer ID,
  no longer the day: a route keeps its six. After becoming Champion, a quarter of the areas'
  sets end with a Legend. The set still fills the row's free slots, and with its day and night
  Pokémon together an area has fewer of them: of the 81 maps with several land tables, 30 keep
  all six, 22 have two or fewer (the National Park has room for one).
- **Hidden Pokémon.** `gen_hidden_encounters.py` gave a map's day and night tables different
  hidden Pokémon (six in all, for three icons). Now a map's tables share one set of three. All
  258 families with no other source still have hidden slots: the 21 Water and Ice families the
  nine water-only maps have no room for go to the caves (Ice) and the grass.
- Evidence: `dexnav_wild_match` (Route 29 lists its five own Pokémon and six Wild Variety
  Pokémon at night, the next day and at noon alike; at night the day's Pokémon turn up; every
  battle is listed), `dexnav` and `level_cap_wild` (Rattata is now the fourth icon),
  `wild_variety`, `bug_contest` (the National Park lists eleven own Pokémon and one Wild Variety
  Pokémon; every battle outside the contest is listed), `dexnav_caves`, and the whole suite.

## D43. The TM shops leave out the TMs the player has

- The user asked: "when I buy the tms from the mart, can you get rid of the ones I've already
  purchased and just leave the new ones there".
- **What.** Every TM shop (each Poké Mart's TM clerk, the Goldenrod Dept. Store 5F and Celadon's
  3F TM counter: all of them `EventScript_TMShop`, D36) lists only the TMs the player doesn't
  have, in the TM case or in the PC. A TM bought there leaves the list at once. The cursor stays
  on its row, which then holds the next TM (or CANCEL after the last one), and a list that has
  become short enough to fit the window scrolls back to its top. With every TM on sale had, the
  list is CANCEL alone, and its description says "You have every TM on sale here!". This replaces
  D36's OWNED label.
- **While TMs are reusable.** Heart & Soul's INFINITE TMS (on by default) makes every TM a
  reusable item, so a TM the player has is one there is nothing more to buy of: the shop only
  ever said "That item is sold out" for it. With INFINITE TMS off, teaching uses a TM up, so the
  list keeps every TM and more of one can be bought, as before.
- **How.** `src/shop.c`: `BuyMenuFillListMenuItems` builds the buy list without the TMs the player
  has (`BuyMenuIsReusableTM`: in a normal mart, a TM that is an important item; `BuyMenuFindOwnedTMs`
  marks what the TM case and the PC hold, in one pass over each). `sMartInfo.listCount` counts
  what it lists, and the scroll arrows follow it. After a purchase, `BuyMenuRemoveBoughtTM` takes
  out only the bought TM's entry and makes the list menu again (`DestroyListMenuTask`, then
  `ListMenuInit` at the same row, the scroll offset brought within the shorter list). Kurt's, the
  decoration and the Battle Point shops are unchanged, and an important item that isn't a TM
  still says SOLD OUT.
- **No pause (0.14.3).** 0.14.2 asked `CheckBagHasItem` and `CheckPCHasItem` about every TM on sale,
  each going through all 208 slots of the TM case for a TM the player doesn't have (12.7 frames
  of CPU time with 198 on sale, by emurun's profiler; 0.5 in 0.14.3), and after each purchase it
  did that again and drew the list twice. With eight badges and few TMs, the list came back on
  screen 26 frames after A on "Here you go! Thank you very much." (6 in 0.14.3, 5 in 0.14.1,
  which only drew it again), and BUY showed the list 66 frames after A (50 in 0.14.1 and 0.14.3).
  Those are mGBA's; VBA-M's are 30, 8, 70 and 52. The review of 0.14.2 found it.
- Evidence: `tm_shop_owned` (Cherrygrove with every TM but ten, one of the ten in the PC: nine
  listed; the last bought twice, first with the list still longer than the window (it scrolls
  back one row, the arrows stay), then once it fits (back to the top, no arrows); then the first
  and a middle one, with the list, the scroll offset, the cursor and the arrows checked after
  each; BUY again; with every TM, CANCEL alone and its description (screenshot); with INFINITE TMS off, all
  71 listed and a second Flip Turn bought), `tm_clerk` (Violet's four gift TMs left out, 111 of
  the 115; Flip Turn bought, 110), `tm_clerks` (Focus Punch bought in Pewter: the list of 197 back
  on screen within 8 frames of A, the strip under its last row showing again, which fails on
  0.14.2 and on a build drawing the list twice, 10 and 12 frames; 197 at the Indigo Plateau too),
  `tm_shop` (Goldenrod 5F: 70, 114, 172, 190, 197, then 196 listed as TMs are bought and badges
  earned).

## D44. Emerald Imperium's evolutions

(Since 0.15.0's second build the data is Imperium's own dex's, not the Radical Red dex's: D45. What
follows is the first build's; D45 lists what changed.)

- The user asked, about the list of special evolutions: "Can you make all of these evolutions match
  what is needed from Pokemon emerald imperium". Asked about the details, they chose: every
  evolution, ordinary levels included; only Imperium's ways (the ways that worked before go, unless
  that leaves a form impossible to get); and Imperium's evolution shop.
- **Source.** Imperium's evolutions are Radical Red's: its developer, asked whether there are trade
  evolutions, answered that most evolutions are the same as RR, so you can use RR Dex
  ([PokéCommunity](https://www.pokecommunity.com/threads/new-release-pokemon-emerald-imperium.534582/page-4)),
  and its changelogs fix evolutions to "match RR data" (Rattata, Swinub and Piloswine, Pineco). So
  the data is the Radical Red dex's (the `data.js` of D35, SHA-256 `04c9dc94…5596df9`): each
  species' evolutions, `[method, parameter, target, extra]`, with the methods' meanings in the
  file's own `evolutions` table. Where Radical Red's Evolution Changes v4.1 document and its data
  differ, the data wins, as in Imperium: Bayleef evolves at 32 (the document says every starter
  evolves at 16 and 36), and Koffing becomes Galarian Weezing at 35 at night (the document says
  40). Imperium's changelogs add one fix on top: White-Striped Basculin evolves at 44 like the
  other two stripes, its form by gender (1.2). Its other evolution fixes (Dusk Lycanroc, Dipplin,
  Roaming Gimmighoul, Tandemaus without a battle) are already Radical Red's data.
- **How.** `tools/crystal_imperium/imperium_evolutions.py` reads the dex data and the species
  table as compiled (`src/pokemon.c` through the preprocessor, as `imperium_species.py` does) and
  writes `src/data/pokemon/species_info/imperium_evolutions.h`: one line for each of the 231
  species whose evolutions change, `[SPECIES_X].evolutions = EVOLUTION(...)` at the end of
  `gSpeciesInfo`, with what it replaces in a comment (`P_IMPERIUM_EVOLUTIONS`). `--report` prints
  every change. ROM: 1.5 KB smaller (89.6 KB free).
  - Radical Red's Link Cable is the Linking Cord. Its "day" is "not at night" here (6:00–18:59,
    `IF_NOT_TIME TIME_NIGHT`, so every hour has one form), its night 19:00–5:59 and its dusk the
    evening (18:00–18:59, Dusk Lycanroc). The engine takes the first route that applies, so
    Sylveon's comes before Espeon's and Umbreon's, and Dusk Lycanroc's before Midday's.
  - Radical Red lists some forms as several entries under one name (three Burmy, two Shellos, four
    Deerling and four Pumpkaboo): they go to this game's forms in order (East Shellos evolves at 32,
    West at 30). A form it doesn't list (the Vivillon patterns, Flabébé's colours, White-Striped
    Basculin, Antique Sinistea, Artisan Poltchageist) takes its base form's methods and evolves
    into its own form.
  - **What Heart & Soul keeps**, because no Radical Red method reaches the form: the Alcremie
    flavours (the stones for the other creams and the spins with Sweets, besides Radical Red's
    Shiny Stone for Vanilla Cream), Bloodmoon Ursaluna (a Peat Block at night in the Mt. Moon area
    or in Sinjoh; Ursaring becomes Ursaluna at 48), Three-Segment Dudunsparce and the Family of
    Three (1 in 100 by personality value, on each of Radical Red's routes) and Own Tempo Rockruff's
    Dusk Lycanroc. Goodra keeps fog with the rain. Porygon also evolves with an Up-Grade: Imperium's
    shop sells one and no other evolution uses it.
  - What goes: every trade, held-item-trade and "trade for" route; levels that replaced trades
    (Kadabra 42...); place routes (Route 10, the Power Plant, the forests and ice caves, Shoal
    Cave); regions (Alolan, Hisuian and Galarian forms now come by time of day or an item, so every
    one, Galarian Weezing and Mr. Mime included, can be made anywhere); Beauty, recoil, critical
    hits, steps, coins, move-use counts, Leader's Crests, Scrolls, script triggers; and Heart &
    Soul's extra items (Dragon Scale, Protector, Electirizer, Magmarizer, Dubious Disc, Reaper
    Cloth, Oval Stone, Razor Claw and Fang, Deep Sea Tooth and Scale, Sachet, Whipped Dream, the
    apples, pots, teacups and armours, Metal Alloy, Galarica Cuff and Wreath, Black Augurite).
- **Imperium's shop.** Its Verdanturf Town Mart sells its fifteen evolution items for 500 each
  (Fire, Thunder, Leaf, Water, Sun and Moon Stone, Prism Scale, Ice Stone, Link Cable, Dusk, Dawn
  and Shiny Stone, King's Rock, Metal Coat, Upgrade: its item document, "Poké Marts items").
  Here the Goldenrod Dept. Store 2F clerk, open from the second badge like Verdanturf, sells the
  same fifteen after the balls, and the lines at the end of `gItemsInfo` (`src/data/items.h`)
  make them all 500, in every shop.
- **Items no evolution uses.** The care packages no longer give them (the apples, Sachet, Whipped
  Dream, Dragon Scale, Oval Stone, the pots and teacups, Protector, Electirizer, Magmarizer,
  Leader's Crest, the armours, Dubious Disc, Reaper Cloth, Metal Alloy, the Galarica items, the 999
  Gimmighoul Coins, Black Augurite, the Scrolls); Razor Claw and Fang, King's Rock, the Deep Sea
  items, the Sweets and the Peat Block stay, as held items or for the forms above. The Mahogany
  shop stops selling them. Four side-battle rewards that were evolution items for the trainer's
  own Pokémon now give that Pokémon's new one: Fantina's Reaper Cloth and Volkner's Electirizer
  become Linking Cords (Dusclops, Electivire), Roark's Protector a King's Rock (Kleavor), Katy's
  three apples a Leaf Stone and a Sun Stone (Flapple, Appletun). Item balls on the maps are
  Heart & Soul's and stay; their items sell.
- Two people who said the trade evolutions happen by level (Violet City's Trainer School, the
  Goldenrod Dept. Store 4F) name the Linking Cord now, and the school's sends the player to the
  2F shop. Eggs walk the evolutions back (`GetEggSpecies`, `src/daycare.c`): only two hatch
  something else, Basculegion's (Red-Striped Basculin, the first species that evolves into it)
  and Dusk Lycanroc's (an ordinary Rockruff, as in the official games).
- **The Milcery spin, fixed.** `CanTriggerSpinEvolution` (`src/field_player_avatar.c`) tested
  `gSpecialVar_0x8000 != EVO_NONE`, but a short clockwise spin, `SPIN_CW_SHORT`, is 0 too, so it
  never evolved anything: no Vanilla or Matcha Cream with a Sweet. Now a judged spin is tracked
  apart. A spin that evolves nothing starts the next from 0 (its time used to add to the next
  one's), and the frame counter, 11 bits wide, stops at 2047 (34 s) instead of wrapping to 0.
- Evidence: `imperium_evolutions` (a Linking Cord evolves Kadabra, a Shiny Stone makes Alolan
  Raichu in Johto, a Rare Candy above the cap evolves a level-30 Munchlax, a level-45 Kadabra
  doesn't evolve; by day, LEFT UP RIGHT DOWN in place turns Milcery holding a Strawberry Sweet into
  Alcremie; the Goldenrod 2F list and the prices), `care_packages` (no Dubious Disc, Electirizer,
  Sweet Apple, Gimmighoul Coin or Scroll), `side_battles`, `validate.py` (the overrides in the
  evolution families) and the whole suite.

## D45. The official Emerald Imperium dex

- The user asked, after D44: "Especially Gengar, also make the levels they learn moves the same as
  imperium, like primape learns rage fist at 35 I think so I can get the evolution earlier", and
  "Can you update movesets to match exactly what imperium mons can learn, like pikachu can learn
  zippy zap, I feel like the move sets aren't that great now"; also "add friendship berries" and
  "Make them available in goldenrod not mahogany".
- **Source.** Imperium's documentation (its Boss Battles sheet's front page) links its own dex,
  "Official online Pokedex tool for Pokemon Emerald Imperium" (https://dex.emeraldimperium.net).
  The dex's page script holds Imperium's data as JavaScript literals: species (abilities, level-up,
  TM and tutor moves, Egg Moves, evolutions), moves, items, abilities and types.
  `tools/crystal_imperium/ei_dex.py` reads them from a saved copy of the script
  (`assets/index-Cgh1ktsP.js`, SHA-256 `7eddbfdc…947abdbb`) as data, without running it; the file
  isn't kept in this repository. `imperium_species.py` and `imperium_evolutions.py` read it
  (`--ei-dex`) in place of the Radical Red dex (D35, D39, D44). Like that one, it is design data
  (D2): which moves, abilities and evolutions each species has. Its 1,534 entries map onto this
  game's species by their names ("Raichu-Alola", "Basculin-Blue-Striped"); Imperium's Primal forms
  and two Pikachu forms aren't in this game, and stay out. Its own Megas stayed out too until
  0.16.0, when D58 added them; the script matches them by name like any species.
- **What changes against the Radical Red data.** Mostly nothing: Imperium's list of differences
  is in its dex already, except two that the dex lacks and that are gone since 0.15.0 (they were
  D35's and D39's explicit rules): Galarian Moltres learns no Trick Room by TM, and Alolan
  Marowak's third ability is Heart & Soul's Cursed Body, not Battle Armor. Mega Blaziken keeps
  Speed Boost: the dex gives it Imperium's own Striker, which isn't in the engine, and a slot
  with one keeps Heart & Soul's (Blaine's postgame Mega Blaziken counts on it). Elsewhere the
  data changes:
  - Evolutions, 47 species (219 in all differ from Heart & Soul's). Imperium keeps the trades beside
    its items (Kadabra, Machoke, Graveler, Haunter, Boldore, Gurdurr, Phantump and Pumpkaboo trade or
    take a Linking Cord; Rhydon, Seadra, Electabuzz, Magmar, Dusclops, Onix, Scyther, Poliwhirl,
    Slowpoke and Feebas trade holding their item or take Imperium's; Karrablast and Shelmet trade
    for each other). Bayleef evolves at 36 ("All starters evolve at level 16 and 36"), Riolu at 30
    at any hour, Mantyke at 30 only, Slakoth at 18, Tympole at 25, Scraggy at 39, West Shellos at
    32, Bergmite at 37, Girafarig at 45 only, Nincada at 20 with no Shedinja ("catchable post game";
    the DexNav finds it here). Primeape, Tangela, Aipom, Yanma, Bonsly, Steenee and Mime Jr. evolve
    by their move only (no level). Ursaring evolves at 48: Ursaluna by day, Bloodmoon at night,
    so the Peat Block goes. Dunsparce: Two-Segment by Hyper Drill, Three-Segment at 45. Duraludon
    also takes a Metal Alloy, Feebas also evolves by Beauty, Porygon by the Linking Cord only.
    Magneton and Charjabug also evolve in a place, New Mauville in Imperium: Route 10 and the
    Power Plant here, as in Heart & Soul. Imperium's changelog fix on top: Tandemaus evolves
    without a battle (1.2). Imperium's nine Shiny Stone routes for Milcery give Vanilla Cream (the
    first one that applies wins), so the other flavours keep Heart & Soul's ways (D44).
  - Moves: 63 level-up learnsets (Empoleon's Iron Head at 42, the Hoenn starters' first move at 6,
    Detect for Protect, Greninja's Bounce...), the TM and tutor lists (Heavy Slam, Gravity and Water
    Pulse for many species; Radical Red's tutor moves Uproar, Hone Claws, Toxic Spikes, Frost Breath
    and Cosmic Power, which Imperium doesn't teach, go), a few Egg Moves. Moves Imperium teaches no
    one (Blast Burn, Hydro Cannon, Frenzy Plant) keep their official compatibility, as Heart &
    Soul's other moves do (D39). Draco Barrage and Dark Hole stay Imperium's postgame TMs.
  - Abilities: 474 species have Imperium's (Abomasnow's Slush Rush, Medicham's Huge Power,
    Garbodor's Stench, Emboar's Blaze and Reckless...). Its own abilities stay out (D2): Striker,
    Feline Prowess, Fatal Precision, Sage Power, Bone Zone, Bull Rush, Self Sufficient, Blazing
    Soul, Quill Rush, Bad Company; a slot with one keeps one of Heart & Soul's, except the Torchic
    line's (no hidden ability, rather than the Speed Boost Imperium took away).
- The user's examples: Pikachu learns Zippy Zap at 55 (Raichu at 62), in Imperium as here since
  0.11.0. Primeape learns Shadow Punch at 35 and evolves into Annihilape when it levels up knowing
  it; Rage Fist comes at 64. Gengar comes from Haunter by trade or a Linking Cord.
- **Items.** The Metal Alloy is back in the 7th badge's care package; the Peat Block leaves the 8th
  badge's. The items only a trade uses (Protector, Dragon Scale, Electirizer, Magmarizer, Reaper
  Cloth) stay out of the packages: a Linking Cord or Imperium's item evolves the same Pokémon.
- **Shops.** The Goldenrod Dept. Store 2F clerk also sells the six Berries that raise friendship
  (Pomeg, Kelpsy, Qualot, Hondew, Grepa and Tamato: they lower an EV each), after the evolution
  items, for ¥20 each (Imperium's Rustboro clerk gives Pomeg Berries away). The Mahogany shop sells no
  evolution items any more (all of the ones evolutions use are on the 2F list): Rage Candy Bars,
  Never-Melt Ice, Razor Fang and Razor Claw.
- **Trainers.** Five boss Pokémon had abilities their species lost: Medicham and Meditite's Pure
  Power (Chuck's rematch, Candice's and Maylene's side battles) becomes Huge Power, Whitney's
  rematch Bloodmoon Ursaluna's Scrappy becomes Mind's Eye, Koga's rematch Overqwil's Poison Touch
  Intimidate.
- **Wild Variety.** The pool (D14) is every Pokémon nothing evolves into, so the evolutions change
  it: Shedinja joins (446 Pokémon), Melmetal leaves the legends (121). Each area's draw depends on
  the pool's size, so most areas have other Wild Variety Pokémon than in 0.14 (still the same at
  every hour, D42). The guide lists Nincada's Shedinja as gone, with SELECT in the DexNav to find
  it (the dex lists Imperium's Ninjask route only: "catchable post game").
- Evidence: `imperium_species.py --check`, `imperium_evolutions.py --check` and `validate.py`
  against the dex; `move_pools` (Mew's tutor list: Scald and Work Up, not Cosmic Power),
  `tutor_category` (a Caterpie: Magikarp has no tutor move any more), `imperium_evolutions` (the 2F
  list with the Berries), `care_packages` (a Metal Alloy, no Peat Block), `dexnav_wild_match` (the
  pool's counts), `hm_field_moves` (Magikarp's party menu has no LEARN MOVES) and the whole suite.

## D46. Trainers like Emerald Imperium's: levels, evolutions, IVs

- The user: "I need the game to be harder. Some of the teams created are duds like why am I
  fighting a lvl 72 dragonair why is it not evolved. Also I was level 72 fighting a lvl 44
  trainer. I need more ace trainers, more put together competitive teams for boss and leaders, I
  really want it more like emerald imperium honestly". This entry is the engine part; the teams
  are D47.
- Imperium's Boss Battles sheet (its documentation) gives an ordinary trainer's levels as
  "Highest Lv -1", "-2" or "-3": below the player's highest level, whatever it is; every trainer's
  IVs are 31; its bosses are at the level cap, as here (D21).
- **Why a level-44 trainer at 72.** The cap curve (D29) puts each trainer's Heart & Soul level at
  the same place under this game's caps, once: a route's trainers stayed at the curve's level for
  that part of the game when the player came back much stronger.
- **Levels** (`GetDifficultyAdjustedTrainerLevel`, `src/battle_main.c`; since 0.15.2 every trainer
  is at the player's level cap instead, D56). An ordinary trainer's
  Pokémon are now at the player's highest level (`GetHighestLevelInPlayerParty`, Eggs aside) minus
  1 to 3: the trainer's strongest one level below, each other one more level below for each level
  it was below the strongest in Heart & Soul, at most three. Never below its place on the cap
  curve, never above the cap; then EASY and HARD scale it as before (D4), within the cap. Bosses
  stay at the cap.
- **Evolutions** (`GetTrainerMonEvolvedSpecies`). A trainer's Pokémon is as evolved as its level
  allows, as Imperium's always are: by a level evolution at its level, by any other (an item, a
  trade, friendship, a move) from level 32, taking the first route that applies (Eevee's first is
  Sylveon's). A boss's team is made for its stage's cap, the level in its party data: there it
  stays as designed (Whitney's Aipom at 33, though a trainer's would evolve knowing Double Hit
  from 32), and only a boss fought later, raised to a later cap, evolves. Even then a Pokémon
  holding an Eviolite or Everstone stays as it is, and so does one holding an item that works for
  its own species only (Light Ball, Lucky Punch, the Deep Sea items, Metal and Quick Powder): an
  Eviolite marks the ones meant to stay. (The first build evolved bosses at their own level too:
  Whitney's Aipom became an Ambipom, and the `whitney` balance test's team lost all 24 battles.)
  An ordinary trainer's level follows the player's, so its Pokémon evolve whatever they hold. The
  Dragonair of Dragon's Den and the Blackthorn Gym (Heart & Soul's 40 to 43, the 70s on the curve)
  are Dragonite now. An ability the party data names is taken from the slot the evolved species
  has it in, or its slot in the party data's species.
- **IVs.** Heart & Soul's ordinary trainers have 0 in every IV (796 Pokémon); an opponent's all-0
  IVs are 31s now, as Imperium's. Other spreads (a special attacker's 0 Attack) stay.
- Only opponents' parties: a partner's party, or one made for the player, stays as its data has it.
- Evidence: `trainer_levels` (new: Dragon Tamer Paul against a level-72 TYPHLOSION, his Dratini
  at 69 and Dragonair at 71, all Dragonite, 31 IVs; Ben's Eviolite Lickitung raised to the cap;
  Whitney's Aipom and Stantler at her 33, Ambipom and Wyrdeer raised to 85; the cap curve's 31 for
  a level-10 player; the cap, 85, for a level-90 one), `boss_levels` (the Grunt's Koffing one
  below the player), `difficulty` (Albert's Pokémon one below the player, then 90% and 110%),
  `whitney` (2 wins in 24 for its team), the boss and Gym tests. The tests read a party member's
  species, which is encrypted, with the runner's `expectpartyspecies` (`expect_party_species`).

## D47. Competitive rematch bosses and Ace Trainers

- Same request as D46: "more ace trainers, more put together competitive teams for boss and
  leaders, I really want it more like emerald imperium honestly".
- **Bosses.** 41 bosses still had Heart & Soul's own teams, only levelled to the cap: the Johto
  Gym Leaders' rematches in the Fighting Dojo and the Elite Four's and Lance's after the Johto
  League (`_2`, 13), every postgame rematch after the Kanto League (`_POSTOBC`: the sixteen Gym
  Leaders, Blue, the Elite Four and Lance, 21), the rival's last two battles for each starter (6)
  and Elder Li. They had no chosen natures or abilities, filler (Clair's Dragonair and Shelgon,
  Whitney's Rage and Defense Curl) and items like Quick Claw and Scope Lens. Each now has an
  Emerald Imperium-style team: six Pokémon (Li three), each with a job, an item, a nature, an
  ability and four moves, the trainer's type with one or two Pokémon for its weaknesses, a lead
  with a plan (hazards, Sticky Web, weather, terrain, screens, Fake Out, Tailwind), and one Mega
  Evolution. The rematches at 90 have EV spreads (they apply with Minimal Grinding off, D30); the
  postgame teams at 100 have none, as D41's level-100 trainers, so Red stays the only one with
  EVs. Sub-legendaries, Ultra Beasts and Paradox Pokémon: at most three a team, as Imperium's
  postgame uses them, and no restricted legendary (Blue's postgame ace is Heart & Soul's Thick
  Club Alolan Marowak, not Mewtwo). Bag items: two Full Restores in the rematches, three in the
  postgame (Red keeps the most, four: D27). Li's three are Eviolite Pokémon at the first cap
  (Bronzor, Phantump, Weepinbell): Stealth Rock, burns and Strength Sap.
- The late main-story bosses Crystal Imperium designed earlier (the Kanto Gym Leaders, Blue, the
  Elite Four, Lance, Clair, the Rocket executives, the rival's 4th and 5th battles) keep their
  teams in this release.
- **How.** Five designers, one group of bosses each, wrote the teams with a kit built on
  `validate.py`'s data (legal abilities, moves and Mega Stones here) and its checker; a critic
  then read all 41 as a competitive player. Its 35 changes: Lance's postgame Rayquaza knew Dragon
  Ascent, a second Mega Evolution with no stone (Noivern instead, Mega Garchomp last); the
  postgame EVs and legendaries above; repeated Megas and sets (Koga gets his own Mega Beedrill in
  place of Janine's Gengar core, Chuck his Mega Heracross, Sabrina Mega Alakazam, Morty's two
  Megas swap, Bugsy's postgame Mega Pinsir, Bruno's rematch Mega Lucario); a dud ace (the
  Chikorita rival's walling Meganium attacks now); Booster Energy for two Paradox Pokémon whose
  ability never started. `boss_teams.py` holds the teams and `validate.py` checks them as every
  reworked boss: four moves, each learnable, abilities the species has in this build, every
  Pokémon at its stage's cap.
- **The checker had two holes**, found while designing: it merged every `#if` branch of the
  species files (Defiant counted for Empoleon, Lightning Rod for Zapdos, though this build has
  Gen 9's abilities), and a name without its own constant took the alphabetically first form
  (Meowstic-F, Lycanroc Dusk) where trainerproc's constant is the default form (Meowstic-M,
  Midday). Either would have let a team pass that trips the illegal-ability assert in battle.
  `validate.py` now evaluates the conditions with the build's own preprocessor and resolves
  names through `species.h`'s defines. One design (Falkner's rematch Zapdos) needed the fix.
- **Ace Trainers.** 59 new Ace Trainers (the Cooltrainer class) stand on 46 routes, 26 in
  Johto and 33 in Kanto (`ace_trainer_data.py`, trainer IDs 679 to 737): one on each route the
  player walks, two on the long ones, where their line of sight crosses the route's main path.
  `ace_trainers.py` writes their parties, scripts and map objects and checks every spot
  (reachable, not by a door, a line of sight over walkable tiles, nothing cut off: Route 20's
  first spot would have cut off a tile). They are ordinary trainers under D46 (one to three
  below the player's strongest, evolved, 31 IVs) with Imperium-style teams for the route's stage
  (the badges the player has when the route can first be reached): three Pokémon on the first
  routes, four after the first badge, five to the fourth, six from the fifth and on the routes
  past Cianwood and Mahogany (43, 47, 48), EVs from the sixth and in Kanto (since D59, full spreads
  from the 3rd badge through the Johto League and the ace's in one stat at the 2nd); every Pokémon
  with an item, a nature, an ability and four moves; every team with a plan (sand, rain, sun, snow,
  Trick Room, hazards, screens, Tailwind, terrain, pivots); no Mega Stones (since D59, Megas on a
  third of the teams from the 5th badge and two thirds from the 8th and in Kanto, counted with the
  route mini-bosses and Heart & Soul's Cooltrainers; the first Aces with one, Leander and Maxim, are
  at the 8th badge); sub-legendaries in
  Kanto only, one at most. Each has a name and texts of its own. The two on Route 23 are stage
  8: the player reaches it with eight badges, before the Johto League. Heart & Soul's own
  Cooltrainers (20, 26 teams with their phone rematches) get competitive teams that keep their
  themes (Gwen's Eeveelutions, the Blackthorn Gym's and Dragon's Den's Dragons, Irene's and
  Jenn's Water types).
- **A critic read the Aces too**, all 59 and the 26 Cooltrainer teams, as a competitive player.
  It found copies: Astrid had three of Grusha's sets, Hayate was Janine's and Koga's team one
  route from Fuchsia, Vera Bruno's and Chuck's, Sable Karen's, Evangeline the Kimono Girls'
  Eeveelutions, the Blackthorn Gym's Fran Lance's team (stronger than Clair's) and Cooltrainer
  Nick Red's. 25 teams changed: those sets went to Pokémon no boss uses (Sawk, Sirfetch'd,
  Falinks, Zoroark, Crawdaunt, Glaceon, Sylveon, Grafaiai, Greninja, Dragalge, Flapple, Haxorus),
  Articuno and Zapdos left the Aces at their own catch spots (Seafoam, the Power Plant), Suicune
  left an S.S. Aqua Cooltrainer, Emma's team is off rain and Nolan has no Wake's Barraskewda
  (Johto had three rain teams), a second Psychic Terrain team and a second screens team got other
  plans. Smaller fixes: a Focus Sash Cacturne in its own sandstorm, a Choice Scarf on a Tailwind
  team, filler moves, and four battle tips that were wrong. Two names Heart & Soul's own trainers
  have (Kenji, Roland) became Kaito and Rowan. Every changed set passed the same checks.
- **Route 29's Ace** first stood in the grass where the DexNav, Infinite Repel and level-cap play
  tests walk; a player hunting there would have walked into him too. Kaito stands at the route's
  west end, the one way into Cherrygrove City, facing the path.
- **The code review** (after the critic) found three more things. Eight Aces had the stage of
  the usual order, not of the earliest: Desmond, Miriam, Kaia and Soren can be reached from
  Ecruteak with three badges, Astrid, Nolan, Solana and Viktor with four (Surf takes the player
  to Cianwood and Mahogany). Met that early, their floors on the cap curve were above the cap,
  so the whole team battled at the cap; their stages are now 3 and 4, and they fight one to
  three below the player like the others. Route 17's Ryker and Matilda stood where a Biker
  walking the lane could see the same tile: two trainers who see the player at once battle
  together with three Pokémon each, so half of the Ace's team would have stayed out. They moved
  ((12,70), (24,62)); a check of every Ace against every trainer that turns or walks found one
  more, unlikely case (Route 3's wandering Hiker Burt and Gideon, KNOWN_ISSUES 76).
  `ace_trainers.py`'s own check only looks at a trainer's first tile and last facing. And a
  trainer's Pokémon with no moves in its party data learns its last four level-up moves, which
  can be Return (a Rocket Grunt's Raticate learns it at 28): with no friendship it hit with
  power 1. The battle code now gives 255 to a trainer's Pokémon that knows Return, Pika Papow or
  Veevee Volley and has no friendship of its own.
- Not changed: three Cooltrainers' rematches (Gaven, Beth, Reena) have their first battle's
  teams, as the critic noted; they fight at the player's level anyway.
- Evidence: `boss_rematches` (every new boss loads with its whole team at its stage's cap and
  plays to a result against the prepared six), `ace_trainers_johto`, `ace_trainers_kanto`,
  `cooltrainers` (each Ace Trainer's team size and levels, one to three below the prepared six,
  and a result), `ace_sight` (Kaito sees the player at the end of Route 29, walks up,
  battles, and stays beaten), `ace_sight_town` (the first step out of Cherrygrove onto Route 29
  is in his line), `trainer_levels` (Grunt 15's Raticate battles with 255), `validate.py`.

## D48. The TMs come in the care packages

- The user: "I also want to buy the tms just give them to me at milestones along with the care
  packages" (read as: not to buy them, but to get them at the milestones with the care packages).
- **What.** The packages carry the TMs the TM shops sell (D36), in the same steps: the starting
  package the 71 sold from the start (status moves, moves under 70 power and Heart & Soul's own
  5F stock), then the package of the k-th milestone the TMs the shops add at k badges: 44 with the
  first (multi-hit, variable-power and 70–79 power), 40 with the second (strong setup and
  hazards, 80–89), 18 with the third (90–99: Ice Beam, Thunderbolt, Flamethrower), 5, 3, 10 and 5
  with the fourth to seventh, and Explosion and Misty Explosion with the eighth. All 198 by the
  eighth badge; the Champion's and the Kanto packages bring none. Each package's message ends
  "and 71 TMs" (since 0.25.0, D74: 69, 44, 42, 18, 4, 3, 11, 5 and 2). The tiers are `tm_list.py`'s (`badges_needed`), so the packages and the shops can't
  disagree.
- A TM the player has already (bought, found or given by a Gym Leader) isn't given again while TMs
  are reusable (INFINITE TMS, on by default). With INFINITE TMS off, where teaching uses a TM up,
  the package gives one of each regardless. The TM clerks stay: they list only the TMs the player
  doesn't have (D43), so with the packages their lists are empty or short, and with INFINITE TMS
  off they sell more copies.
- **Saves from before 0.15.1.** `VAR_CARE_PACKAGE_TMS` (0x40DE, Emerald's `VAR_GIFT_UNUSED_1`: its
  only writer, `ClearMysteryGiftVars`, is compiled out with `FREE_MYSTERY_GIFT`) counts the tiers
  that have arrived. A save that received packages earlier gets all their TMs at once on its next
  step on a route or in a town ("PROF. ELM sent the TMs that go with your earlier care packages:
  173 TMs went into your TM CASE!" for a save with three badges), after any catch-up of the
  pre-0.12.0 contents and before the next new package. A package's TMs come at its end, so a
  package that stopped with the Bag and PC full brings them when its rest arrives.
- **How.** `tools/crystal_imperium/care_packages.py` writes the tiers into
  `src/data/care_packages.h` (`sCarePackageTMs`) and the catch-up's messages into
  `data/scripts/care_packages.inc` (`CARE_PACKAGE_TMS`); `src/care_packages.c` gives them, finding
  the TMs the player has with one pass over the TM case and the PC, as the shops do.
- Evidence: `care_packages` (Flip Turn and no Giga Drain after the starting package; every tier's
  TM, Giga Drain to Explosion, after eight badges; a pre-0.12.0 save gets its three badges' TMs
  after the bigger packages; a 0.12.0–0.15.0 save with three badges gets 173 TMs in one message,
  none of the fourth badge's, and only once), `tm_clerks`, `tm_shop`, `tm_shop_owned`, `tm_clerk`,
  `tm_case`, `tm_reusable`, `relearner_training_kit`, `story_opening` and the whole suite.

## D49. A cheat code for shiny Pokémon everywhere

- The user: "And add a cheat that makes all Pokemon shiny".
- **SHINYA** (aliases SHA and ALLSHINY), typed at the NES like Imperium's codes (D37), switches
  every wild and gift Pokémon shiny, and entering it again switches it back. It isn't one of
  Imperium's codes (its SHINYS and SHINYR do the starters and the roaming Pokémon, D37), so it is
  named like them.
- **How.** The code sets `FLAG_CODE_SHINY_ALL` (extended content flag 122, unreferenced before),
  which is the expansion's `P_FLAG_FORCE_SHINY` (`include/config/pokemon.h`): `CreateBoxMon` makes
  every Pokémon whose original trainer is the player shiny (wild ones, the DexNav's, static and
  gift Pokémon, the starters), the Day-Care's Eggs hatch shiny, and a script's `givemon` gives
  shiny ones. Trainers' Pokémon aren't the player's and stay as they are.
- Evidence: `cheat_shiny_all` (SHINYA on, SHA off, ALLSHINY on again; a level-50 gift Cyndaquil
  and the first wild Pokémon on Route 29, a Pidgey, are shiny: the shiny bit of their data and the
  battle's screenshot).

## D50. Emerald Imperium's base stats

- The user: "emerald imperium even makes some Pokemon stronger like it buffs their original stats
  so they're more fun to use like Pokemon that are normally weak are now strong".
- **What.** `imperium_species.py` (D45) now also takes each species' six base stats from
  Imperium's official dex and writes the ones that differ into
  `src/data/pokemon/species_info/imperium_stats.h`, overrides at the end of the species table like
  `imperium_abilities.h`: 294 species. Most are buffs to Pokémon that are weak in the official
  games: Farfetch'd 377 → 435 (75 HP), Sunflora 425 → 500 (135 Sp. Atk), Parasect 405 → 460,
  Ledian 390 → 415 (90 Attack), Raichu 485 → 515, Fearow 442 → 467 (115 Speed), Tauros, Octillery,
  Ariados, Granbull, Qwilfish, Corsola... Some only move points between stats (Flareon keeps 525
  with 95 Speed; Articuno keeps 580). Each line names the old values.
- A species is matched by its own name in the dex, as for abilities; a form the dex doesn't list
  keeps its stats. Imperium's own forms don't exist here and are skipped (D2); its own Megas were
  skipped too until 0.16.0, when D58 added them with the dex's stats and types. The dex's
  types aren't taken: only stats were asked for.
- **Both sides.** The trainers' Pokémon use the same species data, so a route trainer's
  Farfetch'd or a boss's Parasect is stronger too, as in Imperium.
- Evidence: `imperium_stats` (Farfetch'd's 75 HP and 70 Defense, Raichu's 100 Attack and Sp.
  Atk, Sunflora's 135 Sp. Atk, Flareon's 95 Speed and 65 Sp. Atk, Pikachu's own 90 Speed in the
  ROM's species table; a level-50 Farfetch'd with 150 HP, 127 before), `imperium_species.py
  --check`, and the whole suite (battles against bosses and trainers whose Pokémon changed).

## D51. Pikachu, strong without evolving, with its newest sprite

- The user: "One Pokemon in specific I want competitive and make it the most recent sprite is
  pikachu, I don't want to evolve it to be good make its stats better so I can use it full time".
- **Stats.** Pikachu's base stats are 60 HP, 90 Attack, 60 Defense, 120 Speed, 90 Sp. Atk and 70
  Sp. Def: 490 in all, from the official 35/55/40/90/50/50 (320), which Emerald Imperium keeps.
  Fast and solid on its own, a step above Let's Go's Partner Pikachu (430); Imperium's Raichu
  (515, D50) is still stronger without an item, and a Light Ball (care packages) makes Pikachu hit
  harder than it. The cosplay, cap, Partner and World Pikachu are the same Pikachu and get the
  same stats; the Let's Go starter form keeps its own. Trainers' Pikachu change too: Red's lead
  (level 100, Hasty, 252 Speed EVs) now has 372 Speed where D27 says 306.
- They are this game's own, in `src/data/pokemon/species_info/crystal_imperium_stats.h`, after
  Imperium's `imperium_stats.h` at the end of the species table.
- **Sprite.** This build shows the GBA-style sprites (`P_GBA_STYLE_SPECIES_GFX`), and for
  Pikachu that is Emerald's. The newest Pikachu sprites the engine has are its Gen 4/5-style ones
  (`anim_front.png`, `back.png` and the female's heart tail), which `P_GBA_STYLE_PIKACHU_GFX`
  (FALSE) now gives Pikachu alone, with their sizes and offsets; every other Pokémon keeps its
  GBA-style sprite.
- Evidence: `pikachu` (the six base stats and a cap Pikachu's in the ROM, Raichu's untouched; a
  level-50 Pikachu with 135 HP, 110 before; the Gen 4/5 sprite sizes for Pikachu and the GBA ones
  for Raichu; screenshots of its summary and of its back in a battle), `red` (Pikachu's 372 Speed).

## D52. DexNav marks the Pokémon already caught

- The user: "can you put something in the dexnav to show I've already caught that mon".
- **Rows.** A caught Pokémon (the Pokédex's caught flag) has a small Poké Ball at its icon's lower
  right in the area's rows: the 8x8 ball DexNav already draws at the end of a row whose Pokémon
  are all caught. The hidden row marks its Pokémon only when it shows them (detector mode on).
- **The list of every Pokémon** (SELECT): a Poké Ball at the right end of a caught Pokémon's row,
  drawn into the list's window in its own colours as each row is printed (the list menu's
  `itemPrintFunc`), so it scrolls with the names.
- Evidence: `dexnav_caught` (Route 29's DexNav and the list with nothing caught, then the same
  frames with everything caught by the CAUGHTALL code: the two first land slots' corners and the
  list's first row differ, by the balls; screenshots). `tools/emurun`'s `expectrectne` checks that
  something was drawn where it wasn't.

## D53. The follower is the lead again after the PokéVial

- The user: "when I use the pokevial, it keeps the Pokemon that was last alive as my follower
  instead of resetting to my newly healed mon".
- The follower is the first Pokémon in the party able to battle. With the lead fainted, the next
  one follows; the PokéVial healed the lead but nothing told the follower, from the L menu or a
  registered PokéVial (from the Bag, the way back to the field updates it). `HealPartyWithPokeVial`
  now calls `UpdateFollowingPokemon` when the field is up (`gMain.callback2 == CB2_Overworld`).
- Evidence: `pokevial_follower` (a fainted Cyndaquil lead and a Pidgey: the follower object is
  Pidgey; after the L menu's PokéVial it is Cyndaquil, healed to 51 HP; on 0.15.0 it stays Pidgey).
  `tools/emurun`'s `expectfind` finds an array element by a field (the follower object by its
  local ID) and checks another.

## D54. 999 PP Max from the start

- The user: "And I want 999 ppmax".
- The starting care package brings 999 PP Max, a full Bag slot (`MAX_BAG_ITEM_CAPACITY`), instead
  of 10. The other packages brought 323 more over the game (Radical Red's 153 with the 6th badge,
  10 with each of the first five, 20 to 50 with three Kanto badges and 20 at the Ice Path); they
  bring none now, so the PP Max are one stack instead of spilling into a second slot.
- PP Max fill the Bag up to 999 instead of adding to it: a save that has some gets the rest
  (`src/care_packages.c` `PPMaxShortOfStock`; `CARE_PACKAGE_PP_MAX_STOCK` is generated from the
  starting package's line, and `care_packages.py --check` refuses PP Max in any other package).
  The PP Max picked up on the maps (Whirl Islands, Dragon's Den) still add to it.
- **Saves whose starting package came before 0.15.2.** On a step outside, after the TM catch-up
  (D48), PROF. ELM sends the rest up to 999 once: "PROF. ELM sent 959 PP MAX, so now you have
  999!" (`CARE_PACKAGE_PP_MAX`). `FLAG_CARE_PACKAGE_PP_MAX` (Heart & Soul's unused extended-content
  flag 123) marks it done; a new starting package sets it too. With neither the Bag nor the PC
  able to take them, they wait for another map, as a package that stopped does. A save that has
  999 or more already only gets the flag.
- Evidence: `care_packages_start` (999 with the starting package, the flag), `care_packages` (999
  with the starting package, still 999 after the eight badge packages; a 0.12.0–0.15.0 save with
  40 PP Max gets its TMs on the first step and 959 PP Max on the next, then nothing more).

## D55. One Ace Trainer a map, at a spot chosen for it

- The user: "Why so many ace trainers in the same route in random spots, can you just make them more
  intentional and not so obvious".
- **Before.** D47 put the 59 new Ace Trainers on 46 routes, one on each route the player walks and
  two on the long ones, wherever their line of sight crossed the route's main path. Measured
  against the rules below: 13 routes had two, 11 stood on 7 routes that already have Heart & Soul's
  own Ace Trainers (Route 27 had six Ace Trainers in all), 29 stood on the main path itself, 6 in
  tall grass and 8 within three tiles of the edge where the next map joins.
- **Now every map has one new Ace Trainer at most,** and none has one where Heart & Soul has its
  own (a trainer with the Cooltrainer sprite). 21 moved off the crowded routes to caves, forests and
  other places at the same point of the story: Union Cave, Ilex Forest, the National Park, the Cliff
  Edge Gate, the Whirl Islands, the Ice Path (two floors), Dark Cave, Tohjo Falls, Victory Road
  (three floors), Viridian Forest, Mt. Moon and the square above it, Rock Tunnel (two floors),
  Diglett's Cave, the Power Plant, the Seafoam Islands and the Fighting Dojo. Their keys name the new
  place (`UNIONCAVE_BRODIE`), and their texts were rewritten for it. 36 of the 38 left on their
  routes stand somewhere new; Route 48's Solana kept her bridge, and Route 20's Bjorn is back on
  his 0.15.1 tile (sight 4 now) after the critics moved him off the Gym sign's. Route 21 has none:
  it is a Surf route whose only land is the grass patch below Pallet Town and a few sand bars,
  which nobody has to walk through.
- **Each spot was chosen as Heart & Soul's own trainers stand:** just off the walking path at a
  landmark (a bridge, a fork, a narrow pass, a cave mouth, a clearing below a ledge), with trees,
  rock, a fence or water at its back, facing the way the player comes, so the player walks into
  its line of sight without it standing in the road. `ace_trainers.py` now refuses a map with a
  second new Ace Trainer or with Heart & Soul's own, a spot in tall grass or on ice, a line of sight
  over ice, a spot within three tiles of an edge where another map joins, within three of another
  trainer or within five of a route mini-boss or a side battle (D41).
- Every Ace Trainer keeps its trainer ID, team and stage (D47, D56): one beaten in an earlier save
  stays beaten at its new spot.
- **Checks.** Six designers placed them with a map tool (main paths, reach, the rules above). An
  in-game tour then took a screenshot of every spot by day (the harness's new `teleport` puts the
  player on a tile no walk from a warp reaches), and six critics went over each screenshot and
  the map as a player would. They moved seven: Selene and Wesley a tile out from under a tree's
  crown that hid them; Naia off Route 32's fishing pier, where she made a fourth trainer with
  Heart & Soul's three fishermen, to the square in front of its Pokémon Center; Estelle out of a
  sunken yard on Route 4 nobody has to walk into, to the foot of the cliff by Mt. Moon's door;
  Edison from a line of sight over tall grass to the Power Plant's front door; Magnus out of a
  cluster with the sightseeing couple and the Rocket on Nugget Bridge, to its south half; and
  Bjorn off the only tile from which the Cinnabar Gym sign can be read.
- Fixed in `ace_trainers.py`: an Ace Trainer that moved to another map left its old object behind
  when its key stayed the same, and one moved along its own map counted its old object as a wall in
  its new line of sight.
- Evidence: `ace_sight` (Kaito, now in the plaza below Route 29's climb to the Route 46 gate, sees
  the player step into his line and battles; the defeat flag is set), `ace_sight_moved` (the first
  Ace Trainer to move, Brodie in Union Cave, the same), `ace_trainers_johto`, `ace_trainers_kanto`
  (every team as before), `ace_trainers.py --check`. `ace_sight_town` is gone: Kaito no longer
  stands by Cherrygrove. The sight tests start next to the line (`teleport`) and win the battle
  with the Ace's Pokémon at 1 HP (what they check is the line of sight and the flag).

## D56. Every trainer at the player's level cap

- The user: "Keep everything consistent I want to fight teams with the same level cap as me".
- **Before.** The bosses were at the player's level cap (D21): the Gym Leaders, the Elite Four, the
  rival, the Rocket executives, the route mini-bosses and the side battles. Every other trainer
  was one to three levels below the player's strongest Pokémon (D46), at least at its Heart &
  Soul level's place on the cap curve (D29), then scaled to 90% on EASY and 110% on HARD, and
  never above the cap. A route's trainers were a few levels under its boss, and moved with the
  player's own level rather than the cap.
- **Now every opponent's Pokémon are at the player's level cap,** on every difficulty, whatever
  the player's own level: a level-10 player with six badges meets a level-66 Rocket Grunt. It is
  the cap of the player's progress (badges, then the Johto and Kanto Leagues) in the player's cap
  table: the HARD caps with LEVEL CAP on HARD, the NORMAL ones otherwise, also with LEVEL CAP off
  (as the bosses: not 100). After the Kanto League there is no cap left, so trainers are at 100,
  as the postgame bosses already were. The bosses are as before: the cap of their stage or the
  player's, whichever is later, and their stage is the earliest point the battle can happen, so in
  play that is the player's cap too.
- **Teams made for a stage keep their Pokémon as made.** Besides the bosses' (D46), the Ace
  Trainers' (D47, D55) and Heart & Soul's Cooltrainers' with competitive teams: their party data
  has every Pokémon at their stage's NORMAL cap (`ace_trainers.py` `party_levels`; the
  Cooltrainers' stages are in `ace_trainer_data.UPGRADE_STAGES`, as 0.15.0 had them), and
  `src/data/level_cap_bosses.h` lists them (`sTeamsMadeForStage`, written by `boss_teams.py`). At
  or below that level they keep their species; raised to a later cap they evolve, except a Pokémon
  holding an Eviolite, an Everstone or an item for its own species. Before, they evolved as any
  ordinary trainer's, whatever they held (an Eviolite Gloom at 32 became a Vileplume). Unlike a
  boss, such a team is never above the player's cap, even met before its stage.
- Heart & Soul's own trainers' Pokémon evolve as their level allows, as before (D46). At the cap
  more of them are evolved: the Grunt's Koffing is a Weezing at 66. But no trainer's Pokémon
  holding an Eviolite, an Everstone or an item for its own species evolves now, whoever's team it
  is: the review found five of Heart & Soul's own trainers whose Pokémon evolved past their item
  (a Lass's Eviolite Happiny battled as a Blissey, Derek's Light Ball Pikachu as a Raichu).
- **A partner's Pokémon are at the player's cap too** (`src/battle_partner.c`): Lance's in the
  Rocket Hideout's tag battle were at Heart & Soul's 35 to 42 against two Rockets at the cap.
- EASY no longer lowers trainers' levels (ordinary trainers keep Heart & Soul's AI on it, D20; the
  bosses, Ace Trainers and upgraded Cooltrainers have the smart AI in their party data, so on every
  difficulty), and
  HARD no longer raises them (its caps, the SET style and no Bag in trainer battles stay, D25).
  The challenge menu says so: its DIFFICULTY descriptions promised -10% and +10% levels and its
  LEVEL CAP ones that only bosses follow the caps (`src/challenge_menu.c`). EASY's says "Simpler AI
  (not for bosses or Ace Trainers); trainers can't use items." (at first "Heart & Soul's AI", which
  the final review found wrong for those teams).
- **Prize money** comes from the level the trainer's Pokémon battle at (`GetTrainerBattleLevel`),
  not their party data's (KNOWN_ISSUES #39, open since 0.8.0): trainers pay in proportion to the
  cap now, e.g. a Youngster ¥240 at the first cap instead of ¥112.
- Removed: `GetLevelOnCapCurve` and its table of Heart & Soul's caps (`src/caps.c`), the "below
  the player" rule and the EASY and HARD level scaling (`src/battle_main.c`), `ace_trainers.py`'s
  `curve`. Wild Pokémon are unchanged (D28, D29).
- Evidence: `trainer_levels` (rewritten: Dragon Tamer Paul's four at 85 against a level-72 and a
  level-90 TYPHLOSION, all Dragonite; the Grunt's Koffing at 66, a Weezing, against a level-10
  one with six badges; Ace Trainer Kaito at 15 with his Shinx, Cutiefly and Riolu as made, raised
  to 85 with Luxray, Lucario and his Eviolite Cutiefly; Albert's ¥240; Ben, Whitney, Abe, Frank
  and Grunt 15 as before), `difficulty` (Albert's Pokémon at the cap on EASY, 15, and on HARD,
  12; 15 with LEVEL CAP off), `boss_levels` (the Grunt's Koffing at 66 with six badges), the Ace
  Trainer and Cooltrainer tests (`ace_trainers_johto`, `ace_trainers_kanto`, `cooltrainers`:
  every Pokémon at its stage's cap; the review found them still expecting D46's levels, and they
  were regenerated).

## D57. The Infinite Repel keeps every wild Pokémon away

- The user: "Also when you restart the Infinite repel isn't working".
- The switch itself survives a restart: `FLAG_INFINITE_REPEL_ON` is a saved flag that nothing
  clears or shares, and a test that saves with it on, resets and continues finds it on and no
  wild battle in 80 grass steps. But the Infinite Repel worked like a Repel that never wears off
  (D10): it kept away only wild Pokémon below the lead's level (KNOWN_ISSUES #47). With a weaker
  lead, or where the wild Pokémon are stronger than the lead (New Bark Town's water, 25 to 29),
  they still appeared, as if the Infinite Repel had stopped working.
- Now, as Emerald Imperium's does, it keeps every wild Pokémon away while it's on: no random
  encounter on land or water, roamers and outbreaks included (`StandardWildEncounter`,
  `src/wild_encounter.c`). What the player starts still works: Rock Smash, Headbutt, fishing,
  Sweet Scent, DexNav. Rock Smash and Headbutt find any Pokémon with it on; only a Repel's steps
  keep the weaker ones away (at first they kept the Repel rule, so with a lead at the cap they
  found nothing). The Bug-Catching Contest and the Safari Zone keep their Pokémon: they are what
  the player is there for. The repel can't be switched on or off in them: the Bag and SELECT give
  ELM's advice instead (`ItemUseOutOfBattle_InfiniteRepel`), and the L menu is closed there (at
  first only the encounters were exempt, so the player could switch it on there and be told wild
  Pokémon would stay away). The Battle Frontier's wild
  Pokémon facilities are unchanged. Its message and description say so ("Wild {PKMN} will stay
  away.").
- Evidence: `infinite_repel` (also: a level-2 lead, no stronger than Route 29's Pokémon, meets
  none in 80 grass steps; saved with the repel on, reset and continued, it is still on and no
  battle starts), `bug_contest` (with the repel on, the contest's Pokémon still appear; SELECT switches it outside
  the contest and not in it).

## D58. Emerald Imperium's Megas

- The user: "Emerald imperium also has custom Megas that I really like that would be cool".
- **What may be used (amends D2).** None of Imperium's code or files, except one release of sprites.
  Its 24 Megas' numbers (base stats, types, abilities) and their stones' names are facts from its
  official dex, which D45 and D50 already read: Imperium 1.3's (Mega Empoleon O and D, Infernape,
  Slaking and Roserade changed in 1.3). The sprites of the eight Megas Imperium had drawn (Luxray,
  Infernape, Torterra, Roserade, Empoleon's two, Dusknoir, Slaking) are iriv24's own release on Team
  Aqua's Asset Repo (`Pokemon/New Megas/iriv24/`): "you are free to use them however you want and
  make edits to them as desired", as long as each sprite's artist is credited (CREDITS.md, README).
  The other 16 are drawn with the engine's own Gigantamax sprites, as in Imperium.
- **Species.** 25, numbered 1573-1597 after `SPECIES_GLIMMORA_MEGA`, so no saved species moves.
  Toxtricity's Amped and Low Key forms each have one, as the engine splits Meowstic's Megas, so each
  goes back to its own form after a battle; `SPECIES_TOXTRICITY_MEGA`, the dex's name, is the Amped
  one. `P_IMPERIUM_MEGA_EVOLUTIONS` (`include/config/species_enabled.h`) compiles them, their
  sprites and their form changes. `SPECIES_EGG` moves from 1573 to 1598. The one saved place that
  holds it is a Hall of Fame record (an Egg in the party), and a record never holds a Mega (they
  revert before it is written), so `FixOldHallOfFameEggs` (`src/hall_of_fame.c`) reads 1573 there
  as an Egg when the records are loaded.
- **Their data.** Stats, types and abilities are the dex's. Six of the abilities are Imperium's
  own; those Megas get the official ability that plays closest:

  | Mega | Imperium's ability | Here | What changes |
  |---|---|---|---|
  | Torterra | Ice Eater: absorbs Ice moves to heal | Thick Fat | Ice and Fire moves do half: its 4× Ice weakness is 2×, not an immunity |
  | Empoleon O | Emperor's Presence: its and an ally's Water and Steel moves +30% | Adaptability | its own Water and Steel moves +33%; no ally boost (doubles only) |
  | Coalossal, Centiskorch | Mountaineer: no damage from Rock moves or Stealth Rock | Magic Guard | no Stealth Rock or other indirect damage; Rock moves hit |
  | Machamp | ORAORAORAORA!: punches hit a second time for 50% | Iron Fist | punches ×1.2 in one hit |
  | Dusknoir (hidden slot; Prankster in the others, as in Imperium) | THE GRIPPER: contact moves trap | Shadow Tag | traps every foe but a Ghost from the moment it is in, without a hit |
  | Garbodor | Parasitic Waste: attacks that poison drain | Regenerator | a third of its HP back when it switches out |

  Iron Fist (Mega Infernape) and Liquid Voice (Mega Lapras) work as everywhere in this game, without
  Imperium's changes to them (Iron Fist 1.3× instead of 1.2×, Liquid Voice also +20%): D35 and D45
  took which abilities a species has, not Imperium's changes to abilities. The rest is the base
  form's: catch rate, EV yield, Egg data, held items, category, height and weight (the Gigantamax
  entries weigh 0, which Low Kick and Heavy Slam read), learnsets (Mega Lapras's and Mega Snorlax's
  with their Egg Moves, as the dex lists them), cry and follower sprite. EXP yield is the base's +
  50, as the classic Megas'. Each has a Pokédex entry of our own, describing its sprite (the dex has
  none). A Mega with more base HP than its base form gains the difference when it Mega Evolves, as
  every stat is recalculated: a level-50 Dusknoir's 120 HP become 180.
- **Sprites.** The 16 show the Gigantamax sprites and icons: their graphics compile with the new flag
  while `P_GIGANTAMAX_FORMS` stays off, so no Gigantamax species, form change or Dynamax comes back.
  Mega Appletun shows Flapple's, a byte-identical picture. The eight drawn ones are as released;
  none came with shiny colours for Mega Torterra, Roserade or Slaking, so theirs were made here: each
  colour takes the change its base form's official shiny palette makes at the same index (the Mega
  palettes keep their base's layout). They may differ from Imperium's own: the release's screenshots
  of those couldn't be opened from here to compare. The eight show their base form's icon (none was
  released).
- **Mega Stones.** 23 items after TM198, 1001-1023, so no saved item moves: Applite serves Appletun
  and Flapple, Toxtricitite both Toxtricity, Empoleonite O and D the two Mega Empoleon. A Pokémon's
  held item has 11 bits now (`include/pokemon.h`): the last stone, 1023, would just fit in the old
  10, but no item could ever come after it. The bit was `unused_02`'s, which nothing wrote, so older
  saves read the same (the old-save test holds Loaded Dice, 762, which sets the old field's top
  bit). Names: the dex's (`EMPOLEONITE O`, `LUXRITE`, not its location sheet's "Luxite");
  descriptions in the engine's words ("This stone enables Luxray to Mega Evolve in battle.");
  icons: the classic stones' shape (Kangaskhanite's) in each Mega's colours. ¥10,000, as D9's.
- **Where.** The Goldenrod Mega Specialist sells them in D9's tiers, each in the tier of the classic
  stones Imperium gives at the same place (BALANCE.md): from 3 badges Butterfrite, Luxrite,
  Roseradite, Garbodorite, Orbeetlite, Coalossite, Applite, Sandacondite, Toxtricitite and
  Centiskite (20 stones in all); from 6 also Machampite, Kinglerite, Laprasite, Snorlaxite,
  Torterrite, Infernapite, Empoleonite O and D, Dusknoirite and Drednawite (56); from 8 also
  Slakite, Grimmite and Copperajite (65; Mega Slaking has 700 base stats and Comatose); the Johto
  Champion's list has all 70. As in Imperium, four of Sinnoh's leaders give theirs after their side
  battle (D41), each before the shop sells it: Fantina Dusknoirite, Maylene Machampite, Crasher Wake
  Drednawite and Laprasite, Byron Copperajite. MEGA gives all 70 stones (D37).
- **Room.** The Megas take 75,008 bytes of ROM. 39,748 were free: Legends: Z-A's 44 Mega cries
  (660,552 bytes of samples) were in the ROM though their Megas aren't (`P_GEN_9_MEGA_EVOLUTIONS` is
  off, D9). They now need that flag too, in the cry IDs (`include/constants/cries.h`), both cry
  tables (`sound/cry_tables.inc`) and the samples (`sound/direct_sound_data.inc`), which stay in
  step; cry IDs aren't saved. ROM: 98.13% of 32 MB, 626,356 bytes free. EWRAM: +148 bytes, the
  randomizer's run-time table of every species (260,028 of 262,144).
- **Fixed on the way:** a Low Key Toxtricity had Amped Toxtricity's form changes, so it came out of
  every battle Amped, sent out or not (pokeemerald-expansion's, since 2024). A Toxtricity a save
  already turned Amped stays Amped.
- **Not in this change:** no boss or side-battle team uses one of these Megas (their teams and
  tests would change); Imperium's changes to abilities every species has stay out (above).
- Evidence: `imperium_megas` (new: every Mega's stats, types, abilities and Mega flag in the ROM;
  Mega Luxray, Mega Machamp, Mega Empoleon D, the Low Key Mega Toxtricity, Mega Appletun and Mega
  Dusknoir with its hidden Shadow Tag Mega Evolve by R against Falkner, with their species,
  ability and stats, and are their base form after the battle, the Low Key Toxtricity and a second
  one too; MEGA gives the 23 stones), `mega_specialist` (the four lists, 20, 56, 65 and 70 stones,
  each with its tier's new stones and not the later ones), `toxtricity_low_key` (new: two Low Key
  Toxtricity stay Low Key; both came out Amped on 0.15.2), `cheat_codes` (70 stones), the old-save
  test (a Heart & Soul 2.0.6 save's Leftovers and Loaded Dice still held), `dexnav_wild_match` and
  `dexnav_any` (no Mega in Wild Variety or the DexNav list: their counts are unchanged),
  `mega_evolution`; `validate.py` (new: every compiled Mega Evolution's stone is a Mega Stone in the
  Mega Specialist's last list, which MEGA gives, every list holds the one before and sells nothing
  else, every Mega is `isMegaEvolution` and never randomized), `side_battles.py --check`,
  `imperium_species.py --check` (the dex's 24 Megas match these entries: nothing to rewrite). All
  78 play tests and the old-save test pass on mGBA and VBA-M with this ROM (TESTING.md).
  `FixOldHallOfFameEggs` is checked by reading only.

## D59. The trainer standard: every designed team redesigned

- The user, after meeting a level-39 Quilava and a level-39 Weepinbell on the rival in the Burned
  Tower: "You need to review every trainer team and do a better job ... Study the way imperium and
  radical red are built I need this on that same level", then "make the AI better, the teams
  better, do better".
- **Before.** The 234 designed battles (the bosses, the rival, Team Rocket, the side battles, the
  route mini-bosses, the Ace Trainers and the upgraded Cooltrainers) had competitive sets but kept
  many Pokémon below the stage their level calls for: 60 Pokémon in 34 battles at their own stage
  (26 past a level evolution), and 28 more on 19 teams once a battle was fought later (an Eviolite
  kept any of them unevolved: Petrel's Pupitar at 66, D56). The rival's Burned Tower team had a
  Quilava and a Weepinbell at the cap (39 on HARD caps), the starter past its evolution and the
  Weepinbell with Chlorophyll on a team with no sun.
- **The study.** Radical Red's and Emerald Imperium's trainers were studied for how they are built,
  from their public documents and data (Radical Red 4.1's boss sheet and trainer dumps, Emerald
  Imperium 1.3.1's trainer data, Boss Battles sheet and changelogs: TRAINER_STANDARD.md 0.1), for
  their rules, not for their teams (D2: no team of either game was copied, and the designers never
  opened their team lists; a review script
  compared every set and team with both games' data and found nothing copied but Red's canonical
  six, which D27 keeps). What makes them hard is not levels: their Pokémon are as evolved as their
  level allows, hold items and have natures, abilities and four moves that fit a plan, their teams
  have a setup move, priority and a pivot or hazards, bosses Mega Evolve from the early Gyms and
  have EVs, and the late bosses bring legendaries.
- **The standard,** `docs/crystal_imperium/TRAINER_STANDARD.md`: rules by code (E evolution, Z team
  size, I items, N natures, V IVs and EVs, A abilities, M moves, P plans, Megas and legendaries, C
  class themes, DB doubles, R rematches, S variety and copies, L levels), each tagged [V] (checked
  by `validate.py`, an error), [W] (a warning) or [C] (for a critic's reading). Approved for it:
  Megas on bosses and side battles from the 3rd badge, Morty included (this changes D21's "Morty
  has none"); Megas on a third of the mini-boss and Ace Trainer teams from the 5th badge and two
  thirds from the 8th and in Kanto (this changes D47's "no Mega Stones"); full EV spreads on the
  designed teams from the 3rd badge through the Johto League, none after the Kanto League (as D47
  had it; this changes D47's "EVs from the sixth"); a legendary-tier Pokémon for each Elite Four
  member and up to two for Lance, no
  restricted legendary but N's Zekrom; Red still the hardest battle (D27). EVs and IVs count with
  Minimal Grinding off (D3), as the player's do; a nature always does, so a Trick Room team's
  members (its setters and slow Pokémon) have Speed-lowering natures as well as 0 Speed IVs, and a
  fast support Pokémon such as Will's Xatu keeps its Speed.
- **The engine,** the redesign's first part: a team fought after its stage evolves as any
  trainer's does, Eviolite holders too, except a named Eviolite species (bulkier with its Eviolite
  than evolved: Golbat, Sneasel, Scyther, Chansey, Porygon2, Dusclops, Rhydon...) and a Light Ball
  Pikachu; an evolved Pokémon can hold another item (`raised_item`). A rematch tier made for a part
  of the game is offered from it on (the rematch gate by stage), which gave Gaven, Beth and Reena
  their later teams back.
- **The redesign.** Six work groups redesigned 193 of the 234 battles (the other 41 already met
  every rule a script checks), each team checked by a script against every such rule at its stage
  and at every later stage its battle can be fought, then read by a critic as a Radical Red or
  Emerald Imperium player would:
  - F1, the rival, Team Rocket and Elder Li (23): the Burned Tower rival has Pupitar with Stealth
    Rock, Crobat, Weavile, a Focus Sash Gengar, Mega Absol and his final-stage starter; Petrel's
    Hideout team has nothing left that evolves when it is fought later; Ariana's three are built
    for the tag battle beside Grunt 23.
  - F2, the Gym Leaders, the Elite Four and Lance, Eusine, Kanto and its mini-bosses, the
    rematches (30): Megas from Morty's Mega Gengar on; Will's Trick Room with Cresselia and Mega
    Slowbro, Koga's Munkidori, Bruno's Terrakion and Mega Machamp, Karen's Darkrai and Mega
    Houndoom, Lance's Raging Bolt and Latios; Chuck's and Jasmine's 5th, 6th and 7th Gym versions
    each a team of its own.
  - F3, the side battles and the Johto route mini-bosses (23); F4, the Ace Trainers and the
    upgraded Cooltrainers (42, with the Megas the standard's share needs); F5, the Cooltrainer
    rematch families (9: Gaven's tiers made for the 8th badge, the Johto League and the Kanto
    League, Beth's and Reena's for the 7th, the 8th and the Johto League).
  - F6, the 66 designed battles the others didn't cover, mostly for EV spreads, team roles and
    repeated sets: Pryce's three Gym versions each a team of its own (Iron Bundle from the 6th
    Gym, Baxcalibur too at the 7th), sets the Kimono Girls' lone Pokémon win with, priority from
    Pokémon that use it on the postgame rematches (Gale Wings Talonflame, Fake Out Munkidori, Mach
    Punch Pawmot, Shadow Sneak Mimikyu) and fewer repeated Megas (Roark's Aerodactyl, Volkner's
    Luxray, Iris's Lapras, Gardenia's Roserade, Will's postgame Latias). Red keeps his six species
    and EVs; his Mega Charizard Y now has Drought (the battle gives a Mega the ability of its base
    form's slot, and Solar Power's slot gave it Sheer Force) for a sun the team uses.
- **The validator** reports every finding by its rule: 591 warnings on 0.15.2's designed teams,
  0 errors and 0 warnings now.
- **Measured** (the play tests, 0.17.0's regression; the automated player never heals or uses the
  Bag): Whitney, the 3rd Gym, beat a six of the Pokémon a player has by then in all 36 battles it
  played with two game plans when her team was made (it took two to four of her six each time),
  and in the regression won 36 of 36 on mGBA and 35 on VBA-M, naive and planned, so her battles
  are reported, not judged. Playing game plans, the prepared six beat Morty 19 and 18 times in 24
  (mGBA, VBA-M), Jasmine 4 and 5 times in 16 (naively 3 and 1: its Ground moves miss her Air
  Balloon Magnezone, Levitate Bronzong and Skarmory) and Koga 4 and 7 times in 8; sixes built for
  them beat Karen 7 and 8 times in 18 and Blue 7 and 5 times in 16 (holding care-package items and
  Mega Evolving Ampharos, as Red's six does; with a Gardevoir and a Lucario where its Staraptor
  and Garchomp are, 1 and 2 of 24), and Red 7 times in 24 on both. Red stays the hardest battle by
  design (D27: EVs that Minimal Grinding leaves him, four Full Restores, level 100); the tests'
  sixes differ by battle, so their counts don't rank the battles.
- **The AI** is unchanged: the smart AI every trainer has (D20) was measured, on 0.16.0's teams
  before the redesign, against two more of the engine's AI flags, Try To 2HKO and Predict Move, in
  126 battles, and neither did better (D20). 0.18.0 changed it (D60).
- Not yet: Heart & Soul's 425 ordinary trainers keep their own teams at the cap (D56); they are the
  standard's next part.

## D60. The trainer AI on Emerald Imperium's level

- The user, after 0.17.0: "The trainer AI is still better in emerald imperium".
- **The study.** Emerald Imperium's AI is pokeemerald-expansion's (its base is 1.10; ours, 1.15.2, is
  newer) with about 80 commits of its own. Every AI commit EI made after its last upstream merge
  (160, December 2024 on) was read against our engine: 79 had reached upstream and are in ours, the
  others were sorted into present, partly present, absent or not applicable. EI's compiled trainer
  data and AI settings were compared with ours. No EI code was copied (D2): each behaviour below is
  written for our engine from what EI's does.
- **What made ours weaker.** Not knowledge (our trainers knew as much as EI's bosses) but flags EI
  never had, scoring defects and EI's own tuning:
  - every trainer had four flags that make it play worse: `Random Switch-ins` (inside `Smart
    Trainer`: a random member of the right kind of switch-in, not the best resist or the bulkiest),
    `HP Aware` (-2 to set-up moves, stat drops and screens once its Pokémon is at 70% HP or less,
    and to many boosts while the player's is at 31-70%, overriding the check that already decides
    whether a boost is safe), `PP Stall Prevention` (once the player switched an immune Pokémon
    into a move, that move was dropped half the time for the rest of the battle, even against
    Pokémon it would KO) and `Ace Pokemon` on all 234 designed teams (the last Pokémon stays
    out of every switch-in until it is the only one left; EI gives it to 3 bosses);
  - no trainer ever used Shell Smash: it was refused unless the Pokémon had both physical and special
    attacks, which none of the 25 trainer sets have (Pryce's Cloysters, Red's Blastoise, Brock, Misty,
    Gardenia, N...), and its score counted Attack twice and Special Attack never (an upstream typo);
  - the AI's stored HP percentage fell to 0 for the rest of a turn once it had checked whether the
    player could still KO it after a heal (a healing or draining move weighed while it was faster
    and in KO range, a Regenerator pivot, Recycle with Ripen, a healing or X item; an upstream bug),
    so later checks that turn saw a Pokémon at 0%;
  - while it chose, the AI read Bolt Beak and Fishious Rend at half power, Payback always doubled
    and Analytic by last turn's order.
- **The new AI** (`AI_FLAG_IMPERIUM`). On NORMAL and HARD every trainer has Emerald Imperium's boss
  AI (Check Bad Move, Try To Faint, Check Viability, Omniscient, Smart Switching, Smart Mon Choices)
  and none of the four flags above, even when its party data names them; EASY keeps each trainer's
  own AI: Heart & Soul's for ordinary trainers, the party data's smart AI (D5) for the designed teams
  (D20). Its behaviours, re-implemented from EI's:
  - Shell Smash whenever it is safe, by physical and special smashers alike; refused at +6, held back
    when its defences are already at -3, and White Herb only adds to a boost that is worth it.
  - Set-up safety: a boost counts only if, on its highest damage roll, the player needs two hits or
    more to KO the trainer when the trainer is faster, three or more when it is slower (a 2-5 hit
    attack counts all five); no boosting below 40% HP; Defense and Special Defense raised only
    against attacks of that kind and out of quick KO range; Bulk Up, Calm Mind, Quiver Dance and
    Victory Dance judged on their attacking stat and Speed, so the defensive half doesn't tip a
    trainer in KO range into boosting.
  - In single battles, pivots out of a lost trade with U-turn, Volt Switch, Flip Turn, Chilly
    Reception or Parting Shot (one that can lower a stat) when a good switch-in waits and no move
    KOs: moving first when the player would KO it next (keeping a third of its HP, a quarter with
    Regenerator), or moving second when it survives this hit but not the next and has no useful
    boost to lose.
  - Of two attacks that need as many hits, the clearly stronger one (its lowest roll beats the
    other's highest; for its own 2-5 hit attacks 3 hits at most), after accuracy, and not when one
    of them costs a turn or half its HP.
  - No free charge turn (Solar Beam without sun); phazing with Roar or Whirlwind into the player's
    Stealth Rock or Spikes when no attack KOs and it survives the turn (never into Guard Dog or
    Ingrain); no weather move under Cloud Nine or Air Lock; the free switch always taken while the
    player is out of reach (in the air, underground, underwater or vanished) or charging (50%
    before); the last-chance priority move 80% of the time (50% before); the player's Illusion seen
    through; Magic Guard and Rock Head counted right in recoil; Bolt Beak, Fishious Rend, Payback
    and Analytic judged by the turn order it expects.
  - EI's roll policy, judging its own attacks on their highest roll, is written
    (`AI_FLAG_IMPERIUM_HIGH_ROLLS`, with a KO-certainty tie-break so a one-roll-in-sixteen KO
    doesn't tie a sure one) but not given to any trainer: measured, it changed nothing (below).
  - The Ace rule's cost has a flip side: a team built around a late sweeper may now bring it in
    earlier, as a revenge killer, where it meets the player's healthy checks (Ace Trainer Rhea's
    Focus Sash Dragapult: the player AI beat her 6 times in 12 instead of 2). Over all the designed
    battles the trainers won by more without it (an HP lead 4.9 points smaller, t = 3.6), though not
    significantly more often (3.0 points, standard error 2.0).
- **For every AI** (not behind the flag, so EASY's and smart wild Pokémon's too), two upstream
  defects are fixed: Quiver Dance, Tail Glow, Geomancy, Clangorous Soul, Take Heart and Fillet Away
  now count as boosts Encore would lock in, as every other boost already did (the AI doesn't boost
  with them into the player's Encore, and its Encore is encouraged after the player used one), and
  the HP percentage above is kept (KNOWN_ISSUES #91).
- **HARD without badge boosts.** Heart & Soul's Gym Badges raise the player's Attack, Defense,
  Speed and Special stats by 10% in battle (Gen 3's rule); Emerald Imperium has none (Gen 4 on).
  HARD, which plays by EI's rules (D25), now has none either; NORMAL and EASY keep them.
- **The measurement.** The play tests' autopilot never switches and repeats one move, so it can't
  judge a smarter AI (D20 and 0.17.0's flag tests couldn't). A measurement build
  (`include/imperium_ai_measure.h`, 0 in a release: none of it is in the ROM) hands the player's side
  to a fixed AI, Emerald Imperium's boss set, which doesn't change with the trainer AI being
  measured; `tools/emurun/ai_measure.py` replays the 210 designed battles of the play tests (the
  same teams at the same caps) three times each and counts the player AI's wins and the margin (each
  side's HP left). The expansion's own AI-vs-AI mode had hung after the player's first Pokémon
  fainted (D27): the switch-in message named an in-game partner that doesn't exist; the measurement
  build has the player's side speak as the player.
- **Measured** (630 AI-vs-AI battles a build, mGBA; the player's AI beats a weaker trainer AI
  more often):
  - 0.17.0's AI lost 77.7% of them (487 of 627 with a result); the new AI 72.3% (455 of 629). Paired
    by trainer (the 210 battles are against 195 trainers; one fought in two battles counts once),
    the new AI did better than 0.17.0's against the player AI for 49 trainers and worse for 23 (sign
    test, z = 3.1); per trainer, the player AI won 5.6 points less often against it (standard error
    1.8) and ended its battles with an HP lead 5.3 points smaller (t = 3.6).
  - Step by step (per trainer): EI's boss flags and the behaviours with the Ace rule still on, 4.3
    points fewer player wins than 0.17.0 (HP lead unchanged); EI's roll policy added to that build,
    no change (-0.3 points, HP lead -0.5), so it isn't used; the Ace rule off as well (without the
    roll policy), 7.3 points fewer than 0.17.0 and an HP lead 5.8 points smaller. So dropping the
    Ace rule gave most of the HP-lead change (4.9 of 5.8 points) but only 3.0 of the 7.3 win points,
    within noise. The reviewed AI that ships measured as the Ace-rule-off build, within noise (the
    player AI won 1.7 points more often against it, standard error 1.4).
  - The trainers used Shell Smash 17 times (0 before); a set-up move was their last move at the end
    of 4.4% of turns (3.5%; 3.2% and 2.6% without a move repeated from the turn before, as on a turn
    it couldn't act); and they phazed with Whirlwind and Roar at most 112 times (22), 109 of them
    into their own Stealth Rock or Spikes (129 turn ends show a phazing move, 17 of them with the
    player's Pokémon still in and acting).
  - The four trainers who had looked weaker in the Ace-rule-off run were played 9 more times on
    each AI (12 frame offsets, of which the first three replay the measurement exactly): Koga lost
    7 and 9 of 9, Karen 6 and 7, Sabrina 8 of 16 and 5 of 18, Ace Rhea 6 and 2 (the Ace rule,
    above). Three runs a battle are noisy; the totals are what the decision rests on.
- **Checked.** 12 unit tests of the behaviours (`test/battle/ai/ai_imperium.c`) and one of HARD's
  badge boosts (`test/battle/badge_boost_imperium.c`) pass; the expansion's 376 AI tests give the
  same results on 0.17.0 and on this code (312 pass; the other 64 don't pass on 0.17.0 either,
  TESTING.md). They run without the Imperium flag, but none of them checks the two fixes for every
  AI. A smart wild Pokémon (a scripted battle such as Arceus's) fought after a trainer with
  `Prediction` (Red, Steven, Finley, Mualani) predicts the player's move from a copy of that
  trainer's flags, as in 0.17.0; on NORMAL and HARD the copy is now the new set without the Imperium
  flag, so it lacks the HP Aware and PP Stall Prevention that 0.17.0's copy had. A review of the
  change by four reviewers and a verifier found 10 defects, all fixed before the measurement of the
  final build, among them: the 3-hit count had also capped the player's multi-hit attacks in the
  set-up check, Roar's bonus could beat a KO and was given into Guard Dog and Ingrain, the Cloud
  Nine rule hit Chilly Reception, the slow pivot read the AI's own move limits for the player's
  moves, the 100% free switch also fired after Fly had landed, Parting Shot counted as a pivot when
  it couldn't lower a stat, and the Imperium flag leaked into smart wild battles through the
  player's copy of the trainer's flags.

## D61. The starter's generation, as in Emerald Imperium

- The user: "Can you add the option to choose your start gen 1-9 like emerald imperium".
- **Emerald Imperium.** Its public source, read as text (D2: nothing copied), its 1.3 changelog and
  its 1.3 encounter tracker: PROF. BIRCH offers a scrolling list, Gen 1 to Gen 9 (and Cancel), that
  fills the lab's three Poké Balls (grass, fire, water) with that generation's first partners, at
  Lv 5, and changes them as often as the player asks him before taking one. The ball, not the
  generation, decides the rival's team: he keeps the Hoenn starter that beats the ball's type. With
  the Mono code the list is of its types instead.
- **Here.** PROF. ELM asks at the end of his intro, after "Go on. Pick one!": he has first partner
  Pokémon from every region and can fill the balls with any generation's three; "Which generation's
  POKéMON would you like to see?" opens GEN 1 KANTO to GEN 9 PALDEA (six rows, scrolling). The
  cursor starts on the current generation, Johto's in a new game, so A keeps Heart & Soul's three,
  and B keeps the balls as they are. After a choice he names the three ("These BALLS now hold
  TURTWIG, CHIMCHAR and PIPLUP!"); the player then looks at each ball as before (picture, cry,
  "Do you want {POKéMON}, the {category} POKéMON?"). Talking to him again before taking one opens
  the list again, as often as the player likes; once a Pokémon is taken he gives the errand, as
  before.
- **The 27**, grass, fire and water, the balls' order (every generation's own first partners, the
  list Emerald Imperium has too): Bulbasaur, Charmander, Squirtle; Chikorita, Cyndaquil, Totodile;
  Treecko, Torchic, Mudkip; Turtwig, Chimchar, Piplup; Snivy, Tepig, Oshawott; Chespin, Fennekin,
  Froakie; Rowlet, Litten, Popplio; Grookey, Scorbunny, Sobble; Sprigatito, Fuecoco, Quaxly. Lv 5,
  as before; every line evolves at 16 and 36 here (D44).
- **The rival.** As in Emerald Imperium, the ball decides. `VAR_STARTER_MON` is still the ball (0
  grass, 1 fire, 2 water), so his seven battles, the police scene's stolen ball and Jessica's
  Tauros trade work as before: he takes the Johto starter that beats the ball's type (Cyndaquil
  against any grass starter, Totodile against fire, Chikorita against water). With the MONO code
  (D37) the ball decides too, whatever it holds (Cyndaquil for the left ball, and so on), so there
  his starter need not counter the player's. A rival with the chosen generation's counter would need 144 more designed sets (24 lines
  in battles 2 to 7) and 24 more first-battle Pokémon, and there are no trainer IDs for them (126
  free, 168 needed): a party-pool or party-swap project, which Emerald Imperium doesn't do either.
  Against the final forms, the Johto counter has an attack of its own type that is super effective
  on 26 of the 27; Empoleon (the Gen 4 water ball) takes Meganium's Grass attacks neutrally, and
  only Body Press (battles 3 and 5) and Earth Power (6 and 7) hit it super effectively; battle 4's
  Meganium has neither.
- **Precedence.** With the MONO code (D37) the balls hold its type's three and ELM offers no list,
  as he doesn't while the One-Type Challenge or the starter randomizer picks his Pokémon (the choice
  would change nothing, or only which random Pokémon came out). Emerald Imperium shows its Mono
  types at BIRCH; here MONO's type is chosen at the NES, as since 0.12.0.
- **Shiny.** The shiny roll stays a ball's (`ScrCmd_showmonpic` rolls it the first time each ball
  is looked at during a visit), so a new generation keeps each ball's roll and switching can't
  re-roll it. SHINYS (D37) makes the three shiny in any generation.
- **What else follows the starter.** The credits' last slide shows the Pokémon of the player's
  ball as ELM offers it (`GetStarterPokemon` now gives the chosen generation's, or MONO's; both
  showed the Johto one before). It is worked out again from the settings rather than recorded, so
  under the starter randomizer it is still the ball's own Pokémon (as before), MONO's regional forms
  (Alolan Geodude, Galarian Zigzagoon) show as their base forms (the slides go by National Dex
  number), and a One-Type Challenge switched on after the pick shows its pick. Mom's ¥10,000 gift
  is a doll of the same Pokémon when one exists: the Johto and Hoenn starters' dolls, the big
  Venusaur, Charizard and Blastoise dolls for the Kanto three, Pichu's and Duskull's for two of
  MONO's; otherwise the Johto starter's from the same ball (Chikorita's, Cyndaquil's or
  Totodile's), as before. Steven's Hoenn starter (Silph
  Co.) is still a free choice of Treecko, Torchic or Mudkip. Like the other Pokémon from outside
  Johto, a starter from Gens 3 to 9 is listed in the Pokédex once it has the National Dex (Oak, at
  Olivine's port).
- **Saves.** `VAR_STARTER_GENERATION` (0x40FC, unreferenced in every earlier build) holds 1 to 9; 0,
  a game that never chose, means Johto's. Older saves (Heart & Soul 2.0.6, every Crystal Imperium)
  read 0 there and keep their three; a save made in the lab before taking a Pokémon gets the list
  from ELM. The randomizer's seed defines, dead while the seed is the trainer ID, no longer name
  0x40FC.
- **Code.** `src/lab_starters.c` (the table, `GetLabBallSpecies`, ELM's callnatives; the lab's
  `GetLabStarterSpecies` moved there from `src/cheat_codes.c`, which keeps MONO's lists:
  `GetMonoStarterSpecies`), `data/maps/NewBarkTown_Lab_hns/scripts.inc`, `src/starter_choose.c`
  (`GetStarterPokemon`), `src/mom_savings.c` (the doll).
- **Evidence.** `starter_generations` (new play test, mGBA and VBA-M): the list from ELM's intro;
  B keeps Johto's; every generation's three balls (27 Pokémon, `VAR_STARTER_MON` 0 to 2); ELM again:
  the cursor on GEN 9 (scrolled down), B keeps it (the cursor moved first), then GEN 3 and back to
  GEN 9, each ball's shiny roll kept; Quaxly taken (Lv 5, it
  follows), no list after, the errand; SAVE and CONTINUE keep both; at Cherrygrove the rival sends
  out Chikorita against the water ball; MONO (Fighting: Machop in the middle ball), the One-Type
  Challenge and the starter randomizer: no list. Three unit tests (`test/lab_starters.c`): every
  generation's balls hold first stages of the grass, fire and water types in that order, and
  `GetStarterPokemon` gives the same; 0 and unknown values give Johto's; MONO wins over the
  generation. `story_opening` now marks Route 29's Ace Trainer (D47) as beaten before the walk
  west: its check of the first wild battle had depended on a random encounter coming before his
  tiles, and with this change's lab script that encounter no longer came.
- **Not measured.** BALANCE.md's early bosses were measured with the Johto three only; the other 24
  starters share their types and evolve at the same levels, but their win rates are unmeasured.

## D62. Pikachu keeps its stats and Zippy Zap's critical hit; the Light Ball is ×1.5

- The user, after 0.18.0: "The elite 4 was too easy, pikachu basically one shotted everybody", then "I
  want to keep pikachus stats high it's so usable just not one shot". On a first fix that also took
  away Zippy Zap's sure critical hit: "No don't do that I want zippy zap to have critical hit".
- **Why it one-shot them.** Measured with a damage calculator that copies the engine's integer damage
  code step by step and gave the engine's numbers on all 92 values checked (4 stats, the 48 rolls of
  the engine's own damage tests, 40 from 20 Elite Four cases run in the engine), and in the game
  itself:
  - D51's stats (60/90/60/120/90/70) with the Light Ball, which doubled both Attack and Sp. Atk: at
    85 (31 IVs, no EVs under Minimal Grinding, a neutral nature) 368 in both, 405 with NORMAL's badge
    boost. That is about a base-199 attacker, above Mega Mewtwo Y's Sp. Atk and Mega Mewtwo X's Attack
    at once. The item was made for Pikachu's official 55 and 50 (Emerald Imperium's Pikachu: 248
    Attack and 232 Sp. Atk with it, the same way).
  - Zippy Zap as compiled (pokeemerald-expansion's data): Scarlet and Violet's 80 power, +2 priority
    and evasion boost together with Let's Go's sure critical hit, which there goes with 50 power. A
    critical hit does ×2 here (Heart & Soul's `B_CRIT_MULTIPLIER` GEN_3), so it hits like a 160-power
    priority move (240 with STAB) that also ignores Intimidate, screens and Defense boosts.
  - Against the first Elite Four and Lance (30 Pokémon at 85; NORMAL, Minimal Grinding on), a Light
    Ball Pikachu one-shot 22 on every roll, 21 before they could move; no other attacker the
    calculator tried came close in what it KOs before the target moves (at most 13: Raichu with a
    Life Orb and the same Zippy Zap). In the game, a lone Light Ball Pikachu (Naive; Zippy Zap,
    Thunderbolt, Surf, Grass Knot; the eight badges; no switching or items) beat Koga 8 times in 8,
    Karen 4, Will 3, Bruno 1 and Lance 0.
- **The change.** Pikachu's stats stay D51's, and Zippy Zap stays as compiled (80 power, +2 priority,
  +1 evasion and a sure critical hit), as the user asked. The Light Ball raises Pikachu's Attack and
  Sp. Atk by half, not double (`battle_util.c`). With D51's 90 and 90 that is 303 Attack in battle (202
  on the summary; Adamant, 85, 31 IVs; 333 with NORMAL's badge boost) against Emerald Imperium's Light
  Ball Pikachu's 272, with this game's better bulk and Speed. Emerald Imperium's critical hits do ×1.5
  and it has no badge boosts (D60), and its Zippy Zap is 50 power with no evasion boost: per Zippy
  Zap, this Pikachu still does about 2.4 times what Emerald Imperium's does on HARD and 2.6 times on
  NORMAL (the table's 50-power row is this game's Pikachu with Emerald Imperium's move).
- **Effect.** One-shots of the 30, on every roll (before the target moves), with each Pikachu set's
  best moves:

  | Light Ball | Zippy Zap | NORMAL | HARD |
  |---|---|---|---|
  | ×2 (0.19.0) | 80, sure crit | 22 (21) | 19 (18) |
  | **×1.5 (now)** | **80, sure crit** | **14 (14)** | **11 (11)** |
  | ×1.5 (the first fix, turned down) | 80, no sure crit | 8 (7) | 6 (5) |
  | ×1.5 | 50, sure crit (Emerald Imperium's) | 9 (8) | 6 (6) |
  | none | 80, sure crit | 7 (7) | 5 (5) |

  The sure critical hit alone, with no Light Ball boost, one-shots 7: while Zippy Zap keeps its 80
  power and the crit, the one-shots can't go lower through the item. In the game, the same lone
  Pikachu still beats Koga 8 times in 8, but now never beats Karen, Will, Bruno or Lance: it knocks out
  1.1 of Karen's Pokémon a battle on average, 1.0 of Will's, 1.4 of Bruno's and 0.25 of Lance's
  (before: 4.0, 3.1, 1.6 and 0.25; in 6 of 8 battles, on both builds, Lance's AI switches Gyarados out
  to Raging Bolt ahead of Zippy Zap and nothing is knocked out). Against the rematch teams at 90,
  which the user meets next as Champion, it beats Bruno twice in 8 and the others never (0.19.0:
  Bruno 8 times, Lance 2, Will 1).
- **Also measured.** The Elite Four battle as designed (levels at 85, items, abilities, Megas, D60's
  AI). Koga's first team has no answer to a fast Electric attacker (no Ground type, no Electric
  immunity or resistance), so nothing to switch to; the AI does switch before a knockout to a
  Pokémon that resists the attack and wins the match-up (Lance's Gyarados to Raging Bolt, 6 times in
  8). The others and the rematch teams have answers (KNOWN_ISSUES #95). Emerald Imperium's Elite Four
  is stronger by design (box legendaries such as Calyrex-Shadow, Reshiram and Xerneas, and Dialga and
  Palkia in its Champion battle), which this game's trainer standard leaves out (D59); no team
  changes here.
- **Red.** His Pikachu holds a Light Ball, so it hits a quarter less: the test six now beats Red 12
  times in 24 on mGBA and 16 on VBA-M (10 and 8 before). He keeps the strongest setup by design (D27:
  all six at 100, EVs, the Prediction AI, the most Full Restores; `validate.py` checks these, not
  battle results). Pokéfan Derek's last rematch Pikachu holds one too. No trainer uses Zippy Zap.
- **Evidence.** Unit tests: `test/battle/hold_effect/light_ball.c` (the expansion's, now ×1.5 for
  every Pikachu form, both stats) and `test/battle/pikachu_imperium.c` (Zippy Zap's sure critical hit,
  80 power and +2 priority; in battle it goes first, is a critical hit whatever the roll and raises
  evasion), which fail if the sure critical hit is taken away. Play tests: `pikachu`, `red`, and the
  full suite on mGBA and VBA-M. The in-game runs gave Pikachu its nature by pressing UP nature+1
  times, around the play tests' nature bug (KNOWN_ISSUES #96).
- **Since 0.25.0 (D74)** Zippy Zap is Emerald Imperium's: 50 power, 5 PP, +1 priority and no evasion boost,
  still a sure critical hit.

## D63. RAISE TO LV. CAP: the PC brings the boxes to the level cap

- The user: "Also add something that lets you set box mon to level cap like imperium".
- **Emerald Imperium** (its public source read as text, D2; its 1.2 and 1.3 changelogs): a second nurse
  in every Pokémon Center sets one party Pokémon to the level cap, and since 1.3 every Pokémon in the
  party and the 14 boxes that has no PC mark. It writes the cap's least experience, evolves nothing
  and teaches nothing; marking a Pokémon keeps it out. It also lowered Pokémon above the cap and let
  ordinary Eggs through.
- **Here.** The Pokémon Storage System's menu has a new entry, the fifth of six, RAISE TO LV. CAP
  (between MOVE ITEMS and SEE YA!), so it works from any PC, the L menu's PC and the Pokémon Box
  Link, from the first day. (Emerald Imperium greys its two level-cap choices out until the player
  has met its move relearner, because players skipped level-up moves; here the party menu's
  relearner, LEARN MOVES, is there from the start.) A then asks "Raise N POKéMON to Lv. L? Any with
  a MARK will be left as it is." (NO first); YES raises them (the party, then a box a frame) and
  says how many, then "Evolve: RARE CANDY. Moves: LEARN MOVES.", so the player knows where the
  skipped moves are. With nothing to raise it says so and asks nothing. Emerald Imperium's
  one-Pokémon choice has no entry of its own: the Rare Candy Box's count already starts at the cap
  (D33).
- **Which Pokémon.** Every Pokémon in the party and the 14 boxes that is below the level, isn't an
  Egg (nor a Bad Egg) and has no PC mark; in a Nuzlocke, not a fainted one. Nothing is lowered: a
  party Pokémon's level is the one its experience gives, not the stored one. The Day-Care's two
  aren't covered.
- **Not at Lv. 50.** Where `FLAG_LIMIT_TO_50` holds every Pokémon at Lv. 50 (inside the Trainer
  Hill, after the first Hall of Fame; in the code also the Battle Pike and Pyramid), it says "POKéMON are treated as
  Lv. 50 here, so RAISE TO LV. CAP can't be used." and asks nothing. There stats are worked out at
  Lv. 50 and the party's stored level is 50, so a boxed Pokémon's HP reads as Lv. 50's (a Nuzlocke's
  fainted ones read as alive) and, before the experience was used for the party, a Lv. 100 Pokémon
  in the Hill with LEVEL CAP OFF was counted and set down to the cap's experience. Both found by the
  release's review and fixed before it shipped. A Rare Candy has the same stored-level problem there
  (KNOWN_ISSUES #97), and a fainted Pokémon deposited there keeps the HP it lost against its Lv. 50
  max HP (#98); both are older than this release, and fixed in 0.21.0 (D66).
- **The level.** The level cap (NORMAL or HARD); with LEVEL CAP OFF, NORMAL's cap for the player's
  progress, the level the trainers battle at (D56), not 100.
- **What changes.** The experience only, to the level's least; party Pokémon get their stats
  worked out again and their HP goes up by the max HP gained, so a full one stays full and a
  fainted one stays fainted. A boxed Pokémon keeps no level or stats: they are worked out when it is
  withdrawn. Nothing evolves and no move is learned, as in Emerald Imperium: one Rare Candy from the
  Rare Candy Box evolves a Pokémon at the cap (D33), and the relearner teaches what it skipped.
- **A fix with it.** A level gained while fainted (a Rare Candy, this option) didn't follow into the
  HP the PC keeps for a stored Pokémon (`OW_PC_HEAL`: no healing in the PC), so a fainted Pokémon
  could come back from the PC alive, a Nuzlocke revival. `CalculateMonStats` now keeps a fainted
  Pokémon's lost HP at its new max HP.
- **Saves.** Nothing new is saved: the level is in the experience, the opt-out in the marks.
- **Code.** `src/raise_to_cap.c`, the storage menu in `src/pokemon_storage_system.c`,
  `CalculateMonStats` in `src/pokemon.c`. Tests: `test/raise_to_cap.c` (9 unit tests: the level in
  each cap mode at four stages (no badges, one badge, Johto and Kanto Champion); a boxed Pokémon
  raised, nothing else changed; Eggs, each mark and Pokémon at or above the level left alone; a hurt
  and a fainted Pokémon through the PC; party stats and HP; the Nuzlocke rule; the count asked about
  is the count raised; a party Pokémon held at Lv. 50 isn't lowered; no use at Lv. 50), the two
  fainted-HP cases failing without the fix and the Lv. 50 one with the stored level; the play test
  `raise_to_cap` (the menu from the L menu's PC, refused at Lv. 50, NO, YES, the party's, BOX 1's and
  BOX 14's experience and species after, the marked ones, the Egg and the two above the cap as they
  were, the fainted one still fainted with the HP the PC keeps at its new max HP, which fails without
  the fix, nothing left to raise after, SEE YA! still last); `tools/emurun` reads a stored Pokémon's
  experience (`expectpartyexp`) and all 11 bits of a held item.

## D64. The side battles by region: Johto's in Johto, Kanto's by its Gyms, the postgame after the Kanto League

- The user: "Organize the added gym battles better, the ones I need to battle for johto region keep them
  in johto and then the kanto extra leaders organized better as well". Their answers to our questions
  (all four recommended options): Johto's eight stay in Johto and only Volkner moves; each of Paldea's
  eight waits in a Kanto Gym's town and battles once that Gym's badge is won; the nine postgame
  characters keep their spots but are hidden until the Kanto League is won; Red stays as he is (he needs
  only the Kanto League; every side battle stays optional, D41).
- **Before** (D41): Volkner, the last of Sinnoh's eight, stood at the Indigo Plateau, a Kanto map section
  in front of the League; Paldea's eight all opened together on the Johto League (`FLAG_IS_CHAMPION`),
  already set before Kanto can be reached, and stood where they liked (Iono in Lavender Town, which has
  no Gym; Brassius on Route 25); all nine postgame characters stood on their maps from a new game and only
  said "Win the KANTO LEAGUE", six of them in Johto (Wallace in Cherrygrove was the first side-battle
  character a new game met).
- **Now:**
  - Johto: Volkner waits in Blackthorn City beside Clair's Gym (21,26), still for the eighth badge. All
    eight of Sinnoh's stand in Johto, one per badge count (0 to 8).
  - Kanto: each of Paldea's eight waits in a Kanto Gym's town and battles once that Gym's badge is won:
    Katy in Pewter City (Brock's, `FLAG_BADGE09_GET`), Kofu in Cerulean City by Misty's Gym (31,31;
    `FLAG_BADGE10_GET`), Iono beside Lt. Surge's Gym in Vermilion City (19,24; `FLAG_BADGE11_GET`),
    Brassius by Erika's Gym in Celadon City (16,30; `FLAG_BADGE12_GET`), Tulip in Saffron City
    (Sabrina's, `FLAG_BADGE13_GET`), Ryme by Janine's Gym in Fuchsia City (12,32; `FLAG_BADGE14_GET`),
    Grusha on Cinnabar Island (Blaine's, `FLAG_BADGE15_GET`: Heart & Soul's Blaine battles in the
    Seafoam Islands) and Larry in Viridian City (Blue's, `FLAG_BADGE16_GET`). Before the badge each says
    whom to beat first; the lines that named their old places were rewritten. Kanto has one level cap
    (90) whatever its badges (D29), so their teams don't change.
  - The postgame: the nine stand where they did but are hidden until the Kanto League is won.
    `FLAG_HIDE_SIDE_POSTGAME` (Heart & Soul's unused extended flag 124) is their objects' flag: set at
    New Game and every Continue while `FLAG_IS_KANTO_CHAMPION` is unset (`GiveQoLKeyItems`, which a save
    from an older version also runs), cleared when it is set and by the Kanto League's Hall of Fame,
    beside `setflag FLAG_IS_KANTO_CHAMPION`. A save past the Kanto League keeps them.
- **Saves:** trainer IDs and reward flags don't change, so a battle already won stays won and a reward
  not yet given is given at the new spot. A side battle's object on a map it has left stays in its slot,
  hidden for good (`FLAG_RECEIVED_QOL_KEY_ITEMS`, set at New Game and every Continue) with a script that
  does nothing (`RetiredSideBattle_EventScript`): a save keeps its map's objects by slot and gets their
  scripts back by slot, so a deleted object would shift the slots after it and leave a save made beside
  it with no script to run. On Continue, a save from an older version made on a changed map gets the
  map's own template for an object the map gained since (before, its slot was empty in the save and a
  blank object stood at (0,0) until the player left the map), and every object's hide flag follows the
  map, so a hidden visitor or a retired slot hides once it is next spawned (`src/overworld.c`
  `LoadSaveblockObjEventScripts`; found by the release's review). An object shown on screen when the
  game was saved is restored as it was until it scrolls away or the player leaves (KNOWN_ISSUES #69);
  talking to a retired one does nothing.
- **The generator** (`side_battles.py`): a battle may name its objects' hide flag; objects left behind
  are retired, never deleted, and `--check` looks at every map for a live side-battle object outside the
  table. `boss_teams.py --check` now checks each side battle's team stage against its gate's earliest
  point (a badge count is its own stage; Falkner's to Morty's badge flags 1-4, Chuck's, Jasmine's and
  Pryce's 5, Clair's 8, a Kanto badge or the Johto League 9, the Kanto League 10), and the TM and Mega
  Stone checks of the rewards use the same stage.
- Evidence: `side_battle_spots` (new): walks up to Volkner in Blackthorn (no battle with 7 badges, his
  battle with 8) and to each of Paldea's eight but Iono (no battle without their Gym's badge, theirs
  with it), and onto the five tiles the visitors left (the Indigo Plateau, Lavender Town, Route 25,
  Vermilion's pier, Celadon's street); `side_battles`: Iono beside Lt. Surge's Gym (no battle without
  his badge), Cynthia's spot empty on a new game and her battle once the Kanto League's flags are set,
  Wallace and Wally shown after it; the old-save test (Continue hides the postgame visitors); the
  generators' `--check` modes.

## D65. BOSSES: who to beat on the way to Red

- The user: "add a tracker that helps track who I need to beat like a trainer list leading to the boss
  bottle red". Their answer to our question: every Gym Leader, both Pokémon Leagues, every visiting
  challenger and Red, on JOHTO, KANTO and TO RED pages, the next one marked, beaten ones ticked,
  uncollected rewards flagged (the recommended option; the story battles left out). Emerald Imperium
  has no such list: this one is our own (D2).
- **Where:** a ninth L-menu entry, BOSSES, after STATS (D34), always there. A fades to the list, as
  the DexNav does; B goes back to the L menu with its cursor on BOSSES, B again to the field. Nine
  entries fill the L menu: its tiles end at 0x122, below the YES/NO box's at 0x125, and its rows fill
  the screen's 20; `STATIC_ASSERT`s in `src/l_menu.c` stop a tenth. Not with BUTTON MODE L=A, where
  the L menu doesn't open (KNOWN_ISSUES #44).
- **The pages** (L and R, or LEFT and RIGHT; no wrap; each keeps its place while the list is open):
  - JOHTO: Candice, Falkner, Bugsy, Gardenia, Whitney, Fantina, Morty, Maylene, Chuck, Wake, Jasmine,
    Byron, Pryce, Roark, Clair, Volkner, the Johto League (each Gym followed by the visitor that opens
    after it).
  - KANTO: Brock, Katy, Misty, Kofu, Lt. Surge, Iono, Erika, Brassius, Sabrina, Tulip, Janine, Ryme,
    Blaine, Grusha, Blue, Larry, the Kanto League.
  - TO RED: Wallace, Cynthia, N, Cyrus, Iris, Wally, Archie, Maxie, Geeta, Red.
- **A row:** a tick once beaten (a "!" while a visitor's reward waits), the name and the place. The
  next boss on the way to Red (the first Gym, League or Red not beaten, in page order) is red; a
  visitor whose battle isn't open yet is gray. The top bar names the page and how many of its rows
  are beaten ("5/17 BEATEN"). An info window under the list says what the row is and what opens it
  ("GYM 4 - ECRUTEAK CITY", "OPTIONAL - OPENS WITH 5 BADGES", "OPTIONAL - OPENS AFTER BROCK'S BADGE",
  "OPTIONAL - OPENS AFTER THE KANTO LEAGUE", "LAST BOSS - AFTER THE KANTO LEAGUE") and how it stands
  ("NEXT ON THE WAY TO RED", "OPEN - TALK TO HER FOR A BATTLE", "BEATEN - REWARD WAITING: TALK TO
  HER", "BEATEN"). The list opens on the next boss's page with the cursor on it (on RED once all is
  done). It looks like Heart & Soul's challenge menu (its top bar, frame and colours).
- **States** read flags the game already keeps, so the list needs no save data and works on old saves:
  a Gym's badge flag, the Leagues' champion flags, `FLAG_DEFEATED_RED`, a visitor's trainer flags (either
  of Gardenia's two teams) and reward flag, and its gate tested as its script tests it (the badge count,
  or the gate's flag). A visitor beaten before its gate opens (a save from before 0.21.0's Kanto gates)
  shows as beaten. NEXT is only a suggestion where the order is free (Johto's fifth to seventh Gyms,
  most of Kanto's), and Whitney and Clair stay NEXT until their badge, which comes after their battle.
- **Data:** `tools/crystal_imperium/boss_tracker.py` writes `src/data/boss_tracker.h`: its own rows for
  the Gyms, the Leagues and Red, and the visitors' from `side_battles.py`'s table (name, trainer IDs,
  reward flag, gate and the place's map section), so a visitor who moves or opens at another point
  moves in the list too. `--check` (in CI, after `side_battles.py`) stops on a visitor missing from the
  pages, a main row's flag no script sets, and a name, place or line that doesn't fit.
- **Cost:** ROM +5,648 bytes; EWRAM +4 bytes (one pointer to the list's state, allocated while it is
  open, about 18 KB of heap, and freed when it closes); no save data.
- Evidence: `test/boss_tracker.c` (10 unit tests: the pages and their order; NEXT on a new game
  (FALKNER), with badges 1 to 4 (CHUCK), with eight (the JOHTO LEAGUE, then BROCK), after the Kanto
  League (RED) and none after Red; visitors never NEXT; every visitor LOCKED until its gate, OPEN, then
  REWARD and BEATEN; a page's count; every text fits); `boss_tracker` (the L menu's nine entries, the
  list on the next boss, L/R and LEFT/RIGHT, scrolling, B back to the L menu with the list's memory
  freed, marks for badges, a beaten visitor with and without its reward, the KANTO and TO RED pages
  later in the game); `l_menu` (nine entries); the old-save test (BOSSES opens on a Heart & Soul save,
  FALKNER next).

## D66. Nothing works from the Trainer Hill's Lv. 50

- Found by 0.20.0's review (KNOWN_ISSUES #97, #98). On the post-game Trainer Hill's floors (and, in the
  code, in the Battle Pike and Pyramid) `FLAG_LIMIT_TO_50` makes `CalculateMonStats` store Lv. 50 for the
  party and work stats out at 50. Heart & Soul has no PC on those floors, but this game's portable PC
  (the L menu's PC and the Pokémon Box Link) and its Rare Candy Box reach them:
  - a Rare Candy worked from the stored Lv. 50: a Lv. 70 Cyndaquil given one there was Lv. 51 after the
    Hill;
  - the PC keeps the HP a Pokémon lost (`OW_PC_HEAL`), there measured against Lv. 50 stats: a Lv. 70
    Quilava that fainted and was deposited there came back with 43 HP after the Hill, a Lv. 30 one with
    65,492 (the number wrapped around); a Pokémon withdrawn there got Lv. 50 stats the same way.
- **Now:** one rule, `ArePokemonTreatedAsLevel50()` (`src/pokemon.c`, the flag). While it holds:
  - the storage menu refuses DEPOSIT POKéMON, WITHDRAW POKéMON and MOVE POKéMON, as it refuses RAISE TO
    LV. CAP (D63): "POKéMON are treated as Lv. 50 here, so they can't be moved." MOVE ITEMS still works;
  - level-up items (Rare Candies, the Rare Candy Box, Exp. Candies) aren't used: the party menu says
    "POKéMON are treated as Lv. 50 here, so it won't have any effect." (until A or B) before the count
    and before the evolution a Rare Candy at the cap would start (D33), and `PokemonUseItemEffects`
    skips the level-up for any other caller;
  - a Nuzlocke's sweep of fainted Pokémon (after field poison) leaves them in the party: the PC would
    keep the HP they lost against Lv. 50 (the Hill's battles were exempt already). Leaving the Hill
    works their HP out at the real level again, and the next sweep counts them (found by the release's
    review).
- Evidence: `test/trainer_hill.c` (3 unit tests: the rule is the flag; under it a Rare Candy on a Lv. 70
  Pokémon isn't used and it is still Lv. 70 after the Hill, then Lv. 71 with a candy outside it; a
  Nuzlocke's fainted Pokémon stays in the party); `raise_to_cap` (under the flag DEPOSIT, MOVE POKéMON
  and WITHDRAW give the message and no storage screen opens; a Rare Candy from the Bag on a Pokémon at
  the cap gives the message, and the party menu stays: no evolution, nothing changed); `l_menu` (with
  one Pokémon in the party, where WITHDRAW would open the boxes, it gives the message under the flag).

## D67. One friendship Berry is enough

- The user: "pomeg berry isn't giving max friendship to help evolve". The six Berries the Goldenrod Dept.
  Store 2F sells for friendship (D45: Pomeg, Kelpsy, Qualot, Hondew, Grepa and Tamato, ¥20) worked as in the
  official games: friendship +10 below 100, +5 below 200 and +2 from there (more with a Soothe Bell), each
  lowering an EV by 10. A Pokémon at the usual 70 needed about 33 of them to reach the 220 a friendship
  evolution asks for (`P_FRIENDSHIP_EVO_THRESHOLD` is Gen 3's).
- **Now:** one of the six raises friendship to the maximum, 255 (`IsMaxFriendshipBerry`, used where
  `PokemonUseItemEffects` changes friendship, `src/pokemon.c`), so a Pokémon that evolves by friendship
  evolves at its next level-up (a Rare Candy, at the cap too, D33), at the time of day its evolution names.
  The rest is as before: the Berry still lowers its EV by 10; with none to lower it still raises
  friendship; at maximum friendship it only lowers the EV, and with that EV at 0 too it won't have any
  effect; where the game changes no friendship (the Battle Pike and Pyramid) it changes none. Other items
  that change friendship (vitamins, the bitter herbal medicines) keep their small steps.
- All six, not only the Pomeg Berry: the shop and the guides sell and describe them together as the
  friendship Berries, and since each lowers a different EV a player can pick one whose stat the Pokémon
  doesn't use. Their Bag descriptions ("Makes a Pokémon friendly but lowers base HP.") still hold.
- Saves: nothing new is saved.
- Evidence: `test/friendship_berries.c` (6 unit tests: the six follow the rule, HP Up, the Oran Berry and the Soothe Bell don't; one from 70
  friendship gives 255 and lowers its EV from 100 to 90; with 0 friendship and no EV it still gives 255; at
  255 a Pomeg lowers HP EVs from 15 to 5 and 0, then changes nothing; a Golbat at 70 has no evolution, after
  one Pomeg Berry its level-up evolution is Crobat; HP Up still raises friendship by a few points);
  `friendship_berries` (play test: one Pomeg Berry from the Bag and a Rare Candy turn Golbat into Crobat,
  one Tamato Berry and a Rare Candy Chansey into Blissey, and another Pomeg Berry on Crobat, at 255 with
  no HP EVs, won't have any effect and stays in the Bag).

## D68. Legendaries on the Elite Four and Lance

- The user: "crystal imperium is still too easy, elite 4 teams should have way more legendaries, more boss
  fights in the game with more legendaries as well". Their answers to our questions: three legendaries for
  each of the Elite Four in the first battle and four for Lance, all six on their rematches; box legendaries
  (Mewtwo, Lugia, Ho-Oh, Kyogre, Groudon, Rayquaza, Arceus...) wherever legendaries are allowed.
- **Rule P4 (TRAINER_STANDARD, `trainer_rules.py`)**, before: none before stage 5; one Paradox Pokémon or
  Ultra Beast at stage 5-6; one sub-legendary or mythical from stage 7; each Elite Four member one, Lance up
  to two; at most three after the Johto League; no restricted legendary (N's Zekrom the one exception).
  **Now:** a restricted legendary counts like the other legendary-tier kinds; the Elite Four's first battle
  has exactly three each and Lance four; their `_2` and `_POSTOBC` rematches six; other bosses up to one at
  stage 5-6 (Paradox or Ultra Beast), two at stage 7, three at stage 8 and four after the Johto League;
  mini-bosses and Aces as before, without restricted legendaries; Red keeps his classic six (D70). Rule P3:
  a team of six legendary-tier Pokémon needs no Mega (few legendaries have one).
- **The first battle** (cap 85), each member's type and plan kept, a Mega on each:
  - Will: Azelf (Stealth Rock, Taunt), Lunala (Calm Mind) and Mega Mewtwo Y behind Xatu's screens, with
    Gallade and Reuniclus;
  - Koga: Pecharunt (Parting Shot), Choice Specs Naganadel and Eternatus with Toxapex's Toxic Spikes,
    Alolan Muk and Mega Beedrill;
  - Bruno: Terrakion (Stealth Rock), Koraidon (its own sun, Choice Band) and Choice Scarf Urshifu with
    Hitmontop, Conkeldurr and Mega Machamp;
  - Karen: Ting-Lu (Stealth Rock), Swords Dance Chien-Pao and Nasty Plot Darkrai with Umbreon, Honchkrow and
    Mega Houndoom;
  - Lance: Dialga (Stealth Rock), Raging Bolt, Latios and Dragon Dance Zygarde with Mega Gyarados and
    Dragonite.
- **The rematches**, all six legendary: Will Deoxys, Tapu Lele, Hoopa Unbound, Lunala, Solgaleo and Mega
  Mewtwo X (after the Kanto League: Deoxys, Azelf, Lugia, Necrozma, Lunala, Mega Mewtwo Y); Koga Nihilego,
  Pecharunt, Naganadel, Eternatus, Poison Arceus and Okidogi (then Munkidori and Fezandipiti for Naganadel and
  Okidogi); Bruno Great Tusk, Iron Hands, Koraidon, Rapid Strike Urshifu, Marshadow and Zamazenta (then
  Terrakion, Buzzwole, Koraidon, Urshifu, Pheromosa and Crowned Zamazenta); Karen Ting-Lu, Yveltal, Hoopa
  Unbound, Chien-Pao, Roaring Moon and Darkrai (then Iron Jugulis for Hoopa); Lance Dialga, Palkia,
  Rayquaza, Raging Bolt, Regidrago and Mega Latios (then the Origin forms of Dialga, Palkia and Giratina,
  Rayquaza, Zygarde and Mega Latias).
- Some legendaries this build doesn't have (Kyurem's fused forms, Dusk Mane Necrozma, Shadow Rider Calyrex)
  or can't Mega Evolve here (Darkrai): `validate.py` checks every species, ability and move.

## D69. A much harder rival

- The user: "Also the rival is so damn easy".
- **His first battle** (Cherrygrove, no badges, cap 15) was Heart & Soul's: his starter alone. Now three Pokémon:
  Gastly (Eviolite; Hypnosis, Hex), Sneasel (Eviolite; Ice Shard, Knock Off) and his starter with an Oran Berry
  (rule Z1's table: the rival has three at stage 0).
- **Every battle from the second** uses Red's AI (with `Prediction`, D27) and more potions in his bag (two Super
  Potions at Azalea, two Hyper Potions at the Burned Tower, three Full Restores from Goldenrod).
- **Legendaries**, as rule P4 now allows a boss (D68): two in the Goldenrod Underground (Choice Specs Darkrai,
  Spectrier, in place of Alakazam and Gengar), three on Victory Road (Choice Scarf Chien-Pao, Choice Specs
  Spectrier, Darkrai with Hypnosis, in place of Weavile, Gengar and Ursaluna), four on Mt. Moon (Yveltal,
  Spectrier, Chien-Pao, Hoopa Unbound with Mega Tyranitar and his starter) and four at the Indigo Plateau
  (Roaring Moon, Yveltal, Spectrier, Chien-Pao with Mega Tyranitar and his starter). His line stays his ace.

## D70. Red's classic six, maxed out

- The user: "Red was super easy" (0.21.1's red play test: the planned counter six beat him 12 and 16 times in 24
  on mGBA and VBA-M). Their answer: keep his classic six (Pikachu, Espeon, Snorlax, Venusaur, Blastoise,
  Charizard), no legendaries, maxed out.
- **Psychic Terrain and Tailwind.** Both of his battles start in a permanent Psychic Terrain and a permanent
  Tailwind on his side (`STARTING_STATUS` in `boss_teams.py`, trainerproc's `Starting Status`; rule P7 allowed a
  permanent terrain or Trick Room on postgame bosses, and now Red's Tailwind). The Tailwind doubles his six's
  Speed for the whole battle. The terrain
  blocks priority moves aimed at his grounded Pokémon (Zippy Zap, Fake Out, Sucker Punch, Mach Punch, Extreme
  Speed...) and powers Espeon's Psychic moves by 30%. He uses no priority himself (rule M8 exempts a team that
  starts in Psychic Terrain), so Pikachu drops Fake Out and Volt Tackle for Thunderbolt, Surf, Grass Knot and
  Volt Switch, Light Ball and Timid. Venusaur is a bulky sleeper (Sleep Powder, Giga Drain, Sludge Bomb,
  Synthesis; Black Sludge, Bold; the rematch Earth Power); Snorlax, Espeon, Blastoise and Mega Charizard Y keep
  their plans (Mt. Silver's snow needs his own weather, rule P6: Drought).
- Unchanged: level 100, his EVs (the only ones Minimal Grinding keeps), four Full Restores, the AI with
  `Prediction`.
- Measured (`red` play test, mGBA, 24 battles each, the counter six played to a plan): 0.21.1's counter six,
  which leans on priority (Sucker Punch, Mach Punch), beat 0.21.1's Red 12 times and this Red with the terrain
  alone never. A six prepared for the terrain (no priority; Mega Mewtwo Y, whose Psystrike the terrain powers,
  for Blastoise) beat him 12 times with the terrain alone and 7 times with the terrain and the Tailwind, which
  is the Red of 0.22.0. The play test keeps that six and asks for at least one win in 24: hard, still beatable.

## D71. The randomizer's LEGENDARIES works with BALANCING

- The user: "when I add legendaries into the wild Pokemon randomizer they don't show up". The challenge menu's
  randomizer has BALANCING (similar Pokémon by evolution stage; on in a new game) and LEGENDARIES ("Include
  legendary Pokémon in randomization!"). With BALANCING on, `GetRandomizerOption` returned `MON_EVOLUTION`
  whatever LEGENDARIES said, and that mode keeps legendaries in a group of their own: a legendary only ever
  replaced a legendary, so LEGENDARIES ON put none on a route. It worked only with BALANCING off.
- **Now** (`src/randomizer.c`): with both on, the mode is `MON_EVOLUTION_WITH_LEGENDARIES`, where legendaries
  join the evolution-stage groups (most of them with the Pokémon that don't evolve; Cosmog, Type: Null, Kubfu,
  Poipole and Meltan by their stage). The species table is rebuilt for the new mode. It applies to everything
  the randomizer changes (wild Pokémon, DexNav, trainers, gifts, Eggs), as LEGENDARIES did with BALANCING off.
  LEGENDARIES off is unchanged.
- Evidence: `test/randomizer_legendaries.c` (3 unit tests: with BALANCING on and LEGENDARIES off no Pokémon
  becomes a legendary over three seeds; with both on some do; with BALANCING off and LEGENDARIES on some do, as
  before).

## D72. Legendary guardians and the Mt. Silver gauntlet

- The user: "more boss fights in the game with more legendaries as well" and "Red was super easy"; asked, they
  chose both legendary guardian bosses at legendary spots, scaled to that point's level cap, and a postgame
  gauntlet of legendary-heavy bosses before Red, all in BOSSES, with box legendaries everywhere legendaries are.
- **Now** (`tools/crystal_imperium/side_battles.py` GUARDIANS and GAUNTLET, `boss_teams.py`): twelve new side
  battles (trainers 738 to 749, rewards `FLAG_SIDE_REWARD_<NAME>` in the free flags 125 to 136):
  - Guardians: Flannery (Burned Tower 1F, 3 badges), Juan (Whirl Islands 1F, 4), Winona (Tin Tower 1F, 8), Roxanne
    (Mt. Moon's square, Brock's badge), Wattson (Route 10's Power Plant entrance, Lt. Surge's), Lorelei (Seafoam
    Islands 1F, Blaine's) and Giovanni (Cerulean Cave 1F, the Kanto League). Hoenn's Gym Leaders and Kanto's old
    Elite Four and its old boss, none of whom HnS uses; the Frontier Brains are left out because HnS has them in
    its Battle Frontier.
  - The gauntlet: Sidney (Mt. Silver's outside), Phoebe (1F's waterfall room), Drake (2F), Glacia (the snowfield,
    in its snow) and Steven (3F, before the summit), there once the Kanto League is won (`FLAG_HIDE_SIDE_POSTGAME`,
    like the postgame visitors of D41).
  - Each team: six, its stage's EVs (none after the Kanto League, as the other visitors), one Mega, a setup move,
    priority and a pivot or hazards, and exactly two legendary-tier Pokémon by stage 4, three at 5 to 7, four at 8
    and five after a League, of any kind (rule P4's new branch for `trainer_rules.GUARDIANS`). No legendary the
    player meets on the same or the next map (P5: no beasts in the Burned Tower or Tin Tower, no Lugia, Articuno,
    Zapdos or Mewtwo by their own spots).
  - Their objects are added at the end of each map's object list, so a save made on one of these maps keeps its
    objects' slots. The battles are optional: the story and Red need none of them. BOSSES lists them by where they
    come in the game (JOHTO, KANTO, TO RED).
- Evidence: `tools/emurun/tests/legendary_guardians.emu` (each of the twelve talked to on its map: the six with a
  badge gate give a not-yet line without it and no battle; with the gate every battle is against
  `TRAINER_SIDE_<NAME>_HNS` with six Pokémon), `boss_tracker.emu` and `test/boss_tracker.c` (56 rows, 37 visitors),
  `validate.py` (0 errors), `side_battles.py --check`, `boss_teams.py --check`, `boss_tracker.py --check`.

## D73. Harder: trained trainers, prediction for everyone, no badge boosts on NORMAL

- The user: "Harder harder harder, the game is too easy" (after "Red was super easy" and "the rival is so damn
  easy"). The biggest gap found: Minimal Grinding (on by default) set every Pokémon's EVs to 0 but Red's (D27), so
  every boss's competitive spread did nothing, and the teams with no EVs in their data (route trainers, the
  first Gyms and rival battles, the postgame visitors) had none anyway.
- **Now**, on NORMAL and HARD:
  - Under Minimal Grinding a trainer's Pokémon keeps its EVs (`src/pokemon.c` `KeepsEvsUnderMinimalGrinding`:
    any Pokémon in `gEnemyParty` in a trainer battle); the player's and wild Pokémon still battle with 0.
  - Every opponent's Pokémon is trained when its party is made (`src/battle_main.c` `TrainTrainerMon`, after
    its party data's EVs): what the data leaves of 510 EVs goes, 252 at most a stat, to the stat its damaging
    moves use (by count; an even mix takes the higher base stat; none: HP), then Speed (HP with 0 Speed IVs, a
    Trick Room set), then HP, Defense and Sp. Def. A spread of 508 or more is left as it is. A Pokémon with no
    nature in its data (`NATURE_HARDY`, which trainerproc writes for none; no team names Hardy) gets one that
    raises that stat and lowers one it doesn't use: Adamant or Modest, Lonely or Mild for a mix, Brave or Quiet
    on Trick Room, Bold or Relaxed with no attacks (`MON_DATA_HIDDEN_NATURE`, so the personality, gender and
    ability stay).
  - Every trainer's AI has `AI_FLAG_PREDICTION` (`IMPERIUM_TRAINER_AI` in `src/battle_ai_main.c`): move and
    switch prediction, which only Red and the rival had (D27, D69).
  - No Gym Badge stat boosts on NORMAL either (`ShouldGetStatBadgeBoost`), as on HARD since 0.18.0 (D25, D60).
- EASY keeps everything as before: only Red's Pokémon keep their EVs, nothing is trained, each trainer's
  party-data AI, and Heart & Soul's badge boosts.
- The team data and its rules don't change (`TRAINER_STANDARD.md` V4 still says which teams have EVs in their
  data); the battle fills the rest. D27's "only Red keeps his EVs" now holds on EASY only; Red still has the
  most Full Restores, his own spreads, the Psychic Terrain and Tailwind (D70).
- Evidence: `tools/emurun/tests/trained_trainers.emu` (Youngster Joey's level-15 Rattata on NORMAL: 40 Speed and
  38 Attack, trained Adamant, and the prediction flags; on EASY 31 and 26, no prediction),
  `test/trained_trainers.c` (6 tests), `test/battle/badge_boost_imperium.c` (boosts on EASY, none on NORMAL or
  HARD), `test/battle/badge_boost.c` (the engine's boost tests, on EASY), `red.emu` (Red's Pikachu keeps its 372
  Speed).

## D74. Emerald Imperium's moves

- The user, after 0.24.0: "Update the movesets, some moves are normal type when they need to be fairy for
  example, and the power is 40 instead emerald imperium buffing the moving, copy everything from emerald
  imperium".
- **Source.** Emerald Imperium's official dex (D45), the same saved copy of its page script: its 937 moves with
  type, power, accuracy, PP, category and flags. Imperium follows Radical Red's move changes and has a few of its
  own (its changelog, 1.3: Ion Deluge 5 PP, Mighty Cleave 90, Barb Barrage doubles against any status, Raging
  Bull's type for Granbull and Bouffalant).
- **The numbers.** `tools/crystal_imperium/imperium_moves.py --ei-dex PATH` compares every move with this game's
  compiled data (`species_db.py`) and writes the 163 moves that differ, 199 values, as designated overrides at the
  end of `gMovesInfo` (`src/data/moves_info_imperium.h`, included while `B_IMPERIUM_MOVE_DATA` is on in
  `include/config/battle.h`):
  - 5 types: Covet Fairy, Cut and Snap Trap Steel, Flash Electric, Jaw Lock Fighting.
  - 55 powers, 40 of them up: Mud-Slap 20 → 40, Rock Smash 40 → 60, Mega Drain 40 → 60, Cut 50 → 75, Leech Life
    60 → 80, Shadow Punch 60 → 80, Poison Fang 50 → 75, Needle Arm 60 → 95, Shadow Claw 70 → 80, Attack Order
    90 → 120, Inferno and Supercell Slam 100 → 120, Blast Burn, Hydro Cannon and Frenzy Plant 150 → 160... and
    15 down: Self-Destruct 200 → 100, Explosion 250 → 150, Poison Sting 30 → 15 (Heart & Soul's buffs), Roar of
    Time 150 → 80, Chloroblast 150 → 120, Zippy Zap 80 → 50, Sparkly Swirl 120 → 95...
  - 103 accuracies, 90 of them to 100% (Hyper Beam, Rock Slide, Play Rough, Draco Meteor, Leaf Storm, Overheat,
    Icicle Crash, the starters' 160-power moves...), Stone Edge and Power Whip 90%, Dark Void 80%, the Hisuian
    storms 90%.
  - 28 PP, 21 of them down: Substitute, Fake Out, Charm and the Protect family 5, Giga Drain 10...
  - Flash and Diamond Storm special; Spike Cannon, Flash Cannon and Snipe Shot ballistic, False Swipe and Shadow
    Claw slicing, Armor Cannon a pulse move.
  - Left alone as the same value written two ways: a move that can't miss (accuracy 0 here, 999 in the dex), a
    status move's accuracy, and power worked out in battle (1 here: Return, Beat Up...).
- **The effects.** The dex holds numbers and descriptions; the effects that go with them are Radical Red's (its
  changelog, PokéPorto's copies), where the dex's numbers and descriptions agree:
  - Flash: a 60-power special Electric attack, 50% to lower Attack (it was an accuracy-lowering status move).
  - Roar of Time: 80 power, 10 PP, −6 priority, forces the target out like Dragon Tail; no recharge.
  - Jaw Lock traps only the target. Ice Hammer no longer lowers the user's Speed.
  - Zippy Zap: 50 power, 5 PP, +1 priority and a sure critical hit, no evasion boost.
  - Chloroblast: 120 power, recoil of ⅓ of the damage instead of half the user's HP.
  - Bitter Malice: 60 power, double against any status condition, 30% frostbite. Barb Barrage: double against
    any status condition (Imperium 1.3), not only poison; 30% poison.
  - Rock Slide flinches 20% of the time (30%). Springtide Storm can't miss in rain.
  - Raging Bull has its user's primary type: Granbull's is Fairy; a Normal type's stays Normal and Paldean
    Tauros's are as before (`src/battle_main.c`).
  - **Frostbite instead of freeze** (`B_USE_FROSTBITE`): the dex says Ice Beam and Blizzard "May cause
    frostbite". Frostbite does 1/16 of the HP each turn and halves Sp. Atk; the Pokémon still moves.
- **Left out**, as Imperium's dex doesn't show them: Radical Red's added effects and no recharge after a KO for
  Blast Burn, Hydro Cannon, Frenzy Plant and Meteor Assault (the dex keeps the recharge and 5 PP), Razor Shell's
  critical hits (the dex: lowers Defense), Will-O-Wisp and Thunder Wave never missing for a user of their type,
  Bleakwind Storm's frostbite, Frost Breath's freeze, Misty Explosion's Sp. Def drop, and Radical Red's ability
  changes (Imperium's abilities are D45's).
- **Zippy Zap and D62.** The user asked in 0.19.0 that Zippy Zap keep its sure critical hit. Imperium's keeps it;
  its power, PP, priority and evasion boost are now Imperium's. Koga's first team still has nothing faster than
  it (#95), but at +1 his Shadow Sneak now ties it and goes by Speed.
- **Descriptions.** Imperium's text isn't copied (D2): the moves whose effect changed get descriptions written
  here; Roar of Time uses Circle Throw's.
- **What follows the numbers.** The TM shops' badge tiers (`tm_list.py` reads the overrides): Leech Life moves
  from 0 badges to 2, Poison Fang from 0 to 1, Shadow Claw from 1 to 2 and Supercell Slam from 4 to 6, so the shops sell 69 TMs with no badges
  and 113 with one (71 and 115 before; `tm_clerk`, `tm_clerks`, `tm_shop` and `tm_shop_owned` count them); the care
  packages' TMs with them (`care_packages.py`): 69, 44, 42, 18, 4, 3, 11, 5 and 2. The trainer standard (`validate.py`, which reads the compiled
  moves): 0 errors. Imperium's dex isn't in CI (its script stays out of the repository, as for
  `imperium_species.py`); the generated file is checked in and `--check` runs where the dex is saved.
- **Heart & Soul's FAIRY TYPES** (a challenge option, on in a new game): off, every Fairy move becomes Normal or
  another type and Fairy Pokémon lose the type, Covet included.
- Evidence: `test/battle/move_imperium.c` (15 tests: the numbers, each changed effect in battle, frostbite from Ice
  Beam), `test/battle/pikachu_imperium.c` (Zippy Zap), and the engine's tests of these moves compared with
  0.24.0's (TESTING.md).

## D75. Wild Pokémon: the day's set and surprises

- **Taken out in 0.25.1** at the user's request (D76): each area keeps its randomized Pokémon for the whole game
  again, and there are no surprise battles.

- The user: "also make the randomizer for wild pokemon more robust I want to be a bit more surprised with what I
  find".
- **Why it wasn't.** With Heart & Soul's randomizer on for wild Pokémon, MAP SEEDED (on by default) gave each of an
  area's encounter slots one randomized Pokémon for the whole game: a route's 12 were the same on every visit,
  and DexNav listed them (D24, D42). BALANCING keeps evolution stages, and GEN SCOPE starts at GEN 1-3 (Heart &
  Soul's default).
- **The day's Pokémon.** A slot's Pokémon is now the day's: its seed adds the RTC day counter (the real clock or
  Heart & Soul's fake one) to the save's seed, the map, the area and the slot (`RandomizeWildEncounter`,
  `src/randomizer.c`). It stays the same all day, so DexNav's list and the battles still agree (the user's "Same
  list all day", D42), and changes at midnight. The Wild Variety set stays the area's own (D42).
- **Surprises.** One wild battle in ten (`WILD_SURPRISE_PERCENT`, `include/config/randomizer.h`) in the grass, on
  the water or fishing is a Pokémon drawn afresh, as the options allow (BALANCING's evolution stage, LEGENDARIES,
  GEN SCOPE), not one of the day's that DexNav lists (`RandomizeWildBattleMon`). The roll and the draw use the
  game's RNG, as the encounter's own rolls do: the second RNG only moves in battle, so a first version that used
  it gave the same roll at every step until the next battle (`dexnav_randomizer` met the same surprise 12 times
  in 12). DexNav's detector and its lists use the day's Pokémon.
- Without MAP SEEDED, or with CHAOS, every battle was already a new random Pokémon, and still is; with the wild
  randomizer off nothing changes. MAP SEEDED's description says "Each area has its {PKMN} of the day, and now and
  then a surprise."
- GEN SCOPE (LOCK_FREE at a PC's challenge viewer) can be set to GEN 1-9 for every generation, and MAP SEEDED
  turned off for a new Pokémon in every battle; neither default changes.
- Evidence: `test/randomizer_wild.c` (4 tests: a slot's Pokémon is the same all day; 11 or 12 of a map's 12 slots
  change the next day; 60 to 140 of 1,000 battles are surprises; with the randomizer off a battle is the table's
  Pokémon), `dexnav_randomizer` (Route 29's randomized list; battles are listed but for surprises).

## D76. Wild randomizer: the same Pokémon all game, every generation (0.25.1)

- The user, after 0.25.0: "I don't want the wild people to change every time, the surprise part I don't like it
  all, just wanted better Pokémon randomized that's all". Asked what "better" should mean (strong lines only,
  strong lines from every generation, fully evolved only, or just every generation), they chose every
  generation.
- **D75 is taken out.** With MAP SEEDED on, an encounter slot keeps one randomized Pokémon for the whole game
  again (seeded by the randomizer seed, the map and the slot, as before 0.25.0), and every wild battle is one of
  the area's Pokémon that DexNav lists. `RandomizeWildBattleMon` and `WILD_SURPRISE_PERCENT` are gone, and MAP
  SEEDED's description is Heart & Soul's again.
- **A new game's GEN SCOPE is GEN 1-9** (`RANDOMIZER_DEFAULT_GEN_SCOPE_1_3` FALSE; Heart & Soul's default was
  GEN 1-3): the randomizer draws from every generation, with no filter on strength. BALANCING still matches
  evolution stages and LEGENDARIES still decides legendaries. A save from before keeps its GEN SCOPE, which is
  LOCK_FREE: it can be set to GEN 1-9 at a PC's challenge viewer. The One-Type Challenge's starters follow GEN
  SCOPE as before, so with that challenge a new game can offer starters from every generation.
- Tests: `test/randomizer_wild.c` (an area's 12 slots keep their Pokémon on days 5, 6 and 300; 1,000 battles
  from one slot with the RNG moving are all its Pokémon; a new game's default is every generation, and 90 or more
  of 360 draws over 30 maps are Gen 4–9 Pokémon; with the randomizer off, the table's Pokémon), and
  `dexnav_randomizer` as in 0.24.0 (12 battles, all listed).
- **`bosses_m3`'s Jasmine.** CI run 49872869840 (0.25.1's code) failed on VBA-M only there: with 0.25.0's
  moves (D74) the prepared six won 0 of 16 against Jasmine (1 of 16 on mGBA; 1 and 2 of 32 on mGBA with two
  game plans). Like Chuck and Pryce she is fought by a six built for her since then, Fire first in Drought's
  sun: 27 of 32 on mGBA when built, 16 of 16 on VBA-M in CI run 49919991737 (BALANCE.md). The test changed,
  not Jasmine.

## D77. Randomizer: strong lines only, and every generation for old saves (0.26.0)

- The user, after 0.25.1: "Randomizer still gives shitty Pokémon options". In 0.25.1 they had chosen every
  generation with no filter on strength (D76). A save from before 0.25.1 also kept GEN SCOPE at GEN 1-3, so its
  randomized Pokémon didn't change at all.
- **Strong lines only.** The Pokémon the randomizer gives the player (wild Pokémon, static encounters, gift and
  starter Pokémon, eggs) come from lines whose strongest Pokémon has a base stat total of at least 500
  (`RANDOMIZER_STRONG_LINE_BST`). That is the species itself or a Pokémon it evolves into, with this game's
  stats (Emerald Imperium's and our own changes). Mega Evolutions don't count: they are form changes.
  - About half of the first stages pass. In: every starter, the pseudo-legendary lines, Eevee, Riolu, Ralts,
    Growlithe, Magikarp, Gastly, Abra, Machop and Scyther. Out: Caterpie, Weedle, Pidgey, Rattata, Sentret,
    Hoothoot, Zigzagoon, Bidoof, Patrat, Wurmple and the like.
  - About four in ten single-stage Pokémon pass (Tauros, Heracross, Lapras, Aerodactyl…). A third of those
    are Paradox Pokémon, which the randomizer's LEGENDARIES option counts as ordinary Pokémon (Heart & Soul's
    rule).
  - A higher bar would cut good lines: at 510, Gengar, Alakazam, Machamp, Scizor, Excadrill and Talonflame
    would go.
- **How it draws.** BALANCING still matches the evolution stage, so an early route gives first stages (a
  Larvitar, not a Tyranitar). LEGENDARIES and GEN SCOPE work as before.
  - The randomizer makes the same draws as before, until a strong line comes up. A slot whose Pokémon was
    already a strong line keeps it.
  - After 64 draws without one (a group, or a gen scope, with no strong line), any Pokémon of the group will
    do, as before. The starter and gift list does the same for a Pokémon it already has.
  - Trainers' randomized Pokémon, learnsets and evolutions are randomized as before.
- **Every generation for old saves.** A save from before 0.26.0 gets GEN SCOPE set to GEN 1-9 once when it
  loads (save version 7, as D38 turned FAST BATTLES on). The player can set GEN 1-3 again at a PC. New games
  have had GEN 1-9 since 0.25.1 (D76).
- The WILD and STARTER options' descriptions say "all from strong evolution lines".
- Tests:
  - `test/randomizer_strong.c`: the 500 bar on known lines; 360 wild draws over 30 maps, with every
    generation and with GEN 1-3, all strong lines at Pidgey's stage; static and gift Pokémon strong;
    trainers' Pokémon still include weak lines.
  - `old_save_test.sh`: a Heart & Soul 2.0.6 save's GEN 1-3 becomes GEN 1-9, save version 7.
  - `dexnav_randomizer` as before. Its 12 Route 29 battles meet Ralts, Pidove, Rolycoly, Amaura and Grimer.
