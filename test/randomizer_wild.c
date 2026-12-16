// Crystal Imperium (DECISIONS.md D76): with the randomizer on for wild Pokemon and MAP SEEDED on, an area's
// encounter slots keep their randomized Pokemon for the whole game (DexNav lists them, D42), and every wild
// battle is one of them: 0.25.0's Pokemon of the day and surprise battles (D75) are gone. A new game's GEN
// SCOPE is every generation (RANDOMIZER_DEFAULT_GEN_SCOPE_1_3 FALSE), so later generations' Pokemon turn up.
#include "global.h"
#include "pokemon.h"
#include "random.h"
#include "randomizer.h"
#include "rtc.h"
#include "test/test.h"
#include "constants/species.h"

#define SLOTS 12

static void SetWildRandomizer(bool32 on)
{
    struct ChallengeSettings *cs = &gSaveBlock3Ptr->challengeSettings;
    cs->tx_Random_WildPokemon = on;
    cs->tx_Random_MapBased = TRUE;
    cs->tx_Random_Chaos = FALSE;
    cs->tx_Random_Similar = TRUE;
    cs->tx_Random_IncludeLegendaries = FALSE;
    cs->tx_Random_GenScope = RANDOMIZER_DEFAULT_GEN_SCOPE_1_3;
}

// The Pokemon of a map's 12 grass slots on a day
static void GetDaySlots(s16 day, u16 *species)
{
    u32 slot;
    gLocalTime.days = day;
    for (slot = 0; slot < SLOTS; slot++)
        species[slot] = RandomizeWildEncounter(SPECIES_PIDGEY, 1, 2, WILD_AREA_LAND, slot);
}

TEST("Randomizer wild: with MAP SEEDED a slot keeps its Pokemon every day")
{
    struct ChallengeSettings saved = gSaveBlock3Ptr->challengeSettings;
    s16 savedDay = gLocalTime.days;
    u16 first[SLOTS], nextDay[SLOTS], later[SLOTS];
    u32 i;

    SetWildRandomizer(TRUE);
    GetDaySlots(5, first);
    GetDaySlots(6, nextDay);
    GetDaySlots(300, later);
    for (i = 0; i < SLOTS; i++)
    {
        EXPECT_NE(first[i], SPECIES_PIDGEY);
        EXPECT_EQ(first[i], nextDay[i]);
        EXPECT_EQ(first[i], later[i]);
    }
    gLocalTime.days = savedDay;
    gSaveBlock3Ptr->challengeSettings = saved;
}

TEST("Randomizer wild: every wild battle in a slot is the slot's Pokemon, with no surprises")
{
    struct ChallengeSettings saved = gSaveBlock3Ptr->challengeSettings;
    u32 i;
    u16 slotMon;

    SetWildRandomizer(TRUE);
    slotMon = RandomizeWildEncounter(SPECIES_PIDGEY, 1, 2, WILD_AREA_LAND, 0);
    for (i = 0; i < 1000; i++)
    {
        Random(); // the game's RNG moves between battles
        EXPECT_EQ(RandomizeWildEncounter(SPECIES_PIDGEY, 1, 2, WILD_AREA_LAND, 0), slotMon);
    }
    gSaveBlock3Ptr->challengeSettings = saved;
}

TEST("Randomizer wild: a new game's GEN SCOPE is every generation, and later generations turn up")
{
    struct ChallengeSettings saved = gSaveBlock3Ptr->challengeSettings;
    u32 map, slot, draws = 0, laterGens = 0;

    EXPECT_EQ(RANDOMIZER_DEFAULT_GEN_SCOPE_1_3, FALSE);
    SetWildRandomizer(TRUE);
    for (map = 0; map < 30; map++)
    {
        for (slot = 0; slot < SLOTS; slot++)
        {
            u16 species = RandomizeWildEncounter(SPECIES_PIDGEY, map, 3, WILD_AREA_LAND, slot);
            draws++;
            if (SpeciesToNationalPokedexNum(species) > 386) // after Deoxys: Gen 4 to 9
                laterGens++;
        }
    }
    EXPECT_EQ(draws, 360);
    EXPECT_GE(laterGens, 90);
    gSaveBlock3Ptr->challengeSettings = saved;
}

TEST("Randomizer wild: with the randomizer off a wild battle is the table's Pokemon")
{
    struct ChallengeSettings saved = gSaveBlock3Ptr->challengeSettings;
    u32 i;

    SetWildRandomizer(FALSE);
    for (i = 0; i < 200; i++)
        EXPECT_EQ(RandomizeWildEncounter(SPECIES_PIDGEY, 1, 2, WILD_AREA_LAND, i % SLOTS), SPECIES_PIDGEY);
    gSaveBlock3Ptr->challengeSettings = saved;
}
