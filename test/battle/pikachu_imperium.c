// Crystal Imperium (DECISIONS.md D62): Pikachu keeps D51's stats, and Zippy Zap keeps its sure critical hit (the
// user's choice); what changed is the Light Ball, x1.5, checked in test/battle/hold_effect/light_ball.c. Since
// 0.25.0 (D74) Zippy Zap is Emerald Imperium's: 50 power, 5 PP, +1 priority and no evasion boost, still a sure
// critical hit.
#include "global.h"
#include "test/battle.h"

TEST("Crystal Imperium: Zippy Zap keeps its sure critical hit, with Emerald Imperium's 50 power and +1 priority")
{
    EXPECT(MoveAlwaysCrits(MOVE_ZIPPY_ZAP));
    EXPECT_EQ(GetMovePower(MOVE_ZIPPY_ZAP), 50);
    EXPECT_EQ(GetMovePP(MOVE_ZIPPY_ZAP), 5);
    EXPECT_EQ(GetMovePriority(MOVE_ZIPPY_ZAP), 1);
    EXPECT_EQ(GetMoveCategory(MOVE_ZIPPY_ZAP), DAMAGE_CATEGORY_PHYSICAL);
}

// criticalHit: FALSE makes the critical hit roll fail: a sure critical hit doesn't roll
SINGLE_BATTLE_TEST("Crystal Imperium: Zippy Zap goes first and is a critical hit whatever the roll, with no evasion boost")
{
    GIVEN {
        PLAYER(SPECIES_PIKACHU) { Speed(1); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(100); }
    } WHEN {
        TURN { MOVE(player, MOVE_ZIPPY_ZAP, criticalHit: FALSE); MOVE(opponent, MOVE_CELEBRATE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ZIPPY_ZAP, player);
        MESSAGE("A critical hit!");
        NOT ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_EVASION], DEFAULT_STAT_STAGE);
    }
}
