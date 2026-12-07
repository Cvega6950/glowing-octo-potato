// Crystal Imperium (DECISIONS.md D71): in the challenge menu's randomizer, LEGENDARIES works with BALANCING on.
// Before 0.22.0 BALANCING (on by default) gave legendaries their own group, so a legendary could only replace a
// legendary and LEGENDARIES ON put none in the wild (src/randomizer.c)
#include "global.h"
#include "randomizer.h"
#include "test/test.h"
#include "constants/species.h"

static bool32 IsLegendaryForTest(u32 species)
{
    return gSpeciesInfo[species].isRestrictedLegendary || gSpeciesInfo[species].isSubLegendary
        || gSpeciesInfo[species].isMythical || gSpeciesInfo[species].isUltraBeast;
}

// How many times, over three seeds, the wild randomizer turns a non-legendary species into a legendary
static u32 CountLegendaryResults(void)
{
    u32 seed, species, count = 0;
    enum RandomizerSpeciesMode mode = GetRandomizerOption(RANDOMIZER_OPTION_SPECIES_MODE);

    for (seed = 1; seed <= 3; seed++)
    {
        for (species = 1; species < RANDOMIZER_SPECIES_COUNT && species < NUM_SPECIES; species++)
        {
            u32 result;
            if (gSpeciesInfo[species].baseHP == 0 || IsLegendaryForTest(species))
                continue;
            result = RandomizeMon(RANDOMIZER_REASON_WILD_ENCOUNTER, mode, seed * 0x9E3779B9, species);
            if (result != species && IsLegendaryForTest(result))
                count++;
        }
    }
    return count;
}

static void SetRandomizerSettings(bool32 balancing, bool32 legendaries)
{
    struct ChallengeSettings *cs = &gSaveBlock3Ptr->challengeSettings;
    cs->tx_Random_Chaos = 0;
    cs->tx_Random_GenScope = 0;
    cs->tx_Random_Similar = balancing;
    cs->tx_Random_IncludeLegendaries = legendaries;
}

TEST("Randomizer legendaries: BALANCING on and LEGENDARIES off, no Pokemon becomes a legendary")
{
    struct ChallengeSettings saved = gSaveBlock3Ptr->challengeSettings;
    SetRandomizerSettings(TRUE, FALSE);
    EXPECT_EQ(GetRandomizerOption(RANDOMIZER_OPTION_SPECIES_MODE), MON_EVOLUTION);
    EXPECT_EQ(CountLegendaryResults(), 0);
    gSaveBlock3Ptr->challengeSettings = saved;
}

TEST("Randomizer legendaries: BALANCING and LEGENDARIES on, legendaries replace other Pokemon")
{
    struct ChallengeSettings saved = gSaveBlock3Ptr->challengeSettings;
    SetRandomizerSettings(TRUE, TRUE);
    EXPECT_EQ(GetRandomizerOption(RANDOMIZER_OPTION_SPECIES_MODE), MON_EVOLUTION_WITH_LEGENDARIES);
    EXPECT_GT(CountLegendaryResults(), 0);
    gSaveBlock3Ptr->challengeSettings = saved;
}

TEST("Randomizer legendaries: BALANCING off and LEGENDARIES on, legendaries replace other Pokemon as before")
{
    struct ChallengeSettings saved = gSaveBlock3Ptr->challengeSettings;
    SetRandomizerSettings(FALSE, TRUE);
    EXPECT_EQ(GetRandomizerOption(RANDOMIZER_OPTION_SPECIES_MODE), MON_RANDOM);
    EXPECT_GT(CountLegendaryResults(), 0);
    gSaveBlock3Ptr->challengeSettings = saved;
}
