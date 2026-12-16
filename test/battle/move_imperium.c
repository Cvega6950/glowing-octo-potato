// Crystal Imperium (DECISIONS.md D74): Emerald Imperium's move data, from its dex, and the effects that change
// with it (src/data/moves_info_imperium.h, written by tools/crystal_imperium/imperium_moves.py). These check a
// sample of the numbers and every changed effect; each battle test fails with Heart & Soul's own move data.
// The test save is zeroed, which turns Heart & Soul's FAIRY TYPES off (Fairy moves and Pokemon become Normal,
// GetMoveType and GetSpeciesType), so the tests that need Fairy turn it on (a new game has it on). Heart & Soul's
// battle text doesn't match the engine's MESSAGE checks (its own Headbutt flinch test fails the same way), so
// these check the battle's state instead.
#include "global.h"
#include "test/battle.h"

static void SetFairyTypes(bool32 on)
{
    gSaveBlock3Ptr->challengeSettings.tx_Mode_Fairy_Types = on;
}

TEST("Crystal Imperium moves: types, power, accuracy, PP and categories are Emerald Imperium's")
{
    EXPECT(B_IMPERIUM_MOVE_DATA);
    SetFairyTypes(TRUE);
    EXPECT_EQ(GetMoveType(MOVE_COVET), TYPE_FAIRY);
    SetFairyTypes(FALSE);
    EXPECT_EQ(GetMoveType(MOVE_CUT), TYPE_STEEL);
    EXPECT_EQ(GetMovePower(MOVE_CUT), 75);
    EXPECT_EQ(GetMoveAccuracy(MOVE_CUT), 100);
    EXPECT_EQ(GetMovePP(MOVE_CUT), 25);
    EXPECT_EQ(GetMovePower(MOVE_MUD_SLAP), 40);
    EXPECT_EQ(GetMovePower(MOVE_ROCK_SMASH), 60);
    EXPECT_EQ(GetMovePower(MOVE_MEGA_DRAIN), 60);
    EXPECT_EQ(GetMovePower(MOVE_LEECH_LIFE), 80);
    EXPECT_EQ(GetMovePower(MOVE_POISON_STING), 15);
    EXPECT_EQ(GetMovePower(MOVE_EXPLOSION), 150);
    EXPECT_EQ(GetMovePower(MOVE_BLAST_BURN), 160);
    EXPECT_EQ(GetMoveAccuracy(MOVE_BLAST_BURN), 100);
    EXPECT_EQ(GetMoveAccuracy(MOVE_ROCK_SLIDE), 100);
    EXPECT_EQ(GetMoveAccuracy(MOVE_STONE_EDGE), 90);
    EXPECT_EQ(GetMovePP(MOVE_SUBSTITUTE), 5);
    EXPECT_EQ(GetMoveType(MOVE_JAW_LOCK), TYPE_FIGHTING);
    EXPECT_EQ(GetMovePower(MOVE_JAW_LOCK), 90);
    EXPECT_EQ(GetMoveType(MOVE_SNAP_TRAP), TYPE_STEEL);
    EXPECT_EQ(GetMoveCategory(MOVE_DIAMOND_STORM), DAMAGE_CATEGORY_SPECIAL);
    EXPECT(IsSlicingMove(MOVE_SHADOW_CLAW));
    EXPECT(IsBallisticMove(MOVE_FLASH_CANNON));
    EXPECT(IsPulseMove(MOVE_ARMOR_CANNON));
}

TEST("Crystal Imperium moves: Flash is a 60-power special Electric attack with a 50% Attack drop")
{
    EXPECT_EQ(GetMoveType(MOVE_FLASH), TYPE_ELECTRIC);
    EXPECT_EQ(GetMoveCategory(MOVE_FLASH), DAMAGE_CATEGORY_SPECIAL);
    EXPECT_EQ(GetMovePower(MOVE_FLASH), 60);
    EXPECT_EQ(GetMoveEffect(MOVE_FLASH), EFFECT_HIT);
    EXPECT(MoveHasAdditionalEffectWithChance(MOVE_FLASH, MOVE_EFFECT_ATK_MINUS_1, 50));
}

SINGLE_BATTLE_TEST("Crystal Imperium moves: Flash hits and lowers the target's Attack half the time")
{
    PASSES_RANDOMLY(50, 100, RNG_SECONDARY_EFFECT);
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_FLASH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_FLASH, player);
        HP_BAR(opponent);
    } THEN {
        EXPECT_EQ(opponent->statStages[STAT_ATK], DEFAULT_STAT_STAGE - 1);
    }
}

SINGLE_BATTLE_TEST("Crystal Imperium moves: Covet is Fairy, so it hits a Ghost type")
{
    GIVEN {
        SetFairyTypes(TRUE);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_MISDREAVUS);
    } WHEN {
        TURN { MOVE(player, MOVE_COVET); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_COVET, player);
        HP_BAR(opponent);
    } THEN {
        SetFairyTypes(FALSE);
    }
}

SINGLE_BATTLE_TEST("Crystal Imperium moves: Roar of Time moves last, drags the target out and needs no recharge")
{
    GIVEN {
        ASSUME(GetMovePriority(MOVE_ROAR_OF_TIME) == -6);
        PLAYER(SPECIES_WOBBUFFET) { Speed(100); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(1); }
        OPPONENT(SPECIES_BULBASAUR) { Speed(1); }
    } WHEN {
        TURN { MOVE(player, MOVE_ROAR_OF_TIME); MOVE(opponent, MOVE_CELEBRATE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ROAR_OF_TIME, player);
        HP_BAR(opponent);
    } THEN {
        EXPECT_EQ(opponent->species, SPECIES_BULBASAUR);
        EXPECT(player->volatiles.rechargeTimer == 0);
        EXPECT(!MoveHasAdditionalEffect(MOVE_ROAR_OF_TIME, MOVE_EFFECT_RECHARGE));
    }
}

SINGLE_BATTLE_TEST("Crystal Imperium moves: Raging Bull has its user's primary type (Granbull's is Fairy)")
{
    u32 species;
    PARAMETRIZE { species = SPECIES_GRANBULL; }
    PARAMETRIZE { species = SPECIES_TAUROS; }
    GIVEN {
        SetFairyTypes(TRUE);
        ASSUME(GetSpeciesType(SPECIES_GRANBULL, 0) == TYPE_FAIRY);
        ASSUME(GetSpeciesType(SPECIES_TAUROS, 0) == TYPE_NORMAL);
        PLAYER(species);
        OPPONENT(SPECIES_MISDREAVUS);
    } WHEN {
        TURN { MOVE(player, MOVE_RAGING_BULL); }
    } SCENE {
        if (species == SPECIES_GRANBULL) {
            ANIMATION(ANIM_TYPE_MOVE, MOVE_RAGING_BULL, player);
            HP_BAR(opponent);
        } else {
            NONE_OF {
                ANIMATION(ANIM_TYPE_MOVE, MOVE_RAGING_BULL, player);
                HP_BAR(opponent);
            }
        }
    } THEN {
        SetFairyTypes(FALSE);
    }
}

SINGLE_BATTLE_TEST("Crystal Imperium moves: Jaw Lock traps only the target")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_JAW_LOCK); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_JAW_LOCK, player);
        HP_BAR(opponent);
    } THEN {
        EXPECT(opponent->volatiles.escapePrevention);
        EXPECT(!player->volatiles.escapePrevention);
    }
}

SINGLE_BATTLE_TEST("Crystal Imperium moves: Ice Hammer doesn't lower the user's Speed")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_ICE_HAMMER); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ICE_HAMMER, player);
        HP_BAR(opponent);
        NOT ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE);
    }
}

SINGLE_BATTLE_TEST("Crystal Imperium moves: Bitter Malice and Barb Barrage double against any status", s16 damage)
{
    u32 status1;
    enum Move move;
    PARAMETRIZE { move = MOVE_BITTER_MALICE; status1 = 0; }
    PARAMETRIZE { move = MOVE_BITTER_MALICE; status1 = STATUS1_PARALYSIS; }
    PARAMETRIZE { move = MOVE_BITTER_MALICE; status1 = STATUS1_BURN; }
    PARAMETRIZE { move = MOVE_BARB_BARRAGE; status1 = 0; }
    PARAMETRIZE { move = MOVE_BARB_BARRAGE; status1 = STATUS1_PARALYSIS; }
    PARAMETRIZE { move = MOVE_BARB_BARRAGE; status1 = STATUS1_SLEEP; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET) { Status1(status1); }
    } WHEN {
        TURN { MOVE(player, move); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, move, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(2.0), results[1].damage);
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(2.0), results[2].damage);
        EXPECT_MUL_EQ(results[3].damage, Q_4_12(2.0), results[4].damage);
        EXPECT_MUL_EQ(results[3].damage, Q_4_12(2.0), results[5].damage);
    }
}

SINGLE_BATTLE_TEST("Crystal Imperium moves: Bitter Malice frostbites 30% of the time")
{
    PASSES_RANDOMLY(30, 100, RNG_SECONDARY_EFFECT);
    GIVEN {
        ASSUME(GetMovePower(MOVE_BITTER_MALICE) == 60);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_BITTER_MALICE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_BITTER_MALICE, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_STATUS, B_ANIM_STATUS_FRB, opponent);
    } THEN {
        EXPECT(opponent->status1 & STATUS1_FROSTBITE);
    }
}

SINGLE_BATTLE_TEST("Crystal Imperium moves: Barb Barrage poisons 30% of the time")
{
    PASSES_RANDOMLY(30, 100, RNG_SECONDARY_EFFECT);
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_BARB_BARRAGE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_BARB_BARRAGE, player);
        HP_BAR(opponent);
        STATUS_ICON(opponent, poison: TRUE);
    }
}

SINGLE_BATTLE_TEST("Crystal Imperium moves: Ice Beam frostbites instead of freezing")
{
    PASSES_RANDOMLY(10, 100, RNG_SECONDARY_EFFECT);
    GIVEN {
        ASSUME(B_USE_FROSTBITE == TRUE);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_ICE_BEAM); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ICE_BEAM, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_STATUS, B_ANIM_STATUS_FRB, opponent);
    } THEN {
        EXPECT(opponent->status1 & STATUS1_FROSTBITE);
        EXPECT(!(opponent->status1 & STATUS1_FREEZE));
    }
}

SINGLE_BATTLE_TEST("Crystal Imperium moves: Chloroblast's recoil is a third of the damage dealt")
{
    s16 damage, recoil;
    GIVEN {
        ASSUME(GetMovePower(MOVE_CHLOROBLAST) == 120);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_CHLOROBLAST); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CHLOROBLAST, player);
        HP_BAR(opponent, captureDamage: &damage);
        HP_BAR(player, captureDamage: &recoil);
    } THEN {
        EXPECT_EQ(recoil, damage * 33 / 100);
    }
}

SINGLE_BATTLE_TEST("Crystal Imperium moves: Rock Slide flinches 20% of the time")
{
    PASSES_RANDOMLY(20, 100, RNG_SECONDARY_EFFECT);
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Speed(100); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(1); }
    } WHEN {
        TURN { MOVE(player, MOVE_ROCK_SLIDE); MOVE(opponent, MOVE_CELEBRATE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ROCK_SLIDE, player);
        HP_BAR(opponent);
        NOT ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
    }
}

SINGLE_BATTLE_TEST("Crystal Imperium moves: Springtide Storm can't miss in rain")
{
    PASSES_RANDOMLY(100, 100, RNG_ACCURACY);
    GIVEN {
        ASSUME(GetMoveAccuracy(MOVE_SPRINGTIDE_STORM) == 90);
        PLAYER(SPECIES_WOBBUFFET) { Speed(1); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(100); }
    } WHEN {
        TURN { MOVE(opponent, MOVE_RAIN_DANCE); MOVE(player, MOVE_SPRINGTIDE_STORM); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_RAIN_DANCE, opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SPRINGTIDE_STORM, player);
        HP_BAR(opponent);
    }
}
