#ifndef GUARD_CONFIG_RANDOMIZER_H
#define GUARD_CONFIG_RANDOMIZER_H

#define RANDOMIZER_AVAILABLE                   1
#define RANDOMIZER_SEED_IS_TRAINER_ID          1

// Default for the challenge menu's GEN SCOPE row on a new game.
// TRUE  = restrict the randomizer to Gen 1-3 families and their cross-gen
//         evolutions; FALSE = draw from every generation.
// Crystal Imperium (DECISIONS.md D76): every generation since 0.25.1, at the user's request (Heart & Soul's
// default was GEN 1-3).
#define RANDOMIZER_DEFAULT_GEN_SCOPE_1_3       FALSE

// Crystal Imperium (DECISIONS.md D77): the Pokémon the randomizer gives the player (wild, static, gift, starter
// and egg Pokémon) come only from lines whose strongest Pokémon has at least this base stat total, the species
// itself or a Pokémon it evolves into (Mega Evolutions don't count). Trainers' Pokémon are not filtered.
// 0 turns the filter off.
#define RANDOMIZER_STRONG_LINE_BST             500

// The rest of these defines are only usable from C code
#ifndef __ASSEMBLER__

#if RANDOMIZER_AVAILABLE

#define RZ_TRAINER_ID_IS_SEED       1

#define RANDOMIZER_DYNAMIC_SPECIES    1

#if RANDOMIZER_DYNAMIC_SPECIES
#define RANDOMIZER_MAX_EVO_STAGES   5
#endif // RANDOMIZER_DYNAMIC_SPECIES

#include "item.h"
// Highest TM the randomizer can roll for field items. Derived from the active
// FOREACH_TM list so each build target (Emerald/FRLG: TM50, HnS: TM92) covers
// its full TM range instead of a hardcoded bound.
#define RANDOMIZER_MAX_TM           (ITEM_TM01 + NUM_TECHNICAL_MACHINES - 1)

// Force-enable/disable overrides (uncomment to force)
//#define FORCE_RANDOMIZE_WILD_MON                  1
//#define FORCE_RANDOMIZE_FIELD_ITEMS               1
//#define FORCE_RANDOMIZE_TRAINER_MON               1
//#define FORCE_RANDOMIZE_FIXED_MON                 1
//#define FORCE_RANDOMIZE_STARTER_AND_GIFT_MON      1
//#define FORCE_RANDOMIZE_EGG_MON                   1
//#define FORCE_RANDOMIZE_ABILITIES                 1
//#define FORCE_RANDOMIZE_EVOLUTIONS                1
//#define FORCE_RANDOMIZE_EVO_METHODS               1
//#define FORCE_RANDOMIZE_TYPE_EFFECTIVENESS        1

// Species mode var (used for legend-aware / BST / evo-stage grouping)
#include "constants/vars.h"
#define RANDOMIZER_VAR_SPECIES_MODE               VAR_UNUSED_0x404E

#if !RANDOMIZER_SEED_IS_TRAINER_ID
// Crystal Imperium: 0x40FA-0x40FC are VAR_CARE_PACKAGE_RESUME, VAR_MONO_STARTER_TYPE and
// VAR_STARTER_GENERATION now; 0x40DF is free while FREE_MYSTERY_GIFT is TRUE (vars_hns.h)
#define RANDOMIZER_VAR_SEED_L                     0x40FF
#define RANDOMIZER_VAR_SEED_H                     0x40DF
#endif

#endif // RANDOMIZER_AVAILABLE

#endif // __ASSEMBLER__

#endif // GUARD_CONFIG_RANDOMIZER_H
