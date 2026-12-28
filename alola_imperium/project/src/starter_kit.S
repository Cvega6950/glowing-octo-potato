/*
 * Starter kit. Runs each time the Bag is opened and hands over any item of the
 * kit the player doesn't have. The items themselves never run out (see
 * tools/items.py), so one of each is enough.
 *
 * Addresses are file offsets in the Gen VII Expansion's Bag.cro and are the
 * same in game versions 1.0 and 1.2.
 */
.syntax unified
.arm

.section .open_bag, "ax"        @ 0xd080, was: mov r5, #0
    bl      give_kit

.section .use_patch, "ax"       @ 0x17278, was: bl remove_item
    bl      use_ability_patch

.text
/* r4 = Bag screen, its field 0x3c = the player's items (Savedata::MyItem) */
give_kit:
    push    {r4-r6, lr}
    ldr     r5, [r4, #0x3c]
    adr     r6, kit
next:
    ldrh    r4, [r6], #2
    cmp     r4, #0
    beq     done
    mov     r0, r5
    mov     r1, r4
    bl      get_item_num
    cmp     r0, #0
    bne     next
    mov     r0, r5
    mov     r1, r4
    mov     r2, #1
    mov     r3, #1
    bl      add_item
    b       next
done:
    pop     {r4-r6, lr}
    mov     r5, #0              @ the instruction this replaced
    bx      lr

/* The Expansion's Ability Patch has its own menu that always uses one up. */
use_ability_patch:
    cmp     r1, #888
    bxeq    lr
    b       remove_item

    .balign 4
kit:
    .hword  50                  @ Rare Candy
    .hword  77                  @ Max Repel
    .hword  852                 @ Big Malasada
    .hword  44                  @ Sacred Ash
    .hword  645                 @ Ability Capsule
    .hword  888                 @ Ability Patch
    .hword  889                 @ Linking Cord
    .hword  891                 @ Nature Mint
    .hword  0
    .balign 4
