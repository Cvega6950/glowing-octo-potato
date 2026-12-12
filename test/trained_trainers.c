// Crystal Imperium (DECISIONS.md D73): on NORMAL and HARD every opponent's Pokemon is trained:
// TrainTrainerMon (src/battle_main.c) gives what its party data leaves of a full spread to the stat
// its attacks use and Speed (HP on Trick Room, with 0 Speed IVs; HP and Speed with no attacks), and a
// nature raising that stat to one with none in its party data (tools/emurun/tests/trained_trainers.emu)
#include "global.h"
#include "battle_main.h"
#include "pokemon.h"
#include "test/test.h"
#include "constants/moves.h"
#include "constants/species.h"

static void MakeMon(u16 species, u16 move1, u16 move2, u16 move3, u16 move4)
{
    u16 moves[MAX_MON_MOVES] = {move1, move2, move3, move4};
    u32 i, zero = 0;

    ZeroPlayerPartyMons();
    CreateMonWithIVs(&gPlayerParty[0], species, 50, 0, OTID_STRUCT_PLAYER_ID, MAX_PER_STAT_IVS); // personality 0: Hardy
    for (i = 0; i < MAX_MON_MOVES; i++)
        SetMonData(&gPlayerParty[0], MON_DATA_MOVE1 + i, &moves[i]);
    for (i = 0; i < NUM_STATS; i++)
        SetMonData(&gPlayerParty[0], MON_DATA_HP_EV + i, &zero);
}

static void ExpectEvs(u32 hp, u32 atk, u32 def, u32 spAtk, u32 spDef, u32 speed)
{
    EXPECT_EQ(GetMonData(&gPlayerParty[0], MON_DATA_HP_EV), hp);
    EXPECT_EQ(GetMonData(&gPlayerParty[0], MON_DATA_ATK_EV), atk);
    EXPECT_EQ(GetMonData(&gPlayerParty[0], MON_DATA_DEF_EV), def);
    EXPECT_EQ(GetMonData(&gPlayerParty[0], MON_DATA_SPATK_EV), spAtk);
    EXPECT_EQ(GetMonData(&gPlayerParty[0], MON_DATA_SPDEF_EV), spDef);
    EXPECT_EQ(GetMonData(&gPlayerParty[0], MON_DATA_SPEED_EV), speed);
}

TEST("Trained trainers: a physical attacker gets Attack and Speed, and Adamant")
{
    MakeMon(SPECIES_MACHAMP, MOVE_CLOSE_COMBAT, MOVE_KNOCK_OFF, MOVE_BULLET_PUNCH, MOVE_BULK_UP);
    TrainTrainerMon(&gPlayerParty[0], TRUE);
    ExpectEvs(6, 252, 0, 0, 0, 252);
    EXPECT_EQ(GetMonData(&gPlayerParty[0], MON_DATA_HIDDEN_NATURE), NATURE_ADAMANT);
}

TEST("Trained trainers: a special attacker gets Sp. Atk and Speed, and Modest")
{
    MakeMon(SPECIES_ALAKAZAM, MOVE_PSYCHIC, MOVE_SHADOW_BALL, MOVE_FOCUS_BLAST, MOVE_CALM_MIND);
    TrainTrainerMon(&gPlayerParty[0], TRUE);
    ExpectEvs(6, 0, 0, 252, 0, 252);
    EXPECT_EQ(GetMonData(&gPlayerParty[0], MON_DATA_HIDDEN_NATURE), NATURE_MODEST);
}

TEST("Trained trainers: an even mix takes the higher base stat, with Lonely or Mild")
{
    // Base Attack 130 against Sp. Atk 60: Attack, and Lonely keeps Sp. Atk
    MakeMon(SPECIES_MACHAMP, MOVE_CLOSE_COMBAT, MOVE_FIRE_BLAST, MOVE_NONE, MOVE_NONE);
    TrainTrainerMon(&gPlayerParty[0], TRUE);
    ExpectEvs(6, 252, 0, 0, 0, 252);
    EXPECT_EQ(GetMonData(&gPlayerParty[0], MON_DATA_HIDDEN_NATURE), NATURE_LONELY);
    // Base Sp. Atk 135 against Attack 50: Sp. Atk, and Mild
    MakeMon(SPECIES_ALAKAZAM, MOVE_PSYCHIC, MOVE_FIRE_PUNCH, MOVE_NONE, MOVE_NONE);
    TrainTrainerMon(&gPlayerParty[0], TRUE);
    ExpectEvs(6, 0, 0, 252, 0, 252);
    EXPECT_EQ(GetMonData(&gPlayerParty[0], MON_DATA_HIDDEN_NATURE), NATURE_MILD);
}

TEST("Trained trainers: a Trick Room Pokemon gets HP instead of Speed, and Brave")
{
    u32 zero = 0;
    MakeMon(SPECIES_CONKELDURR, MOVE_DRAIN_PUNCH, MOVE_MACH_PUNCH, MOVE_KNOCK_OFF, MOVE_ICE_PUNCH);
    SetMonData(&gPlayerParty[0], MON_DATA_SPEED_IV, &zero);
    TrainTrainerMon(&gPlayerParty[0], TRUE);
    ExpectEvs(252, 252, 6, 0, 0, 0);
    EXPECT_EQ(GetMonData(&gPlayerParty[0], MON_DATA_HIDDEN_NATURE), NATURE_BRAVE);
}

TEST("Trained trainers: a Pokemon with no attacks gets HP and Speed, and Bold")
{
    MakeMon(SPECIES_CHANSEY, MOVE_SOFT_BOILED, MOVE_TOXIC, MOVE_STEALTH_ROCK, MOVE_NONE);
    TrainTrainerMon(&gPlayerParty[0], TRUE);
    ExpectEvs(252, 0, 6, 0, 0, 252);
    EXPECT_EQ(GetMonData(&gPlayerParty[0], MON_DATA_HIDDEN_NATURE), NATURE_BOLD);
}

TEST("Trained trainers: party data's EVs and nature stay, and only the rest of the spread is added")
{
    u32 ev = 252;
    // The party data's 252 Speed and Timid: Sp. Atk gets the rest, the nature stays
    MakeMon(SPECIES_ALAKAZAM, MOVE_PSYCHIC, MOVE_SHADOW_BALL, MOVE_NONE, MOVE_NONE);
    SetMonData(&gPlayerParty[0], MON_DATA_SPEED_EV, &ev);
    TrainTrainerMon(&gPlayerParty[0], FALSE);
    ExpectEvs(6, 0, 0, 252, 0, 252);
    EXPECT_EQ(GetMonData(&gPlayerParty[0], MON_DATA_HIDDEN_NATURE), NATURE_HARDY);
    // A full spread (252 HP, 252 Defense, 4 Sp. Def) is left as it is
    MakeMon(SPECIES_CHANSEY, MOVE_SEISMIC_TOSS, MOVE_SOFT_BOILED, MOVE_NONE, MOVE_NONE);
    SetMonData(&gPlayerParty[0], MON_DATA_HP_EV, &ev);
    SetMonData(&gPlayerParty[0], MON_DATA_DEF_EV, &ev);
    ev = 4;
    SetMonData(&gPlayerParty[0], MON_DATA_SPDEF_EV, &ev);
    TrainTrainerMon(&gPlayerParty[0], FALSE);
    ExpectEvs(252, 0, 252, 0, 4, 0);
}
