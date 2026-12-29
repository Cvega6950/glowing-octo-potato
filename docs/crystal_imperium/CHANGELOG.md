# Crystal Imperium changelog

## 0.26.0-experimental (2026-12-29)

### Randomizer: only strong Pokémon lines (DECISIONS.md D77)
- "Randomizer still gives shitty Pokémon options": the randomizer's wild, static, gift and starter Pokémon now come
  only from lines whose best Pokémon has 500 or more base stats. That uses this game's stats; Megas don't count.
  - In: every starter, the pseudo-legendary lines, Eevee, Riolu, Ralts, Growlithe, Gastly, Machop and the like.
  - Out: Caterpie, Pidgey, Rattata, Sentret, Hoothoot, Bidoof, Patrat, Wurmple and the like.
- With BALANCING on, evolution stages still match: early routes give first stages (a Larvitar, not a Tyranitar).
  A slot that already had a strong line keeps its Pokémon.
- **Old saves draw from every generation too:** a save from before 0.26.0 gets GEN SCOPE set to GEN 1-9 once
  (new games have had it since 0.25.1). It can be set back at a PC.
- Trainers' randomized Pokémon are unchanged. The WILD and STARTER options' descriptions say "all from strong
  evolution lines".
- Tests: `test/randomizer_strong.c` (5 tests; all 12 `Randomizer` tests pass), the old-save test checks GEN
  SCOPE, `dexnav_randomizer` as before. All 89 play tests pass on mGBA and on VBA-M (CI run 52582423439), with
  0.25.1's battle counts on both.

## 0.25.1-experimental (2026-12-16)

### Wild randomizer: the same Pokémon all game, every generation (DECISIONS.md D76)
- "I don't want the wild people to change every time, the surprise part I don't like it all, just wanted better
  Pokémon randomized": 0.25.0's daily change and surprise battles are gone. With MAP SEEDED on (the default),
  each area keeps its randomized Pokémon for the whole game again, and every wild battle is one DexNav lists.
- **New games randomize from every generation:** GEN SCOPE starts at GEN 1-9 (Heart & Soul's default was GEN
  1-3), with no filter on strength. For a save from before, set GEN SCOPE to GEN 1-9 at a PC's challenge viewer.
- 0.25.0's moves are unchanged.
- Tests: `test/randomizer_wild.c` rewritten (all 7 `Randomizer` tests pass), `dexnav_randomizer` back to
  0.24.0's (12 battles, all listed). All 89 play tests pass on mGBA, with 0.25.0's battle counts.
- `bosses_m3`: Jasmine faces a six built for her (Fire in Drought's sun), as Chuck and Pryce do. With 0.25.0's
  moves the general six won 0 of 16 against her on VBA-M (CI) and 1 of 16 on mGBA; the new six won 13 of 16 on
  mGBA. Her team is unchanged.
- CI (run 49919991737) passes on both emulators: all 89 play tests on VBA-M too, Jasmine 16 of 16 there; the
  other sampled battles stayed in range (TESTING.md has the counts).

## 0.25.0-experimental (2026-12-16)

### Emerald Imperium's moves (DECISIONS.md D74)
- "copy everything from emerald imperium": every move now has Emerald Imperium's type, power, accuracy, PP,
  category and flags, from its official dex: 163 moves changed.
  - Types: **Covet is Fairy**, Cut and Snap Trap Steel, Flash Electric, Jaw Lock Fighting.
  - 40 moves hit harder: **Mud-Slap 40** (was 20), **Rock Smash 60** (40), Mega Drain 60, Cut 75, Leech Life 80,
    Shadow Punch 80, Poison Fang 75, Needle Arm 95, Shadow Claw 80, Attack Order 120, Inferno and Supercell Slam
    120, Blast Burn, Hydro Cannon and Frenzy Plant 160... 15 hit softer: Self-Destruct 100 and Explosion 150
    (Heart & Soul had 200 and 250), Poison Sting 15 (30 in Heart & Soul), Roar of Time 80, Chloroblast 120,
    Zippy Zap 50, Sparkly Swirl 95...
  - 90 moves are now 100% accurate: Hyper Beam, Rock Slide, Play Rough, Draco Meteor, Leaf Storm, Overheat,
    Icicle Crash, Fury Swipes, Slam, the starters' strongest moves...; Stone Edge and Power Whip 90%.
  - Less PP for 21 moves: Substitute, Fake Out, Charm and the Protect family 5, Giga Drain 10...
- New effects that go with them (Radical Red's, which Imperium follows):
  - **Flash** is a 60-power special Electric attack that may lower Attack (50%).
  - **Roar of Time** (80 power) forces the target out like Dragon Tail and needs no recharge.
  - **Jaw Lock** traps only the target; **Ice Hammer** no longer lowers your Speed.
  - **Zippy Zap**: 50 power, 5 PP, +1 priority, still a sure critical hit (as you asked in 0.19.0), no evasion
    boost.
  - **Chloroblast** costs a third of the damage dealt instead of half your HP.
  - **Bitter Malice** and **Barb Barrage** double against any status condition; Bitter Malice may frostbite.
  - **Rock Slide** flinches 20% of the time; **Springtide Storm** can't miss in rain.
  - **Raging Bull** has its user's main type: Granbull's is Fairy.
  - **Frostbite replaces freeze**, as in Imperium: Ice Beam, Blizzard and the rest may frostbite (1/16 of the HP
    each turn, Sp. Atk halved) instead of freezing. Ice Heal and the Aspear Berry cure it, and their texts now
    say so; its FRB icon shows in battle, in the party and on the summary screen.
- The TM shops follow the new power: Leech Life needs 2 badges, Poison Fang 1, Shadow Claw 2 and Supercell Slam
  6, so the shops sell 69 TMs from the start (71 before) and 113 with the first badge (115); the care packages
  give them at those points (69 in the starting one).
- Not taken from Radical Red, as Imperium's dex doesn't have them: no recharge after a KO for the starters'
  160-power moves, Razor Shell's critical hits, Frost Breath's freeze, ability changes.
- Fairy moves are Fairy only with the challenge menu's FAIRY TYPES on (the default); off, Heart & Soul makes them
  Normal (Covet too).

### Wild Pokémon: the day's set and surprises (D75)
- "I want to be a bit more surprised with what I find": with the randomizer on for wild Pokémon and MAP SEEDED
  on (the default):
  - **Each area's randomized Pokémon change every day.** They stay the same all day, so DexNav's list still
    matches what you meet, and change at midnight. Before, an area kept the same Pokémon for the whole game.
  - **One wild battle in ten is a surprise:** a Pokémon drawn afresh (within BALANCING, LEGENDARIES and GEN
    SCOPE) that isn't on DexNav's list. In the grass, on the water and fishing.
- For even more: GEN SCOPE is GEN 1-3 by default (Heart & Soul's); set it to GEN 1-9 at a PC's challenge viewer
  for every generation, or turn MAP SEEDED off there for a new Pokémon in every battle.
- Tests: `test/randomizer_wild.c` (new), `dexnav_randomizer` (30 battles: 3 surprises, the rest on DexNav's list).

### Results
- On mGBA 85 of the 89 play tests passed as they were. The four TM shop tests (`tm_clerk`, `tm_clerks`, `tm_shop`,
  `tm_shop_owned`) count 69 and 113 TMs now and pass.
- The sampled boss battles stayed in their ranges with the new moves (0.24.0's in brackets): Morty 1 in 24 (2),
  Jasmine 1 in 16 (2), Chuck 4 in 8 (2), Pryce 5 in 16 (4), Clair 2 in 16 (1); Koga 1 in 8 (1), Will 5 in 8 (4),
  Bruno 6 in 12 (5), Karen 1 in 18 (1), Lance 3 in 24 (5); Blue 8 in 16 (8), Red 8 in 24 (8), Bugsy's game plan
  14 in 40 (16), Whitney 0 in 24 (0).

## 0.24.0-experimental (2026-12-12)

### Harder: trained trainers, prediction for everyone, no badge boosts on NORMAL (DECISIONS.md D73)
- "Harder harder harder, the game is too easy". On NORMAL and HARD:
  - **Every trainer's Pokémon keeps its EVs under Minimal Grinding** (on by default). Before, Minimal Grinding
    set every Pokémon's EVs to 0 but Red's, so the bosses' competitive spreads did nothing; yours stay at 0.
  - **Every trainer's Pokémon is trained:** what its team doesn't give of a full 510-EV spread goes to the stat
    its attacks use and to Speed (to HP on a Trick Room team; HP and Speed for one with no attacks), and one
    whose team gives it no nature gets one that raises that stat (Adamant or Modest; Lonely or Mild for a mixed
    set; Brave or Quiet on Trick Room; Bold or Relaxed with no attacks). Route trainers, the early Gym Leaders
    and rival battles and the postgame visitors, whose teams had no EVs, are now trained too: a route trainer's
    level-15 Rattata has 40 Speed and 38 Attack instead of 31 and 26.
  - **Every trainer predicts your moves and switches** (the AI that only Red and the rival had): it reads the
    move you are likely to pick and the Pokémon you are likely to switch to, and plays against them.
  - **Gym Badges no longer boost your stats on NORMAL**, as on HARD since 0.18.0 (Emerald Imperium has no badge
    boosts).
- EASY keeps the old rules: untrained trainers (only Red keeps his EVs), the party-data AI and the badge boosts.
- Red keeps his own designed EVs, four Full Restores, the Psychic Terrain and Tailwind.
- Tests: `trained_trainers` (new play test: Youngster Joey's Rattata is trained and predicts on NORMAL, not on
  EASY), `test/trained_trainers.c` (new unit tests: physical, special, mixed, Trick Room and support spreads and
  natures; party-data EVs and natures kept), `test/battle/badge_boost_imperium.c` (boosts on EASY only).
- Measured on mGBA with the same sixes and game plans as 0.23.0 (its counts in brackets): the Elite Four's sixes
  beat Koga 1 time in 8 (5), Will 4 in 8 (6), Bruno 5 in 12 (10), Karen 1 in 18 (15) and Lance 5 in 24 (22); the
  prepared six beat Morty 2 times in 24 (16), Jasmine 2 in 16 (4) and Clair 1 in 16 (5), and Pryce's six beat
  him 4 times in 16 (5). Red, whose EVs were already kept, 8 in 24 (7).
- On VBA-M (CI): Koga 3 in 8 (4), Will 8 in 8 (5), Bruno 7 in 12 (8), Karen 4 in 18 (17), Lance 3 in 24 (18);
  Morty 6 in 24 (13), Jasmine 4 in 16 (7), Clair 1 in 16 (10), Pryce 4 in 16 (8); Red 6 in 24 (3). Blue's new
  six won 9 of 16 and Bugsy's game plan 16 of 40. All 89 play tests pass on both emulators.
- Three play tests were changed for the harder trainers, as they failed: in `bosses_m5` the six built for Blue has
  legendaries, as the Elite Four's sixes have (without them it won none of 16; with them 8 of 16 on mGBA);
  `bosses_m4` gives Archer's Mega Houndoom six battles to come out (the predicting AI switches it in and out);
  in `bugsy` the six plays a game plan, Flaaffy holding a Lum Berry from the first care package against
  Butterfree's Sleep Powder (16 of 40 on mGBA; played naively it won none of 40, 11 in 0.23.0).
- Play-test harness: `hold_item` gives Berries. It never had (the Berries pocket's menu has GIVE below USE, and it
  chose USE), so Chuck's six in `bosses_m3` didn't hold the Lum Berry its plan counts on; it does now.

## 0.23.0-experimental (2026-12-07)

### Legendary guardians (DECISIONS.md D72)
- "more boss fights in the game with more legendaries as well": seven new optional bosses wait at the game's
  legendary spots, each with legendaries for its point in the game and a Mega Evolution, their Pokémon at your
  level cap:
  - Flannery in the Burned Tower from the 3rd badge (Heatran, Chi-Yu, Mega Camerupt);
  - Juan on the Whirl Islands from the 4th (Walking Wake, Keldeo, Mega Swampert);
  - Winona in the Tin Tower from the 8th (Rayquaza, Tornadus, Galarian Zapdos and Moltres, Mega Altaria);
  - after the Johto League, Roxanne on Mt. Moon after Brock's badge (Mega Diancie, Terrakion, Nihilego, Iron
    Thorns, Regirock), Wattson at the Power Plant after Lt. Surge's (Tapu Koko, Raging Bolt, Iron Hands,
    Zeraora, Xurkitree, Mega Ampharos) and Lorelei in the Seafoam Islands after Blaine's (Kyurem, Suicune, Iron
    Bundle, Tapu Fini, Regice, Mega Lapras);
  - Giovanni in Cerulean Cave once the Kanto League is won (Groudon, Zygarde, Landorus, Great Tusk, Ting-Lu,
    Mega Garchomp).
- Two legendaries each by the 4th badge, four at the 8th and five after a League. One reward each: ten Gems of
  their type and an evolution stone, Rare Candies, an Ability Capsule or Patch, PP Maxes, a Gold Bottle Cap or
  (Steven) a Master Ball.

### The Mt. Silver gauntlet (D72)
- Hoenn's Elite Four and Steven wait on the way up Mt. Silver once the Kanto League is won, five legendaries
  each at level 100: Sidney outside (Mega Absol, Darkrai, Yveltal, Hoopa, Urshifu, Iron Jugulis), Phoebe in the
  waterfall cave (Mega Banette, Giratina, Lunala, Marshadow, Flutter Mane, Blacephalon), Drake on 2F (Mega
  Salamence, Arceus, Dialga, Palkia, Latios, Naganadel), Glacia in the snow (Mega Glalie, Articuno, Arceus,
  Regice, Glastrier, Chien-Pao) and Steven on 3F before the summit (Mega Metagross, Solgaleo, Jirachi, Kartana,
  Magearna, Registeel). Optional like the other visitors: Red still needs only the Kanto League.
- BOSSES (L menu) lists all twelve with the other challengers (37 now), in play order, with what opens each.
- Tests: `legendary_guardians` (new play test: each of the twelve talked to; the guardians say not yet without
  their badge and battle with it; every battle is against the right trainer with six Pokémon), `boss_tracker`
  (play test and unit tests with the new rows).

## 0.22.0-experimental (2026-12-07)

### The Elite Four and Lance with legendaries (DECISIONS.md D68)
- "crystal imperium is still too easy, elite 4 teams should have way more legendaries": in the first battle
  Will, Koga, Bruno and Karen have three legendaries each and Lance four, box legendaries among them (Mewtwo,
  Lunala, Eternatus, Koraidon, Dialga, Zygarde...), each keeping their type and a Mega Evolution. Their rematches
  after the Johto League and after the Kanto League are all six legendaries (Rayquaza, Palkia, Yveltal,
  Solgaleo, Lugia, Necrozma, the Origin forms of Dialga, Palkia and Giratina...).
- The trainer standard's rule P4 changed with it: box legendaries count like the other legendary kinds; bosses
  may have two from the 7th badge, three from the 8th and four after the Johto League.

### A much harder rival (D69)
- "the rival is so damn easy": three Pokémon already in Cherrygrove (Gastly, Sneasel and his starter), Red's AI
  and more potions from Azalea on, and legendaries from the Goldenrod Underground: two there, three on Victory
  Road, four on Mt. Moon and at the Indigo Plateau (Darkrai, Spectrier, Chien-Pao, Yveltal, Hoopa, Roaring Moon).

### Red, maxed out (D70)
- "Red was super easy": his classic six stay, now with a permanent Psychic Terrain (no priority move works on his
  grounded Pokémon, Zippy Zap included; his Espeon's Psychic is 30% stronger) and a permanent Tailwind on his side
  (his six move at double Speed), with sets built for them. The red play test's counter six, which beat 0.21.1's
  Red 12 times in 24, never won against him; a six prepared for the terrain with a Mega Mewtwo Y wins 7 times in
  24.

### The randomizer's LEGENDARIES works (D71)
- "when I add legendaries into the wild Pokemon randomizer they don't show up": with BALANCING on (the default),
  LEGENDARIES ON did nothing; a legendary only ever replaced a legendary. Now legendaries join the randomizer's
  groups by evolution stage, so they appear on routes, in DexNav and everywhere else the randomizer changes.

## 0.21.1-experimental (2026-11-22)

### One friendship Berry is enough (DECISIONS.md D67)
- "pomeg berry isn't giving max friendship to help evolve": one Pomeg, Kelpsy, Qualot, Hondew, Grepa or
  Tamato Berry (Goldenrod Dept. Store 2F, ¥20) now raises a Pokémon's friendship to the maximum, so a
  Pokémon that evolves by friendship evolves at its next level-up (a Rare Candy works), at the time of day its
  evolution needs (Espeon by day, Umbreon at night; L > TIME sets it). Before, one raised it
  by 10, 5 or 2 as in the official games, and a Pokémon needed about 33 of them. Each still lowers its EV by
  10 (HP, Attack, Defense, Sp. Atk, Sp. Def, Speed): pick one whose stat the Pokémon doesn't use.
- Tests: `friendship_berries` (new play test: one Pomeg Berry and a Rare Candy turn Golbat into Crobat, one
  Tamato Berry and a Rare Candy Chansey into Blissey, and another Pomeg Berry on Crobat won't have any
  effect); `test/friendship_berries.c` (6 unit tests).

## 0.21.0-experimental (2026-11-16)

### The side battles by region (DECISIONS.md D64)
- "Organize the added gym battles better, the ones I need to battle for johto region keep them in
  johto and then the kanto extra leaders organized better as well": Sinnoh's eight all wait in Johto
  now. Volkner moved from the Indigo Plateau to Blackthorn City, beside Clair's Gym, and still battles
  you with all eight badges; the other seven stay where they were.
- Paldea's eight each wait in a Kanto Gym's town and battle you once you have that Gym's badge: Katy
  in Pewter City (Brock's), Kofu in Cerulean City by Misty's Gym, Iono beside Lt. Surge's Gym in
  Vermilion City, Brassius by Erika's Gym in Celadon City, Tulip in Saffron City (Sabrina's), Ryme by
  Janine's Gym in Fuchsia City, Grusha on Cinnabar Island (Blaine's) and Larry in Viridian City
  (Blue's). Before that they tell you whom to beat first. Their teams are as before (Kanto has one
  level cap).
- The nine postgame challengers (Cynthia, Iris, Geeta, N, Cyrus, Wallace, Maxie, Archie, Wally) keep
  their spots but only appear once you've won the Kanto League, so nobody tells you to come back later
  on your journey. Red still needs only the Kanto League; every side battle stays optional.
- Saves: battles you've won stay won and a reward you couldn't carry is still given, at the new spot.
  Continuing a save made on a map that changed, the new visitor is there and a hidden one goes once it
  leaves the screen (Continue now takes the map's own object list for what changed since the save; a
  blank object no longer stands in the map's corner). One that was on screen when you saved stays until
  you leave the map, and does nothing.
- Tests: `side_battle_spots` (new) walks up to Volkner and seven of Paldea's eight without and with
  their badge, and onto the five spots the visitors left; `side_battles` checks Iono's new spot and
  gate and that Cynthia is hidden until the Kanto League; the old-save test checks that Continue hides
  the postgame visitors on a save before the Kanto League. `side_battles.py --check` now fails on a side
  battle left behind on a map, and `boss_teams.py --check` on a team made for another stage than its
  gate's.

### BOSSES: who to beat on the way to Red (DECISIONS.md D65)
- "add a tracker that helps track who I need to beat like a trainer list leading to the boss bottle
  red": the L menu has a new entry, BOSSES (after STATS). It lists every Gym Leader, both Pokémon
  Leagues, all 25 side-battle challengers and Red on three pages, JOHTO, KANTO and TO RED (L and R to
  change), in the order you meet them, each Gym followed by the challenger who opens after it.
- The next boss on your way to Red is in red, and the list opens on it. Beaten ones get a tick; a "!"
  means a challenger you've beaten still has a reward for you (talk to them again). Challengers whose
  battle isn't open yet are gray. The box under the list says where each one is and what opens it
  ("OPTIONAL - OPENS AFTER BROCK'S BADGE", "OPTIONAL - OPENS AFTER THE KANTO LEAGUE"...).
- It reads what your save already has: it works on old saves at once and saves nothing new. The L menu
  is now full (nine entries).
- Tests: `boss_tracker` (new), `l_menu` (nine entries), the old-save test (BOSSES opens on an old
  save); 10 unit tests (`test/boss_tracker.c`).

### Nothing works from the Trainer Hill's Lv. 50 (DECISIONS.md D66)
- Fixed: inside the Trainer Hill, where every Pokémon counts as Lv. 50, a Rare Candy worked from Lv. 50
  and could lower a Pokémon (KNOWN_ISSUES #97), and a Pokémon that fainted there and was deposited
  there came back from the PC with the wrong HP (#98). There the PC no longer moves Pokémon between
  your party and boxes (DEPOSIT, WITHDRAW and MOVE POKéMON say "POKéMON are treated as Lv. 50 here, so
  they can't be moved."; MOVE ITEMS still works), level-up items have no effect (the message waits for
  A or B), and a Nuzlocke's fainted Pokémon stay in your party there instead of going to the PC.
- Tests: `test/trainer_hill.c` (3, new) and `test/old_save_objects.c` (1, new); `raise_to_cap` checks
  the PC's refusals and a Rare Candy's there, `l_menu` WITHDRAW's with one Pokémon in the party.

### CI
- CI's first job runs the data checks after the build. Since 2026-10-30 `validate.py` has preprocessed
  `global.h`, which includes a header the build generates (`include/constants/map_groups.h`), so on
  GitHub that job stopped at its first check and didn't build or run the mGBA play tests. The VBA-M job
  wasn't affected.

## 0.20.0-experimental (2026-11-16)

### Pikachu keeps its stats and Zippy Zap's critical hit; the Light Ball is ×1.5 (DECISIONS.md D62)
- "The elite 4 was too easy, pikachu basically one shotted everybody", then "I want to keep pikachus
  stats high it's so usable just not one shot" and "I want zippy zap to have critical hit": Pikachu
  keeps D51's 60/90/60/120/90/70, and Zippy Zap keeps its 80 power, +2 priority and sure critical hit.
  What changes is the Light Ball, which doubled both of Pikachu's attacking stats: an item made for
  Pikachu's official 55 and 50 made D51's 90 and 90 hit like a base-199 attacker.
- The Light Ball now raises Pikachu's Attack and Sp. Atk by half. With it, a Pikachu has 303 Attack
  in battle (202 on the summary; Adamant, level 85), more than Emerald Imperium's Light Ball Pikachu
  (272), with better bulk and Speed, and its Zippy Zap still hits about two and a half times as hard
  as Emerald Imperium's, which has 50 power and does ×1.5 on a critical hit (×2 here).
- Against the first Elite Four and Lance (30 Pokémon at 85), a Light Ball Pikachu one-shots 14 on
  every roll on NORMAL (22 before) and 11 on HARD (19), with Minimal Grinding on, the default (15 on
  both with it off; 22 before). Alone, with Zippy Zap, Thunderbolt, Surf and Grass Knot and no
  switching, it still beats Koga every time, but no longer Karen (4 times in 8 before), Will (3) or
  Bruno (1), and against the rematch teams it beats Bruno twice in 8 (8 before) and Lance and Will
  never (2 and 1).
- Red's Pikachu and Pokéfan Derek's last rematch Pikachu hold Light Balls too, so they hit a quarter
  less: the test six now beats Red 12 times in 24 on mGBA and 16 on VBA-M (10 and 8 before). He keeps
  the strongest setup by design (level 100, EVs, the Prediction AI and the most Full Restores).
- Koga's team for the first challenge still has no answer to a fast Electric attacker (KNOWN_ISSUES
  #95); no team changes in this release.
- Tests: the engine's Light Ball tests expect ×1.5; `test/battle/pikachu_imperium.c` (new) keeps
  Zippy Zap's sure critical hit, 80 power and +2 priority, and checks in battle that it goes first, is
  a critical hit whatever the roll and raises evasion.

### RAISE TO LV. CAP in the PC, like Emerald Imperium's level-cap nurse (DECISIONS.md D63)
- "Also add something that lets you set box mon to level cap like imperium": every PC's storage menu
  (a Pokémon Center's, the L menu's PC and the Pokémon Box Link) has a new choice, RAISE TO LV. CAP,
  between MOVE ITEMS and SEE YA!. It asks "Raise N POKéMON to Lv. L? Any with a MARK will be left as
  it is." (NO first), then raises every Pokémon in your party and the 14 boxes that is below the
  level, isn't an Egg and has no mark (in a Nuzlocke, no fainted one either), and says how many,
  with a reminder: "Evolve: RARE CANDY. Moves: LEARN MOVES." (the party menu's move relearner).
- It can't be used where every Pokémon counts as Lv. 50 (inside the Trainer Hill): there a Pokémon's
  level and HP read as Lv. 50's, so it says so and asks nothing.
- The level is your level cap; with LEVEL CAP OFF, NORMAL's cap for your progress, the level the
  trainers battle at (D56).
- Only the experience changes, to the level's least; party Pokémon get their new stats, and their HP
  goes up by the max HP they gained. Nothing evolves and no move is learned, as in Emerald Imperium:
  a Rare Candy evolves one at the cap, and the relearner teaches the moves it skipped.
- To keep a Pokémon as it is, give it a mark (MARK, on a Pokémon in the PC).
- Fixed: a Pokémon that fainted and then gained a level (a Rare Candy can be used on a fainted
  Pokémon) came back alive from the PC, which doesn't heal (KNOWN_ISSUES #94).
- Saves: nothing new is saved.
- Known, older than this release, inside the Trainer Hill, where every Pokémon counts as Lv. 50: a
  Rare Candy works from Lv. 50, so one used on a Pokémon above Lv. 50 sets it to Lv. 51 (KNOWN_ISSUES
  #97); and a Pokémon that faints there and is deposited there (L menu PC, Box Link) comes back from
  the PC with the wrong HP (#98). Don't use Rare Candies or deposit a fainted Pokémon there.
- Tests: a new play test (`raise_to_cap`) opens the PC from the L menu and checks the new choice,
  that it can't be used where every Pokémon counts as Lv. 50, the count and level it asks about, NO,
  YES, the experience and species of the party's, BOX 1's and BOX 14's Pokémon after, the marked
  ones, the Egg and the two above the cap left alone, the fainted one still fainted with the HP the
  PC keeps at its new max HP, nothing left to raise after and SEE YA! as the last choice; 9 unit
  tests (`test/raise_to_cap.c`), one of them that a Pokémon counted as Lv. 50 isn't lowered.
  `tools/emurun` reads a stored Pokémon's experience (`expectpartyexp`) and all 11 bits of a held
  item (`expectpartyitem` read 10).

## 0.19.0-experimental (2026-11-14)

### Any generation's starters, as in Emerald Imperium (DECISIONS.md D61)
- "Can you add the option to choose your start gen 1-9 like emerald imperium": PROF. ELM can now
  fill his three Poké Balls with the first partners of any generation. At the end of his intro he
  asks "Which generation's POKéMON would you like to see?": GEN 1 KANTO to GEN 9 PALDEA, the cursor
  on Johto's (A keeps them, B too). He names the three he put in the balls; talk to him again to
  change them, as often as you like, until you take one. Bulbasaur, Charmander, Squirtle; Chikorita,
  Cyndaquil, Totodile; Treecko, Torchic, Mudkip; Turtwig, Chimchar, Piplup; Snivy, Tepig,
  Oshawott; Chespin, Fennekin, Froakie; Rowlet, Litten, Popplio; Grookey, Scorbunny, Sobble;
  Sprigatito, Fuecoco, Quaxly (grass, fire and water, the balls' order), all at Lv 5.
- As in Emerald Imperium, the rival's team follows the ball, not the generation: he takes the Johto
  starter that beats your ball's type (Cyndaquil against grass, Totodile against fire, Chikorita
  against water). With the MONO code the ball decides too, whatever it holds.
- With the MONO code the balls hold its type's three and ELM offers no list; nor while the One-Type
  Challenge or the starter randomizer picks his Pokémon. SHINYS works in every generation.
- The credits' last slide and Mom's starter doll (¥10,000 saved) follow the starter you chose: a
  doll of it where one exists (the Johto and Hoenn starters, the big Venusaur, Charizard and
  Blastoise dolls for Kanto's), else the Johto starter's from the same ball as before. The credits also
  show MONO's starter now (but not the starter randomizer's: they show the ball's own Pokémon).
- Saves: the generation is in a var no earlier version used, and 0 means Johto's, so older saves
  keep their starters.
- Tests: a new play test (`starter_generations`) chooses every generation and checks its three
  balls, the cursor, B, choosing again, a starter taken, SAVE and CONTINUE, the rival at Cherrygrove
  and MONO, the One-Type Challenge and the randomizer; three unit tests check the table
  (`test/lab_starters.c`). `story_opening` marks Route 29's Ace Trainer as beaten before its walk
  west, so its first wild battle no longer depends on an encounter coming before his tiles.

## 0.18.0-experimental (2026-11-09)

### The trainer AI on Emerald Imperium's level (DECISIONS.md D60)
- "The trainer AI is still better in Emerald Imperium": EI's AI changes and settings were studied
  against ours (every AI commit EI made after its last engine update, its trainer data, its AI
  settings) and the differences re-implemented in our own code (no EI code is copied).
- Every trainer on NORMAL and HARD now has EI's boss AI, and four flags that made ours play worse
  are gone: random switch-ins (instead of the best resist or the bulkiest Pokémon), the HP-aware
  penalty that held back even safe boosts at 70% HP or less, the PP-stall rule that, half the time,
  dropped a move for the rest of the battle once you switched an immune Pokémon into it, and the Ace
  rule (the last Pokémon now comes in whenever it is the best choice, as on all but 3 of EI's
  bosses). EASY keeps each trainer's own AI (Heart & Soul's for ordinary trainers), apart from the
  two fixes for every AI below.
- EI's behaviours, written for this engine:
  - Shell Smash is finally used (it never was: Pryce's Cloysters, Red's Blastoise, Brock, Misty,
    Gardenia, N...), whenever it is safe.
  - Boosts only when the trainer survives your best damage roll (twice if it is slower), never below
    40% HP; defensive boosts only against attacks of that kind.
  - Pivots out of lost trades in single battles (U-turn, Volt Switch, Flip Turn, Chilly Reception,
    Parting Shot) when a good switch-in waits.
  - The clearly stronger of two attacks that need as many hits; no free charge turns; Roar and
    Whirlwind into the Stealth Rock or Spikes on your side; no weather under Cloud Nine; the free
    switch always taken while you are out of reach (Fly, Dig, Dive, Phantom Force) or charging; the
    last-chance priority move more often; your Illusion seen through; Bolt Beak, Fishious Rend,
    Payback and Analytic judged by the turn order it expects (while it chose, it read Bolt Beak and
    Fishious Rend at half power, Payback always doubled and Analytic by last turn's order).
- Two fixes for every AI, EASY's and smart wild Pokémon's too: Quiver Dance, Tail Glow, Geomancy,
  Clangorous Soul, Take Heart and Fillet Away count as boosts Encore would lock in, as every other
  boost already did; and the AI's HP percentage no longer falls to 0 for the rest of a turn once it
  has checked whether you could still KO it after a heal (both upstream defects).
- HARD drops Heart & Soul's badge stat boosts (+10% to your Pokémon's stats), as EI has none.
- Measured over the 210 designed battles of the play tests with an AI playing your side (630
  battles a build, 627 and 629 with a result): it beat the trainers 72% of the time, against 78%
  with 0.17.0's AI; trainer by trainer the new AI did better for 49 of the 195 trainers and worse
  for 23. Without the Ace rule the trainers won their battles by more.
- In the play tests the autopilot's teams won 37.6% (mGBA) and 42.5% (VBA-M) of the 15 sampled
  battles from Bugsy to Red, against 44.6% on both with 0.17.0's AI (BALANCE.md).
- New measurement tool: a test build where an AI plays your side lets the trainer AI be measured
  over the 210 designed battles of the play tests (`tools/emurun/ai_measure.py`, TESTING.md).

## 0.17.0-experimental (2026-11-05)

### Every designed team to the trainer standard (DECISIONS.md D59)
- Trainers on Radical Red's and Emerald Imperium's level (the rival in the Burned Tower had a level-39
  Quilava and Weepinbell). Both games' trainers were studied for how they are built (not for their
  teams, which aren't copied), and that became the trainer standard (`TRAINER_STANDARD.md`): every
  Pokémon as evolved as its level allows wherever its battle can be fought (but the named Eviolite
  species holding an Eviolite and a Light Ball Pikachu), real sets (an item, a nature and an ability
  that fit, four useful moves), boss teams with a setup move, priority and a pivot or hazards from the
  3rd badge, full EV spreads from the 3rd badge through the Johto League (they count with Minimal
  Grinding off, as yours do), Megas from the 3rd badge on (the Burned Tower rival's and Morty's
  first), and a legendary for each Elite Four member.
- 193 of the 234 designed battles were redesigned to it, each team checked by script and read by a
  critic; the other 41 already met every rule a script checks and keep their teams:
  - The rival. His Burned Tower team is Pupitar with Stealth Rock, Crobat, Weavile, a Focus Sash Gengar,
    Mega Absol and his fully evolved starter; every later battle has a Mega (Tyranitar from the 4th).
  - Team Rocket: Proton's poison and Nasty Plot Houndoom; Petrel's Zoroark disguised as his Mega
    Sableye; Ariana's three built for the tag battle beside Grunt 23; Archer's Kingambit and Mega
    Houndoom.
  - The Gym Leaders. Falkner's Tailwind, Whitney's Clefable and Miltank (a real wall now), Morty's
    Mega Gengar, Chuck's, Jasmine's and Pryce's 5th, 6th and 7th Gym versions each a team of its own
    (Pryce's later ones with Iron Bundle and Baxcalibur), and some of the rematches.
  - The Elite Four and Lance: Will's Trick Room with Cresselia and Mega Slowbro, Koga's Munkidori, Bruno's
    Terrakion and Mega Machamp, Karen's Darkrai and Mega Houndoom, Lance's Raging Bolt and Latios.
  - Kanto's Gym Leaders, Blue and the Kanto mini-bosses; Red keeps his six, and his Mega Charizard Y now
    brings its sun (Drought). The postgame rematches' priority moves hit (Gale Wings Talonflame,
    Fake Out Munkidori, Mach Punch Pawmot, Shadow Sneak Mimikyu), and the Kimono Girls' lone
    Pokémon have sets that win alone.
  - The side battles (fewer repeated Megas: Roark's Mega Aerodactyl, Volkner's Mega Luxray, Iris's
    Mega Lapras, Gardenia's Mega Roserade), the route mini-bosses, the Ace Trainers (Megas from the
    8th badge, on 20 of the 31 teams after the Johto League) and the Cooltrainers (Megas from the
    7th badge), whose rematch teams are each made for their own part of the game (Gaven's last after
    the Kanto League).
  - Every designed team passes the standard's checks: 0 errors and 0 warnings from `validate.py`
    (591 warnings on 0.16.0's teams).
- The trainer AI is unchanged: in 126 test battles (on 0.16.0's teams) the smart AI every trainer has
  (D20) was beaten as often as, or less often than, with two more of the engine's AI flags added
  (the 2HKO check, move prediction).

### Teams fought later evolve
- A boss's, Ace Trainer's or Cooltrainer's team fought after the part of the game it was made for
  evolves at your cap, as any trainer's does, Eviolite holders too: Ace Kaito's Cutiefly is a
  Ribombee from two badges on (before, an Eviolite kept any of them as made: 0.16.0's Petrel had a
  Pupitar at 66 in the Rocket Hideout, past Tyranitar's 55). Only a Pokémon that is bulkier
  with its Eviolite than evolved (the trainer standard's named Eviolite species: Golbat, Sneasel,
  Scyther, Chansey, Porygon2, Dusclops, Rhydon...) or a Light Ball Pikachu stays as it is, and one
  that evolves into one of them stops there (Route 30's Mikey's Eviolite Pichu becomes a Pikachu,
  holding its raised item). A
  team can give an evolved Pokémon another item instead of its Eviolite.
- Heart & Soul's own trainers keep 0.15.2's rule: an Eviolite, an Everstone or a Pokémon's own item
  keeps it as it is (Lass Carrie's Happiny).

### Cooltrainer rematches
- Gaven, Beth and Reena offer their later rematch teams again: since 0.15.2 their third teams
  waited for the sixteenth badge. A rematch team made for a part of the game is offered from it
  on (Gaven's second after the Johto League and his third after the Kanto League, Beth's and
  Reena's third after the Johto League). Heart & Soul's other
  rematch trainers are unchanged.

### Fixes
- Mega Snorlax's and Mega Orbeetle's icons had the wrong colours (Snorlax's garden and tree blue,
  Orbeetle's dome salmon and teal); they use the palettes their icons were drawn for.

### Tools
- The designed teams can give a Pokémon IVs (0 Speed for a Trick Room team, Hidden Power's type),
  EVs and an item for when it has evolved in a battle fought later (`team_kit.py`).
- `validate.py` checks every designed team against the trainer standard with the build's own species,
  move and item data (`species_db.py`, `trainer_rules.py`): evolution at every point of the game a
  battle can be fought, team sizes, items, natures, IVs and EVs, abilities, moves, team roles,
  Trick Room, Megas, legendaries, map weather, tag battles, rematch tiers and repeated sets.
  Since the redesigned teams meet every rule it checks, any finding fails the check
  (`trainer_rules.PENDING`, which made 0.15.2's findings warnings during the redesign, is empty).
- Play tests: `designed_species` (written by `trainer_tests.py` from the teams: all 234 designed
  battles as made at their stages), `fought_later`, `rematch_gate`, `tag_battle` (Ariana's real
  multi battle with Lance); the test runner checks a Pokémon's held item (`expectpartyitem`).
- The test runner takes script lines up to 4,094 characters and game plans of up to 64 rules: a
  longer line was cut at 512 bytes and its tail run as a command of its own, and a plan kept only
  its first 16 rules (Karen's, Lance's, Blue's, Chuck's and Pryce's last Pokémon got no planned
  move). `emu.py` refuses a longer line or plan.
- Tests that named a boss's Pokémon read the team data instead (Falkner's lead), and the turn
  timing test (`battle_turn_flow`) gives Whitney's lead one plain move, whatever her team leads
  with (her Aipom's Fake Out moved first).
- The boss tests follow the new teams: Koga, Morty and Jasmine are fought with game plans, Karen gets
  18 tries, Blue's six holds care-package items, Mega Evolves Ampharos and brings a Rotom-Wash, a
  Staraptor and a Garchomp, and Whitney's battles are reported, not judged (the autopilot won 1 of
  72 against her new team, on mGBA and VBA-M).

## 0.16.0-experimental (2026-10-31)

### Emerald Imperium's Megas (DECISIONS.md D58)
- 24 new Mega Evolutions from Emerald Imperium, with its stats, types and abilities: Butterfree,
  Machamp, Kingler, Lapras, Snorlax, Slaking, Torterra, Infernape, Empoleon (two: Mega Empoleon O
  and Mega Empoleon D, one stone each), Luxray, Roserade, Dusknoir, Garbodor, Orbeetle, Drednaw,
  Coalossal, Flapple, Appletun, Sandaconda, Toxtricity (Amped or Low Key, each back to its own form
  after the battle), Centiskorch, Grimmsnarl and Copperajah. As with the other Megas: hold the
  stone, have the Mega Ring, and press R in the move menu.
- Eight have their own sprites, drawn for Emerald Imperium by camioftargon, Rachel T,
  IridescentMirage, Pokets and iriv24's brother and released for anyone to use with credit; the
  others look like their Gigantamax forms, as in Imperium.
- Their 23 Mega Stones: the Goldenrod Dept. Store 5F Mega Specialist sells them beside the classic
  ones, ¥10,000 each: ten from 3 badges (Butterfrite, Luxrite, Roseradite, Garbodorite, Orbeetlite,
  Coalossite, Applite for Appletun and Flapple, Sandacondite, Toxtricitite, Centiskite), ten more
  from 6 (Machampite, Kinglerite, Laprasite, Snorlaxite, Torterrite, Infernapite, Empoleonite O and
  D, Dusknoirite, Drednawite) and the last three from 8 (Slakite, Grimmite, Copperajite). As in
  Imperium, Fantina, Maylene, Crasher Wake and Byron give Dusknoirite, Machampite, Drednawite and
  Laprasite, and Copperajite after their side battles, before the shop has them. The MEGA code
  gives all 70 stones.
- Six of them have an ability Imperium made itself and get the closest official one: Mega
  Torterra Thick Fat (Ice Eater), Mega Empoleon O Adaptability (Emperor's Presence), Mega Coalossal
  and Mega Centiskorch Magic Guard (Mountaineer), Mega Machamp Iron Fist (ORAORAORAORA!), Mega
  Dusknoir Shadow Tag as its hidden ability (THE GRIPPER), Mega Garbodor Regenerator (Parasitic
  Waste). Iron Fist and Liquid Voice work as in the official games, without Imperium's boosts.
- Saves from earlier versions keep working: no saved Pokémon or item changes its number (an Egg
  in an older Hall of Fame record still shows as an Egg), and Pokémon keep their held items.
- Fixed: a Low Key Toxtricity in the party turned into an Amped one after every battle, even if it
  wasn't sent out.
- The cries of Legends: Z-A's Megas, which aren't in the game, are left out of the ROM, which
  makes room for these.

### Tools
- `validate.py` checks the Mega Stones: every Mega Evolution's stone is a Mega Stone in the Mega
  Specialist's last list, which the MEGA code gives, and his lists only grow and sell nothing else.
- `tools/emurun`: `expect_species_data` and `expect_buy_list(present=...)`; new play tests
  `imperium_megas` and `toxtricity_low_key`; `mega_specialist` checks each of the four lists; the
  old-save test checks two held items, `battle()` can start a double battle.

## 0.15.2-experimental (2026-10-31)

### The Infinite Repel keeps every wild Pokémon away (DECISIONS.md D57)
- While it's on, no wild Pokémon jumps out at you on land or water, whatever your lead's level
  (before, only Pokémon weaker than your lead stayed away, so stronger ones still appeared, as
  if it had stopped working). Fishing, Rock Smash, Headbutt, Sweet Scent and DexNav still work,
  and the Bug-Catching Contest and the Safari Zone keep their Pokémon (it can't be switched there).

### Every trainer at your level cap (DECISIONS.md D56)
- Every trainer you battle has its whole team at your level cap, on every difficulty, as the
  bosses always did: route trainers, Rocket Grunts, Ace Trainers, everyone. Before, ordinary
  trainers were one to three levels below your strongest Pokémon, and EASY and HARD scaled them.
  Your own level doesn't change theirs: the cap does.
- The Ace Trainers and Heart & Soul's Cooltrainers keep their teams as designed at their part of
  the game (an Eviolite Pokémon stays unevolved); fought later, at a higher cap, they evolve.
- Prize money follows the level trainers battle at, so they pay more.
- Your partner in a tag battle (Lance in the Rocket Hideout) is at your cap too.
- No trainer's Pokémon evolves past an Eviolite, an Everstone or its own item (a Light Ball
  Pikachu stays a Pikachu).
- The challenge menu's DIFFICULTY and LEVEL CAP descriptions say what they do now.

### Ace Trainers at spots of their own (DECISIONS.md D55)
- One new Ace Trainer per map at most (a route, a cave floor, a forest), and none where Heart &
  Soul already has its own Ace Trainers: 13 routes had two, and Route 27 had six Ace Trainers in
  all.
- 21 moved off the crowded routes to caves, forests and other places at the same point of the
  story (Union Cave, Ilex Forest, the Ice Path, Victory Road, Mt. Moon, Rock Tunnel, the Seafoam
  Islands, the Fighting Dojo...), with their lines rewritten for the new place.
- Every one stands just off the path at a landmark, with trees, rock or water at its back,
  facing the way you come: none in the middle of the road, in tall grass or at the edge of the
  screen where the next map starts. Their teams are the same, and one you've beaten stays beaten.

### 999 PP Max (DECISIONS.md D54)
- The starting care package brings 999 PP Max, a full stack, instead of 10. The later packages,
  which brought 323 more over the game, bring none now.
- A save from an earlier version gets the rest up to 999, once, on its next step outside.

## 0.15.1-experimental (2026-10-30)

### The TMs come in the care packages (DECISIONS.md D48)
- No more buying TMs: the starting care package brings the 71 TMs the shops sell from the start,
  and each Johto badge's package the ones the shops add with it (44 with the first, 40 with the
  second, 18 with the third: Ice Beam, Thunderbolt, Flamethrower...), all 198 by the eighth. A TM
  you have already isn't given twice.
- A save from an earlier version gets the TMs of the packages it already received, all at once, on
  its next step outside.
- The TM clerks stay, for anything missing (and, with INFINITE TMS off, more copies).

### Emerald Imperium's base stats (D50)
- 294 Pokémon have Imperium's base stats, from its official dex, most of them buffs to Pokémon
  that are weak in the official games: Farfetch'd (75 HP, 70 Defense), Sunflora (135 Sp. Atk),
  Parasect, Ledian (90 Attack), Raichu, Fearow (115 Speed), Tauros, Octillery, Ariados, Granbull,
  Qwilfish, Corsola and many more. Trainers' Pokémon change with them.

### Pikachu, strong without evolving (D51)
- Pikachu has 60 HP, 90 Attack, 60 Defense, 120 Speed, 90 Sp. Atk and 70 Sp. Def (490 in all,
  320 before), so you can use it all game without a Thunder Stone; with a Light Ball it hits
  harder than Raichu. Its cosplay and cap forms too.
- Pikachu shows its newest sprites (the Gen 4/5-style ones), front and back; the other Pokémon keep
  theirs.

### DexNav marks the Pokémon you've caught (D52)
- A small Poké Ball at the corner of each caught Pokémon's icon in DexNav, and after its name in
  the list of every Pokémon (SELECT).

### A code for shiny Pokémon (D49)
- **SHINYA** (or SHA, or ALLSHINY) at the NES in your room: every wild Pokémon, gift Pokémon and
  Egg is shiny until you enter it again.

### Fixes
- After the PokéVial healed a fainted lead, the Pokémon following you was still the one that had
  been next in line; now the healed lead follows again at once (D53).

### Tools
- `tools/crystal_imperium/care_packages.py` takes the TM tiers from `tm_list.py`; `tools/emurun`'s
  `no_care_packages()` marks the TMs as received too.
- `tools/crystal_imperium/imperium_species.py` writes the base stats
  (`species_info/imperium_stats.h`); `tools/emurun`: `expect_base_stat`, new play tests
  `imperium_stats`, `cheat_shiny_all`, `pikachu`, `dexnav_caught` and `pokevial_follower`;
  `expect_species_field`, `expect_follower_species`; the runner's `expectrectne` and `expectfind`.

## 0.15.0-experimental (2026-10-30)

### Emerald Imperium's evolutions (DECISIONS.md D44, D45)
Pokémon evolve the way they do in Emerald Imperium, from its official dex: 219 species change.
`docs/crystal_imperium/EVOLUTIONS.md` lists how every Pokémon evolves, generated from the game's data.
- **Trade evolutions take a Linking Cord too** (trading still works): Kadabra, Machoke,
  Graveler, Haunter, Rhydon, Electabuzz, Magmar, Porygon, Dusclops, Boldore, Gurdurr,
  Karrablast, Shelmet, Phantump and Pumpkaboo. They no longer evolve by level (Kadabra did at
  42). Others take Imperium's item: a Metal Coat for Onix and Scyther, a King's Rock for
  Slowpoke, Poliwhirl and Scyther's Kleavor, a Prism Scale for Seadra and Feebas, a Water or Sun
  Stone for Clamperl (Huntail, Gorebyss), a Dusk Stone for Porygon2, a Shiny Stone for Spritzee
  and Swirlix.
- **Regional forms, anywhere**, by time of day or an item: a Shiny Stone makes Alolan Raichu, a
  Sun Stone Alolan Exeggutor, an Ice Stone Galarian Mr. Mime and Hisuian Avalugg, a Leaf Stone
  Hisuian Lilligant, a Metal Coat Hisuian Sliggoo. At night Cubone becomes Alolan Marowak (28),
  Koffing Galarian Weezing (35), Quilava, Dewott and Rufflet their Hisuian forms (36); by day
  Dartrix becomes Hisuian Decidueye. Galarian Slowpoke becomes Galarian Slowbro at 37 and
  Galarian Slowking with a King's Rock. "Day" is any time but night (6:00 to 18:59).
- **Friendship, places and special methods** became levels or items: Munchlax and Riolu at 30,
  Alolan Meowth at 28, Crabrawler at 30; Magnezone and Vikavolt by Thunder Stone (or on Route
  10 and in the Power Plant), Probopass by Metal Coat, Leafeon and Glaceon by their stones only;
  Gliscor, Weavile and Porygon-Z with a Dusk Stone, Chansey from Happiny with a Shiny Stone.
  Kingambit and Archaludon at 50 (Archaludon also with a Metal Alloy), Sneasler at 47, Gholdengo
  at 45, Wyrdeer and Hydrapple at 44, Overqwil at 36, Runerigus at 35, Pawmot at 32, Sirfetch'd
  and Dipplin at 30, Brambleghast at 27, Rabsca at 16. Urshifu: a Dusk Stone (Single Strike) or a
  Water Stone (Rapid Strike); Armarouge and Ceruledge: a Sun or a Moon Stone; Polteageist: a Moon
  Stone. Basculegion from any Basculin at 44, its form by gender. Meltan becomes Melmetal with a
  Metal Coat. Ursaring becomes Ursaluna at 48 by day and Bloodmoon Ursaluna at 48 at night.
- **Moves:** Primeape evolves when it levels up knowing Shadow Punch, which it learns at 35;
  Tangela, Aipom, Yanma, Bonsly, Steenee and Mime Jr. evolve by their move too (no level).
  Lickilicky also at 35, Mamoswine at 45, Grapploct at 36. Sylveon: friendship with a Fairy-type
  move. Dunsparce: Two-Segment Dudunsparce by Hyper Drill, Three-Segment at 45.
- **Levels:** the starters at 16 and 36, most early two-stage Pokémon at 16 (Pidgey, Rattata,
  Hoothoot, Ledyba, Spinarak, Hoppip, Zigzagoon...), many earlier than before (Ponyta and Mienfoo
  28, Pawniard 36, Deino 44 and Zweilous 59, Noibat 36), a few later (Grimer 40, Ivysaur,
  Croconaw, Grotle and the Gen 7 and 8 starters 36, Cosmoem 64). Nincada becomes Ninjask at 20
  and no longer gives a Shedinja (as in Imperium; the DexNav finds Shedinja). Mantyke evolves at
  30, with no Remoraid needed.
- **Kept from Heart & Soul**, for the forms nothing else reaches: the Alcremie flavours (stones
  and spins holding a Sweet; Imperium's Shiny Stone gives Vanilla Cream).
- **Wild Variety:** Shedinja joins the Pokémon an area can have (it no longer comes from Nincada),
  Melmetal leaves the postgame legends (it comes from Meltan). Most areas have other Wild Variety
  Pokémon than in 0.14; each still keeps its own all day.

### Emerald Imperium's movesets (D45)
- Abilities, level-up moves, Egg Moves and TM and tutor moves come from Imperium's official dex
  (they came from the Radical Red dex, which it agrees with nearly everywhere): Empoleon learns
  Iron Head at 42, the Hoenn starters their first attack at 6, Heavy Slam, Gravity and Water Pulse
  are TM moves for many more Pokémon, Abomasnow has Slush Rush, Medicham Huge Power, Garbodor
  Stench, Emboar Blaze and Reckless. Radical Red's tutor moves Imperium doesn't have (Uproar, Hone
  Claws, Toxic Spikes, Frost Breath, Cosmic Power) and its moves Soul Robbery, Sonic Slash and
  Forbidden Spell leave the learnsets; Draco Barrage and Dark Hole stay as postgame TMs.
- Pikachu learns Zippy Zap at 55 and Raichu at 62, in Imperium as here.

### Evolution items and friendship Berries in Goldenrod
- The Goldenrod Dept. Store 2F clerk sells Emerald Imperium's fifteen evolution items for ¥500
  each, after the balls: the Fire, Thunder, Leaf, Water, Sun, Moon, Ice, Dusk, Dawn and Shiny
  Stones, the Prism Scale, the Linking Cord, the King's Rock, the Metal Coat and the Up-Grade.
  They cost ¥500 in every shop. After them come the six Berries that raise friendship (Pomeg,
  Kelpsy, Qualot, Hondew, Grepa, Tamato; ¥20).
- The Mahogany shop sells no evolution items any more (Rage Candy Bars, Never-Melt Ice and the
  Razor Fang and Claw). Items no evolution uses leave the care packages (the Dragon Scale,
  Protector, Electirizer, Magmarizer, Dubious Disc, Reaper Cloth, Oval Stone, Sachet, Whipped
  Dream, the apples, pots, teacups and armours, the Galarica items, Black Augurite, Peat Block,
  the Gimmighoul Coins, the Scrolls); the Metal Alloy stays. Side battles that gave one give the
  trainer's Pokémon's new item: Fantina and Volkner a Linking Cord, Roark a King's Rock, Katy a
  Leaf Stone and a Sun Stone. Two people who said the trade evolutions happen by level name the
  Linking Cord now.

### Harder trainers, as Emerald Imperium's (D46)
- **Ordinary trainers fight at your level:** their Pokémon are one to three levels below your
  strongest (Imperium's "Highest Lv -1 to -3"), never under their old level on the cap curve,
  never above the cap. A route's trainers stay a fight when you come back stronger.
- **Trainers' Pokémon are evolved** as far as their level allows: the Dragonair of Dragon's Den
  and the Blackthorn Gym are Dragonite now. A boss's team stays as designed at its own level; a
  boss you fight later, raised to a later cap, is evolved too, except its Eviolite Pokémon.
- **31 IVs:** Heart & Soul's ordinary trainers had 0 in every IV; Imperium's have 31, and so do
  these now.

### Competitive rematch and postgame bosses, and Ace Trainers (D47)
- **41 bosses get Emerald Imperium-style teams** in place of Heart & Soul's: the Johto Gym
  Leaders' rematches in the Fighting Dojo, the Elite Four's and Lance's rematches after the Johto
  League, every postgame rematch after the Kanto League (the sixteen Gym Leaders, Blue, the Elite
  Four and Lance), the rival's last two battles (Mt. Moon and the Indigo Plateau) and Elder Li.
  Each Pokémon has a job, an item, a nature, an ability and four moves; each team has a plan
  (hazards, weather, terrain, screens, Tailwind, pivots, setup) and one Mega Evolution. The
  postgame teams use up to three legendaries, Ultra Beasts or Paradox Pokémon each, none
  restricted, and no EVs, so Red is still the hardest battle. No more Dragonair and Shelgon in
  Clair's rematch.
- **59 Ace Trainers on the routes**, as in Emerald Imperium: 26 in Johto and 33 in Kanto, one on
  every route you walk (two on the long ones), standing where they see you on the main path.
  Three Pokémon on the first routes, up to six with competitive EVs in Kanto, each team built
  around a plan (sand, rain, sun, snow, Trick Room, hazards, screens, Tailwind, terrain). They
  fight at your level, like every trainer. The first, Kaito, waits at the end of Route 29, just
  before Cherrygrove City.
- **No Ace Trainer copies a boss.** A critic played through all 59 teams and the 26 Cooltrainer
  teams as a competitive player and 25 changed: Astrid had Grusha's sets, Hayate Janine's and
  Koga's, Vera Bruno's and Chuck's, Sable Karen's, Evangeline the Kimono Girls' Eeveelutions;
  the Blackthorn Gym's Fran had Lance's team and Cooltrainer Nick Red's; the Articuno and Zapdos
  that stood at their own catch spots are gone; Johto has fewer rain teams; wrong battle tips
  (screens with a Light Clay last eight turns, not five) are right now.
- **Heart & Soul's own Cooltrainers** have competitive teams too, keeping their themes (Gwen's
  Eeveelutions, the Blackthorn Gym's Dragons, Irene's and Jenn's Water types).

### Fixes
- Milcery never evolved after a short clockwise spin (the engine read it as no spin at all), so
  a Sweet gave no Vanilla or Matcha Cream that way. A spin that evolves nothing now starts the
  next one from zero, and a very long one no longer counts from zero again after 34 seconds.
- Five boss Pokémon had abilities their species no longer has (Medicham's Pure Power, now Huge
  Power; a Scrappy Bloodmoon Ursaluna, now Mind's Eye; a Poison Touch Overqwil, now Intimidate).
- A trainer's Return hit with power 1 (Cooltrainer Kelly's Lopunny): trainers' Pokémon have no
  friendship unless their team gives them some. Every trainer Pokémon that knows Return, Pika
  Papow or Veevee Volley now has full friendship, and the validator checks it. A Pokémon whose
  trainer gives it no moves and that learned Return by level (a Rocket Grunt's Raticate learns it
  at 28) gets full friendship in battle too.
- The trainer checker could pass an ability a Pokémon doesn't have in this game (Defiant
  Empoleon, Lightning Rod Zapdos: older games' abilities), or check the wrong form (Meowstic-F for
  a Meowstic, which is Meowstic-M here), or read an ability from a species macro shared by
  several forms for the wrong Pokémon; any of these would stop a battle with an error screen. It
  now reads the species data as the game is built.

### Tools
- `tools/crystal_imperium/ei_dex.py` reads the official Emerald Imperium dex's data (a saved copy
  of its page script, `--ei-dex`); `imperium_species.py` and `imperium_evolutions.py` write from
  it, and `imperium_evolutions.py` also writes `EVOLUTIONS.md`.
- `tools/crystal_imperium/ace_trainers.py` places Ace Trainers on the routes (`ace_trainer_data.py`).
- `tools/emurun`: `party_cursor`, `expect_bag_lacks`, `expect_battler(..., bits=8)` for a
  battler's one-byte fields, `expect_party_species` (the runner's `expectpartyspecies` decrypts a
  party member's species); new play tests `imperium_evolutions`, `trainer_levels`,
  `boss_rematches`, `ace_trainers_johto`, `ace_trainers_kanto`, `cooltrainers`, `ace_sight`.

## 0.14.3-experimental (2026-10-28)

### No pause after buying a TM (DECISIONS.md D43)
- 0.14.2 checked every TM on sale against the whole TM case again after each purchase, and drew
  the list twice: with eight badges and few TMs, "Here you go! Thank you very much." stayed on
  screen about 20 frames (a third of a second) longer, and BUY took 16 frames longer to show the
  list. Now the bought TM alone leaves the list, and opening it checks the TM case once: both are
  as quick as before 0.14.2.

### Tools
- `tools/emurun`: `snap_buy_list_edge` and `buy_one_on_time` (the list must be back on screen
  within some frames of a purchase), `expect_buy_arrows`; `tm_shop_owned` also buys the last TM
  while the list is longer than the window, and checks the scroll arrows.

## 0.14.2-experimental (2026-10-27)

### TM shops list only the TMs you don't have (DECISIONS.md D43)
- Every TM shop (the TM clerk in each Poké Mart, the Goldenrod Dept. Store 5F, Celadon's TM
  counter) leaves out the TMs you already have, in the TM case or in the PC, instead of marking
  them OWNED. A TM you buy leaves the list right away, with the cursor on the next one. Once you
  have every TM on sale, the list is just CANCEL: "You have every TM on sale here!"
- That's with INFINITE TMS on (the default). With it off, teaching uses a TM up, so the TMs you
  have stay on the list and you can buy more.

### Tools
- `tools/emurun`: `buy_one`, `expect_buy_list` and `expect_buy_cursor` for a shop's buy list,
  `take_from_tm_case`; new play test `tm_shop_owned`.

## 0.14.1-experimental (2026-10-27)

### The DexNav list is the same all day (DECISIONS.md D42)
Leaving a route and coming back could show other Pokémon in the DexNav: the route's own Pokémon
changed with the time of day, and its Wild Variety Pokémon every day. Now:
- **Each area keeps one list at every hour:** its morning, day and night Pokémon together, and
  the wild Pokémon match it (Route 29's Pidgey, Sentret and Hoppip turn up at night too, and its
  Hoothoot by day). The Pokédex's area map shows them whichever time of day it shows.
- **Each area's Wild Variety Pokémon stay the same** (they changed every day). They fill the
  DexNav row's free icons, so a route with many Pokémon of its own has fewer of them.
- **Hidden Pokémon:** a map's three hidden Pokémon are the same at every hour (its day and night
  tables had three each); every family that had a hidden spot still has one.
- Sinjoh Ruins keeps its daytime Pokémon at night: its night ones would not fit in the DexNav
  row (they are all found elsewhere).

### Tools
- `gen_hidden_encounters.py`: one hidden set per map; Water and Ice families the water-only maps
  have no room for go to the caves and the grass.
- `tools/emurun`: `wild_variety_sample(..., not_in=...)` tallies battles against more lists.

## 0.14.0-experimental (2026-10-27)

### Side battles (DECISIONS.md D41)
Optional battles with Gym Leaders from newer regions, Emerald Imperium-style, and the postgame's
visitors before Red. Talk to one, answer YES, win, and they give you a reward once. Each battles
once, at your level cap with six Pokémon; lose, and they wait for another try.
- **Johto: Sinnoh's eight Gym Leaders**, one for each badge count:
  - Candice: Violet City's Trainer School, from the start.
  - Gardenia: Ilex Forest, by the Route 34 gate, from 2 badges. Her stronger team comes out from 4.
  - Fantina: Ecruteak City, 3 badges.
  - Maylene: Cianwood City, 4 badges.
  - Crasher Wake: Lake of Rage, 5 badges.
  - Byron: Olivine City by the lighthouse, 6 badges.
  - Roark: Route 44 by the Ice Path, 7 badges.
  - Volkner: Indigo Plateau, 8 badges.
- **Kanto: Paldea's eight Gym Leaders**, after the Johto League:
  - Katy in Pewter City, Larry in Viridian City, Brassius on Route 25, Kofu on Vermilion City's
    pier, Iono by Lavender Town's Radio Tower, Ryme in Celadon City, Tulip in Saffron City and
    Grusha on Cinnabar Island.
- **The postgame, after the Kanto League**, at level 100 like Red:
  - Cynthia at the Ruins of Alph, Iris in Blackthorn City, Geeta on Route 28 on the way to
    Mt. Silver, N in the National Park, Cyrus in Mahogany Town, Wallace in Cherrygrove City,
    Maxie in Fuchsia City, Archie in Cerulean City and Wally in Pallet Town.
  - Red is still the hardest battle, and still needs only the Kanto League.
- **Battle music:** Johto's Gym Leader theme for Sinnoh's eight, Kanto's for Paldea's eight, and
  the Champion theme for the postgame (Maxie and Archie: Emerald's Team Magma and Team Aqua leader
  theme).
- **Rewards:**
  - Ten Gems of the trainer's type, which nothing else gives.
  - TMs before the TM shops sell them.
  - Mega Stones before the Goldenrod Mega shop stocks them (Gengarite, Lucarionite, Gyaradosite,
    Metagrossite, Tyranitarite).
  - Evolution items, and the Rotom Catalog (Volkner).
  - The Exp. Charm (Larry) and the Catching Charm (Iono).
  - From the postgame: a Master Ball, Ability Patches, an Ability Capsule, the Oval Charm and
    PP Maxes.
  - A reward goes whole to the Bag, or to the PC when a pocket is full. If neither has room,
    nothing is given until you come back with room.
- **Their own sprites**, in battle and on the map, from their artists' free releases (CREDITS.md):
  iriv24 (Emerald Imperium's author), PurrfectDoodle, RHcks (commissioned by darklight177), Kasen,
  Galaxeeh and PurpleZaffre. Wallace, Maxie, Archie and Wally use Emerald's sprites.

### Tools
- `tools/crystal_imperium/side_battles.py` and `side_sprites.py` generate the side battles and
  their sprites' entries, with checks: each trainer stands on land, can be walked up to and blocks
  no path, a reward's TMs and Mega Stones aren't on sale yet, the sprites fit the GBA's formats.
- `tools/emurun`: `waituntil8`, and `yes_no()` in `emu.py` to answer a YES/NO box once it is up.
  `probe.py` compiles under `build/emurun/probe/` instead of `src/`, where a build running at the
  same time as the tests picked its file up and failed to link.
- New play test `side_battles`.

## 0.13.0-experimental (2026-10-27)

### Quality of life
- **Faster battles** (DECISIONS.md D38). A trainer battle against one Pokémon takes about a third
  less time, with nothing left out:
  - The battle no longer spends a frame on each step of its scripts, and no longer waits for a
    Pokémon's cry to end before going on.
  - With **FAST BATTLES** (START > OPTION > BATTLE, on by default): the battle's intro, move
    animations and the Pokémon's own animations play at double speed; a hit Pokémon blinks
    twice instead of four times; the HP bar and trainers sliding in move twice as fast; and
    messages like "fainted!", "gained Exp. Points!" or "You got ¥… for winning!" go on by
    themselves after a moment (A or B still goes on at once). A trainer's words still wait for
    you.
  - **"X used Y!" at once** (with FAST BATTLES): the message appears whole instead of letter by
    letter, and animations no longer wait for their last sound to end, at the start or at the end
    (a stat change's "Attack fell!" comes half a second sooner).
  - **A chosen move starts at once** (DECISIONS.md D40). The steps between picking a move and
    the Pokémon moving (the choice confirmed, the turn order, the move's checks, "X used Y!")
    now share frames: the move's animation starts 3 frames (a twentieth of a second) after you
    pick it, against 46 in 0.12.0, and the next Pokémon's move starts 3 frames after the first
    one's HP bar stops. A turn of two moves takes 211 frames from your choice to the next menu
    (0.12.0: 489). The shared frames work with FAST BATTLES off too.
  - With FAST BATTLES, the animations' colour changes (a darkened background, a flash, poison's
    purple pulse) play at the same double speed as the rest of them, Growl-type cries no longer
    hold the battle until they end, "fainted!" and "gained Exp. Points!" go on after about 0.4 s
    (A or B still at once), a Pokémon sent out during the battle (a trainer's ball tray, the ball,
    the health box sliding in) plays at double speed, and the Exp. bar fills as its sound starts.
    Knocking out a trainer's Pokémon and seeing the next one sent out takes a third less time.
  - **The battle's menus no longer freeze the game** (FAST BATTLES or not): the moves take input
    5 frames after FIGHT (10 before), each turn's action menu comes 4 frames sooner, and going
    back from the moves with B pauses 1 frame (5 before). They look exactly as before.
  - **FAST INTRO** (no slide-in at the start of a battle) is on for new games.
  - Saves from earlier versions get FAST INTRO and FAST BATTLES turned on once. Turn either off
    in START > OPTION > BATTLE for the classic pace; TEXT SPEED FASTER prints text almost at once.

### Pokémon
- **Emerald Imperium's and Radical Red's move pools** (DECISIONS.md D39). Level-up moves and Egg
  Moves were already Radical Red's (0.11.0); now TMs and tutor moves are too:
  - Each Pokémon learns the TMs and tutor moves Radical Red teaches it: TYPHLOSION gets Aura
    Sphere and Mystical Fire, but no longer Shadow Ball or Body Slam. TMs and tutor moves Radical
    Red doesn't have work as before. Pokémon keep the moves they already know.
  - Radical Red's other TM and tutor moves are tutor moves here, in the move relearner (party
    menu > LEARN MOVES > TUTOR MOVES): Cosmic Power, Hone Claws, Toxic Spikes, Uproar and
    Celebrate, and after the Hall of Fame Draco Barrage and Dark Hole (Emerald Imperium's
    postgame TMs).
  - **Radical Red's own moves**: Aqua Fang (Gyarados, Feraligatr, Sharpedo...), Dark Hole
    (Darkrai, and a tutor move), Soul Robbery (Mewtwo), Sonic Slash (Ninjask), Draco Barrage
    (Tropius, Hydreigon, Kommo-o, Guzzlord, and a tutor move for most Dragons) and Forbidden
    Spell (Unown, Chimecho), with their effects: Draco Barrage hits Fairy-types, uses the
    stronger of Attack and Sp. Atk and hurts the user; Forbidden Spell calls one of eight moves.
  - Imperium's changes: Jirachi learns Moonblast, Dragapult Shadow Claw, Galarian Moltres Trick
    Room, and Dusclops and Dusknoir Amnesia.
  - Terapagos follows Radical Red's (its Terastal Form's) list too, and female Basculegion has a
    list of its own, as in Radical Red.

### Fixes
- The move relearner's TM MOVES list held 60 moves. With most TMs in the Bag, opening it for
  MEW, or any Pokémon that learns more than 60 of them, could crash the game; it now holds all
  206 TMs and HMs.
- The party menu showed only three entries for a Pokémon that had nine (a lead with LEARN MOVES,
  three field moves, SWITCH, ITEM and FOLLOWER: one more than the menu held), and B then froze
  the game. It now shows all nine (since 0.4.0).
- The summary screen's START (relearn moves) opened the kind of moves last used in the party
  menu's relearner, often an empty list; it now opens one the Pokémon has moves in, and leaves
  the one set before as it was (so Blackthorn's Move Tutor teaches level-up moves even after a
  summary was opened from its PC).

## 0.12.0-experimental (2026-10-26)

### Quality of life
- **Emerald Imperium's care packages** (DECISIONS.md D16). Imperium's are Radical Red's: 10 of
  nearly every held item, Berry, booster and evolution item, and big stacks. About 6,500 items in
  all now, against about 2,500 before.
  - A **starting package** from PROF. ELM as soon as you have a Pokémon, as Imperium's from PROF.
    BIRCH: the Shiny Charm, 153 Quick Balls, 10 of every type-boosting item and every type-resist
    Berry, and 10 Leftovers, Focus Sashes, Eviolites and more.
  - The **badge packages** follow Radical Red's, 10 of each item: 50 Heal Balls after the first
    badge, 153 Ability Capsules and 153 Ability Patches after the second, 50 Dream Balls and the
    Choice items after the third, 153 PP Max after the sixth, 100 Beast Balls for the Champion.
  - **Nine location packages** wait along the story, each with a theme: the weather Rocks in Union
    Cave, Light Clay and the Herbs in Ilex Forest, the Choice items in the National Park, the Orbs,
    Assault Vests and Heavy-Duty Boots in the Burned Tower, and more in the Lighthouse, Mt. Mortar,
    the Lake of Rage, the Ice Path and Victory Road.
  - When the Bag and the PC are both full, a package waits for room instead of losing items.
  - Saves from earlier versions get every package they already received again, with the new
    contents, and the location packages for places they are past.
- **Emerald Imperium's cheat codes at the NES** in your room (DECISIONS.md D37): "Enter a code?",
  then type it, in any case. **MEGA** gives the Mega Ring and every Mega Stone (47), **MAXMONEY**
  (MMY) the most money, **CAUGHTALL** (CAL) every Pokémon caught in the National Pokédex,
  **EZCATCH** (EZC) switches Easy Catch, **SHINYS** (SHS) makes PROF. ELM's Pokémon shiny,
  **MONO** lets you pick a type for PROF. ELM's three Pokémon (Imperium's monotype starters),
  **SHINYR** (SHR) makes the roaming Pokémon shiny, and **DEXALL** (DXA) is always on already.

### Fixes
- The Goldenrod Mega Specialist no longer sells Staraptite: Mega Staraptor isn't in this game, and a
  Staraptor holding the stone could Mega Evolve into a missing species (DECISIONS.md D9).
- The care packages and the MEGA code keep 20 slots of the Bag's items pocket free for the
  story's one-time gifts, such as the Plates, by sending new items to the PC while it has room.

## 0.11.0-experimental (2026-10-25)

### Pokémon
- **Emerald Imperium's abilities and movesets** (DECISIONS.md D35). Imperium takes its Pokémon
  data from Radical Red, so every species both games have now has Radical Red's abilities, level-up
  moves (evolution moves included) and Egg Moves, with Imperium's own changes (Blaziken's line has
  Blaze and Early Bird instead of Speed Boost and learns Thunderous Kick, Latios and Latias learn
  Memento and Healing Wish at 71). That is 1,098 learnsets, 415 Egg Move lists, and new abilities
  for 491 species: Pidgey has Frisk and No Guard, Spearow Technician, Golbat Infiltrator, Sniper
  and Corrosion. The few abilities and moves Radical Red made itself aren't in this engine: that
  ability slot keeps a Heart & Soul ability, and those moves are left out. TM compatibility, base
  stats and types are unchanged.
- Pokémon in a save keep their ability slot, so they take the new ability of that slot.
- 50 trainer Pokémon had an ability their species no longer has; each gets the one now in its
  slot (Falkner's Pidgey: No Guard).

### Quality of life
- **A TM clerk in every Poké Mart** (D36), behind the counter next to the clerk, in all 13 marts and
  at the Indigo Plateau. Their stock grows with every badge: 71 TMs with none, 115 with one, 155,
  173 (Ice Beam, Thunderbolt and Flamethrower with three, as in Imperium), 178, 181, 191, 196, and
  all 198 with eight. ¥100 each. The Goldenrod Dept. Store 5F and Celadon's TM counter sell the same.
  The Violet City clerk now sells from the start and still gives its four TMs with the Zephyr Badge.
- **Bigger badge packages** (D16): everything comes in stacks, enough for a whole team. That
  means 10 of each type-boosting item (10 Charcoal, 10 Mystic Water, 10 Miracle Seed in the first),
  10 Sitrus and Lum Berries, 5 of each type-resist Berry, 3 to 5 of each staple held item
  (Leftovers, Life Orb, Focus Sash, Eviolite, Assault Vest, ...) and 20 Poké Balls. The packages
  hold 2,541 items now, up from 1,650. A save that already has some packages gets the rest of each,
  one per step ("PROF. ELM sent more of the gear from an earlier package!").

### Fixes
- **The summary shows the nature set with the Training Kit.** It showed the nature the Pokémon
  was born with, while its stats (and the summary's red and blue stat names) followed the new one.
- In shops, a TM you have shows OWNED; SOLD OUT ran into long TM names ("TM01 FOCUS PUNCH").

### Tooling
- `tools/crystal_imperium/imperium_species.py` writes the Imperium species data from the Radical
  Red dex's data file (`--rr-data`, not kept in the repository; `--report` lists what was left
  out). `validate.py` reads the new abilities.
- New tests `summary_nature` (fails on 0.10.1) and `tm_clerks`. `care_packages` checks
  quantities and the top-up for older saves; `tm_shop` and `tm_clerk` check the per-badge lists.
  `emurun` gains `expectqty16` (Bag quantities, which the game stores XORed with a key) and
  `expectsame32`.
- With the new learnsets, Pokémon given from the debug menu know other moves, so `bugsy` gives its
  six the moves a player would have kept, with Sturdy for Geodude and Onix (10 of 40 wins on mGBA,
  5 on VBA-M); `falkner`'s Mareep keeps Tackle; `relearner_training_kit` teaches Fury Swipes step by
  step. All 51 play tests and the old-save test pass on mGBA and VBA-M (TESTING.md).
- 0.10.1 was checked with `battle_healthbox_names` and the battle tests; this is the first full
  run since 0.10.0.

## 0.10.1-experimental (2026-10-25)

### Fixes
- **Battle health box names** (DECISIONS.md D26). After a switch, a shorter name kept the end of
  the longer one before it ("LARVITAR -|" after FERALIGATR, reported on Delta). The Black/White
  battle interface fits a name into 7 tiles but cleared only 6 of them first; now it clears all 7.

### Tooling
- New test `battle_healthbox_names` (it fails on the 0.10.0 ROM). `emurun` gains `snaprect` and
  `expectrect`, which compare a rectangle of the screen with the same rectangle earlier.

## 0.10.0-experimental (2026-10-25)

### Fixes
- **The start menu fits on the screen again** (DECISIONS.md D34). With the Pokédex and the
  Pokégear it had nine entries and EXIT ran off the bottom; the screen has room for eight. The
  DexNav moved to the new L menu.

### Quality of life
- **The L menu, after Emerald Imperium's** (D34). Press **L** in the field for:
  - **POKéVIAL**: heal the party.
  - **PC**: a Pokémon Center's whole PC (Pokémon boxes, item storage, challenges).
  - **DEXNAV**: B in it comes back to the L menu. Pressing L during a DexNav search ends it
    and keeps the chain.
  - **TIME**: MORNING, DAY, EVENING or NIGHT moves the clock forward to 8:00 AM, 12:00 PM,
    6:30 PM or 8:00 PM (the next day if that time has passed; the clock never goes back). The
    map reloads where you stand, so the light, the Pokémon seen by day or by night and the
    people who come at certain times follow at once.
  - **STATS**: the Training Kit (nature, ability) and a new **IVs & EVs** editor, Emerald
    Imperium's Stat Editor. A window shows each stat's IV, EV and value, Hidden Power's type and
    the EVs used; the d-pad picks one, A changes it (UP/DOWN by 1, LEFT/RIGHT by 10), START
    sets every IV to 31. EVs stop at 252 a stat and 510 in all. With Minimal Grinding on (the
    default) every Pokémon battles at 31 IVs and 0 EVs, so, as in Imperium, the EVs are locked
    and the IVs only set Hidden Power's type.
  - **REPEL**, **FOLLOWER** and **AUTO RUN** switches, green when on.
  - The clock and the time of day at the top right.

  It opens once you have a Pokémon, but not in link rooms, the Safari Zone, the Bug Catching
  Contest or the Battle Pike and Pyramid, nor with BUTTON MODE L=A (L is the A button then).
- The Training Kit in the bag has the IVs & EVs editor too.

### Tooling
- New tests `l_menu`, `l_menu_time`, `stat_editor` and `stat_editor_mgm`; `dexnav` checks that
  L ends a search and keeps the chain, and every DexNav test opens it from the L menu, as does
  `old_save_test.sh`. `emurun` gains `expectbits8/16/32` (bitfields); `emu.py` gains `l_menu`,
  `set_save2`, `set_save3`, `expect_follower`, `expect_battler_ivs` and `new_game(minimal_grinding=False)`.

## 0.9.0-experimental (2026-10-25)

### Quality of life
- **Quick Rare Candies** (DECISIONS.md D33). After choosing the Pokémon, pick how many to use;
  at first it's all of them up to the level cap (UP/DOWN change it by 1, LEFT/RIGHT by 10, B
  goes back). They are used at once, with one message and a short sound instead of the level-up
  jingle, so the map music keeps playing, and without the two stat pages. Moves of every level
  passed are still learned, then the Pokémon evolves; the party menu stays open.
- **Fast Egg hatching** (D32). An Egg cycle is 8 steps instead of 256: a Togepi Egg hatches in
  about 90 steps, a starter's in about 170. Flame Body and Magma Armor still halve it.

### TMs, the Emerald Imperium way (D22)
- **Every TM costs ¥100**, Imperium's price, in every shop (they were ¥1,500–8,000). The
  Goldenrod Dept. Store's badge tiers still decide when the strong ones go on sale.
- **A TM clerk in the Violet City Mart** (the second clerk at the counter), from the Zephyr
  Badge on: Imperium's first vendor TMs, Electroweb, Icy Wind, Aerial Ace, Low Kick, Pluck,
  Snarl and Smack Down. The first time, the clerk also gives Bullet Seed, Bulldoze, Bug Bite and
  Stomping Tantrum, the TMs Imperium gives away before its second Gym; a save that already has
  the badge gets them too.

### Tooling
- New tests `rare_candy`, `egg_hatch` and `tm_clerk`; `qol_items` follows the Rare Candy
  question. `emu.py` gains `give_egg` and `expect_item_price`.

## 0.8.1-experimental (2026-10-25)

### Fixes
- **DexNav works in Dark Cave after Flash** (DECISIONS.md D31). It said it was too dark to
  search even after Flash, because Flash only widened the lit circle. Flash now lights the
  whole cave, as in Gold, Silver and Crystal. A save made in Dark Cave after Flash continues
  fully lit.
- **The DexNav Pokémon no longer runs away in caves and on water** (D31). It moved to another
  tile, up to twice, as you came close. Now it stays where it appeared, as in grass.

### Tooling
- New tests `dexnav_caves` (Dark Cave before and after Flash, a save made there before 0.8.1,
  Union Cave) and `dexnav_surf` (a DexNav search while surfing). Both fail on the 0.8.0 ROM.
- The play tests' path finding follows the target's elevation, so it doesn't route through
  water; `emu.py` has `set_save1` and `expect_save1` for SaveBlock1 fields.

## 0.8.0-experimental (2026-10-25)

### Gameplay
- **Emerald Imperium-style level caps** (DECISIONS.md D29): the cap is 85 before you beat the
  Elite Four the first time, as in Emerald Imperium, and climbs to it gym by gym:

  | Stage | No badges | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 (Elite Four) | Kanto | After the Kanto League |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | NORMAL caps | 15 | 24 | 33 | 42 | 50 | 58 | 66 | 75 | 85 | 90 | none (100) |
  | HARD caps | 12 | 21 | 30 | 39 | 47 | 55 | 63 | 72 | 85 | 90 | none (100) |
  | 0.7.x NORMAL | 11 | 16 | 21 | 25 | 31 | 36 | 38 | 45 | 56 | 70 | none |

  Every boss is at the cap (D21), so Falkner is 15, Clair 75, the Elite Four and Lance 85, the
  Kanto Gym Leaders and Blue 90, and Red stays at 100.
- **Other trainers follow the new curve.** Heart & Soul's trainers were made a few levels below
  its old caps; at battle time their levels are mapped onto the new caps in proportion (a
  Rocket Grunt's level-20 Koffing is 31 now; on Routes 26 and 27, the way to the Indigo
  Plateau, trainers go from 42–50 to 71–80). EASY and HARD still scale them by 10%, and none is
  above your cap.
- Wild Pokémon keep Heart & Soul's levels, as in Emerald Imperium: catch them and use the Rare
  Candy Box to bring them up to the cap. They are never above the cap.
- **Every Gym Leader has six Pokémon** (D30), and so do the rival from his second battle on, the
  Rocket executives in all their battles and Eusine. Falkner adds Natu, Fletchling and Murkrow
  to Heart & Soul's three; Bugsy has an Imperium-style team (Ariados, Pineco, Ledian,
  Butterfree, Yanma, Scyther); Whitney adds Furret and Girafarig and her team holds items;
  Morty adds Mimikyu; Chuck, Jasmine and Pryce bring all six as the 5th Gym too; Eusine has a
  rain team.
- **Route mini-bosses, as in Emerald Imperium** (D30): 28 trainers on the routes, 16 in Johto
  and 12 in Kanto, now have competitive teams at your level cap: held items, natures, abilities
  and chosen moves, themed by their class (a Hiker's Rock types, a Swimmer's rain team), with
  the smart boss AI. They have 3 Pokémon on the first routes, up to 6 later on and in Kanto.
  BALANCE.md lists them.

### Tooling
- `GetLevelOnCapCurve` (`src/caps.c`) maps a Heart & Soul level onto the current cap curve;
  `boss_teams.py` has the six-Pokémon teams and the route mini-bosses (`ROUTE_BOSSES`), 126
  bosses in all. `validate.py` reads a form's learnset from its base species when the form has
  none of its own.
- New test `route_bosses` (every mini-boss's team size and levels at the cap, and a battle to a
  result). Tests follow the new levels; `bugsy` and `whitney` bring six Pokémon (`bugsy` with
  the first care package's Charcoal and Eviolites, in 40 tries; `whitney` in 24), `whitney`'s
  Pokémon keep moves a player at 33 would keep (the default movesets at 33 drop Quilava's Fire
  moves), and `bosses_m5` checks Blue's Mega with the six built for him and gives each Kanto
  leader up to three battles to bring out the Mega.

## 0.7.1-experimental (2026-10-25)

### Gameplay
- **Bosses are at your level cap, HARD caps included** (DECISIONS.md D21). Every boss Pokémon
  is at the cap from your own LEVEL CAP setting: NORMAL (11, 16, 21, 25, 31, 36, 38, 45, 56,
  then 70) or HARD (8, 15, 20, 23, 29, 33, 37, 42, 54, then 70), on every difficulty. 0.7.0 used
  the NORMAL caps whatever the setting and added HARD's 10%, so with HARD caps Falkner was 12
  against your cap of 8; now he is 8. EASY no longer lowers bosses either (Falkner 11 with
  NORMAL caps); it still lowers other trainers by 10% and takes their items away.
- **Nothing is above your level cap** (D28). DexNav's level bonus (a fifth of the DexNav chain,
  and in 4% of searches 10 more) could give a Pokémon above the cap, such as a level-12 Turtwig
  at a cap of 8. Every Pokémon you meet or are given is now held at the cap:
  - DexNav (the level in the search window too), random encounters, fishing, Rock Smash, mass
    outbreaks, scripted wild battles, legendaries (e.g. Zapdos, 50, is met at 11 with no badges),
    roaming Pokémon, and gifts such as the Cianwood fisher's level-25 Tentacool.
  - Other trainers: their levels (after EASY's or HARD's scaling) are held at your cap. E.g. a
    Rocket Grunt's level-20 Koffing is 11 if you meet him with no badges (8 on HARD caps).
  - Wild battles where catching is off too: Route 41's level-100 Tentacruel and the post-game
    wild bosses (up to 100) are at the cap if you meet them before it reaches their level.
  - Levels are only ever lowered, never raised, and nothing changes with LEVEL CAP OFF.
- The challenge menu's descriptions say so: LEVEL CAP lists each table's caps ("Bosses are at
  the cap."), and EASY and HARD say their ±10% leaves bosses alone.

### Tooling
- `boss_teams.py` writes each boss's stage into `src/data/level_cap_bosses.h`; the battle
  computes the boss's level from the player's cap table (`GetBossLevel`, `src/caps.c`).
- Harness: `new_game(level_cap=...)` picks LEVEL CAP in the Difficulty tab.
- New test `level_cap_wild` (DexNav with a chain of 100, a level-50 outbreak, Zapdos and the
  Tentacool gift at the cap, on NORMAL and HARD caps). `boss_levels` adds HARD caps (Falkner at
  8, Petrel at 29 and 37) and a Grunt held at the cap; `difficulty` checks that EASY and HARD
  leave Falkner at the cap and scale Youngster Albert.

## 0.7.0-experimental (2026-10-25)

### Gameplay
- **Every boss Pokémon is at the level cap** (DECISIONS.md D21), not just the ace: every Gym
  Leader (all versions and rematches), the rival, Team Rocket's executives, Eusine, the Kimono
  Girls, the Elite Four, Lance, Blue and Red. Each battle's level is the NORMAL cap of the
  earliest point it can happen: 11 for Sprout Tower, Falkner and the first rival battle, then
  16, 21, 25, 31, 36, 38, 45 and 56 up to the Johto League, 70 for Kanto (the Kanto leaders,
  Blue, the Fighting Dojo rematches, the Kanto League) and 100 after the Kanto League (Red and
  every rematch then). With the Rare Candy Box you can always match a boss, never out-level it.
  - A boss fought later than its earliest point is raised to your cap when the battle starts:
    the Rocket Hideout with five or six badges (36 or 38), and the Kanto Gym teams in the
    Fighting Dojo or the Elite Four's rematch after the Kanto League (100). EASY and HARD
    still scale the result to 90% and 110%.
  - Petrel and Ariana in the Rocket Hideout are at 31 if you go there with four badges (the
    Lake of Rage needs Surf, the 4th badge's move); 0.6.0 had them at 34–36.
  - Red: all six at 100 in both battles (0.6.0: 96–100). He stays the hardest battle: the
    only Pokémon with EVs under Minimal Grinding, four Full Restores, prediction AI (D27).
- **Care packages are full of battle gear, Emerald Imperium-style** (D16). The 17 packages now
  hold 287 entries: competitive held items with the staples several times over the game
  (Leftovers ×7, Focus Sash ×8, Life Orb ×5, Assault Vest ×5, Heavy-Duty Boots ×5, Choice
  Band and Choice Specs ×3 each, Choice Scarf ×4, Weakness Policy ×3, Booster Energy ×4 and
  dozens more), all 18
  type-boosting items, all 18 type-resist Berries and the pinch Berries, 35 Sitrus and 19 Lum
  Berries, **93 PP Max** and 8 PP Up, X items, Max Elixirs, Elixirs and Max Ethers, besides
  the balls, healing and evolution items they had.
  - A package lists its contents in one message (two lines a page) instead of one message per
    item. An item whose Bag pocket is full goes to your PC, and you're told.
  - **Continuing an older save?** The gear for the packages you already received arrives too,
    one package per step out on a route or in a town ("PROF. ELM sent the battle gear an
    earlier package didn't have!").

### Tooling
- `tools/crystal_imperium/boss_teams.py` gives every boss a stage and sets its levels from
  `src/caps.c`; Heart & Soul's own boss teams get only their levels (`LEVEL_ONLY`). It also writes
  the boss list the battle code uses (`src/data/level_cap_bosses.h`).
- `tools/crystal_imperium/care_packages.py` writes the care package script from a table (item
  names and line widths come from the game's own data); CI checks it with `--check`. New var
  `VAR_CARE_PACKAGE_GEAR` (0x40E5) for the catch-up.
- `validate.py`: every boss at its stage's cap, no boss trainer missing from the list (Lt.
  Surge's teams were not matched by the boss patterns before), and Red's guard now asks for
  the most Full Restores, since the post-League rematches are at 100 like him.
- Harness: `fill_pocket`, `expect_pc_has`, `no_care_packages` (marks the packages and their gear
  as received, for tests that mustn't be interrupted); `prepared_team(level, items=True)` holds Life Orb,
  Leftovers, Choice Specs, Focus Sash, Choice Band and Expert Belt, all from the first three
  care packages.
- New test `boss_levels` (a boss raised to the cap with six badges and after the Kanto League;
  a Grunt unchanged). `care_packages` checks the new gear, the PC fallback and an older save
  catching up. The boss samples' teams hold items from the care packages the player has by then:
  the prepared six in `bosses_m3`, `bosses_m4` and for Koga, the planned sixes for Will, Bruno,
  Karen and Lance (Bruno and Karen now 12 tries), Bugsy's naive four a Charcoal (12 samples) and Whitney's
  Machop an Eviolite (24 samples). Chuck and Pryce are fought by sixes built for them with a game
  plan (the prepared six won once in 16 against Pryce). `bosses_m4` checks Archer's and the
  rival's Megas with a level-100 six, since at the cap the six can lose before the ace comes out;
  `bosses_m5`'s Janine check no longer leads with Earthquake against Levitate Weezing. `red`
  takes 24 tries (it won 5 and 2 of 12). `difficulty` and `red` expectations follow the new
  levels.

## 0.6.0-experimental (2026-10-24)

### Gameplay
- **HARD plays by Emerald Imperium's and Radical Red's rules.** On HARD every battle uses the
  SET style, so the game never asks "Will you switch Pokémon?" after you knock one out, and
  the Bag can't be used in trainer battles ("Items can't be used now."). Wild battles keep the
  Bag. START > OPTION shows BATTLE STYLE as SET, grayed out. HARD still raises trainer levels
  by 10% and uses HARD level caps. EASY and NORMAL are unchanged.
- **A Gen 5 look:**
  - **Battles** use mudskip's Black/White-style interface: BW healthboxes and text box,
    FIGHT / BAG / POKÉMON / RUN buttons, a move box with each move's type, PP and
    effectiveness, the party-ball bars and ability pop-ups.
  - **The summary screen** is RavePossum's Black/White-style one: a scrolling background, the
    Pokémon with a shadow and idle animation, Gen 5 type and status icons and move
    categories. A on the skills page cycles stats, IVs and EVs. START on the moves pages opens
    the move relearner, as before.
  - Move info in battle is on L (the BW box labels it L; Heart & Soul used START). R still
    toggles Mega Evolution, and throws the last-used ball from the action menu.
  - Moves can no longer be reordered with SELECT during a battle (Gen 4 and later behave this
    way, and the BW interface needs it); reorder them on the summary screen.
  - The options menu's BATTLE UI row (Heart & Soul's GEN 3 / GEN 4 healthboxes) is gone; the
    BW interface replaces both.
- **Red is the hardest battle in the game** (DECISIONS.md D27):
  - Levels 96–100 (the rematch after the Sinjoh story: all 100). Pikachu has Light Ball,
    Espeon Life Orb, Snorlax Leftovers, Venusaur Life Orb, Blastoise White Herb and Charizard
    Charizardite Y.
  - Competitive EVs on all six, and his are the only Pokémon that keep their EVs under
    Minimal Grinding.
  - The boss AI with move and switch prediction, and four Full Restores.
  - A sun team: Mega Charizard Y's Drought powers Chlorophyll Venusaur and Solar Beam.
  - He battles only the Kanto Champion: before the Kanto League he waits ("RED seems to be
    waiting for the KANTO CHAMPION."), so the level cap is gone when you fight him.

### Technical
- The heap is 8 KB larger (EWRAM 99.12% used): the BW battle windows take about 8 KB more
  during a battle, and without it boss battles that decompress big graphics mid-battle ran
  out of memory in the play tests. The Wild Variety pool shrank to the 567 Pokémon it holds.

### Tooling
- emurun: `waituntil32` runs until a value matches (e.g. the battle controller reaching the
  action menu), tapping a key meanwhile; `dump` writes memory to a file (the heap dump found
  the out-of-memory cause). Harness: `expect_battle_style`, `expect_window`.
- The battle autopilot can play a **game plan** (`plan=` in `autobattle`): for each of the
  opponent's Pokémon, which of yours attack it with which move, and which to switch in when
  the one out has none. `hold_item` gives a party Pokémon a held item; `sample_battle` takes
  a plan and a frame limit.
- Autopilot fixes: a forced switch compared menu slots (battle order) with party slots (field
  order) and could keep choosing a fainted Pokémon until the battle timed out; it now finds
  Pokémon by personality value and never retries a slot the game refused. A move the game
  refuses (Choice lock, Taunt, Encore) no longer stalls a battle.
- New tests: `hard_mode_rules`, `bw_ui`, `red`; `dexnav_wild_match` checks the variety pool's
  size. The boss samples got more tries, sized by measured win rates (`bosses_m3`: 8, Pryce
  16; Lance 24). Will, Bruno, Karen, Lance (`bosses_e4`) and Blue (`bosses_m5`) are fought by sixes
  playing a game plan. Red moved from `bosses_m5` to `red`. `validate.py` checks that Red's
  parties stay the strongest in the game.

## 0.5.1-experimental (2026-10-24)

### Fixes
- **DexNav's lists now match the wild Pokémon you meet.** Before, Wild Variety turned 30% of
  encounters into a random pick from about 445 Pokémon that DexNav couldn't list (on Route 29
  at night DexNav showed Hoothoot and Rattata while 6 of 12 test battles were other Pokémon),
  and with the randomizer on for wild Pokémon DexNav showed the unrandomized ones (12 of 12
  battles unlisted).
  - Wild Variety now gives each area a set for the day: up to six Pokémon in the grass and
    three Water-types on the water, in the DexNav row's free slots, evolved for the area's
    highest level. Variety encounters (still 30% by default, 5% per Pokémon in the grass) are
    one of the set, and DexNav lists the set after the area's own Pokémon. The sets change at
    midnight and differ between saves.
  - With the randomizer on and MAP SEEDED on, DexNav lists each slot's randomized Pokémon.
  - A mass outbreak's Pokémon is listed in the grass.
  - Fishing's variety Pokémon come from the water set. DexNav's detector finds what an
    encounter would turn up, and the caught-all marks count the variety Pokémon.
  - After becoming Champion, about a quarter of the day's sets end with a Legendary, Mythical,
    Ultra Beast or Paradox Pokémon (Water-types on the water), instead of 3% of variety
    encounters everywhere.
  - DECISIONS.md D24.

### Tooling
- emurun: `snap16` remembers a list of values (a DexNav row) and `tallynotin` checks against
  it (`@LIST`). Harness: `snap_dexnav_rows`, `fish_sample`, `set_save`, `expect_listed`,
  `new_game(random_wild=True)`.
- New tests: `dexnav_wild_match`, `dexnav_water_match`, `dexnav_randomizer`; `wild_variety`
  checks that DexNav lists no variety Pokémon with WILD VARIETY off.

## 0.5.0-experimental (2026-10-24)

### Gameplay
- **Smarter trainers:** on NORMAL and HARD every trainer uses the smart AI (it knows your
  team, picks the best move, switches smartly and plays around HP). EASY keeps the old AI.
- **Imperium-style bosses for the whole story:** Proton, Petrel, Ariana and Archer; every rival
  battle from Azalea to Victory Road; Morty, Chuck, Jasmine, Pryce (all three versions each)
  and Clair; the Kimono Girls; the Elite Four and Lance; the eight Kanto leaders, Blue and Red.
  Aces at the level cap (70 in Kanto; Red's is 90), full held items, natures, abilities and
  competitive moves. Every Gym Leader from the 5th Gym on, Archer, the rival on Victory Road,
  the Elite Four, Lance, Blue and Red Mega Evolve (Heracross, Steelix, Abomasnow, Altaria,
  Houndoom, Tyranitar, Alakazam, Beedrill, Lucario, Absol, Gyarados, Aerodactyl, Blastoise,
  Manectric, Venusaur, Gengar, Metagross, Camerupt, Pidgeot, Charizard Y).
- **Emerald Imperium's TMs:** 198 TMs. TM01–TM172 are Emerald Imperium's list in its order
  (all but its two custom moves, Dark Hole and Draco Barrage), TM173–TM198 the Heart & Soul
  TMs Imperium lacks. 28 TMs have a new number (TM03 Water Pulse is TM160, TM41 Torment TM179,
  TM70 Rock Climb TM192, TM92 Trick Room TM106, ...); the rest keep theirs.
  - The TM case holds all 198 TMs and 8 HMs, and each TM's description is its move's.
  - The Goldenrod Dept. Store 5F sells every TM: 71 from the start (including Heart & Soul's
    own stock, now cheaper), 155 from 3 badges, 178 from 6, all 198 from 8. Shop lists show
    each TM's move next to its number, as the bag does.
- **HMs without teaching:** carrying an HM, with its badge, is enough for any Pokémon in the
  party to use the field move (Cut, Surf, Strength, Rock Smash, Waterfall, Fly and Flash from
  the lead's party menu). Before, the Pokémon had to be able to learn the move.
- The Mega Stone shop's 6-badge tier counts badges (it unlocked with Jasmine's badge).
- Falkner's Rookidee knows Rock Smash instead of Steel Wing, which it can't learn.

### Fixes
- Teaching a move from the party menu's relearner (LEARN MOVES > TM MOVES) used up the TM even
  with REUSABLE TMS on.

### Save compatibility
- The TM case moved from SaveBlock1 to EWRAM, saved as counts in SaveBlock3. Saves from Heart &
  Soul 2.0.6 and earlier Crystal Imperium builds load: their TMs keep their moves (Heart &
  Soul's TM70 Rock Climb becomes TM192), including TMs in the item PC and held TMs.

### Tooling
- `tools/crystal_imperium/boss_teams.py` holds the boss teams; `validate.py` checks their
  moves are learnable and their aces sit at the cap, and resolves abilities given by macros.
- `tools/crystal_imperium/tm_list.py` holds the TM list and writes the TM constants, the item
  data (with descriptions wrapped to the bag box by glyph width), the shop lists and the old
  numbering for save conversion.
- Harness: Pokémon (Complex) from the debug menu, a prepared team for winnability checks,
  battles by trainer constant, `expectseen` for Mega forms; the autopilot skips moves with no
  PP. `set_var`, `fill_tm_case`, `save_and_continue`; bag checks read the TM case in EWRAM.
- New tests: `bosses_m3`, `bosses_m4`, `bosses_e4`, `bosses_m5`, `tm_case`, `tm_shop`,
  `hm_field_moves`.
  `tm_reusable` also teaches through the relearner; `old_save_test.sh` now saves Heart & Soul
  TMs and checks their conversion.
- `data/battle_anim_scripts.s` read the vanilla TM list (`IS_HNS` was undefined there), which
  only mattered once the TM list changed; `constants/tms_hms.h` now defines it for every user.

## 0.4.1-experimental (2026-10-24)

### Gameplay
- **DexNav shows every Pokémon on its main screen**, seen or not: no more question marks. Any
  of the area's Pokémon (land, water and hidden rows) can be registered with R and searched
  for with A right away. The top bar now reads SELECT: ALL, for the list of every Pokémon.
  A hidden Pokémon detected while walking still shows ??? until R is pressed or the player
  gets close.
- **DexNav searches no longer fail with "The Pokémon got away! Try moving more slowly."**
  Walking, running (Auto Run included) and biking all reach the Pokémon; sneaking with A is
  optional. Before, walking normally within 2 tiles or running/biking within 4 tiles scared
  it off, and with Auto Run on there was no way to sneak. A search now lasts 30 seconds
  (was 15).

### Tooling
- `dexnav` registers, searches for and catches a Rattata that has not been seen, walking up
  to it normally. `dexnav_any` turns Auto Run on and runs up to the Charmander it searched
  for. Both failed with "Try moving more slowly" before the fix.

## 0.4.0-experimental (2026-10-24)

### Gameplay
- **Key items from the first step:**
  - Rare Candy Box (unlimited Rare Candies, capped by the level cap; also without a Nuzlocke).
  - Infinite Repel (now an on/off switch that works).
  - Pokémon Box Link (the PC anywhere).
  - **Training Kit:** change a Pokémon's nature or cycle its ability any time.
  - **PokéVial:** full party heal outside battle, never runs out.

  Older saves receive whichever of them they lack on Continue.
- **DexNav** in the start menu from the first step:
  - Area lists with three **hidden Pokémon** per area; hidden Pokémon are also detected while
    walking.
  - Search levels and chains; R searches for the registered Pokémon.
  - **SELECT lists every Gen 1–9 Pokémon** (all 1,074: every evolution stage, regional
    forms, Legendaries), and any of them can be searched for in any area with wild Pokémon,
    at that area's levels. LEFT/RIGHT jump 100 entries.
- **Wild Variety** (Features tab, 30% by default): that share of wild encounters are any
  Gen 1–9 Pokémon, evolved as far as their level allows. Legendary and Mythical Pokémon join
  Wild Variety's random encounters after becoming Champion.
- 258 evolution families that had no source in the game now appear as hidden Pokémon on 249
  maps.
- **Easy Catch** (Features tab, on by default): every Poké Ball catches.
- **Difficulty selection** (Difficulty tab): EASY (trainer levels −10%, no trainer items),
  NORMAL, HARD (trainer levels +10%, HARD level caps).
- **Milestone care packages** from Prof. Elm after each badge and after becoming Champion,
  with supplies and every evolution item the game had nowhere: Linking Cord, Upgrade,
  Prism Scale, Sachet, Whipped Dream, Sun Stones, Apples, Sweets, Pots, Teacups, Armors,
  Leader's Crest, Metal Alloy, 999 Gimmighoul Coins, Scrolls.
- **Move relearner** in the party menu (level-up, egg, TM and tutor moves).

### Fixes
- DexNav no longer fails at random in small patches of grass.
- Wild Variety leaves the Bug-Catching Contest, the Battle Pike and the Battle Pyramid alone.
- A game saved during a DexNav search loads cleanly.

### Tooling
- The play tests also run on **VBA-M** at the commit Delta's GBA core pins
  (`tools/emurun/build_vbam_core.sh`, `run_all.sh vbam`), locally and in a second CI job. They have a pathfinding walker,
  bag checks and pointer-following addresses.
- New tests:
  - `qol_items`, `infinite_repel`, `relearner_training_kit`, `difficulty`, `autorun`
  - `pokevial`, `easy_catch`, `tm_reusable`
  - `dexnav`, `dexnav_any`, `dexnav_hidden`, `wild_variety`, `bug_contest`, `care_packages`
  - `story_opening`: the real story path from New Game to Elm's lab (starter, errand, Potion)
    and the first wild battle on Route 29, with no debug menu
  - `old_save_test.sh`: a Heart & Soul 2.0.6 save continued in Crystal Imperium
- `whitney` samples 12 battles (the naive team wins about 25%). `falkner` uses the autopilot.
- `tools/crystal_imperium/gen_hidden_encounters.py` generates the hidden tables. The validator
  reads the National Dex from `pokedex.h` (HnS numbers some forms below 1025) and parses nested
  evolution lists. It now reports 449 of 571 families with a source; the other 122 are
  legendary (DexNav's list from the start, Wild Variety after the Champion).
- Play tests run on a fixed cartridge clock (2026-10-24 01:30 UTC, advancing with emulated time),
  so they give the same results at any hour and on any host.

## 0.3.0-experimental (2026-10-23)

### Gameplay
- **Bugsy** rebuilt: Focus Sash Spinarak (Sticky Web), Pineco (Spikes, Rock Tomb), Ledian
  (Reflect, Light Screen), Eviolite Technician Scyther (Fury Cutter). Smart AI.
- **Whitney** rebuilt: Clefairy (Magic Guard; Metronome, Encore, Charm), Aipom (Fake Out,
  U-turn), Intimidate Stantler (Hypnosis), Scrappy Miltank (Rollout, Body Slam, Milk Drink,
  Attract). Smart AI; one Potion instead of Super Potion + Potion.
- Azalea and Goldenrod Gym trainers get defined movesets, abilities and levels close to the cap.

### Tooling
- Battle autopilot (`autobattle`) and win-rate sampling (`sample_battle`, `tally`,
  `expecttally`) in the emulator harness. `names.py` labels logs with species and move names.
- New tests: `bugsy`, `whitney`, `gym_trainers_m2`. Macros: `battle_style_set`.
- The validator now covers Bugsy and Whitney. It caught Aipom being given Technician
  (Ambipom's ability) during the rework.

## 0.2.0-experimental (2026-10-23)

### Gameplay
- **Mega Evolution** enabled for the 48 classic stone Megas and Mega Rayquaza. Press **R** in the move menu to Mega
  Evolve.
- A Mega Specialist on Goldenrod Dept. Store 5F gives the **Mega Ring** after the third badge
  and sells Mega Stones (₽10,000). More stones unlock at badges 6 and 8 and after becoming
  Champion.
- Boss Megas: Lance (Gyarados), Lance rematch (Salamence), Lance postgame (Charizard X),
  Red (Charizard Y).

### Fixes
- The gimmick trigger moved from START (taken by HnS's move info) to R.

### Tooling
- New play tests: `mega_evolution`, `mega_specialist`. New harness macro `give_item`.

## 0.1.0-experimental (2026-10-23)

Based on Pokémon Heart & Soul 2.0.6 (`167aa6d5`).

### Gameplay
- New **Minimal Grinding Mode** (Difficulty tab, ON by default). Every Pokémon battles with
  31 IVs and 0 EVs. Turning it on also enables max player IVs, no EV gain, NORMAL level caps
  and ×1.5 EXP.
- **Falkner** rebuilt: Pidgey (Tailwind), Rookidee (Hone Claws, Power Trip, Steel Wing) and
  Noctowl (Tinted Lens; Hypnosis, Air Cutter, Reflect, Mud-Slap); perfect IVs; Smart AI.
- Bird Keepers Rod and Abe and Elder Li get defined movesets, abilities and items.
- **Sleep Clause** is always on.
- The Goldenrod Flower Shop sells **Ability Capsule** (₽20,000) and **Ability Patch**
  (₽40,000) after the third badge.

### Tooling
- `tools/emurun`: a headless mGBA play-test harness with tests for Falkner, save/load and the
  Flower Shop.
- `tools/crystal_imperium/validate.py`: data validation and generated trainer/encounter
  databases.
- `tools/crystal_imperium/build.sh` and a CI workflow.
- Fixed `make check BUILD=hns` compilation (`fake_rtc.h` include order).
