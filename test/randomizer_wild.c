// Crystal Imperium (DECISIONS.md D75): with the randomizer on for wild Pokemon and MAP SEEDED on, an area's
// encounter slots give their Pokemon of the day: the same all day (DexNav lists them, D42), others the next
// day. WILD_SURPRISE_PERCENT of wild battles are a surprise instead, a Pokemon drawn afresh (src/randomizer.c).
#include "global.h"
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
    cs->tx_Random_GenScope = FALSE;
}

// The Pokemon of a map's 12 grass slots on a day
static void GetDaySlots(s16 day, u16 *species)
{
    u32 slot;
    gLocalTime.days = day;
    for (slot = 0; slot < SLOTS; slot++)
        species[slot] = RandomizeWildEncounter(SPECIES_PIDGEY, 1, 2, WILD_AREA_LAND, slot);
}

TEST("Randomizer wild: with MAP SEEDED a slot gives the same Pokemon all day")
{
    struct ChallengeSettings saved = gSaveBlock3Ptr->challengeSettings;
    s16 savedDay = gLocalTime.days;
    u16 first[SLOTS], again[SLOTS];
    u32 i;

    SetWildRandomizer(TRUE);
    GetDaySlots(5, first);
    GetDaySlots(5, again);
    for (i = 0; i < SLOTS; i++)
    {
        EXPECT_NE(first[i], SPECIES_PIDGEY);
        EXPECT_EQ(first[i], again[i]);
    }
    gLocalTime.days = savedDay;
    gSaveBlock3Ptr->challengeSettings = saved;
}

TEST("Randomizer wild: with MAP SEEDED the slots' Pokemon change from one day to the next")
{
    struct ChallengeSettings saved = gSaveBlock3Ptr->challengeSettings;
    s16 savedDay = gLocalTime.days;
    u16 today[SLOTS], tomorrow[SLOTS];
    u32 i, changed = 0;

    SetWildRandomizer(TRUE);
    GetDaySlots(5, today);
    GetDaySlots(6, tomorrow);
    for (i = 0; i < SLOTS; i++)
    {
        if (today[i] != tomorrow[i])
            changed++;
    }
    EXPECT_GE(changed, SLOTS - 1);
    gLocalTime.days = savedDay;
    gSaveBlock3Ptr->challengeSettings = saved;
}

TEST("Randomizer wild: about one wild battle in ten is a surprise, not the slot's Pokemon of the day")
{
    struct ChallengeSettings saved = gSaveBlock3Ptr->challengeSettings;
    s16 savedDay = gLocalTime.days;
    u32 i, surprises = 0;
    u16 ofTheDay;

    SetWildRandomizer(TRUE);
    gLocalTime.days = 5;
    ofTheDay = RandomizeWildEncounter(SPECIES_PIDGEY, 1, 2, WILD_AREA_LAND, 0);
    for (i = 0; i < 1000; i++)
    {
        if (RandomizeWildBattleMon(SPECIES_PIDGEY, 1, 2, WILD_AREA_LAND, 0) != ofTheDay)
            surprises++;
    }
    EXPECT_EQ(WILD_SURPRISE_PERCENT, 10);
    EXPECT_GE(surprises, 60);
    EXPECT_LE(surprises, 140);
    gLocalTime.days = savedDay;
    gSaveBlock3Ptr->challengeSettings = saved;
}

TEST("Randomizer wild: with the randomizer off a wild battle is the table's Pokemon")
{
    struct ChallengeSettings saved = gSaveBlock3Ptr->challengeSettings;
    u32 i;

    SetWildRandomizer(FALSE);
    for (i = 0; i < 200; i++)
        EXPECT_EQ(RandomizeWildBattleMon(SPECIES_PIDGEY, 1, 2, WILD_AREA_LAND, i % SLOTS), SPECIES_PIDGEY);
    gSaveBlock3Ptr->challengeSettings = saved;
}
