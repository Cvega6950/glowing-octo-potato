// Crystal Imperium (DECISIONS.md D77): the Pokemon the randomizer gives the player (wild, static, gift and
// starter Pokemon) come from strong lines only: the species, or a Pokemon it evolves into, has a base stat
// total of RANDOMIZER_STRONG_LINE_BST (500) or more. The evolution stage still matches. Trainers' Pokemon are
// randomized as before.
#include "global.h"
#include "pokemon.h"
#include "randomizer.h"
#include "test/test.h"
#include "constants/species.h"

#define SLOTS 12

static void SetRandomizer(bool32 genScope1to3)
{
    struct ChallengeSettings *cs = &gSaveBlock3Ptr->challengeSettings;
    cs->tx_Random_WildPokemon = TRUE;
    cs->tx_Random_MapBased = TRUE;
    cs->tx_Random_Chaos = FALSE;
    cs->tx_Random_Similar = TRUE;
    cs->tx_Random_IncludeLegendaries = FALSE;
    cs->tx_Random_GenScope = genScope1to3;
    cs->tx_Random_Trainer = TRUE;
    cs->tx_Random_Static = TRUE;
    cs->tx_Random_Starter = TRUE;
}

TEST("Randomizer strong lines: a line is strong when its best Pokemon has 500 base stats or more")
{
    EXPECT_EQ(RANDOMIZER_STRONG_LINE_BST, 500);
    EXPECT(IsStrongLineSpecies(SPECIES_LARVITAR));
    EXPECT(IsStrongLineSpecies(SPECIES_DRATINI));
    EXPECT(IsStrongLineSpecies(SPECIES_EEVEE));
    EXPECT(IsStrongLineSpecies(SPECIES_MAGIKARP));
    EXPECT(IsStrongLineSpecies(SPECIES_CYNDAQUIL));
    EXPECT(IsStrongLineSpecies(SPECIES_TYRANITAR));
    EXPECT(!IsStrongLineSpecies(SPECIES_PIDGEY));
    EXPECT(!IsStrongLineSpecies(SPECIES_CATERPIE));
    EXPECT(!IsStrongLineSpecies(SPECIES_SENTRET));
    EXPECT(!IsStrongLineSpecies(SPECIES_RATTATA));
    EXPECT(!IsStrongLineSpecies(SPECIES_BIDOOF));
    EXPECT(!IsStrongLineSpecies(SPECIES_NONE));
}

static void ExpectStrongWildPokemon(bool32 genScope1to3)
{
    struct ChallengeSettings saved = gSaveBlock3Ptr->challengeSettings;
    u32 map, slot, draws = 0, firstStages = 0;

    SetRandomizer(genScope1to3);
    for (map = 0; map < 30; map++)
    {
        for (slot = 0; slot < SLOTS; slot++)
        {
            u16 species = RandomizeWildEncounter(SPECIES_PIDGEY, map, 3, WILD_AREA_LAND, slot);
            u16 pre = GetSpeciesPreEvolution(species);

            draws++;
            EXPECT_NE(species, SPECIES_PIDGEY);
            EXPECT(IsStrongLineSpecies(species));
            EXPECT(IsSpeciesInGenScope(species));
            // Pidgey's stage: a first stage (or a baby Pokemon's evolution, which the randomizer counts as one)
            EXPECT_EQ(GetSpeciesPreEvolution(pre), SPECIES_NONE);
            if (pre == SPECIES_NONE)
                firstStages++;
        }
    }
    EXPECT_EQ(draws, 360);
    EXPECT_GE(firstStages, 300);
    gSaveBlock3Ptr->challengeSettings = saved;
}

TEST("Randomizer strong lines: every randomized wild Pokemon is from a strong line, at the slot's stage")
{
    ExpectStrongWildPokemon(FALSE);
}

TEST("Randomizer strong lines: with GEN SCOPE at GEN 1-3 too")
{
    ExpectStrongWildPokemon(TRUE);
}

TEST("Randomizer strong lines: static and gift Pokemon are from strong lines")
{
    struct ChallengeSettings saved = gSaveBlock3Ptr->challengeSettings;
    u32 i;

    SetRandomizer(FALSE);
    for (i = 0; i < 120; i++)
    {
        EXPECT(IsStrongLineSpecies(RandomizeFixedEncounterMon(SPECIES_SUDOWOODO, i, 2, 1)));
        EXPECT(IsStrongLineSpecies(RandomizeFixedEncounterMon(SPECIES_VOLTORB, i, 5, 3)));
    }
    for (i = 0; i < STARTER_AND_GIFT_MON_COUNT; i++)
    {
        if (gStarterAndGiftMonTable[i] != SPECIES_NONE)
            EXPECT(IsStrongLineSpecies(RandomizeStarterAndGiftMon(i, gStarterAndGiftMonTable)));
    }
    gSaveBlock3Ptr->challengeSettings = saved;
}

TEST("Randomizer strong lines: trainers' Pokemon are randomized as before, weak lines included")
{
    struct ChallengeSettings saved = gSaveBlock3Ptr->challengeSettings;
    u32 trainer, weak = 0;

    SetRandomizer(FALSE);
    for (trainer = 1; trainer <= 200; trainer++)
    {
        u16 species = RandomizeTrainerMon(trainer, 0, 6, SPECIES_PIDGEY);
        EXPECT_NE(species, SPECIES_NONE);
        if (!IsStrongLineSpecies(species))
            weak++;
    }
    EXPECT_GE(weak, 40);
    gSaveBlock3Ptr->challengeSettings = saved;
}
