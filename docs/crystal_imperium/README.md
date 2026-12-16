# Pokémon Crystal Imperium

The Johto and Kanto adventure of **Pokémon Heart & Soul** (a Gen 2 remake on the
pokeemerald-expansion GBA engine), rebuilt around the team building, quality of life and
competitive difficulty of **Pokémon Emerald Imperium**, with every Gen 1–9 Pokémon catchable.

> **Status: in development (0.25.0-experimental).** The full Heart & Soul story is in and playable.
> All the systems listed below work and are tested in an emulator. Every trainer fights at your
> level cap (on NORMAL and HARD with Emerald Imperium's boss AI, move and switch prediction, and
> trained Pokémon: full EVs and a nature), every boss from the rival to Red, rematches and postgame included,
> has a team built to a trainer standard on Radical Red's and Emerald Imperium's level (as are the
> side battles, route mini-bosses and Ace Trainers), with all of its Pokémon at the level cap, Ace
> Trainers wait along the way, the Pokémon have Emerald Imperium's abilities, move pools and
> evolutions (from its official dex), Emerald Imperium's own Megas are in, the TM list is Emerald
> Imperium's, and HMs work without being taught. Nobody has played the whole story through yet.

## What you get

From the first step of a new game:

- **Key items:** Rare Candy Box (unlimited Rare Candies up to the level cap), Infinite Repel (an
  on/off switch: no wild Pokémon jump out while it's on), Pokémon Box Link (the PC anywhere), Training Kit (change nature, ability, IVs
  and EVs any time), PokéVial (full heal outside battle, never runs out).
- **The L menu**, as in Emerald Imperium: press **L** in the field for the PokéVial, a PC (all
  of a Pokémon Center's), the DexNav, **TIME** (make it morning, day, evening or night: the
  clock moves forward to that time and the map follows at once), **STATS** (the Training Kit:
  nature, ability, and an IV and EV editor), **BOSSES** (since 0.21.0: every Gym Leader, both
  Leagues, the 25 side-battle challengers and Red on JOHTO, KANTO and TO RED pages, the next one
  on the way to Red in red, beaten ones ticked, a "!" where a reward waits, with where each one is
  and what opens it) and the **REPEL**, **FOLLOWER** and **AUTO RUN** switches (green when on),
  with the clock at the top right. Nothing needs the bag. (Not with
  BUTTON MODE L=A, where L is the A button.)
- **IV and EV editor** (L > STATS > IVs & EVs): each stat's IV, EV and value, Hidden Power's
  type and the EVs used; A changes a value (UP/DOWN by 1, LEFT/RIGHT by 10), START sets every
  IV to 31. EVs stop at 252 a stat and 510 in all. With Minimal Grinding on, the EVs are locked
  and the IVs only set Hidden Power's type, as in Emerald Imperium.
- **Quick Rare Candies:** choose a Pokémon and how many to use (at first, all of them up to the
  level cap); they are used at once, with one message, no stat pages, and no level-up jingle,
  so the music keeps playing. Moves of every level passed are still learned.
- **RAISE TO LV. CAP** (since 0.20.0), like Emerald Imperium's level-cap nurse but in every PC's
  storage menu (a Pokémon Center's, the L menu's and the Box Link's): it raises every Pokémon in your
  party and boxes to the level cap at once (with LEVEL CAP OFF, to the cap of your progress, the
  level trainers battle at). It says how many and asks first. Pokémon you've given a PC mark, Eggs
  and any already at or above the level are left as they are, and so are fainted ones in a
  Nuzlocke. Nothing evolves and no move is learned: a Rare Candy then evolves one at the cap, and
  LEARN MOVES in the party menu teaches what it skipped. It can't be used inside the Trainer Hill,
  where every Pokémon counts as Lv. 50; there the PC moves no Pokémon and Rare Candies have no
  effect either (since 0.21.0).
- **Fast Egg hatching:** an Egg cycle is 8 steps instead of 256, so most Eggs hatch in a
  short walk (a Togepi Egg in about 90 steps).
- **DexNav** (L menu):
  - It shows each area's Pokémon by icon and name, seen or not: the area's own, its Wild
    Variety Pokémon and three hidden ones. The list is the same at every hour and every day:
    an area's morning, day and night Pokémon are all there, and all of them turn up at any
    time. What you run into in the grass or on the water is on the list (with Heart & Soul's
    randomizer on, the day's randomized Pokémon are, but for a surprise one battle in ten). Pick
    any of them: A searches, R registers.
  - SELECT lists **every** Gen 1–9 Pokémon (all 1,074: every evolution stage, regional
    forms, Legendaries), and you can search for any of them anywhere. LEFT/RIGHT jump 100.
  - Walk or run up to a Pokémon found by searching to battle it: no sneaking needed. It stays
    where it appeared, in caves and on water too. In Dark Cave, Flash lights the whole cave, as
    in Gold, Silver and Crystal, and DexNav works there.
  - R repeats a search for the registered Pokémon; L (or START) ends a search and keeps the
    DexNav chain.
  - Hidden Pokémon are also detected while walking.
  - A small Poké Ball marks the Pokémon you've caught, on their icons and in the SELECT list.
  - Search levels improve the chances of egg moves, Hidden Abilities and held items.
- **Wild Variety:** every area has its own set of other Gen 1–9 Pokémon (up to six in the
  grass and three Water-types on the water, as many as fit in the DexNav row beside the area's
  own, already evolved if the area's level allows it), shown in DexNav. 30% of wild encounters
  (adjustable) are one of them. An area keeps its set (it changed every day before 0.14.1).
- **Easy Catch:** every Poké Ball catches (can be turned off).
- **Faster battles** (START > OPTION > BATTLE: FAST BATTLES and FAST INTRO, both on): no
  slide-in at the start; the intro, move animations, the Pokémon's own animations, the HP bar
  and trainers sliding in at double speed; a shorter hit flash; and messages such as "fainted!"
  or "gained Exp. Points!" go on by themselves after a moment (A or B at once; a trainer's
  words wait for you). A chosen move starts at once: "X used Y!" appears whole and the animation
  follows a quarter of a second after you pick the move (about three times sooner). The battle no
  longer pauses on its own bookkeeping or waits for a cry to end. A trainer battle against one
  Pokémon takes about a third less time.
- **Minimal Grinding Mode** (your Pokémon and wild ones battle as if they had 31 IVs and 0 EVs; a
  trainer's keep their EVs on NORMAL and HARD since 0.24.0), **level caps**,
  ×1.5 EXP, an **EASY / NORMAL / HARD** difficulty selection, **Auto Run**
  (START > OPTION > AUTORUN, or the L menu), and a **move relearner** in the party menu.
- **Emerald Imperium-style level caps:** 15 before the first Gym, then 24, 33, 42, 50, 58, 66,
  75 and **85 for the Elite Four**, 90 in Kanto, and no cap after the Kanto League (HARD caps: a
  few levels lower until the Elite Four).
- **Every trainer fights at your level cap:** every Pokémon of every trainer you battle is at
  your current cap, whatever your own level, on every difficulty, evolved as far as that level
  allows (no level-72 Dragonair), with 31 IVs. Teams made for a part of the game (the bosses',
  the Ace Trainers') keep their Pokémon as designed there.
- **Every trainer's Pokémon is trained** (since 0.24.0, NORMAL and HARD): it keeps its EVs under
  Minimal Grinding, which leaves yours at 0, and has a full spread of 510: what its team doesn't
  give goes to the stat its attacks use and to Speed (to HP on a Trick Room team), and one whose
  team gives it no nature gets one that raises that stat (Adamant, Modest...). A route trainer's
  level-15 Rattata has 40 Speed and 38 Attack, not 31 and 26. EASY leaves them untrained.
- **Six Pokémon for every Gym Leader** and the big story bosses, and **28 route mini-bosses**:
  strong trainers on the routes with competitive teams at your level cap, as in Emerald
  Imperium.
- **Ace Trainers along the way:** 59 of them, as in Emerald Imperium, one per map at most (a
  route, a cave floor, a forest; 24 in Johto, 35 in Kanto), each at a spot of its own just off the
  path, with
  teams built around a plan (sand, rain, sun, snow, Trick Room, hazards, screens): three
  Pokémon on the first routes, six with competitive EVs in Kanto. Heart & Soul's own
  Cooltrainers have competitive teams too.
- **The level cap is the level of every trainer, and nothing is above it:** trainers are at
  your cap (NORMAL or HARD caps, on every difficulty), and no wild, DexNav, legendary or gift
  Pokémon is above it.
- **HARD plays by Emerald Imperium's and Radical Red's rules:** the SET battle style (no "Will
  you switch Pokémon?" after a knockout), no Bag in trainer battles and no Gym Badge stat
  boosts (since 0.18.0; on NORMAL too since 0.24.0), with the HARD level caps (trainers are at your cap on every difficulty, so
  HARD doesn't raise their levels).
- **Emerald Imperium's abilities and move pools:** every Pokémon has Imperium's abilities,
  level-up moves, Egg Moves, and TM and tutor moves, from its official dex, so Pidgey has No
  Guard, Golbat Infiltrator and Typhlosion Flash Fire, Typhlosion learns Aura Sphere and Mystical
  Fire, Pikachu Zippy Zap at 55 and Primeape Shadow Punch at 35. Imperium's postgame TMs Draco
  Barrage and Dark Hole are in, as tutor moves after the Hall of Fame. Imperium's own abilities
  (Striker, Bone Zone...) aren't in this engine. **Imperium's base stats** too: 294 Pokémon get
  its buffs (Farfetch'd, Sunflora, Parasect, Ledian, Raichu, Fearow, Octillery...), so Pokémon
  that are weak in the official games are worth using. **Pikachu** is strong without evolving
  (60/90/60/120/90/70, 490 in all) and shows its newest sprites. With those stats the Light Ball
  raises its Attack and Sp. Atk by half, not double (since 0.20.0), so it one-shots fewer of the
  Elite Four; Zippy Zap keeps its sure critical hit (DECISIONS.md D62).
- **Emerald Imperium's moves** (since 0.25.0): every move's type, power, accuracy, PP and
  category are Imperium's, from its dex: Covet is Fairy, Mud-Slap 40, Rock Smash 60, Cut a
  75-power Steel move, Flash a special Electric attack, 90 moves 100% accurate, and Radical Red's
  effects that go with them (Roar of Time forces the target out, Jaw Lock traps only the target,
  Chloroblast's recoil is a third of the damage...). Ice moves frostbite instead of freezing
  (DECISIONS.md D74).
- **A Gen 5 look:** Black/White-style battles (healthboxes, text box, FIGHT / BAG / POKÉMON /
  RUN buttons, a move box with types, PP and effectiveness) and a Black/White-style summary
  screen (A on the skills page shows IVs and EVs).
- **Emerald Imperium's TMs:** 198 reusable TMs. TM01–TM172 are Imperium's list in its order
  (without its two custom moves), TM173–TM198 the Heart & Soul TMs Imperium doesn't have.
  **The care packages bring them, free:** the starting package the 69 with status moves and
  moves under 70 power, then each Johto badge's package the next ones (44 with the first, 42
  with the second, 18 with the third: Ice Beam, Thunderbolt, Flamethrower...), all 198 by the
  eighth. Every Poké Mart still has a TM clerk (¥100 a TM, Imperium's price) whose stock grows
  with every badge in the same steps, for anything you're missing or, with INFINITE TMS off,
  for more copies; its list leaves out the TMs you already have.
- **Emerald Imperium's evolutions**, from its official dex: trade evolutions also take a Linking
  Cord, regional forms come by time of day or an item anywhere (a Shiny Stone makes Alolan Raichu,
  Quilava at 36 at night becomes Hisuian Typhlosion), friendship and special methods became
  levels or stones (Munchlax at 30, Kingambit at 50, Gliscor with a Dusk Stone, Annihilape from a
  Primeape that knows Shadow Punch), and many Pokémon evolve earlier (starters at 16 and 36,
  Pidgey and Rattata at 16). [EVOLUTIONS.md](EVOLUTIONS.md) lists how every Pokémon evolves.
  The Goldenrod Dept. Store 2F sells Imperium's fifteen evolution items for ¥500 each (every
  stone, the Linking Cord, Prism Scale, King's Rock, Metal Coat and Up-Grade) and the Berries that
  raise friendship: one raises it to the maximum, so a Pokémon that evolves by friendship evolves at its
  next level-up, at the time of day its evolution needs.
- **HMs without teaching:** carrying the HM (and its badge) lets any Pokémon in the party use
  Cut, Surf, Strength, Rock Smash, Waterfall, and Fly or Flash from the lead's party menu.
- **A starting care package** from Prof. Elm as soon as you have a Pokémon, as in Emerald
  Imperium: the Shiny Charm, 153 Quick Balls, 999 PP Max, 10 of every type-boosting item and every
  type-resist Berry, Leftovers, Focus Sashes, Eviolites and more. **Nine location packages** wait along the
  story, each with a theme (the weather Rocks in Union Cave, the Choice items in the National
  Park, the Terrain Seeds at the Lake of Rage, ...).
- **Care packages** from Prof. Elm after every badge and after becoming Champion, Emerald
  Imperium's (that is, Radical Red's): 10 of nearly every held item, Berry, booster and evolution
  item, and big stacks (50 Heal Balls after the first badge, 153 Ability Capsules and 153
  Ability Patches after the second, 50 Dream Balls and the Choice items after the third, 100
  Beast Balls for the Champion), and the TMs (above). Each package
  lists what's inside; if a Bag pocket is full, the rest goes to your PC, and if the PC is full
  too, the package waits.
- **Mega Evolution:** the 47 classic Megas plus Rayquaza, and **Emerald Imperium's 24 Megas**
  with its stats, types and abilities: Mega Butterfree, Machamp, Kingler, Lapras, Snorlax, Slaking,
  Torterra, Infernape, Empoleon O and D, Luxray, Roserade, Dusknoir, Garbodor, Orbeetle, Drednaw,
  Coalossal, Flapple, Appletun, Sandaconda, Toxtricity, Centiskorch, Grimmsnarl and Copperajah
  (eight with the sprites drawn for Imperium, the others looking like their Gigantamax forms, as in
  Imperium). Stones from the Mega Specialist on Goldenrod Dept. Store 5F (from 3 badges, more
  with 6 and 8 and as Champion), a few from the side battles, or all 70 at once with the MEGA code.
  Six of Imperium's Megas have an ability Imperium made itself; they get the closest official one
  (DECISIONS.md D58).
- **Any generation's starters** (since 0.19.0), as in Emerald Imperium: PROF. ELM can fill his
  three Poké Balls with the first partners of any generation, GEN 1 KANTO to GEN 9 PALDEA (grass,
  fire and water every time, Lv 5); talk to him again to change them until you take one. (Not
  with the MONO code below, or the challenge menu's ONE TYPE ONLY or randomized STARTER POKéMON:
  those choose his Pokémon, and he offers no list.) The rival still takes the Johto starter that beats
  your ball's type.
- **Emerald Imperium's cheat codes** at the NES in your room: turn it on, answer YES to "Enter a
  code?" and type one (any case):

  | Code | Alias | Does |
  |---|---|---|
  | MEGA | | the Mega Ring and every Mega Stone (70); enter it again for any that didn't fit |
  | MAXMONEY | MMY | money to the maximum |
  | CAUGHTALL | CAL | every Pokémon caught in the National Pokédex |
  | EZCATCH | EZC | switches Easy Catch off or on |
  | SHINYS | SHS | PROF. ELM's Pokémon shiny (before you choose one) |
  | MONO | | pick a type for PROF. ELM's three Pokémon (before you choose one; instead of a generation) |
  | SHINYR | SHR | the roaming Pokémon shiny |
  | SHINYA | SHA, ALLSHINY | every wild Pokémon, gift Pokémon and Egg shiny; enter it again to stop (not one of Imperium's) |
  | DEXALL | DXA | the DexNav already shows every Pokémon |
- Legendary and Mythical Pokémon are on the DexNav list from the start. Once you are
  Champion, about a quarter of the areas' Wild Variety sets include one.
- **Cheat menu:** hold R and press START in the overworld for HnS's debug menu (give any
  Pokémon or item, and more; *Flags & Vars… → Pokédex Flags All* fills the Pokédex). Use it
  with care: it can also change story flags.
- **Emerald Imperium's boss AI for every trainer** on NORMAL and HARD (since 0.18.0): it knows your
  team, picks its moves for KOs and effects, switches and brings in its next Pokémon (its ace
  included) for the match-up, and plays with Emerald Imperium's own behaviours: Shell Smash and
  other boosts only when it survives your best roll, pivots out of lost trades, phazing into your
  hazards, the stronger of two attacks, no free charge turns. Since 0.24.0 every trainer also
  predicts your moves and switches (only Red and the rival did before), and NORMAL, like HARD,
  drops Heart & Soul's badge stat boosts, as Emerald Imperium has none. (EASY keeps Heart & Soul's AI for ordinary trainers.)
  Sleep Clause.
- **Imperium-style bosses for the whole story and the postgame:** every Johto Gym Leader (Chuck,
  Jasmine and Pryce in three versions, for whichever order you take them), the rival from Azalea to
  the Indigo Plateau, Team Rocket's executives, the Kimono Girls, the Elite Four and Lance, the
  eight Kanto leaders, Blue and Red, and every rematch: the Johto leaders in the Fighting Dojo, the
  Elite Four again after the Johto League, and all of them after the Kanto League, with legendaries
  and Paradox Pokémon. **Every boss Pokémon is at your level cap** (not just the ace; with HARD
  level caps, the HARD cap), with held items, natures, abilities, competitive moves, and Mega
  Evolutions from the 3rd badge on (the Burned Tower rival's and Morty's first). A boss you fight
  later than usual (the Rocket Hideout with six badges, a rematch after the Kanto League) is raised
  to your cap then, its Pokémon evolved as that level allows (a named Eviolite species holding its
  Eviolite, such as Petrel's Golbat, stays as it is); rematches after the Kanto League are at 100.
- **Trainers on Radical Red's and Emerald Imperium's level** (since 0.17.0): every designed team,
  from the bosses to the side battles, the route mini-bosses, the Ace Trainers and the Cooltrainers,
  is built to a written standard (`TRAINER_STANDARD.md`) and checked by script: its Pokémon as
  evolved as their level allows wherever you meet them (but a named Eviolite species holding its
  Eviolite, such as Golbat, Aipom or Rhydon, and Red's Light Ball Pikachu), a set for each (item,
  nature, ability and four moves that fit a plan), a setup move, priority and a pivot or hazards on
  the boss and side-battle teams from the 3rd badge, EV spreads from the 3rd badge through the Johto
  League in the team data (none after the Kanto League but Red's; since 0.24.0, on NORMAL and
  HARD, every trainer keeps its EVs under Minimal Grinding and the battle fills each spread to 510),
  and legendaries: three for each of the Elite Four and four for Lance in the first battle, box
  legendaries such as Mewtwo, Lunala, Eternatus, Koraidon and Dialga among them, and all six on every
  Elite Four rematch (since 0.22.0). Other bosses may have two from the 7th badge, three from the 8th
  and four after the Johto League.
- **The rival** (since 0.22.0, much harder): three Pokémon already in Cherrygrove, Red's AI and more
  potions from Azalea on, and legendaries from the Goldenrod Underground (Darkrai, Spectrier,
  Chien-Pao, Yveltal...).
- **Red is the hardest battle in the game:** his classic six at level 100, competitive EVs (kept
  under Minimal Grinding even on EASY, where no other trainer's are), the boss AI with move and
  switch prediction, four Full Restores and Mega Charizard Y. Since 0.22.0 every battle with him
  starts in a permanent Psychic Terrain (no priority move works on his grounded Pokémon, Zippy Zap
  included) and a permanent Tailwind on his side (his six move at double Speed). He battles only the Kanto Champion, so win
  the Kanto League first (the level cap is gone by then).
- **Side battles, Emerald Imperium-style:** Gym Leaders from newer regions wait around the map.
  Talk to one, answer YES, and win for a reward, once: ten Gems of their type and items such as
  TMs and Mega Stones before the shops sell them, the Rotom Catalog, the Exp. Charm and the
  Catching Charm. Sinnoh's eight in Johto, one for each badge count (Candice in Violet City's
  Trainer School from the start, Volkner in Blackthorn City for the eighth); Paldea's eight in
  Kanto, each in a Gym's town for that Gym's badge (Katy in Pewter after Brock, Kofu in Cerulean
  after Misty, Iono in Vermilion after Lt. Surge, Brassius in Celadon after Erika, Tulip in Saffron
  after Sabrina, Ryme in Fuchsia after Janine, Grusha on Cinnabar after Blaine, Larry in Viridian
  after Blue); and, once you've won the Kanto League, nine visitors at level 100 on the way to Red:
  Cynthia, Iris, Geeta, N, Cyrus, Wallace, Maxie, Archie and Wally. All are optional: Red needs only
  the Kanto League. Each has their own sprites (Credits).
- **Legendary guardians and the Mt. Silver gauntlet** (since 0.23.0): seven more optional bosses at the
  game's legendary spots, with legendaries for their point in the game (two by the 4th badge, four at the
  8th, five after a League): Flannery in the Burned Tower (3 badges), Juan on the Whirl Islands (4),
  Winona in the Tin Tower (8), Roxanne on Mt. Moon (after Brock), Wattson at the Power Plant (after
  Lt. Surge), Lorelei in the Seafoam Islands (after Blaine) and Giovanni in Cerulean Cave (after the
  Kanto League). Once you've won the Kanto League, Hoenn's Elite Four and Steven wait on the way up
  Mt. Silver, five legendaries each at level 100 (Sidney, Phoebe, Drake, Glacia, Steven).

All of these are in the challenge menu at the start of a new game (and on the settings PC in
your house), except Auto Run, which is in the Options menu and the L menu.

## Requirement status (2026-10-25)

| # | Requirement | Status | Evidence |
|---|---|---|---|
| 1 | Gen 1–9 Pokémon, abilities, moves, evolution methods, sprites, wild encounters | **Done** | Engine data for all 1,025 species, with Emerald Imperium's abilities, level-up moves and Egg Moves (D35; `validate.py`, `summary_nature`). Wild Variety on every route (`wild_variety`). The DexNav list of any Pokémon (`dexnav_any`). Hidden slots for the 258 families that had no source. Emerald Imperium's evolution methods, Radical Red's (D44; `imperium_evolutions`), with its evolution items for ¥500 in Goldenrod. |
| 2 | DexNav: route lists, species search, hidden Pokémon hunting | **Done** | `dexnav`, `dexnav_any`, `dexnav_hidden`; the lists match the wild Pokémon you meet (`dexnav_wild_match`, `dexnav_water_match`, `dexnav_randomizer`); caves, Dark Cave after Flash and water (`dexnav_caves`, `dexnav_surf`) |
| 3 | Infinite Rare Candy in normal play, regardless of Nuzlocke | **Done** | `qol_items` (no Nuzlocke, before the first Gym); several at a time, no jingle or stat pages (`rare_candy`) |
| 4 | Toggleable Auto Run in Options | **Done** | `autorun` (walk/run distances with it off and on) |
| 5 | Minimal Grinding, difficulty selection, optional level caps | **Done** | `falkner` (31 IV / 0 EV stats), `difficulty`, `qol_items` (cap stops candies), `boss_levels` and `level_cap_wild` (bosses at the cap, nothing above it); HARD's Imperium / Radical Red rules (`hard_mode_rules`) |
| 6 | Portable PC, move relearning, reusable TMs, Infinite Repel, easy nature/ability changes | **Done** | `qol_items`, `relearner_training_kit`, `tm_reusable`, `infinite_repel`; Emerald Imperium's 198 TMs at ¥100, more with each badge, from a TM clerk in every Poké Mart (`tm_case`, `tm_shop`, `tm_clerk`, `tm_clerks`) and HMs without teaching (`hm_field_moves`); everything in Emerald Imperium's L menu, with an IV/EV editor and a time changer (`l_menu`, `l_menu_time`, `stat_editor`, `stat_editor_mgm`) |
| 7 | Complete Johto adventure, Gyms, Rockets, Elite Four, Kanto postgame | **Kept from HnS; not played through** | The story scripts are Heart & Soul's. The opening is played on the real story path (`story_opening`: Mom, Elm's lab, the starter, Elm's errand, Route 29), and every reworked boss battle is started from the debug menu and played to a result (`falkner`, `bugsy`, `whitney`, `bosses_m3`, `bosses_m4`, `bosses_e4`, `bosses_m5`, `red`; Red is also talked to on the Mt. Silver summit); no full playthrough has been done. |
| 8 | Works on Delta (iOS) | **Passes on Delta's emulator core; no iPhone test** | The play tests and the save-compatibility test run on VBA-M at the commit Delta's GBA core pins, as on mGBA (results in TESTING.md). A device test is still needed for Delta's own app layer. |

Also asked for and done: DexNav and Rare Candy before the first Gym (both are there from the
first step), Easy Catch, an unlimited PokéVial given with the Rare Candy Box, milestone care
packages (in stacks since 0.11.0), Emerald Imperium's L menu (with a start menu that fits on
the screen again), Emerald Imperium's abilities and move pools, a TM clerk in every Poké Mart,
Emerald Imperium's custom Megas (D58), every designed trainer team brought to the trainer
standard (D59: 193 of the 234 redesigned, the other 41 already met it), Emerald Imperium's trainer
AI (D60), any generation's starters (D61), a Pikachu that keeps its stats and Zippy Zap's critical
hit but one-shots fewer of the Elite Four (D62), the PC's RAISE TO LV. CAP (D63), Emerald Imperium's
moves (D74) and a wild randomizer with the day's Pokémon and surprises (D75).

**Not done yet:** a full story playthrough; a test on a real iPhone; Imperium-style teams for
Heart & Soul's other ordinary trainers (they keep their own teams, at your level cap, evolved,
with 31 IVs); the abilities Imperium and Radical Red made themselves, which the engine doesn't
have (D35, D45; six of Imperium's Megas have the closest official one, D58). Imperium's two TMs
of Radical Red moves, Dark Hole and Draco Barrage, are postgame tutor moves instead (D39).

Details: [EVOLUTIONS.md](EVOLUTIONS.md) · [FEATURE_MATRIX.md](FEATURE_MATRIX.md) · [TESTING.md](TESTING.md) ·
[DECISIONS.md](DECISIONS.md) · [BALANCE.md](BALANCE.md) · [KNOWN_ISSUES.md](KNOWN_ISSUES.md) ·
[CHANGELOG.md](CHANGELOG.md)

## Building

You do **not** need a Pokémon ROM; the game is compiled entirely from source.

On Ubuntu 24.04 / Debian (or WSL2 on Windows):

```sh
sudo apt install build-essential git libpng-dev gcc-arm-none-eabi binutils-arm-none-eabi libnewlib-arm-none-eabi
# optional, for the emulator play tests:
sudo apt install libmgba-dev
git clone https://github.com/Cvega6950/glowing-octo-potato.git
cd glowing-octo-potato
git checkout claude/pokemon-crystal-imperium-vsmmzc
tools/crystal_imperium/build.sh          # -> CrystalImperium.gba
tools/crystal_imperium/build.sh --test   # also run the emulator play tests
```

The first build takes a few minutes. Tested tool chain: arm-none-eabi-gcc 13.2.1, libmgba 0.10.2.

## Patches

`tools/crystal_imperium/make_patches.sh` writes both patches into `build/release/`:

- **Source patch series** (`git format-patch` on top of Heart & Soul's tag `2.0.6`): apply it
  to an HnS 2.0.6 checkout with `git am` and build as above.
- **BPS patch** from the Heart & Soul 2.0.6 ROM, built from that tag with the same tool chain,
  to `CrystalImperium.gba`. Apply it with Flips or Rom Patcher JS. `SHA1SUMS` lists both ROMs'
  hashes; the patch only applies to that exact HnS ROM. The script checks that the patch
  rebuilds the ROM byte for byte.

No patch against an original Nintendo ROM is provided, and no ROM files are distributed from
this repository.

## Playing on Delta (iPhone)

1. Get `CrystalImperium.gba` onto the phone. Either:
   - build it as above and copy it over (AirDrop, iCloud Drive or Files), or
   - make this GitHub repository **private**, then open *Actions → Crystal Imperium → latest
     run → Artifacts* and download `CrystalImperium-<commit>` on the phone. CI only uploads
     the ROM for private repositories, because the ROM contains Nintendo's copyrighted
     assets.
2. In Delta, tap **+** → **Files** and pick `CrystalImperium.gba`.
3. Use the in-game SAVE (START → SAVE). Delta keeps the cartridge save between sessions.
4. If the day/night clock misbehaves, open the settings PC in your house and set Clock Type
   to the ROM's fake clock.

Device testing on Delta has not been done yet. Please report what happens using the checklist
in [TESTING.md](TESTING.md).

## Saves

Saves from Heart & Soul 2.0.6 and from earlier Crystal Imperium builds load. On Continue they
receive any key items they are missing and the DexNav (so their L menu is complete), and their TMs keep their moves under the
new numbering (Heart & Soul's TM70 Rock Climb becomes TM192, for example). Easy Catch and Wild Variety (30%) are on
for them, and any care packages for badges already earned arrive one per step. Minimal
Grinding starts OFF for HnS saves and can be turned on from the settings PC.

## Credits

- **Pokémon Heart & Soul**: the PokemonHnS-Development team (see the repository's
  `CREDITS.md`). The whole Johto/Kanto adventure, maps, scripts, music and features come
  from them.
- **pokeemerald-expansion**: the Rom Hacking Hideout (RHH) contributors, and **pret** for the
  pokeemerald decompilation. DexNav is the expansion's (added by ghoulslash).
- **Pokémon Emerald Imperium** (iriv24 and team): the design inspiration for Minimal Grinding
  Mode, Sleep Clause, the QoL key items, competitive trainer philosophy and the TM list (from
  its public TM guide), and the source of its 24 Megas' data (its official dex). No Imperium code
  is used; the battle sprites of Sinnoh's Gym Leaders and Cynthia are iriv24's own release on Team
  Aqua's Asset Repo, used with credit as he asks, and so are the sprites of the eight Megas drawn
  for Imperium (below).
- **Side battle sprites** (the repository's `CREDITS.md`): PurrfectDoodle (Eva), iriv24, RHcks
  (the Paldea Gym Leaders commissioned by darklight177; Geeta, N), Kasen, Galaxeeh and
  PurpleZaffre, from their free releases, used with credit as they ask.
- **Mega sprites** (the repository's `CREDITS.md`): Emerald Imperium's newly drawn Megas, released
  by iriv24 on Team Aqua's Asset Repo for use with credit to their artists: camioftargon (Mega
  Luxray, Mega Infernape and its shiny colours, Mega Dusknoir, Mega Roserade's back sprite), Rachel
  T (Mega Roserade's front sprite), IridescentMirage (Mega Empoleon O and D), Pokets (Mega Slaking)
  and X, iriv24's brother (Mega Torterra). Imperium's other 16 Megas use pokeemerald-expansion's
  Gigantamax sprites.
- **BW Battle UI** by **mudskip** (mudskipper13), and **BW Summary Screen** by **RavePossum**
  with tiles by Againsts, grade sprites by Sphericalice, auto-format code by Vexx, IV/EV code by
  Buffelsaft, nature colors by DizzyEgg, wrapping by Zeturic, reference code by Greenphx9, the
  heart indicator by Skeli, Tera type icons by Zatsu and status icons by Lhea. Both are
  community feature branches for pokeemerald-expansion, used with credit as their authors ask.
- **VBA-M** (play tests on Delta's emulator core) and **mGBA** (play tests), **Flips** (BPS patch).
- Pokémon is © Nintendo / Creatures Inc. / GAME FREAK inc. This is a non-commercial fan
  project; do not sell or redistribute ROM files.
