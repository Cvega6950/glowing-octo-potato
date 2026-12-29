# Crystal Imperium: testing

## Automated checks

| Check | Command | What it proves |
|---|---|---|
| Data validation | `python3 tools/crystal_imperium/validate.py --check` (`--report` lists every designed team's findings and the forms it battles as when fought later; without `--check` it writes them to `docs/crystal_imperium/data/trainer_report.txt`) | Trainer abilities are legal for their species; every boss Pokémon is at the level cap of the boss's stage, and no boss trainer is missing from the list; reworked bosses have 4 moves their species can learn and explicit levels; Red stays the strongest; every compiled Mega Evolution's stone is a Mega Stone in the Goldenrod Mega Specialist's last list, which the MEGA code gives, his lists only grow and sell nothing else, and every Mega is `isMegaEvolution` and never randomized (D58). Every designed team against the trainer standard's rules (`trainer_rules.py`, with the build's own species, move and item data from its preprocessor, `species_db.py`): evolution at every stage the battle can be fought at, as the battle code fields the team there (E1 to E8), team sizes, items, natures, IVs and EVs, abilities, moves, team roles, Trick Room, Megas, legendaries, map weather, two-opponent battles, rematch tiers and repeated sets; the named Eviolite species are the build's tier A ones. Every designed team meets them (0 errors, 0 warnings since the redesign, D59); a [V] finding only warns for a team listed under its rule in `trainer_rules.PENDING` (empty since then; `--pending` prints what the findings give) and fails for any other team; [W] findings always only warn. Reports evolution-family availability. Identifier typos are rejected at build time by trainerproc and the compiler. |
| Generated data is current | `boss_teams.py --check`, `ace_trainers.py --check`, `care_packages.py --check`, `tm_list.py --check`, `trainer_tests.py --check` (in `tools/crystal_imperium/`) | The boss parties and boss list (with the teams made for a stage and their stages, the named Eviolite species and the raised items), the Ace Trainers' parties, scripts and map objects, the care package table and script, the TM list, the TM item data and the shop lists, and the `designed_species` play test match their sources. |
| Imperium species data is current | `imperium_species.py --ei-dex index.js --check` (in `tools/crystal_imperium/`; `--report` lists what was left out) | The abilities, level-up learnsets, Egg Moves and TM and tutor lists match the official Emerald Imperium dex's script (`ei_dex.py`: a saved copy of `EI_DEX_URL`, SHA-256 `EI_DEX_SHA256`, D45). The file isn't in the repository, so CI doesn't run this. |
| Imperium evolutions are current | `imperium_evolutions.py --ei-dex index.js --check` (in `tools/crystal_imperium/`; `--report` lists every change) | Every species' evolutions match the dex as D44 and D45 map them, with the forms they keep, and `EVOLUTIONS.md` matches the data. Like the species data, CI can't run it without the file. |
| Imperium move data is current | `imperium_moves.py --ei-dex index.js --check` (in `tools/crystal_imperium/`; `--report` lists what was left alone) | Every move's type, power, accuracy, PP, category and flags match the dex's, as overrides in `src/data/moves_info_imperium.h`, with the effects that change with them (D74). Like the species data, CI can't run it without the file. |
| ROM build | `make hns` | Compiles and links within ROM/EWRAM/IWRAM limits; gbafix writes a valid header. |
| Play tests on mGBA | `tools/emurun/run_all.sh` | Real gameplay in libmgba from power-on: see below. |
| Play tests on VBA-M (Delta's core) | `EMURUN_CORE=... tools/emurun/run_all.sh vbam` | The same tests on VBA-M at the commit Delta's GBA core pins. `tools/emurun/build_vbam_core.sh` builds the core. |
| Patches | `tools/crystal_imperium/make_patches.sh` | The BPS patch rebuilds the ROM byte for byte from the HnS 2.0.6 ROM. |
| Save compatibility | `tools/emurun/old_save_test.sh` (`EMURUN_EMULATOR=vbam` for VBA-M) | A save made with Heart & Soul 2.0.6 continues in Crystal Imperium, its Pokémon holding their items. |

CI (`.github/workflows/crystal_imperium.yml`) runs the build, the validation and generator checks and the mGBA tests in
one job, and the build plus the VBA-M tests in a second job, on pushes to Crystal Imperium
branches. `validate.py` needs a built tree (`make hns`): it preprocesses `global.h`, which includes headers the build
generates (`include/constants/map_groups.h`).

## Emulator play tests (`tools/emurun/tests/`)

Every test boots the ROM from power-on and drives it with button presses. Assertions read game
memory (party data, battle state, flags, vars, the bag); screenshots are written to
`build/emurun/<test>/` (mGBA) or `build/emurun-vbam/<test>/` (VBA-M).

The tests are deterministic. The same ROM and the same inputs give the same run, and the
cartridge clock starts at a fixed time (2026-10-24 01:30 UTC, night in the game) and advances
with emulated time on both emulators. Battle results depend on the RNG, which depends on the
code and on the emulator, so balance checks sample several battles and accept a range.

0.26.0 ROM (SHA-1 `926dacaf657a434fda7348933a2a4f865e0136a0`), 2026-12-29, the randomizer's Pokémon from strong
lines only and every generation for old saves (D77): all 89 play tests pass on mGBA, with 0.25.1's sampled counts
exactly, and `dexnav_randomizer`'s 12 battles are all listed. The save compatibility test passes (a Heart & Soul
save's GEN 1-3 becomes GEN 1-9). The unit tests pass (`Randomizer` 12, `*Imperium` 30, `Old saves` 1). CI run
52582423439 (commit `e669800bec`) passed on both emulators, all 89 play tests on VBA-M with 0.25.1's counts
exactly (the table's VBA-M column).

0.25.1 ROM (SHA-1 `60a5cb6646de4d5942d94d99129b78038ac8d8ca`), 2026-12-16, the wild randomizer back to an area's
Pokémon for the whole game, from every generation (D76): all 89 play tests pass on mGBA, with 0.25.0's sampled
counts exactly; `dexnav_randomizer` is 0.24.0's again (12 battles, all listed). The `Randomizer` unit tests pass (7).
On VBA-M, CI run 49872869840 failed only `bosses_m3`: the prepared six won 0 of 16 against Jasmine (1 of 16 on
mGBA). Since then Jasmine faces a six built for her (its row, D76), and `bosses_m3` passes on mGBA (13 of 16).
CI run 49919991737 (commit `a3bfb30d95`) then passed on both emulators: all 89 play tests on VBA-M, Jasmine 16
of 16. The table's VBA-M column has its counts, with 0.24.0's where they moved.

0.25.0 ROM (SHA-1 `40a69fade556a4b720a6bc3176ba28eec6d48a61`), 2026-12-16, Emerald Imperium's moves (D74) and the
wild Pokémon of the day (D75): on mGBA 85 of the 89 play tests passed as they were, on the ROM before Ice Heal's and
the Aspear Berry's texts said frostbite (SHA-1 `7f1e178c9ed870ec8c57a36391dfc5d331930f42`, otherwise the same). The
four that failed count the TM shops' stock, which the new move power changed (69 TMs with no badges and 113 with
one, not 71 and 115): `tm_clerk`, `tm_clerks`, `tm_shop` and `tm_shop_owned` expect the new counts and pass. Every
sampled boss battle stayed in its range; the table's mGBA column has 0.25.0's counts, with 0.24.0's where they
moved (its VBA-M column had 0.24.0's until 0.25.1's CI run). On the ROM sent, `autorun`, `qol_items`, `care_packages_start`,
`battle_turn_flow`, `dexnav_randomizer`, `tm_clerk`, `save_load` and `bw_ui` pass on mGBA. The unit tests named
below pass (`*Imperium` 30, `Randomizer` 7).

0.24.0 ROM (SHA-1 `a84abdbf0170d8a508ebae160fe945025f297f33`), 2026-12-12, every trainer trained and predicting (D73):
on mGBA 86 of the 89 play tests passed as they were (on VBA-M 88, CI run 49020858263: in `bosses_m5` the six
built for Blue won 4 of 16, but his Mega Pidgeot didn't come out). The three that failed on mGBA sample boss battles
the harder trainers now win more often: `bosses_m5` (the six built for Blue won none of 16), `bosses_m4` (Archer's
Mega Houndoom didn't come out in three battles) and `bugsy` (the naive six won none of 40). They were changed as
their rows say, and `hold_item` was fixed: it had never given a Berry, so Chuck's six in `bosses_m3` now holds its
Lum Berry. With that, all 89 pass on mGBA and on VBA-M (CI run 49028020450, whose mGBA job gave this session's
counts exactly). The old-save test (on mGBA: 0 failures) and the unit tests named below pass too. The table's
results are 0.24.0's; numbers in brackets are
sampled counts (hits/runs) that each test requires to be inside its accepted range, with 0.23.0's after some
(the table's earlier counts: 0.23.0's CI run gave 0.22.0's on VBA-M exactly, so its battles were 0.22.0's).

0.23.0 ROM (SHA-1 `74dd2604149f4d68391aeda301136d7f1f7c564c`), 2026-12-07: all 88 play tests passed on mGBA and on VBA-M
(CI run 47947970470), the new `legendary_guardians` included (0 failures in 54 checks), and so did the old-save test; `make check BUILD=hns
TESTS="Boss tracker"` passed 10 of 10; the sampled counts were 0.22.0's.

0.22.0 ROM (SHA-1 `31f345807054f0c40e4aa7e445ce3969cc7815fa`), 2026-12-07: all 87 play tests passed on both emulators
(mGBA here; VBA-M in CI, run 47895962374, as this session could not build its core).

| Test | Covers | mGBA | VBA-M (Delta's core) |
|---|---|---|---|
| `ace_sight` | An Ace Trainer on its route (D47, D55): Kaito, in the plaza below Route 29's climb to the Route 46 gate, facing left with sight 3, sees the player step into his line, walks up and battles; the battle is against him, his team is three, and once it is won (his Pokémon at 1 HP, Ice Beam) his defeat flag is set | **PASS** | **PASS** |
| `ace_sight_moved` | An Ace Trainer moved off a crowded route (D55): Brodie in Union Cave 1F, facing left with sight 4, sees the player step into his line, walks up and battles; his team is four, and once it is won his defeat flag is set | **PASS** | **PASS** |
| `ace_trainers_johto` | The 28 Ace Trainers met before the Johto League (D47, D56): Johto's 26 and Route 23's two, each against the prepared six at its stage's cap: its whole team (3 to 6), every Pokémon at that cap, and a result (naive play: the prepared six won 18 of 28 on mGBA, 17 of 28 on VBA-M) | **PASS** | **PASS** |
| `ace_trainers_kanto` | The 31 Ace Trainers in Kanto (D47, D56), the same at the Johto Champion's cap, 90 (the prepared six won 13 of 31 on mGBA, 17 of 31 on VBA-M) | **PASS** | **PASS** |
| `autorun` | Real story path (clock scene, Mom's Running Shoes); AUTORUN off: walk, B runs; on: run, B walks | **PASS** | **PASS** |
| `battle_anims` | Every move from 1 to the last, Radical Red's six included (no Z-Moves or Max Moves; Belch and Stuff Cheeks can't be chosen without a Berry), used once by MEW at FAST BATTLES' double speed against a RATTATA with 999 HP and max HP: each gets back to the action menu or ends the battle within 3,000 frames (no animation hangs) | **PASS** | **PASS** |
| `battle_healthbox_names` | Falkner battle: ONIX, then FERALIGATR, then ONIX again; ONIX's name strip in the health box matches the first time pixel for pixel within one bob of the health box (nothing of FERALIGATR's name is left; 8 pixels differ on the 0.10.0 ROM) | **PASS** | **PASS** |
| `battle_prompts` | FAST BATTLES on: a trainer's intro message goes on by itself about 24 frames after it's printed at TEXT SPEED FAST and FASTER (after 2 frames at FASTER in 0.13.0's first build), and A goes on at once (it waited for the 24 frames); QUICK RUN with B runs from a wild battle (it didn't), with FAST BATTLES off too, and A doesn't | **PASS** | **PASS** |
| `battle_speed` | A new game has FAST INTRO and FAST BATTLES on; TYPHLOSION against Youngster Joey with no button pressed but FIGHT and the move: the action menu within 600 frames (430), then on to the defeat text (550 frames), which waits for A; with FAST BATTLES off (OPTION > BATTLE) the intro's message waits for a button | **PASS** | **PASS** |
| `battle_turn_flow` | TYPHLOSION's Swift against Whitney's lead (given four Tackles and Speed 1 before the first turn, whatever her team leads with), FAST BATTLES on: its animation starts within 6 frames of A on the move (15 in 0.13.0's first build), the opposing Pokémon's (Battle Armor: no critical hit's message between them) within 6 frames of the end of Swift's HP bar (16), and the turn ends with the next action menu | **PASS** | **PASS** |
| `boss_levels` | Boss Pokémon at the player's cap at the start of a battle: Petrel at 50 with no badges, 66 with six; Brock at 90 as Johto Champion, 100 as Kanto Champion; a Rocket Grunt, not a boss, at the player's cap too since 0.15.2 (D56): his level-20 Koffing at 15 with no badges and 66 with six, whatever the player's level-40 TYPHLOSION. HARD level caps: Falkner at 12, Petrel at 47, 63 with six badges, the Grunt's Koffing at 12 | **PASS** | **PASS** |
| `boss_rematches` | The 41 bosses with new teams in 0.15.0 (D47): Elder Li at 15, the Johto leaders' and the Elite Four's rematches and the rival's 6th and 7th battles at 90, every postgame rematch at 100; each loads its whole team at the cap and plays to a result against the prepared six with care-package items (naive play: the prepared six won 9 of 41 on mGBA, 10 of 41 on VBA-M) | **PASS** | **PASS** |
| `bosses_e4` | Elite Four and Lance, every Pokémon at the cap (85), with their 0.22.0 teams (D68: three legendaries each, Lance four): each faces a six built for them with legendaries of their own (Koga: Groudon, Mega Mewtwo Y, Landorus, Garchomp, Latios, Heatran; Will: Kingambit, Spectrier, Mega Tyranitar, Yveltal, Zapdos, Gengar; Bruno: Lugia, Mega Mewtwo Y, Xerneas, Togekiss, Zapdos, Latios; Karen: Kyogre, Crowned Zacian, Xerneas, Terrakion, Tapu Koko, Iron Valiant; Lance: Tapu Koko, Xerneas, Kyurem, Groudon, Mamoswine, Zacian), played with a game plan (8, 8, 12, 18 and 24 tries); each beaten at least once; every Mega happens. The 0.21 sixes, without legendaries, beat them 0, 0, 0, 0 and 4 times on mGBA | **PASS** (wins vs Koga 1/8, wins vs Will 5/8, wins vs Bruno 6/12, wins vs Karen 1/18, wins vs Lance 3/24; 0.24.0: 1/8, 4/8, 5/12, 1/18, 5/24) | **PASS** (wins vs Koga 2/8, wins vs Will 8/8, wins vs Bruno 9/12, wins vs Karen 1/18, wins vs Lance 4/24; 0.24.0: 3/8, 8/8, 7/12, 4/18, 3/24) |
| `bosses_m3` | Proton, the rival (Azalea, Burned Tower), Morty, every version of Chuck/Jasmine/Pryce, Clair, all with six Pokémon at the cap: each battle plays to a result against a naive team; the prepared six with care-package items beats Morty, playing a game plan (naively it won 2 and 0 of 24 against the trainer standard's Mega Gengar), at least once in 24, and Clair, played naively, in 16; sixes built for Chuck, Jasmine and Pryce, playing a game plan, beat them at least once in 8, 16 and 16 (Jasmine's since 0.25.1, Fire in Drought's sun with Fighting and Ground for Steelix: with 0.25.0's moves the prepared six won 1 of 16 on mGBA and 0 of 16 on VBA-M, D76) (Chuck's Talonflame holds its Lum Berry against Breloom's Spore since 0.24.0, when `hold_item` learned to give Berries; 16 since 0.18.0, whose Pryce no longer keeps Mega Abomasnow back as his ace, D60); the Megas of Jasmine, Chuck and Pryce as the 5th Gym and Clair's happen (Morty's Mega Gengar and the Burned Tower rival's Mega Absol, new with the trainer standard, aren't checked) | **PASS** (wins vs Morty 1/24, wins vs Jasmine 13/16 (her six), wins vs Chuck 4/8, wins vs Pryce 5/16, wins vs Clair 2/16; 0.24.0: 2/24, 2/16 (the prepared six), 2/8, 4/16, 1/16) | **PASS** (wins vs Morty 4/24, wins vs Jasmine 16/16 (her six), wins vs Chuck 4/8, wins vs Pryce 2/16, wins vs Clair 3/16; 0.24.0: 6/24, 4/16 (the prepared six), 2/8, 4/16, 1/16) |
| `bosses_m4` | Rocket executives (Hideout, Radio Tower), rival 4–5, the five Kimono Girls: each battle plays to a result against the prepared six at the cap, holding care-package items; with the six at 100, Archer's and the rival's Megas happen (Archer's in up to six battles since 0.24.0: the predicting AI switches his Houndoom in and out, D73) | **PASS** (wins vs Archer (mega) 5/6, wins vs Rival Cyndaquil 5 (mega) 0/3) | **PASS** (wins vs Archer (mega) 4/6, wins vs Rival Cyndaquil 5 (mega) 0/3) |
| `bosses_m5` | Kanto leaders at cap 90 vs the prepared six (one try each, tallied); a six built for Blue, with legendaries since 0.24.0 as the Elite Four's sixes have (Kyogre, Mega Mewtwo Y, Zapdos, Landorus-Therian, Latios, Tapu Koko; the 0.23.0 six, Mega Evolving Ampharos, won 0 of 16 against the trained Blue, D73), holding care-package items and playing a game plan, beats him at least once in 16, and his Mega Pidgeot happens in those battles; every leader's Mega happens within three battles of the prepared six at 100 | **PASS** (wins vs Brock 0/1, wins vs Misty 0/1, wins vs Lt. Surge 0/1, wins vs Erika 0/1, wins vs Janine 0/1, wins vs Sabrina 0/1, wins vs Blaine 0/1, wins vs Blue 8/16, wins vs Brock (mega) 0/3, wins vs Misty (mega) 0/3, wins vs Lt. Surge (mega) 3/3, wins vs Erika (mega) 1/3, wins vs Janine (mega) 0/3, wins vs Sabrina (mega) 0/3, wins vs Blaine (mega) 0/3; 0.24.0: Blue 8/16, Erika's, Janine's and Blaine's Megas 2/3, 1/3, 1/3) | **PASS** (wins vs Brock 0/1, wins vs Misty 0/1, wins vs Lt. Surge 0/1, wins vs Erika 0/1, wins vs Janine 0/1, wins vs Sabrina 0/1, wins vs Blaine 0/1, wins vs Blue 7/16, wins vs Brock (mega) 0/3, wins vs Misty (mega) 0/3, wins vs Lt. Surge (mega) 3/3, wins vs Erika (mega) 2/3, wins vs Janine (mega) 1/3, wins vs Sabrina (mega) 0/3, wins vs Blaine (mega) 1/3; 0.24.0: Blue 9/16, Lt. Surge's and Erika's Megas 2/3, 1/3) |
| `boss_tracker` | The L menu's BOSSES list (0.21.0, D65): the L menu has nine entries, BOSSES after STATS; A opens the list on JOHTO with the cursor on FALKNER, the next boss on a new game; R to KANTO and TO RED and no further, L back, LEFT and RIGHT too, each page keeping its cursor; the JOHTO page scrolls; B goes back to the L menu with its cursor on BOSSES and the list's memory freed, B again to the field; with three badges, Candice's trainer flag alone and Gardenia beaten and rewarded, Candice shows a "!", the three Gyms and Gardenia a tick and MORTY is next; her reward given, her tick; later in the game BROCK and then RED are next on their pages, and none once Red is beaten | **PASS** | **PASS** |
| `bug_contest` | Wild Variety is skipped in Bug-Catching Contest mode (0 of 12); outside it, DexNav lists the National Park's 11 own Pokémon and 1 Wild Variety Pokémon, and every battle is listed; with the Infinite Repel on, the contest keeps its Pokémon (D57: a battle in at least 4 of 6 runs), and SELECT switches the repel outside the contest but not in it | **PASS** (variety_in_contest 0/12, variety_in_contest_battles 11/12, variety_outside_contest_not_listed 0/12, variety_outside_contest_battles 11/12, repel_in_contest 0/6, repel_in_contest_battles 5/6) | **PASS** (variety_in_contest 0/12, variety_in_contest_battles 11/12, variety_outside_contest_not_listed 0/12, variety_outside_contest_battles 11/12, repel_in_contest 0/6, repel_in_contest_battles 5/6) |
| `bugsy` | Bugsy's Imperium-style six (all at the cap, 24) leads Ariados; a six of Pokémon caught before Azalea (Quilava's Flame Wheel with the first care package's Charcoal, Flaaffy's Power Gem and Pidgeotto's Dual Wingbeat from evolving, Geodude and Onix with Sturdy, Onix's Eviolite) wins some, not all, of 40 sampled battles. Since 0.24.0 (D73) it plays a game plan, and Flaaffy holds a Lum Berry against Butterfree's Sleep Powder, first in against it: played naively, with Flaaffy's Eviolite, it won none of 40 against the trained Bugsy (11 and 9 of 40 before) | **PASS** (wins vs Bugsy 14/40; 0.24.0: 16/40) | **PASS** (wins vs Bugsy 16/40) |
| `bw_ui` | BW summary screen from the party menu (IVs shown), the BW action box (FIGHT / BAG / POKÉMON / RUN) and the BW move box | **PASS** | **PASS** |
| `care_packages` | The starting package on the first step with a Pokémon (Shiny Charm, 153 Quick Balls, 10 of every type booster and resist Berry); 8 badge packages, one per step, then the Champion package, Radical Red's contents (50 Heal and Dream Balls, 153 Ability Capsules and Patches, 20 Leftovers and Life Orbs, 100 Beast Balls...), 10 Prism Scales, Linking Cords and Metal Alloys and none of the items no evolution uses since D44 and D45 (Peat Block, Up-Grade, Dubious Disc, Electirizer, Sweet Apple, Gimmighoul Coin, Scroll of Darkness); a full Berries pocket sends the Berries to the PC; with 20 free items-pocket slots, the held items go to the PC and the 20 stay free; a full items pocket and PC stop a package at its first held item until another map, then the rest arrives and nothing twice; a save from before 0.12.0 with three badges gets the starting package and its three packages again with the new contents, then the fourth badge's; the TMs (D48): Flip Turn but no Giga Drain after the starting package, a TM of every tier (Giga Drain to Explosion) after eight badges, the TMs of a pre-0.12.0 save's three badges after its bigger packages, and a 0.12.0–0.15.0 save with three badges getting 173 TMs in one message, none of the fourth badge's, once; 999 PP Max with the starting package and still 999 after the badge packages, and a 0.12.0–0.15.0 save with 40 gets 959 more once, on the step after its TMs (D54) | **PASS** | **PASS** |
| `care_packages_start` | The starting package once (Shiny Charm, 10 of every type booster and resist Berry, 10 Leftovers and Focus Sashes, 153 Quick Balls); Union Cave's location package on the first step inside (10 Damp and Icy Rocks); a save with four badges gets the Union Cave, Ilex Forest, National Park and Burned Tower packages, then the four badge packages; a 0.12.0-experimental save gets the bigger starting package (20 Charcoal, one Shiny Charm); 999 PP Max in the starting package (D54) | **PASS** | **PASS** |
| `cheat_codes` | At the bedroom NES, each code typed on the keyboard: a wrong code does nothing; MEGA gives the Mega Ring and the 70 Mega Stones (Emerald Imperium's Luxrite and Copperajite among them, D58), and nothing twice; MMY the maximum money; CAL every Pokémon caught and the National Pokédex; EZCATCH turns Easy Catch off, EZC on again; SHINYR shiny roamers; DXA a message; NO the NES's old line; with a Pokémon already, MONO and SHS are refused; SHINYS and MONO (Dragon): PROF. ELM's middle Poké Ball holds a shiny Gible | **PASS** | **PASS** |
| `cheat_shiny_all` | The SHINYA code (D49) at the NES: on, SHA off, ALLSHINY on again (the flag each time); then a level-50 gift Cyndaquil and the first wild Pokémon on Route 29 (a Pidgey) are shiny (the shiny bit of their data; screenshot) | **PASS** | **PASS** |
| `cooltrainers` | Heart & Soul's own Ace Trainers with competitive teams (D47): 26 teams (rematches included), each with its whole team at its stage's cap (D56) and a result (the prepared six won 11 of 26 on mGBA and on VBA-M) | **PASS** | **PASS** |
| `designed_species` | Written by `trainer_tests.py` from the team tables: all 234 designed battles (bosses, side battles, route mini-bosses, Ace Trainers, upgraded Cooltrainers) started with the player at the team's own stage, the whole team checked: its size, every Pokémon at the stage's cap, as the species it was made as and holding its item (a team made for a stage keeps its Pokémon as made there) | **PASS** | **PASS** |
| `dexnav` | Opened from the L menu: with nothing seen, the area's Pokémon are shown; register Rattata with R, R-search; L ends the search and keeps the chain; R-search again, walk up (no sneaking), battle, catch; search level and chain rise | **PASS** | **PASS** |
| `dexnav_any` | Hidden row on Route 29; SELECT lists all 1,074 Pokémon (Ivysaur, Mewtwo); jump 100; register Squirtle; search Charmander, run up with Auto Run, battle | **PASS** | **PASS** |
| `dexnav_caught` | DexNav marks caught Pokémon (D52): Route 29's DexNav and the SELECT list with nothing caught, then the same frames with everything caught (CAUGHTALL): the first two land slots' lower-right corners and the list's first row (Bulbasaur) show the Poké Ball | **PASS** | **PASS** |
| `dexnav_caves` | Dark Cave: DexNav is too dark before Flash; Flash from the party menu (HM05, Zephyr Badge) lights the whole cave and DexNav searches; a save made there with the old lit circle continues fully lit; Union Cave 1F: the DexNav Geodude stays on its tile, the battle starts, caught | **PASS** | **PASS** |
| `dexnav_hidden` | Detector mode finds hidden Pokémon while walking; creeping up starts the battle | **PASS** (hidden_detected 4/12, hidden_battle 4/12) | **PASS** (hidden_detected 2/12, hidden_battle 2/12) |
| `dexnav_randomizer` | Randomizer on for wild Pokémon (map-seeded): DexNav lists Route 29's randomized Pokémon (strong lines since 0.26.0, D77: the battles meet Ralts, Pidove, Rolycoly, Amaura and Grimer), not Hoothoot and Rattata, and every battle is listed (0.25.0's surprise battles, D75, are gone since 0.25.1, D76) | **PASS** (unrandomized 2/2, random_not_listed 0/12) | **PASS** (unrandomized 2/2, random_not_listed 0/12) |
| `dexnav_surf` | New Bark Town: Tentacool registered from the water row; surfing up to the tile where it appeared, it stays there, the battle starts, caught | **PASS** | **PASS** |
| `dexnav_water_match` | New Bark Town: the water row lists Tentacool and 3 Water-type Wild Variety Pokémon; every surfing battle is listed; fishing gives the town's fishing Pokémon or listed ones | **PASS** (fish_battles 9/10, fish 0/10, surf 5/12, surf_not_listed 0/12) | **PASS** (fish_battles 9/10, fish 0/10, surf 3/12, surf_not_listed 0/12) |
| `dexnav_wild_match` | The Wild Variety pool holds 446 Pokémon, then 121 legends (D45). Route 29 (D42): DexNav lists its 5 own Pokémon (day and night) and 6 Wild Variety Pokémon at night, the next day and at noon alike; every battle is listed, and at night the day's Pokémon turn up too; a listed Wild Variety Pokémon is searched for and battled; an outbreak is listed and met | **PASS** (day_a 4/12, day_a_not_listed 0/12, day_a_day_pokemon 3/12, changed_on_day_b 0/12, day_b_not_listed 0/8, changed_at_noon 0/12, search_target 0/1, battle_target 0/1) | **PASS** (day_a 1/12, day_a_not_listed 0/12, day_a_day_pokemon 6/12, changed_on_day_b 0/12, day_b_not_listed 0/8, changed_at_noon 0/12, search_target 0/1, battle_target 0/1; 0.24.0: day_a 3/12, day_a_day_pokemon 4/12) |
| `difficulty` | Every trainer at the cap on every difficulty: Falkner's party at 15 on EASY (NORMAL caps), 12 on HARD (HARD caps); Youngster Albert's Pokémon at the cap too, whatever the player's level-11 CYNDAQUIL (D56): 15 on EASY, 12 on HARD, 15 with LEVEL CAP off; a Grunt's Koffing at the cap, 12, on HARD | **PASS** | **PASS** |
| `easy_catch` | Catch rate 3 caught by one Poké Ball with EASY CATCH on; two balls fail with it off | **PASS** | **PASS** |
| `egg_hatch` | Fast Egg hatching: a Togepi Egg (10 cycles) from the debug menu hatches during a 126-step walk across New Bark Town (8 steps a cycle; Heart & Soul needs over 2,800) | **PASS** | **PASS** |
| `falkner` | Minimal Grinding stats (31 IV / 0 EV) at level 15; Falkner leads as his team's data designs it (Murkrow since the trainer standard); battle against the real AI runs to a result | **PASS** | **PASS** |
| `flower_shop` | Goldenrod Flower Shop sells Mints, Ability Capsule and Ability Patch after badge 3 | **PASS** | **PASS** |
| `fought_later` | Designed teams fought after their stages (the trainer standard's rule E6): Petrel's Hideout team at 50, 58 and 66 as made (his Eviolite Pupitar left the team in the redesign), his named Eviolite Golbat a Golbat keeping its Eviolite; Ace Kaito two stages later (33: Luxray, Ribombee, Lucario); Benjamin at 58, his named Eviolite Rhydon a Rhydon keeping its Eviolite; Mikey at 50, his Eviolite Pichu a Pikachu (a named Eviolite species, where it stops) holding its raised item; Candice at 85, her Eviolite Snorunt a Glalie holding its raised item, her Sneasel (no Eviolite) a Weavile and her Snover an Abomasnow; every slot's level, species and item from the teams' data (`emu.py expect_designed_party`). Heart & Soul's own: Lass Carrie's Eviolite Happiny and Pokefan Derek's Light Ball Pikachu stay at 85 | **PASS** | **PASS** |
| `friendship_berries` | The friendship Berries (D67): one Pomeg Berry from the Bag (Berries > USE) on a level-20 Golbat, which has no HP EVs to lower, and one Tamato Berry on a Chansey are used up; then one Rare Candy each (above the cap of 15, D33) evolves Golbat into Crobat and Chansey into Blissey (their caught flags), back to the party menu and the field; another Pomeg Berry on Crobat (255 friendship, no HP EVs) won't have any effect: the Berry stays in the Bag. Before 0.21.1 one Berry raised friendship by 10 or 5 and neither evolved | **PASS** | **PASS** |
| `gym_trainers_m2` | All eight Azalea/Goldenrod Gym trainer battles load; the singles play to a result | **PASS** | **PASS** |
| `hard_mode_rules` | HARD: trainer and wild battles play SET; BAG is refused in a trainer battle and opens in a wild one; NORMAL keeps SHIFT; the options menu shows SET, grayed out | **PASS** | **PASS** |
| `hm_field_moves` | A lone Magikarp (can't learn the moves) cuts the Route 29 tree, opens the Fly map from its party menu and surfs, with only the HMs and badges | **PASS** | **PASS** |
| `imperium_evolutions` | Emerald Imperium's evolutions (D44): a Linking Cord evolves a level-20 Kadabra into Alakazam and a Shiny Stone makes Pikachu an Alolan Raichu in Johto, each back to the field; Rare Candies above the cap evolve a level-30 Munchlax into Snorlax (friendship before), and a level-45 Kadabra doesn't evolve (it did at 42); the Goldenrod Dept. Store 2F clerk lists the three balls, the fifteen evolution items, the six friendship Berries and the rest (39), each evolution item ¥500; by day, LEFT UP RIGHT DOWN in place (a short clockwise spin) turns Milcery holding a Strawberry Sweet into Alcremie, which never happened before | **PASS** | **PASS** |
| `imperium_megas` | Emerald Imperium's Megas (D58): in the ROM's species table, each of the 25 Megas' six base stats, two types and three abilities (the dex's, with D58's stand-ins) and its Mega Evolution bit, and Mega Snorlax's weight (Snorlax's, not the Gigantamax entry's 0); against Falkner, a level-50 lead holding its stone Mega Evolves by R and a move: Mega Luxray (a drawn sprite; Strong Jaw, Electric/Dark, Speed 90 → 150), Mega Machamp (a Gigantamax sprite; Iron Fist, Speed 75 → 95, Attack 150 → 165), Mega Empoleon D (Lightning Rod, Speed 80 → 70, Sp. Atk 131 → 151), the Low Key Mega Toxtricity (Punk Rock, Speed 95 → 131), Mega Appletun (Applite; Contrary, Sp. Atk 120 → 155) and Mega Dusknoir from its hidden slot (Hustle, then Shadow Tag; HP 120 → 180); after the battle each is its base form, the Low Key Toxtricity and a second one in the party Low Key; MEGA at the NES gives 70 stones, each of the 23 new ones in the Bag | **PASS** | **PASS** |
| `imperium_stats` | Emerald Imperium's base stats (D50) in the ROM's species table: Farfetch'd's 75 HP and 70 Defense, Raichu's 100 Attack and Sp. Atk, Sunflora's 135 Sp. Atk, Flareon's 95 Speed and 65 Sp. Atk, and Pikachu's own 90 Speed; a level-50 Farfetch'd has 150 HP (127 before) | **PASS** | **PASS** |
| `infinite_repel` | Infinite Repel on: 80 grass steps without a battle, also with a level-2 lead no stronger than Route 29's Pokémon (D57); saved with it on, reset and continued: still on and no battle; off: a battle | **PASS** | **PASS** |
| `l_menu` | Start menu with the Pokédex and Pokégear: eight entries, no DEXNAV, EXIT last. L menu: all nine entries (BOSSES after STATS since 0.21.0); with `FLAG_LIMIT_TO_50` (the Trainer Hill) and one Pokémon in the party, the PC's WITHDRAW gives a message and opens no boxes (D66); REPEL, FOLLOWER and AUTO RUN switch with A and stay; B and L close it; no menu with BUTTON MODE L=A; POKéVIAL heals HP and poison; PC opens SOMEONE'S PC's Pokémon Storage System and logs off; AUTO RUN on turns a 2-tile walk into a 4-tile run | **PASS** | **PASS** |
| `l_menu_time` | TIME from 1:3x AM: MORNING 8:00, DAY 12:00, EVENING 6:30 PM, NIGHT 8:00 PM the same day, then MORNING the next day (never back); the map reloads with the time of day's light and the day/night Pokémon flags; the DexNav chain is kept; the current time of day changes nothing; surfing in New Bark Town, still surfing on the same tile after the reload | **PASS** | **PASS** |
| `legendary_guardians` | The legendary guardians and the Mt. Silver gauntlet (0.23.0, D72): Flannery (Burned Tower 1F), Juan (Whirl Islands 1F), Winona (Tin Tower 1F), Roxanne (Mt. Moon), Wattson (the Power Plant's entrance) and Lorelei (Seafoam Islands 1F) each talked to without their gate (2, 3 and 7 badges; Brock's, Lt. Surge's and Blaine's badge missing after the Johto League): a not-yet line and no battle; with it, the battle starts against `TRAINER_SIDE_<NAME>_HNS` with six Pokémon. Giovanni (Cerulean Cave 1F) and Sidney, Phoebe, Drake, Glacia and Steven on Mt. Silver after the Kanto League: the battle against them, six Pokémon each | **PASS** | **PASS** |
| `level_cap_wild` | Nothing above the level cap: DexNav with a chain of 100 (search window and battle), a level-50 outbreak (also with catching off), Zapdos and the Cianwood fisher's Tentacool gift all at 15 with NORMAL caps; the DexNav Pokémon and the gift at 12 with HARD caps | **PASS** | **PASS** |
| `mega_evolution` | Player's Ampharos Mega Evolves with R; Lance's Gyarados Mega Evolves on turn 1 (against a Golem lead) | **PASS** | **PASS** |
| `mega_specialist` | Mega Ring gift after badge 3; the stone shop's four lists (D9, D58): 65 stones with eight badges, then 20 with three, 56 with six and 70 for the Johto Champion, CANCEL after the last; each list has its tier's Emerald Imperium stones and none of the later tiers' (Diancite only for the Champion) | **PASS** | **PASS** |
| `move_pools` | With every TM and HM in the Bag, the party menu's relearner: TYPHLOSION's TM list has Aura Sphere and Mystical Fire, not Shadow Ball, its tutor list Blast Burn, not Body Slam (Radical Red's compatibility); TERAPAGOS's TM list Hyper Voice, not Solar Beam or Power Gem (Radical Red's Terastal Form); MEW's TM list all 206 TMs and HMs (the list held 60 before), its tutor list 61 moves, 63 with Dark Hole and Draco Barrage after the Hall of Fame; DRAGONITE then learns Draco Barrage and knocks out Whitney's lead in one hit, given the Fairy type, 99 HP, defences, Eviolite and Magic Guard of the CLEFAIRY that led her team until the trainer standard, taking 32 recoil; Impidimp's Egg Move list (none in Heart & Soul) starts with the dex's Parting Shot, and White-Striped Basculin's is empty, as in the dex (D45) | **PASS** | **PASS** |
| `party_menu_actions` | A lead with every party menu entry (SUMMARY, LEARN MOVES, SURF, FLY, FLASH, SWITCH, ITEM, FOLLOWER, CANCEL): all nine shown (the list held eight: the menu showed three, and B froze the game); B and CANCEL close it, back to the field | **PASS** | **PASS** |
| `pikachu` | Pikachu (D51): its six base stats 60/90/60/120/90/70 and a cap Pikachu's Speed in the ROM, Raichu's 70 HP untouched; a level-50 Pikachu has 135 HP (110 before); its sprites are the Gen 4/5-style ones (front 48x48, back 64x56 at 4) while Raichu's stays GBA-style (48x56); screenshots of its summary and of its back in a wild battle | **PASS** | **PASS** |
| `pokevial` | PokéVial in the bag from a new game; heals HP and poison, twice | **PASS** | **PASS** |
| `pokevial_follower` | The follower after the PokéVial (D53): a fainted Cyndaquil lead and a Pidgey, the follower object is Pidgey; after the L menu's PokéVial it is Cyndaquil (healed, 51 HP); 0.15.0 fails here | **PASS** | **PASS** |
| `qol_items` | Rare Candy Box gives 999 candies, the Rare Candy question starts at the 10 levels to the cap, and they stop at the level cap (15); Box Link opens the PC on a route | **PASS** | **PASS** |
| `raise_to_cap` | RAISE TO LV. CAP (D63), from the L menu's PC on a new game (LEVEL CAP NORMAL, no badges: cap 15) with six Pokémon in the party, four in BOX 1 and one in BOX 14: the storage menu's new fifth choice (six in all); with `FLAG_LIMIT_TO_50` set (the Trainer Hill) a message and no question; the question (6 POKéMON to Lv. 15, NO first); NO changes nothing; YES raises the party's Cyndaquil, Caterpie and fainted Sentret, BOX 1's Rattata and Caterpie and BOX 14's Rattata to 15's experience, Sentret still fainted with the HP the PC keeps (its lost HP) at its Lv. 15 max HP, 40, which fails without the `CalculateMonStats` fix, and nothing evolved (both Caterpie, which evolve at 7, are still Caterpie); the marked Pidgey and Spearow, the Togepi Egg and the two Magikarp above the cap keep theirs; then nothing is left to raise (no question), SEE YA! is the last choice and leads back to the field. Since 0.21.0 (D66), with the flag set DEPOSIT POKéMON, MOVE POKéMON and WITHDRAW POKéMON give a message and no storage screen opens (the field's callback stays), and a Rare Candy from the Bag (the Rare Candy Box fills it with 999) on Cyndaquil at the cap says it won't have any effect: the party menu stays, no evolution, its experience unchanged | **PASS** | **PASS** |
| `rare_candy` | Rare Candies several at a time: the count starts at the cap (10) and DOWN takes one off; 9 used at once with no level-up fanfare; one more without a question; B uses none; Caterpie gets 10 at once, learns Bug Bite and evolves; at the cap one more candy evolves Metapod | **PASS** | **PASS** |
| `red` | No battle before the Kanto League; the summit battle is TRAINER_RED_HNS, after the Sinjoh story TRAINER_RED_POSTOBC_HNS; Pikachu (level 100) keeps its EVs (372 Speed with its base 120, D51); since 0.22.0 (D70) he starts in a permanent Psychic Terrain and Tailwind: a level-100 six prepared for them (no priority moves; Mega Mewtwo Y) with items, playing a game plan, beats Red at least once in 24; Mega Charizard Y happens. The 0.21 six, which leaned on Sucker Punch and Mach Punch, beat 0.21's Red 12 times and never this Red with the terrain alone | **PASS** (wins vs Red 8/24; 0.23.0: 7/24) | **PASS** (wins vs Red 5/24; 0.24.0: 6/24) |
| `relearner_training_kit` | Training Kit natures and ability (checked in battle); the party-menu relearner teaches the egg move Fury Swipes in place of Tackle (checked in battle) | **PASS** | **PASS** |
| `rematch_gate` | The phone rematch gate, talking to each trainer on its route with the trainer wanting a rematch: Cooltrainer Gaven (tiers made for 8 badges, the Johto League and the Kanto League) offers his first team again with eight badges and with seven, his second tier beaten or not (0.15.2 offered his second again with eight badges once it was beaten); Reena her third after the Johto League, her second with eight; Youngster Joey and Hiker Kenny (his third listed three times) by Heart & Soul's level ceiling, 19 cases in all, each checked against what the data gives (`emu.py expected_rematch`) | **PASS** | **PASS** |
| `route_bosses` | The 28 route mini-bosses, in groups by the earliest point their routes can be reached: each has its whole team (3 to 6) at the player's cap (15 to 90) and plays to a result against the prepared six | **PASS** | **PASS** |
| `save_load` | In-game save, hard reset, Continue | **PASS** | **PASS** |
| `side_battles` | Side battles (D41). Candice in Violet City's Trainer School: NO keeps her waiting; YES, her six at the cap of no badges (15) to Johto's Gym Leader theme, the win gives 10 Ice Gems and her two TMs once, talking again gives neither a battle nor the reward again; with the items pocket and the PC full, the won battle gives nothing until the player comes back with room. Gardenia in Ilex Forest: no battle with one badge, her first team at 33 with two, her second at 50 with four (then the Grass Gems and the Leaf Stone). Iono beside Lt. Surge's Gym in Vermilion City (since 0.21.0, D64): no battle without his badge after the Johto League, then her six at 90 to Kanto's Gym Leader theme (set to 1 HP since 0.15.1: the battle isn't what this checks) and the Electric Gems and Catching Charm. Cynthia at the Ruins of Alph: on a new game she isn't there (FLAG_HIDE_SIDE_POSTGAME set; the player walks onto her spot), then, with the Kanto League's flags, her six at 100 to the Champion theme. Screenshots of their sprites, Wallace's and Wally's (after the Kanto League) | **PASS** | **PASS** |
| `side_battle_spots` | Where the side battles stand since 0.21.0 (D64). Volkner in Blackthorn City beside Clair's Gym: no battle with 7 badges, his battle with 8; Katy (Pewter), Kofu (Cerulean), Brassius (Celadon), Tulip (Saffron), Ryme (Fuchsia), Grusha (Cinnabar) and Larry (Viridian), walked up to after the Johto League: no battle without their Gym's badge, theirs (six Pokémon) with it; the five spots the visitors left (the Indigo Plateau, Lavender Town, Route 25, Vermilion's pier, Celadon's street) are empty: the player walks onto each | **PASS** | **PASS** |
| `starter_generations` | PROF. ELM's starter generations (D61), from his real intro: the list (GEN 1 KANTO to GEN 9 PALDEA) opens after "Go on. Pick one!" with no generation chosen yet; B keeps Johto's (the middle ball holds Cyndaquil); each generation chosen in turn, and its three balls looked at and declined: Bulbasaur, Charmander, Squirtle to Sprigatito, Fuecoco, Quaxly, `VAR_STARTER_MON` 0, 1 and 2 as before; ELM talked to again: the list opens on GEN 9 (scrolled down), B with the cursor moved to GEN 8 keeps GEN 9, then GEN 3 and back to GEN 9, and the three balls keep the shiny rolls they had (no re-roll); Quaxly taken (Lv 5, the party's and the follower's species), the other balls not to be touched, ELM's errand and no list after it; SAVE, reset and CONTINUE keep the generation, the ball and Quaxly; at Cherrygrove the rival's trigger starts his battle against `TRAINER_RIVAL_CHIKORITA_1_HNS`: since 0.22.0 (D69) three Pokémon, Gastly first and Chikorita last, against Quaxly; with MONO (Fighting) ELM offers no list (mashed A leaves the generation unset) and the middle ball holds Machop; no list either with the One-Type Challenge (Fire) or the starter randomizer | **PASS** | **PASS** |
| `stat_editor` | Minimal Grinding off, level-50 HARDY Cyndaquil from L > STATS: START sets IVs to 31 (114 HP); HP IV 31 UP goes round to 0 (99 HP), B undoes an edit; 252 HP EVs (130 HP) and 252 Attack EVs (104 Attack); Defense EVs stop at the 6 left of 510 (64 Defense) | **PASS** | **PASS** |
| `stat_editor_mgm` | Minimal Grinding on: EVs locked (RIGHT stays on the IVs), stats unchanged; HP IV 30 with the rest at 31 reaches the battle (gBattleMons IVs) | **PASS** | **PASS** |
| `story_opening` | Real story path, no debug: Elm's intro (his generation list answered with the mashed A, which keeps Johto's), Cyndaquil from the middle ball, Elm's errand, the aide's Potion, the starting care package on the first step outside (Shiny Charm, 153 Quick Balls), Route 29 and a wild battle (Route 29's Ace Trainer, whose line the walk west crosses, is marked as beaten first, since 0.19.0) | **PASS** | **PASS** |
| `summary_nature` | A Cyndaquil born HARDY set to MODEST with L > STATS: its stats follow MODEST and the summary prints MODEST (its nature text points at MODEST's name; HARDY's on the 0.10.1 ROM) | **PASS** | **PASS** |
| `summary_relearner` | After the party menu's relearner was left on MEW's TM MOVES, MAGIKARP's summary START opens LEVEL UP (TACKLE, FLAIL), not the empty TM list | **PASS** | **PASS** |
| `tag_battle` | Ariana's real tag battle in the Rocket Hideout: walking onto her trigger with four badges, her and Grunt 23's lines, Lance joining, three Pokémon chosen in the half-party menu; a multi battle with two opponents and Lance as the partner, 3 + 3 opponents: Ariana's first three at 50 as her team's data designs them, the Grunt's three after them | **PASS** | **PASS** |
| `tm_case` | TM163 Temper Flare teaches Cyndaquil (used in battle); all 198 TMs and 8 HMs fill the case; save, reset and Continue keep them | **PASS** | **PASS** |
| `tm_clerk` | TMs cost ¥100 (price data); the Violet City Mart TM clerk sells 69 TMs and gives nothing before the Zephyr Badge; with it, Bullet Seed, Bulldoze, Bug Bite and Stomping Tantrum once, then 113 TMs, the four left off the list (109 listed, D43); Flip Turn bought leaves it (108); 71 and 115 before 0.25.0 (D74); the next talk goes straight to the shop | **PASS** | **PASS** |
| `tm_clerks` | TM clerks behind the counters: Cherrygrove City Mart 69 TMs with no badges (71 before 0.25.0), Azalea Town Mart 155 with two, Pewter City Mart 198 with eight (TM01 bought: the list of 197 back on screen within 8 frames of A), Indigo Plateau 198 (197 listed) | **PASS** | **PASS** |
| `tm_reusable` | One TM teaches two Pokémon and stays in the bag, then a third through the party menu's relearner; the move is used in battle | **PASS** | **PASS** |
| `tm_shop` | Goldenrod 5F TM shop: 69 / 113 / 173 / 191 / 198 TMs at 0 / 1 / 3 / 6 (without Jasmine's badge) / 8 badges (71 / 115 before 0.25.0, D74); TM03 and TM01 bought, each leaving the list (68, 112, 172, 190, 197, 196 listed) | **PASS** | **PASS** |
| `tm_shop_owned` | TM shops leave out the TMs the player has (D43): Cherrygrove with every TM but ten, one of the ten in the PC, lists the other nine; the last bought with the list longer than the window (it scrolls back one row, arrows kept) and once it fits (back to the top, no arrows), then the first and a middle one, each leaving the list at once with the cursor on its row; BUY again: the same five; with every TM, CANCEL alone ("You have every TM on sale here!"); with INFINITE TMS off all 69 stay listed and a second Flip Turn is bought | **PASS** | **PASS** |
| `toxtricity_low_key` | A Low Key Toxtricity stays Low Key (D58): two Low Key Toxtricity (one battles Falkner, one stays in the party) and an Amped one; after the win the two are Low Key and the third Amped, and the party menu shows it (on 0.15.2 both came out Amped) | **PASS** | **PASS** |
| `trained_trainers` | Trained trainers (0.24.0, D73): on NORMAL Youngster Joey's level-15 Rattata keeps its EVs under Minimal Grinding and is trained (252 Attack and Speed, Adamant): 40 Speed and 38 Attack, with the prediction flags in his AI; on EASY 31 Speed and 26 Attack, no prediction | **PASS** | **PASS** |
| `trainer_levels` | Every trainer at the player's cap (D56): Dragon Tamer Paul's four at 85 against a level-72 and a level-90 TYPHLOSION, all Dragonite, 31 IVs; Bird Keeper Abe's 20s are 31s; Pokemaniac Ben's Eviolite Dragonair, raised to the cap, a Dragonite holding its raised item (not a named Eviolite species: before the trainer redesign an Eviolite kept any Pokémon as it was); Whitney's Stantler at her 33 and a Wyrdeer raised to 85, her Eviolite Aipom (a named Eviolite species) still an Aipom; a Rocket Grunt's Koffing at 66, a Weezing, against a level-10 player with six badges; Ace Trainer Kaito at 15 with his Luxio, Cutiefly and Riolu as made, at 85 with Luxray, Lucario and his Eviolite Cutiefly a Ribombee holding its raised item (the Cutiefly before); Youngster Albert pays ¥240 (4 × 15 × 4); Hiker Frank's Kangaskhan battles with its 254 friendship, Paul's Dratini with 0; Grunt 15's Raticate, which has no moves in its party data and learned Return at 28, with 255 (D47) | **PASS** | **PASS** |
| `tutor_category` | Blackthorn's Move Tutor (a Heart Scale for a level-up move): after a summary's relearner was opened from its PC (MAGIKARP: TUTOR), the tutor's relearner still opens TYPHLOSION's level-up moves (in 0.13.0's first build it taught tutor moves) | **PASS** | **PASS** |
| `whitney` | Whitney's six (all at the cap, 33, holding items) leads as designed (the trainer standard's Aipom); a six of the Pokémon a player has by then, holding the starting care package's boosters for their types and Machoke its Eviolite, played naively (24 battles) and with a game plan (12), is reported, not judged: it must lose at least twice in each (when her team was made it won none of 36 with two plans, D59; the autopilot never uses the Bag) | **PASS** (wins vs Whitney 0/24, wins vs Whitney (plan) 0/12) | **PASS** (wins vs Whitney 0/24, wins vs Whitney (plan) 0/12) |
| `wild_variety` | Route 29 at 30%: other Gen 1–9 Pokémon appear; OFF: none, and DexNav lists only the route's own five Pokémon | **PASS** (variety_30 4/12, variety_off 0/12) | **PASS** (variety_30 1/12, variety_off 0/12) |

Save compatibility (`old_save_test.sh`), same ROM, on mGBA: **PASS**. On VBA-M it last ran on 0.16.0's ROM,
where it passed: CI runs only the play tests.
- A Heart & Soul 2.0.6 save (new game, two Pokémon holding Leftovers and Loaded Dice, TM70, TM03
  and HM01 from the debug menu, saved) continues in Crystal Imperium.
- The party is kept, and so are the held items (D58: a held item has 11 bits now): a double battle
  reads Leftovers and Loaded Dice (762, which sets the old 10-bit field's top bit) from the two.
- The five key items and the DexNav are given, so the L menu has all nine entries; BOSSES opens on
  the old save with FALKNER next, and B comes back (0.21.0).
- DexNav search levels read 0, and so does PROF. ELM's starter generation (0.19.0, D61: Johto's).
- The TMs keep their moves under the new numbering: TM70 Rock Climb is TM192 and TM03 Water
  Pulse is TM160 in the TM case (not TM70 Triple Axel or TM03 Flip Turn), HM01 is kept, and the
  old SaveBlock1 slots are cleared.
- DexNav opens from the L menu.
- GEN SCOPE: Heart & Soul's new game has GEN 1-3; Crystal Imperium sets it to GEN 1-9 once and the save
  version is 7 (0.26.0, D77).
- The first step outside (Route 29) brings PROF. ELM's starting care package: a 2.0.6 save
  never had one.

For the 0.15.2 release, the BPS patch applied to the HnS 2.0.6 ROM gave its ROM byte for byte
(`make_patches.sh`), and the source patch series applied with `git am` to tag 2.0.6 gave a tree
identical to the branch. 0.16.0's patches haven't been made yet.

### Battle autopilot

`!autobattle("2,3,1,2")` plays the current battle to the end. It reads the game's state
every frame: which battle controller is waiting for input, whether the party menu is open,
and the battle outcome. Then it answers:
- Each party slot uses one fixed move slot; `m` after the slot number Mega Evolves first.
- Forced switches send out the first healthy Pokémon.
- Text is nudged along: A every 60 frames while nothing waits for an answer. The press isn't
  checked against the screen first, so when an action menu opens in the frame before it, it picks
  FIGHT, skipping a planned switch. A change to a battle's timing changes which battles that
  happens in, by a few wins in a plan-driven sample (D40's check of the bosses' win rates).

It logs every turn with both sides' HP, and each Pokémon's moveset the first time it is sent
out. Pipe the output through `tools/emurun/names.py` to get species and move names.
Battle Style should be SET (`!battle_style_set()`) so the AI's free switch prompts don't appear.

`!sample_battle(trainer, moves, runs, min_wins, max_wins)` replays a saved team state at
different frame offsets and asserts the win count is inside the range: winnable, but not a
free badge. The autopilot cannot drive double battles yet.

### Measuring the trainer AI (`tools/emurun/ai_measure.py`)

The autopilot never switches and repeats one move per Pokémon, so it can't tell a smarter trainer AI
from a weaker one in what matters most against a person: switching, set-up, prediction (D20, D60).
A *measurement build* hands the player's side to a fixed AI instead:

- `include/imperium_ai_measure.h`: set `IMPERIUM_AI_MEASURE` to 1 and `make hns` (never in a
  release; with 0 none of it is compiled). A test then pokes `gImperiumAiVsAi` to 1 before a trainer
  battle, and the player's side plays with Emerald Imperium's boss AI
  (`IMPERIUM_AI_MEASURE_PLAYER_FLAGS`), which doesn't change with the trainer AI being measured. The
  trainer keeps its items; the player's AI uses none; the player's side speaks as the player.
- `ai_measure.py gen OUTDIR --runs 3` turns the designed battles of the play tests (210 battles: the
  bosses, Ace Trainers, Cooltrainers, rematches, route bosses, side battles) into shards, each a new
  game that builds the test's team states and fights each battle RUNS times from frame offsets
  1, 38, 75...; `ai_measure.py run ROM ELF OUTDIR --jobs 4` plays them (about 23 minutes for 630
  battles on 4 cores); `ai_measure.py summary OUTDIR [BASEDIR]` gives each trainer's wins and margin
  (the player's HP left minus the trainer's, as shares of each team's total HP), and the change
  from a baseline with a z-score. Lower is a stronger trainer AI.
- The autopilot prints each side's last used move at the end of every turn (`autobattle: moves
  turn N`; a Pokémon that couldn't act that turn, asleep, frozen, flinching or fully paralysed,
  still shows its previous move, one that fainted during the turn shows none, and the species can
  briefly be a switch-in the AI is weighing) and the opponent's HP when the battle is decided
  (`enemy_hp=`), so a run can estimate how often trainers used a move (Shell Smash, set-up,
  phazing) and count by how much battles were won.
- Limits: the trainers that predict (Red, Steven, Finley, Mualani) can read the player AI's own
  decision, which shares the battle's AI data; the player AI's damage estimates share the trainer's
  table. Three runs a battle detect a change of about 7 win-rate points; a smaller one needs more.

### Other harness features

- `walkto` reads the player's position; `path=True` routes around walls using the loaded map's
  collision, `creep=True` holds A (DexNav), and targets can be read from memory. A soft walk lets
  go of the d-pad as soon as a battle starts (`stop=` on `gMain.inBattle`): since the battle's
  intro goes on by itself (D38), a walk that kept pressing would move the battle's menu cursor.
  The route ignores people standing in the way: walk around a trainer you're going to talk to
  (`side_battles`).
- `!yes_no(yes, label)` answers a script's YES/NO box: it presses B through the message until the
  box is up (`waituntil8` on `sGlobalScriptContextStatus`, which is 1 while a script waits for the
  box), then A for YES or B for NO (`side_battles`). `waituntil8 ADDR VALUE MAXFRAMES [KEY]
  [LABEL]` is `waituntil32` for one byte.
- `!wait_action_menu(label)` waits for the battle's action menu without pressing anything; tests
  no longer press A through a battle's intro, which would now choose FIGHT.
- `trace FRAMES ADDR,ADDR... [KEY]` prints the 32-bit values at up to 8 addresses on every frame
  one of them changes (D38's measurements: the battle's main function, each controller, the
  battle script's position); `waituntilany32` waits for one of several values. Tracing
  `*{gSaveBlock2Ptr}+16` (the play-time counter, which counts the frames whose work the main loop
  finished) shows the frames where the game stood still.
- `within8/16/32 ADDR VALUE FRAMES [LABEL]` runs frame by frame until the value at ADDR is VALUE
  and fails if that takes more than FRAMES frames (`waituntil32` checks every 10 frames): a timing
  check to the frame, or a check that can't miss a short-lived state (`battle_turn_flow`: a move's
  animation starts within 6 frames of A, D40; `mega_evolution`: Lance's Gyarados Mega Evolves before
  a faster battle is over).
- `profile FRAMES INTERVAL FILE [KEY|-] [STACKWORDS]` (mGBA only) samples the CPU every INTERVAL
  cycles (at least 1) while FRAMES frames run;
  `tools/emurun/profile.py FILE --elf pokehns.elf [--frames A B]` names the functions, with a rough
  inclusive time read from the return addresses on the stack (D38: the battle menus'
  pixel-by-pixel copies).
- `!hold_item(item, slot)` gives a party Pokémon an item to hold through the Bag's GIVE, from the Berries
  pocket for a Berry, whose menu has GIVE below USE, not right of it. Before 0.24.0 it pressed RIGHT
  there too and used the Berry on the Pokémon instead, so no test's Pokémon ever held one (Chuck's six's
  Lum Berry in `bosses_m3`; Bugsy's and Blue's new sixes in 0.24.0 found it). `!expect_party_item(party,
  slot, item, label)` checks what a Pokémon holds; the tests that give a Berry check every held item.
- `!move_animation_sweep(state)` uses every move once from a saved battle (`battle_anims`).
- `!open_relearner(slot, presses, category, label)` opens a party Pokémon's move relearner on a
  category (checked); `!expect_relearner_list(...)` checks the list on screen, its length (then
  CANCEL) and the moves it must and mustn't have, against the moves `relearner_list()` reads from
  the teachable learnsets the build generated (TM and tutor lists; a level-up list is given with
  `moves=`); `!close_relearner()` leaves it (`move_pools`, `summary_relearner`).
  `expectfind16` / `expectnotfind16` check whether one of a table's entries holds a value.
- `snaprect` remembers a screen rectangle; `expectrect` compares it on one frame, and
  `expectrectwithin NAME FRAMES` on the first of the next FRAMES that matches: the player's
  health box bobs during the action menu, and the bob doesn't always start in the same phase
  (`battle_healthbox_names`).
- `pokebits8/16/32 ADDR MASK VALUE` writes a bitfield and keeps the bits around it;
  `!set_challenge_option(field, value)` and `!set_text_speed(choice)` set an option in the save
  that way, without the menu (`battle_prompts`: TEXT SPEED FASTER, QUICK RUN with B, FAST
  BATTLES off).
- A command emurun doesn't know fails the test (it was skipped with a warning), and `emu.py` runs
  `make` for the backend in use before each test: a driver built before a new command, such as
  `within8`, let a test pass without its check.
- Addresses can follow pointers: `*PTR+OFF`, `**PTR+A+B`. A static function or variable whose
  name several files use is `name@file` (`{HandleInputChooseAction@battle_controller_player}`,
  `{sMenu@menu}`), found through the linker map.
- `expect_flag`, `expect_var`, `expect_save3`, `expect_bag_has`, `expect_battler`,
  `expect_const` resolve game constants and struct offsets by compiling against the game's own
  headers (`probe.py`), so tests don't hard-code numbers that move when the source changes. The
  probe's C file is written under `build/emurun/probe/` (until 0.13.0 it was in `src/`, where a
  build running at the same time as the tests compiled it into the ROM and failed to link).

## Upstream unit-test suite

`make check` (the Emerald variant, as upstream CI runs it) does not compile on HnS 2.0.6:
`src/braille_puzzles.c` uses `FLAG_RECEIVED_TOGEPI_EGG`, which HnS removed.

`make check BUILD=hns` compiles after our `fake_rtc.h` include fix. Baseline before any
gameplay change (partial run; one worker hung and the run was stopped):
1852 PASS, 1464 FAIL, 477 TO_DO, 27 ASSUMPTION_FAIL, 12 INVALID, 7 KNOWN_FAILING, 1 CRASH.
Many failures come from HnS's runtime challenge settings, which the zeroed test save does
not set. **This suite is not yet a usable regression gate** (KNOWN_ISSUES.md #3).

Parts of it are (0.18.0, D60):
- `make check BUILD=hns TESTS="*Imperium"` runs Crystal Imperium's own tests: the trainer AI's
  behaviours (`test/battle/ai/ai_imperium.c`, 12), the badge boosts
  (`test/battle/badge_boost_imperium.c`: on EASY only since 0.24.0, D73; one test over the three
  difficulties), since 0.20.0 (D62) Zippy Zap (`test/battle/pikachu_imperium.c`, 2: since 0.25.0
  Emerald Imperium's 50 power, 5 PP and +1 priority with the sure critical hit, and in battle it goes
  first, is a critical hit whatever the roll and doesn't raise evasion), and since 0.25.0 (D74)
  Emerald Imperium's moves (`test/battle/move_imperium.c`, 15: a sample of the numbers, Covet's Fairy
  type and flags; Flash a special Electric attack lowering Attack half the time; Covet hitting a Ghost
  type; Roar of Time moving last, dragging the target out and leaving no recharge; Granbull's Raging
  Bull Fairy and Tauros's Normal; Jaw Lock trapping only the target; Ice Hammer keeping the user's
  Speed; Bitter Malice and Barb Barrage doubling against paralysis, burn and sleep; Bitter Malice
  frostbiting 30% of the time and Barb Barrage poisoning 30%; Ice Beam frostbiting, not freezing;
  Chloroblast's recoil a third of the damage; Rock Slide flinching 20%; Springtide Storm hitting in
  rain). They set Heart & Soul's FAIRY TYPES where they need it (the zeroed test save has it off) and
  check the battle's state rather than its text, which Heart & Soul's battle messages don't match
  (the engine's own Headbutt flinch test fails the same way). All 30 pass.
- `make check BUILD=hns TESTS="Lab starters"` (0.19.0, D61) runs the three tests of PROF. ELM's
  balls (`test/lab_starters.c`): every generation's three are first stages of the grass, fire and
  water types in that order, and `GetStarterPokemon` gives the same; 0 (a game that never chose)
  and an unknown value give Johto's; MONO's type wins over the generation. All 3 pass.
- `make check BUILD=hns TESTS="Raise to cap"` (0.20.0, D63) runs the nine tests of RAISE TO LV. CAP
  (`test/raise_to_cap.c`): the level with LEVEL CAP NORMAL, HARD and OFF and at each stage tried; a
  boxed Pokémon raised to the level's experience with nothing else changed; Eggs, each mark and
  Pokémon at or above the level left alone; a hurt and a fainted boxed Pokémon raised and withdrawn
  (the fainted one stays fainted); a party Pokémon's stats and HP; the Nuzlocke rule; the count asked
  about is the count raised; a Lv. 100 party Pokémon held at Lv. 50 (`FLAG_LIMIT_TO_50`, the Trainer
  Hill) isn't counted below Lv. 90; no use while the flag is set. The two fainted cases fail without
  0.20.0's `CalculateMonStats` fix, and the Lv. 50 one if the party's stored level is read. All 9
  pass.
- `make check BUILD=hns TESTS="Boss tracker"` (0.21.0, D65) runs the ten tests of the BOSSES list
  (`test/boss_tracker.c`): the pages and their order; NEXT on a new game (FALKNER), with badges 1 to 4
  (CHUCK, though Jasmine's badge flag comes first), with eight (the JOHTO LEAGUE, then BROCK), after
  the Kanto League (RED) and none once Red is beaten; the visitors never NEXT; every visitor LOCKED
  until its gate, OPEN, REWARD once beaten and BEATEN once rewarded; a page's count; every text fits.
  All 10 pass.
- `make check BUILD=hns TESTS="Trainer Hill"` (0.21.0, D66) runs the three tests of `test/trainer_hill.c`:
  the Lv. 50 rule is `FLAG_LIMIT_TO_50`; under it a Rare Candy on a Lv. 70 Pokémon isn't used (its
  experience stays), it is still Lv. 70 once the flag is cleared, and outside it a candy works (Lv. 71);
  under it a Nuzlocke's sweep leaves a fainted Pokémon in the party. All 3 pass.
- `make check BUILD=hns TESTS="Old saves"` (0.21.0, D64) runs `test/old_save_objects.c`: on Continue, a
  slot the map gained since the save was made gets the map's template (Volkner at (21,26), not a blank
  object), and a saved object's hide flag follows the map while its position (moved by a script) stays.
  It passes.
- `make check BUILD=hns TESTS="Friendship Berries"` (0.21.1, D67) runs the six tests of
  `test/friendship_berries.c`: the six Berries follow the rule, HP Up, the Oran Berry and the Soothe Bell don't; one from 70 friendship gives
  255 and lowers its EV from 100 to 90; with no friendship and no EV it still gives 255; at 255 a Pomeg Berry
  lowers HP EVs from 15 to 5 and 0, then changes nothing; a Golbat at 70 has no level-up evolution and after one
  Pomeg Berry evolves into Crobat; HP Up still raises friendship by a few points. All 6 pass.
- `make check BUILD=hns TESTS="Randomizer strong lines"` (0.26.0, D77) runs the five tests of
  `test/randomizer_strong.c`: Larvitar, Dratini, Eevee, Magikarp, Cyndaquil and Tyranitar are strong lines (500
  base stats or more), Pidgey, Caterpie, Sentret, Rattata and Bidoof aren't; 360 wild draws for Pidgey over 30
  maps are all strong lines at its stage, with GEN SCOPE at every generation and at GEN 1-3; 240 static
  encounters and the starter and gift list are strong lines; of 200 trainers' Pokémon at least 40 are weak
  lines, as before. All 5 pass.
- `make check BUILD=hns TESTS="Randomizer"` (0.25.1, D76) also runs the four tests of `test/randomizer_wild.c`:
  with MAP SEEDED a map's 12 slots keep their Pokémon on days 5, 6 and 300; 1,000 battles from one slot, the
  RNG moving between them, are all its Pokémon (no surprises); a new game's GEN SCOPE is every generation and
  90 or more of 360 draws over 30 maps are Gen 4–9 Pokémon; with the wild randomizer off every battle is the
  table's Pokémon. All 7 pass (12 with `test/randomizer_strong.c` since 0.26.0).
- `make check BUILD=hns TESTS="Randomizer legendaries"` (0.22.0, D71) runs the three tests of
  `test/randomizer_legendaries.c`: with BALANCING on and LEGENDARIES off no Pokémon becomes a legendary over three
  seeds (mode `MON_EVOLUTION`); with both on some do (`MON_EVOLUTION_WITH_LEGENDARIES`), which they never did
  before; with BALANCING off and LEGENDARIES on some do, as before (`MON_RANDOM`). All 3 pass.
- `make check BUILD=hns TESTS="Trained trainers"` (0.24.0, D73) runs the six tests of
  `test/trained_trainers.c`, which train a level-50 Pokémon with no EVs as the battle trains a
  trainer's on NORMAL and HARD: a physical attacker gets 252 Attack, 252 Speed and 6 HP and an Adamant
  nature; a special one 252 Sp. Atk and Modest; an even mix Lonely or Mild, its higher attacking stat
  first; a Trick Room attacker (0 Speed IVs) 252 HP and 252 Attack and Brave; one with no attacking
  move 252 HP, 6 Defense and 252 Speed and Bold; a nature and EVs from the team data are kept, and a
  full spread is left as it is. All 6 pass. The engine's five `Badge boost` tests set EASY since
  0.24.0, the only difficulty that still boosts; all 5 pass.
- The engine's tests that use the moves whose effects changed or frostbite (35 files, by filename:
  `make check BUILD=hns TESTS=test/battle/...c`), compared with 0.24.0's test build (0.25.0, D74): 339
  passed there and 325 here. 19 more stop at an ASSUMPTION_FAIL because they assume the old data: Chloroblast's
  cost of half the user's HP (10), Jaw Lock trapping both sides (and Covert Cloak and Shield Dust tests through
  it), Barb Barrage doubling only against poison, and an accuracy below 100% (Micle Berry 3, an AI test). Two go
  from PASS to FAIL by design: Wobbuffet's Raging Bull is Psychic now, so it hits the Gastly that test expects
  it to miss, and an AI switching test whose Rhyhorn has Rock Smash, now 60 power, wins the 1v1 the test
  expects it to lose. The freeze tests became frostbite tests (`B_USE_FROSTBITE`) and pass.
- `make check BUILD=hns TESTS="Light Ball"` runs the engine's two Light Ball tests, which expect ×1.5
  on Pikachu's Attack and Sp. Atk since 0.20.0 (D62). Both pass.
- `make check BUILD=hns TESTS="AI"` runs the expansion's 376 AI tests: 312 pass, and every test
  has the same result on 0.17.0 and 0.18.0, and on 0.24.0 as with 0.23.0's `battle_ai_main.c`
  (0.24.0's trainers all predict, D73). They run without the Imperium flag; two fixes reach
  every AI all the same (KNOWN_ISSUES #91's HP percentage, and Encore read on six more boosting
  moves, D60), and none of these tests checks them. A filter with a leading `*` matches anywhere in
  a test's name.

## Manual test checklist (whole game)

Status: ☐ not yet tested · ☑ tested and passed · ☒ tested and failed

- ☑ ROM boots to the title screen (mGBA, VBA-M)
- ☑ New Game, Oak intro, name entry, settings menu, bedroom
- ☑ Clock scene, Mom's intro (Pokégear, Running Shoes), New Bark Town (`autorun`)
- ☑ Elm's intro, choose a starter, Elm's errand, the aide's Potion (real story path, no debug: `story_opening`)
- ☑ New Bark Town → Route 29, first wild battle with the starter (`story_opening`)
- ☐ Cherrygrove, Mr. Pokémon, the rival battle, Violet City, played through normally
- ☑ Falkner, Bugsy and Whitney battles (debug-started, real AI and party data)
- ☑ Every other reworked boss battle, Morty to Red (debug-started, real AI and party data:
  `bosses_m3`, `bosses_m4`, `bosses_e4`, `bosses_m5`)
- ☐ Badges 4–8 (Morty … Clair), reached in the story
- ☐ Team Rocket radio tower, Kimono Girls, Lugia/Ho-Oh events
- ☐ Elite Four and Lance, reached in the story
- ☐ Kanto access (S.S. Aqua), Kanto badges 1–8, reached in the story
- ☐ Mt. Silver and Red, reached in the story
- ☑ TMs: teaching a TM past TM100, the full TM case through a save, the 5F shop tiers
  (`tm_case`, `tm_shop`, `tm_reusable`)
- ☑ HMs without teaching: Cut, Fly and Surf with a Pokémon that can't learn them (`hm_field_moves`)
- ☑ The L menu (every entry, the time changer, the IV/EV editor) and a start menu that fits the
  screen (`l_menu`, `l_menu_time`, `stat_editor`, `stat_editor_mgm`)
- ☑ Save / reset / Continue (mGBA, VBA-M)
- ☐ Save survives a full-story playthrough across major map transitions
- ☐ Credits / Hall of Fame

## Delta (iPhone) checklist

The emulator code Delta uses has passed the play tests above; the app itself has not been
tried on a phone yet.
1. Get `CrystalImperium.gba` (see the README) and import it into Delta (Files → Delta).
2. The title screen appears and START responds.
3. New Game reaches the bedroom; the settings menu shows MIN. GRINDING ON, EASY CATCH ON and
   WILD VARIETY 30%.
4. The START menu fits on the screen (EXIT is visible). L opens the L menu (Delta's L button);
   its DEXNAV on Route 29 shows the route's Pokémon (not question marks), and SELECT opens the
   list of every Pokémon. The bag's Key Items hold the Rare Candy Box, Infinite Repel, Box
   Link, Training Kit and PokéVial.
5. Save in-game (START → SAVE), close Delta completely, reopen, choose CONTINUE: the game resumes.
6. Fight one wild battle and one trainer battle.
7. Check the in-game clock behaves. HnS can use the real-time clock or the ROM's fake clock
   (settings → Clock Type); try the fake clock if the RTC misbehaves on Delta.
