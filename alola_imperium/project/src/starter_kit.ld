get_item_num = 0x968;     /* Savedata::MyItem::GetItemNum */
add_item     = 0x8c8;     /* Savedata::MyItem::Add */
remove_item  = 0xaa10;    /* the Bag's own "use one up and refresh the list" */
SECTIONS {
 .open_bag  0xd080  : { *(.open_bag) }
 .text      0x16400 : { *(.text) }
 ASSERT(. <= 0x17000, "starter kit runs into the Expansion's training menu")
 .use_patch 0x17278 : { *(.use_patch) }
}
