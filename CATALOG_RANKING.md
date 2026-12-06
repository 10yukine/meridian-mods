# Catalogue ranking

Written 2026-12-06 from `catalog-triage.json` (302 entries of Horizon's mod mirror). The licence gate comes first, then a mobile rank, then the compile class. Nothing here was run on a phone: every rank is read from the entry's own description, its manifest and its code facts. Where that was not enough the rank is **B** and the reason says "unverified on device".

Target phones: Galaxy A14 5G and A32 class (Helio G and Exynos 1280, mid-range Mali and Adreno), landscape, about 6.5 inch, touch only.

## Ranks

| Rank | Meaning |
|---|---|
| S | Works with no keyboard, clean on touch, negligible CPU and GPU cost. |
| A | Works well once one touch key button or a setting is added, or has a known small caveat. |
| B | Playable but niche, heavy in big scenes, or **unverified on device** (the default when I could not tell). |
| C | Held back by a missing engine feature (owned inventory slots, file dialog, mouse wheel, microphone) or by a mod it depends on. |
| Skip | Unusable on a phone: server-only, desktop-only, a chord with no touch path, or far above the GPU budget. |

Compile class: **none** (content, shader, data: ships as files), **fast** (WebAssembly, under about 15 s), **medium** (native without mixins, a future individual `.so`), **heavy** (native with mixins, needs the whole engine recompiled inside a `.mnbundle`).

## Tiers

| Tier | What | How it ships | Entries | Ranked S / A / B / C / Skip | Already in the catalogue |
|---|---|---|---|---|---|
| 1 | Content, WebAssembly, resource pack, data pack, shader | files in `10yukine/meridian-mods` | 78 | 14 / 25 / 19 / 17 / 3 | 61 |
| 2 | Native with mixins | curated `.mnbundle` packs built per Meridian release | 46 | 10 / 10 / 16 / 8 / 2 | 0 |
| 3 | Native without mixins | future individual `.so` plugins (needs the shared-library loader) | 168 | 14 / 38 / 103 / 9 / 4 | 0 |
| blocked | Cannot legally port or redistribute | never | 10 | not ranked | 0 |
| **Total** | | | **302** | | 61 |

Shipped means listed in `index.json` today (61 projects after the two delistings). Tier 1 by runtime: content 45, wasm 13, shader 12, resourcepack 5, datapack 3.

Entries ranked from the facts in the manifest (HUD, GUI, keys, file dialog, desktop crates, shader hints) carry a specific reason. 86 entries have only a one-line description such as "A Horizon port of X" and were left at **B** for that reason.

## Tier 1: files that ship as they are

Ranked S to Skip, then by id. "In catalogue" = already listed today. Candidates not yet listed are the 17 in the last section.

### Tier 1, rank S (14)

| id | runtime | licence | in catalogue | why |
|---|---|---|---|---|
| clumps | wasm | MIT |  | passive XP-orb merging, no UI or input |
| coords_hud | wasm | MIT | yes | corner HUD, no input; text size in landscape on a 6.5 inch phone unverified |
| day_counter | content | MIT |  | day number on the action bar, no input |
| ender_undertow | datapack | MIT | yes | datapack, no UI or input |
| ender_undertow_resources | resourcepack | MIT | yes | resource pack (skin and sounds), no UI or input |
| flesh_to_leather | content | MIT |  | one furnace recipe |
| fps_overlay | wasm | MIT | yes | corner HUD, no input |
| guard_villagers | wasm | MIT | yes | village guards, no UI or input |
| kotost_skins | resourcepack | MIT | yes | swaps two default skins |
| netherstarrecipe | content | MIT | yes | one recipe |
| right_click_crops | wasm | MIT | yes | tap a crop to harvest and replant, no UI |
| salvage | content | MIT | yes | recycling recipes, no UI |
| silk_spawners | content | MIT | yes | silk touch picks up spawners |
| speedometer | wasm | MIT |  | corner HUD, no input |

### Tier 1, rank A (25)

| id | runtime | licence | in catalogue | why |
|---|---|---|---|---|
| additional_lights | content | MIT | yes | 80 plain lamps and torches, no UI; 1,548 block states, memory unverified on device |
| betterdeserttemples | content | LGPL-3.0-only | yes | worldgen structures, no UI or input; generation cost unverified on device |
| betterendisland | content | LGPL-3.0-only | yes | End island redesign, no UI or input; unverified on device |
| betterfortresses | content | LGPL-3.0-only | yes | Nether fortress redesign, no UI or input; unverified on device |
| betterjungletemples | content | LGPL-3.0-only | yes | worldgen structure, no UI or input; unverified on device |
| betteroceanmonuments | content | LGPL-3.0-only | yes | worldgen structure, no UI or input; unverified on device |
| betterstrongholds | content | LGPL-3.0-only | yes | worldgen structure, no UI or input; unverified on device |
| betterwitchhuts | content | LGPL-3.0-only | yes | worldgen structure, no UI or input; unverified on device |
| clickthrough | wasm | MIT |  | tap to use a container through its sign; the marker needs Sneak, which touch controls have |
| factory_blocks | content | MIT | yes | 49 decorative blocks, no UI |
| fluxxy_pvp | wasm | MIT | yes | HUD helpers (armour, food, counters); settings live in menus |
| gleaming_ores | resourcepack | MIT | yes | animated ore textures, no input; animation cost unverified on a Mali GPU |
| karak_house | content | MIT | yes | village houses and six drinks, no UI |
| mcwfences | content | MIT | yes | 150 fences and walls, no UI |
| mcwtrpdoors | content | MIT | yes | 179 trapdoors, no UI |
| mvs | content | LGPL-3.0-only |  | 160+ structures carried as worldgen, no UI; 2 MB, unverified on device |
| repurposed_structures | content | LGPL-3.0-only | yes | outposts and witch huts as worldgen, no UI; unverified on device |
| silentgems | content | MIT | yes | gems and ores plus worldgen, no UI; unverified on device |
| simplylight | content | MIT | yes | 160 light blocks, no UI |
| vastdepths | content | MIT | yes | metals, tools and armour, no UI |
| vastores | content | MIT | yes | metals, gems and alloys plus worldgen, no UI |
| vaststar | content | MIT | yes | crafting chain items, no UI |
| vastunify | content | MIT | yes | unifies other mods' metals, no UI |
| world_atlas | wasm | MIT | yes | minimap, world map and waypoints; needs touch key buttons for the map keys (M, J); landscape HUD size unverified |
| zoom | wasm | MIT | yes | hold-key zoom: one added touch key button; the mouse-wheel extra zoom has no touch path |

### Tier 1, rank B (19)

| id | runtime | licence | in catalogue | why |
|---|---|---|---|---|
| alvorada | shader | MIT |  | WGSL shader pack with own sky, bloom and refraction; unverified on device |
| cratedelight | content | MIT | yes | crates and bags for crops; may need Farmer's Delight (unverified); unverified on device |
| daybreak | shader | MIT | yes | shader pack that claims to be cheap on the GPU; unverified on device |
| emojiful_twemoji | resourcepack | CC-BY-4.0 | yes | :name: typed on the soft keyboard; chat completion popup unverified on touch |
| ender_undertow_focus | shader | MIT | yes | radial blur post effect; unverified on device |
| founders_journal | datapack | MIT | yes | optional quest datapack; quest screens unverified on touch |
| keystrokes | wasm | MIT | yes | shows WASD and mouse keys; whether touch controls drive those key states is unverified |
| lumina | shader | GPL-3.0 | yes | GPL shader with real-time shadows, water and 3D clouds; unverified on device |
| mcwdoors | content | MIT |  | 239 doors: atlas and memory use unverified on a 4 GB phone |
| mcwpaths | content | MIT |  | 315 blocks: atlas and memory use unverified on a 4 GB phone |
| montarc | shader | MIT | yes | shader pack with soft shadows, coloured light and water; unverified on device |
| nocturne | shader | MIT |  | dark shader with mist, shadows and blood moon; manifest budget is a desktop figure; unverified on device |
| petalveil | shader | MIT | yes | shader that keeps vanilla light and adds sky shadows; lighter than most, still unverified on device |
| regions_unexplored | content | MIT | yes | 71 biomes, 4.6 MB: worldgen and atlas cost unverified on device |
| scriptura_1 | datapack | MIT |  | Portuguese Bible datapack, 2 MB, niche; read through books |
| vanilla_horizon | shader | MIT | yes | keeps vanilla light and adds sunrises, water and rain; unverified on device |
| vastcompressed | content | MIT | yes | every block packed nine at a time (2 MB): atlas and memory unverified |
| vivid_horizon | shader | MIT | yes | volumetric clouds, water and rain shader; unverified on device |
| xtonesreworked | content | MIT | yes | 544 decorative blocks (34 families of 16): atlas and memory unverified |

### Tier 1, rank C (17)

| id | runtime | licence | in catalogue | why |
|---|---|---|---|---|
| arsenal | content | MIT | yes | assets only; needs the native Arsenal mod, which is not in the mirror Blockers: native Arsenal mod missing. |
| deepbore_quarry | content | MIT |  | assets only; needs the native Deepbore Quarry mod Blockers: native deepbore_quarry_native not loadable yet. |
| ends_delight | content | MIT | yes | dishes for Farmer's Delight; useless until that native mod loads Blockers: native Farmer's Delight (Tier 3). |
| finteredit | wasm | MIT |  | selection wand needs a file dialog for schematics and has no touch hotkeys Blockers: file dialog. |
| gravestone | content | MIT | yes | assets only for the native Gravestone mod Blockers: native Gravestone mod missing. |
| item_scroller | wasm | LGPL-3.0-only |  | driven by mouse wheel, drag and an I key; no touch path Blockers: mouse wheel, drag transfer. |
| kotost_gems | content | GPL-3.0-or-later | yes | gems for Kotost Skill Tree; needs that mod Blockers: native Kotost Skill Tree missing. |
| kotost_mage_items | content | MIT | yes | items for Kotost Mage; needs that mod Blockers: native Kotost Mage missing. |
| menu_panorama | resourcepack | MIT | yes | Meridian's launcher replaces Horizon's main menu, so the panorama is probably never shown |
| mifa | content | MIT |  | augment items for Industrial Foregoing; useless until that native mod loads Blockers: native Industrial Foregoing (Tier 3). |
| nethersdelight | content | LGPL-2.1-only | yes | dishes for Farmer's Delight; useless until that native mod loads Blockers: native Farmer's Delight (Tier 3). |
| oceansdelight | content | MIT | yes | dishes for Farmer's Delight; useless until that native mod loads Blockers: native Farmer's Delight (Tier 3). |
| projecte | content | MIT | yes | assets only for the native ProjectE mod, which is not in the mirror Blockers: native ProjectE missing. |
| trinketlantern | content | MIT | yes | lantern for the trinket slot; needs Trinkets equipment slots Blockers: owned inventory slots (trinket slot). |
| vastpacks | content | MIT | yes | assets only for the native Vast Backpacks mod Blockers: owned inventory slots (backpack). |
| voltz | content | MIT | yes | assets only for the native Voltz mod Blockers: native Voltz mod missing. |
| wayfarer_stones | content | MIT |  | assets only for the native Wayfarer Stones mod Blockers: native wayfarer_stones_native not loadable yet. |

### Tier 1, rank Skip (3)

| id | runtime | licence | in catalogue | why |
|---|---|---|---|---|
| solis_pbr | shader | MIT |  | PBR, 3D clouds, eclipses and caustics; far above an A14/A32 GPU budget |
| vivid_horizon_raytracing | shader | MIT | yes | ray-traced light and shafts; far above an A14/A32 GPU budget |
| zenith | shader | MIT | yes | PCSS shadows, volumetric light and PBR water; far above an A14/A32 GPU budget |

## Tier 2: mixin mods for curated `.mnbundle` packs

Pack column: one pack per licence group. Permissive mods can share the default pack; LGPL and GPL-3.0 mods stay opt-in in their own packs. Compile class is heavy for all of them.

### Tier 2, rank S (10)

| id | licence | bucket | pack | why |
|---|---|---|---|---|
| bebpm | CC0-1.0 | ALLOW-PERMISSIVE | default (permissive) | enchanting table range, mixin, passive |
| convenientnametags | Apache-2.0 | ALLOW-PERMISSIVE | default (permissive) | name tag rules, mixin, passive |
| craftingpad | MIT | ALLOW-PERMISSIVE | default (permissive) | portable crafting table, tap to open |
| grindenchantments | LGPL-3.0-or-later | COPYLEFT-LGPL | lgpl opt-in | grindstone moves enchantments, tap (LGPL) |
| more_chat_history | MIT | ALLOW-PERMISSIVE | default (permissive) | chat history size, passive |
| respectmytrims | LGPL-2.1-only | COPYLEFT-LGPL | lgpl opt-in | piglin trim rule, passive (LGPL) |
| skins_3d | MIT | ALLOW-PERMISSIVE | default (permissive) | 3D skin layers, no input; per-player render cost unverified on device |
| toocheap | MIT | ALLOW-PERMISSIVE | default (permissive) | anvil never too expensive, mixin, passive |
| universalbonemeal | MPL-2.0 | ALLOW-PERMISSIVE | default (permissive) | bone meal on more plants, tap |
| universalgraves | LGPL-3.0-only | COPYLEFT-LGPL | lgpl opt-in | grave on death, tap (LGPL) |

### Tier 2, rank A (10)

| id | licence | bucket | pack | why |
|---|---|---|---|---|
| easymagic | MPL-2.0 | ALLOW-PERMISSIVE | default (permissive) | enchanting table keeps its items, mixin, tap GUI |
| eternity_world_map | MIT | ALLOW-PERMISSIVE | default (permissive) | minimap and world map; needs touch key buttons for M, B, H, C, +/-; landscape HUD size unverified |
| flair | MIT | ALLOW-PERMISSIVE | default (permissive) | capes, hats, wings and pets chosen from a menu; per-player render cost unverified |
| gamma | MIT | ALLOW-PERMISSIVE | default (permissive) | one toggle key (G): one added touch key button |
| gyro | MIT | ALLOW-PERMISSIVE | default (permissive) | elytra banking; touch look drives it, gyro sensor input could follow |
| invisibleframes | MIT | ALLOW-PERMISSIVE | default (permissive) | sneak-use an item frame, touch has both |
| map_preview | MIT | ALLOW-PERMISSIVE | default (permissive) | map picture in tooltips and slots; tooltip needs a touch long-press (unverified) |
| mcaccel | CC0-1.0 | ALLOW-PERMISSIVE | default (permissive) | pumpkin faces and similar, mixin |
| universal_viewer | MIT | ALLOW-PERMISSIVE | default (permissive) | peek into maps, shulkers, bundles; needs hover or a held modifier: long-press path unverified |
| yungsbridges | LGPL-3.0-only | COPYLEFT-LGPL | lgpl opt-in | worldgen bridges, no UI (LGPL) |

### Tier 2, rank B (16)

| id | licence | bucket | pack | why |
|---|---|---|---|---|
| accurate_placement | MIT | ALLOW-PERMISSIVE | default (permissive) | hold-use repeats placement; hold is break in split touch controls: conflict unverified |
| big_nukes_native | MIT | ALLOW-PERMISSIVE | default (permissive) | real craters and fallout: heavy world and CPU load, unverified on device |
| client_seed_loader | MIT | ALLOW-PERMISSIVE | default (permissive) | far-terrain LODs on servers: memory use unverified on a 4 GB phone |
| createaddition | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of createaddition. |
| first_person_body | MIT | ALLOW-PERMISSIVE | default (permissive) | renders your body in first person; toggle key and cost unverified |
| freecam_plus | MIT | ALLOW-PERMISSIVE | default (permissive) | detached camera driven by WASD, Space, Shift and U: needs a joystick path, unverified |
| kotost_aura | MIT | ALLOW-PERMISSIVE | default (permissive) | screen takeover on damage, audio and visuals; niche |
| living_hands | MIT | ALLOW-PERMISSIVE | default (permissive) | animated first-person hands, mixin; render cost unverified |
| minimap_worldmap_waypoints_reworked | GPL-3.0-only | COPYLEFT-GPL3 | gpl3 opt-in | minimap and world map (GPL-3.0): keys M, N and mouse button; heavier than eternity_world_map |
| netfeez_aurora_lights | Apache-2.0 | ALLOW-PERMISSIVE | default (permissive) | dynamic held-light glow: GPU cost unverified on Mali |
| rreturn | GPL-3.0-only | COPYLEFT-GPL3 | gpl3 opt-in | checkpoint rewind on F6 to F8 (GPL-3.0): three touch key buttons |
| server_flags | MIT | ALLOW-PERMISSIVE | default (permissive) | country flags in the server list: depends on Meridian's server list UI, unverified |
| spider_man | MIT | ALLOW-PERMISSIVE | default (permissive) | web swinging and wall running need three key buttons and quick timing; unverified |
| storagedrawers | MIT | ALLOW-PERMISSIVE | default (permissive) | punch-to-take versus use-to-insert clash with split touch controls: unverified |
| tokimistoolshed | CC0-1.0 | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: Hammers, excavators, scythes, copper buckets and other tools. |
| trailgrid_maps | GPL-3.0-only | COPYLEFT-GPL3 | gpl3 opt-in | minimap and world map (GPL-3.0): 12 keys; heavier than eternity_world_map |

### Tier 2, rank C (8)

| id | licence | bucket | pack | why |
|---|---|---|---|---|
| blazematica | MIT | ALLOW-PERMISSIVE | default (permissive) | Litematica clone: file dialog for schematics and 14 keyboard-driven keys Blockers: file dialog; keyboard-driven menus. |
| elytraslot | LGPL-3.0-or-later | COPYLEFT-LGPL | lgpl opt-in | elytra in a trinket slot (LGPL) Blockers: owned inventory slots (trinket slot). |
| horizonmatica | MIT | ALLOW-PERMISSIVE | default (permissive) | Litematica clone: keyboard-driven schematic UI (14 keys), schematic file handling Blockers: keyboard-driven menus; schematic file picker. |
| mousewheelie | Apache-2.0 | ALLOW-PERMISSIVE | default (permissive) | scroll and middle-click item moves; no touch path Blockers: mouse wheel; middle click. |
| radiantgear | LGPL-3.0-or-later | COPYLEFT-LGPL | lgpl opt-in | worn glowing trinkets (LGPL) Blockers: owned inventory slots (trinket slot). |
| things | MIT | ALLOW-PERMISSIVE | default (permissive) | trinkets and gadgets for trinket slots; Caps Lock toggle Blockers: owned inventory slots (trinket slot). |
| trinkets | MIT | ALLOW-PERMISSIVE | default (permissive) | extra equipment slots opened with G: needs slot support in the inventory Blockers: owned inventory slots (equipment/trinket slots). |
| voice_chat | MIT | ALLOW-PERMISSIVE | default (permissive) | Simple Voice Chat client: microphone, Opus and push-to-talk keys (11 keys) Blockers: microphone capture; push-to-talk key. |

### Tier 2, rank Skip (2)

| id | licence | bucket | pack | why |
|---|---|---|---|---|
| fpvhorizon | GPL-3.0-only | COPYLEFT-GPL3 | gpl3 opt-in | FPV drone with Betaflight rates and 14 keys needs stick-style input (GPL-3.0) Blockers: stick-style input; 14 key bindings. |
| smwyg | MIT | ALLOW-PERMISSIVE | default (permissive) | needs a Ctrl+T chord over an item; no touch path Blockers: chord Ctrl+T. |

## Tier 3: non-mixin native mods for future individual `.so` files

Pack column is the licence group: copyleft mods stay opt-in and separate. Compile class is medium for all of them.

### Tier 3, rank S (14)

| id | licence | bucket | pack | why |
|---|---|---|---|---|
| accelerateddecay | GPL-3.0-only | COPYLEFT-GPL3 | gpl3 opt-in | leaf decay speed, passive (GPL-3.0) |
| appleskin_hzn | MIT | ALLOW-PERMISSIVE | default (permissive) | food and saturation HUD, no input, tiny |
| betterdays | LGPL-3.0-or-later | COPYLEFT-LGPL | lgpl opt-in | day length, passive (LGPL) |
| blockrunner | MPL-2.0 | ALLOW-PERMISSIVE | default (permissive) | passive speed on path blocks |
| cropsloverain | MIT | ALLOW-PERMISSIVE | default (permissive) | passive crop growth |
| durability | MIT | ALLOW-PERMISSIVE | default (permissive) | durability HUD, no input |
| fallingtrees | GPL-3.0-only | COPYLEFT-GPL3 | gpl3 opt-in | trees fall when cut, passive (GPL-3.0) |
| kidmode | GPL-3.0-or-later | COPYLEFT-GPL3 | gpl3 opt-in | friendly mobs, invulnerable player (GPL-3.0) |
| moredragoneggs | MIT | ALLOW-PERMISSIVE | default (permissive) | passive |
| preferredgamerules | MIT | ALLOW-PERMISSIVE | default (permissive) | new-world gamerules, no UI |
| rightclickharvest | MIT | ALLOW-PERMISSIVE | default (permissive) | tap a grown crop to harvest and replant, no UI |
| safespawn | CC0-1.0 | ALLOW-PERMISSIVE | default (permissive) | passive spawn fix |
| securecrops | MIT | ALLOW-PERMISSIVE | default (permissive) | passive, no trample |
| ukus_armor_hud | MIT | ALLOW-PERMISSIVE | default (permissive) | armour HUD, no input |

### Tier 3, rank A (38)

| id | licence | bucket | pack | why |
|---|---|---|---|---|
| accel_torch | MIT | ALLOW-PERMISSIVE | default (permissive) | right-click (tap) a torch to set speed; very high speeds can hurt phone CPU |
| ambientsounds | LGPL-3.0-only | COPYLEFT-LGPL | lgpl opt-in | ambient sound beds, passive; 2 MB (LGPL) |
| armorstatues | MPL-2.0 | ALLOW-PERMISSIVE | default (permissive) | sneak and use with an empty hand: touch has Sneak and use |
| auto_fishing | MIT | ALLOW-PERMISSIVE | default (permissive) | auto reel and recast; settings screen only |
| autologin | MIT | ALLOW-PERMISSIVE | default (permissive) | joins with a saved password; touch-friendly but stores a secret, security review first |
| bellsandwhistles | GPL-3.0 | COPYLEFT-GPL3 | gpl3 opt-in | decorative station blocks (GPL-3.0) |
| betterdungeons | LGPL-3.0-only | COPYLEFT-LGPL | lgpl opt-in | worldgen dungeons, no UI (LGPL) |
| bettermineshafts | LGPL-3.0-only | COPYLEFT-LGPL | lgpl opt-in | worldgen mineshafts, no UI (LGPL) |
| betterthanmending | GPL-3.0-only | COPYLEFT-GPL3 | gpl3 opt-in | sneak-use with XP: touch has both (GPL-3.0) |
| bibliocraft | MIT | ALLOW-PERMISSIVE | default (permissive) | decorative furniture, no UI |
| botanypots | LGPL-2.1-only | COPYLEFT-LGPL | lgpl opt-in | pot block GUI, tap (LGPL) |
| bridgingmod | MIT | ALLOW-PERMISSIVE | default (permissive) | tap in the air to bridge, no keys |
| carryon | LGPL-3.0-only | COPYLEFT-LGPL | lgpl opt-in | sneak and right-click to pick up blocks: touch has both (LGPL) |
| chathighlight | MIT | ALLOW-PERMISSIVE | default (permissive) | chat keyword colouring, passive |
| chattimestamps | MIT | ALLOW-PERMISSIVE | default (permissive) | chat stamps, passive; longer lines in landscape chat |
| comforts | LGPL-3.0-or-later | COPYLEFT-LGPL | lgpl opt-in | sleeping bags and hammocks, sneak and use (LGPL) |
| disenchanting_table | Unlicense | ALLOW-PERMISSIVE | default (permissive) | block GUI, tap |
| elevatorid | MIT | ALLOW-PERMISSIVE | default (permissive) | elevators on jump and sneak, which touch controls have |
| expandeddelight | MIT | ALLOW-PERMISSIVE | default (permissive) | crops and foods, no UI beyond blocks; needs Farmer's Delight |
| farmersdelight | MIT | ALLOW-PERMISSIVE | default (permissive) | cooking pot, stove and cutting board are tap GUIs; 2.5 MB, unverified on device |
| glassential | MIT | ALLOW-PERMISSIVE | default (permissive) | glass block variants, no UI |
| mythicupgrades | MIT | ALLOW-PERMISSIVE | default (permissive) | gems, ores and armour, no UI |
| obsidianequipmentrework | CC0-1.0 | ALLOW-PERMISSIVE | default (permissive) | obsidian tools and armour, no UI |
| pvp_music | CC0-1.0 | ALLOW-PERMISSIVE | default (permissive) | music during PvP, no UI; 19 MB download |
| repeatable_trial_vaults | MIT | ALLOW-PERMISSIVE | default (permissive) | passive |
| solcarrot | LGPL-2.1-only | COPYLEFT-LGPL | lgpl opt-in | food diversity tracking (LGPL) |
| sootychimneys | MIT | ALLOW-PERMISSIVE | default (permissive) | chimney smoke, passive |
| statuseffectbars | LGPL-3.0-or-later | COPYLEFT-LGPL | lgpl opt-in | HUD of status effects, no input (LGPL) |
| storagedelight | MIT | ALLOW-PERMISSIVE | default (permissive) | barrel-like furniture, tap |
| sushigocrafting | MIT | ALLOW-PERMISSIVE | default (permissive) | foods, no UI |
| tiab | MIT | ALLOW-PERMISSIVE | default (permissive) | time bottle, tap to use |
| timeformatter | MIT | ALLOW-PERMISSIVE | default (permissive) | turns <t:...> tags into times, passive |
| toolbelt | BSD-3-Clause | ALLOW-PERMISSIVE | default (permissive) | belt of tool stacks; the swap key needs a touch key button |
| torchmaster | MIT | ALLOW-PERMISSIVE | default (permissive) | torch rules, passive; no UI |
| vastspawners | MIT | ALLOW-PERMISSIVE | default (permissive) | spawner changes with items, tap |
| veinsweep | MIT | ALLOW-PERMISSIVE | default (permissive) | hold a trigger key (Shift) to chain-break: one added touch key button; chain breaking is CPU-heavy |
| whenchat | MIT | ALLOW-PERMISSIVE | default (permissive) | chat stamps, passive; overlaps chattimestamps |
| yungsextras | LGPL-3.0-only | COPYLEFT-LGPL | lgpl opt-in | scattered decoration, no UI (LGPL) |

### Tier 3, rank B (103)

| id | licence | bucket | pack | why |
|---|---|---|---|---|
| actuallyadditions | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: The Coal Generator and Crusher of Actually Additions, with working recipes, real |
| bhc | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of bhc. |
| bigreactors | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: Extreme Reactors' basic reactor and energizer: the mod's own simulation, fuel, w |
| buildinggadgets2 | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of buildinggadgets2. |
| bwncr | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of bwncr. |
| centered_crosshair | MIT | ALLOW-PERMISSIVE | default (permissive) | Meridian's crosshair is already centred; the effect is unverified |
| charginggadgets | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A charging station that burns fuel into a 1,000,000 FE buffer and charges the ga |
| chisel | GPL-2.0-only | COPYLEFT-GPL2 | gpl2 opt-in (never with GPL-3.0) | chisel tool GUI, 32 variants per block (GPL-2.0-only: never in a GPL-3.0 pack) |
| cloudglass | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of cloudglass. |
| clutter | MIT | ALLOW-PERMISSIVE | default (permissive) | 5 MB of furniture models; sit action needs a touch path; unverified |
| compactmachines | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of compactmachines. |
| constructionstick | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of constructionstick. |
| continuity | LGPL-3.0-only | COPYLEFT-LGPL | lgpl opt-in | connected textures: render cost unverified (LGPL) |
| create_hypertube | Apache-2.0 | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: Ride a hypertube from an entrance to its far mouth, at the jar's own travel spee |
| deepbore_quarry_native | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A machine that digs a square pit down to bedrock on furnace fuel and fills a che |
| dimstorage | AGPL-3.0-only | COPYLEFT-AGPL | agpl opt-in | frequency-linked chests (AGPL-3.0) |
| dynamictrees | MIT | ALLOW-PERMISSIVE | default (permissive) | growing trees are world-heavy; slice 1, unverified on device |
| dysoncubeproject | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Dyson-sphere ray receiver: place the controller where its 3x6x3 shell fits and |
| emojiful | MIT AND CC-BY-4.0 | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: :short_name: in chat shows the emoji (Twemoji). |
| ender_undertow_cinematic | MIT | ALLOW-PERMISSIVE | default (permissive) | forces the camera toward the Enderman scream: motion sickness risk, unverified |
| enderio | Unlicense | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of enderio. |
| enderstorage | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of enderstorage. |
| enhancedvisuals | LGPL-3.0-only | COPYLEFT-LGPL | lgpl opt-in | blood, heartbeat and screen overlays (4.9 MB, heavy_render hint) (LGPL) |
| eternal_starlight | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A port of Eternal Starlight for Horizon, slice 1: the Starlight dimension exists |
| evilcraft | CC-BY-4.0 | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of evilcraft. |
| extended_industrialization | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of extended_industrialization. |
| extradisks | Apache-2.0 | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of extradisks. |
| fluxnetworks | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of fluxnetworks. |
| framedblocks | LGPL-3.0-only | COPYLEFT-LGPL | lgpl opt-in | framed blocks with a hammer GUI (LGPL) |
| functionalstorage | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of functionalstorage. |
| gateways | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A port of Gateways to Eternity for Horizon: a gate pearl opens a gateway, the ga |
| gmut | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of gmut. |
| gtceu | LGPL-3.0 | COPYLEFT-LGPL | lgpl opt-in | unverified on device; the entry gives no mobile detail: The steam chain: a solid boiler, a steam turbine and an electric macerator. |
| hostilenetworks | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of hostilenetworks. |
| iceandfire | LGPL-3.0-or-later | COPYLEFT-LGPL | lgpl opt-in | dragons: large models and animation cost, unverified (LGPL) |
| imfast | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: Removes Minecraft's server-side player and elytra movement limits. |
| industrialforegoing | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of industrialforegoing. |
| industrialforegoingsouls | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of industrialforegoingsouls. |
| industrialization_overdrive | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of industrialization_overdrive. |
| integratedcrafting | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A port of Integrated Crafting for Horizon: a Crafting Interface block that accep |
| integrateddynamics | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of integrateddynamics. |
| integratedtunnels | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of integratedtunnels. |
| ironjetpacks | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of ironjetpacks. |
| itemtooltip | MIT | ALLOW-PERMISSIVE | default (permissive) | extra tooltip lines; touch has no hover so the tooltip path is unverified |
| justdirethings | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of justdirethings. |
| laserbridges | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of laserbridges. |
| laserio | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of laserio. |
| little_big_redstone | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A microchip block that runs redstone logic on its circuit board. |
| living_camera | MIT | ALLOW-PERMISSIVE | default (permissive) | camera lean and sway, tuned for a mouse; comfort unverified |
| measurements | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of measurements. |
| mekanism | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: The Energized Smelter, Enrichment Chamber, Basic Energy Cube and Universal Cable |
| mekanismcovers | MPL-2.0 | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of mekanismcovers. |
| mekanismgenerators | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: Heat generator and the graphite/lava energy chain from Mekanism: Generators, wit |
| mekanismtools | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: 72 Mekanism: Tools items  tools, paxels, armour and shields in six materials. |
| mekmm | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of mekmm. |
| minecolonies | GPL-3.0-only | COPYLEFT-GPL3 | gpl3 opt-in | colony GUIs are large and many (GPL-3.0); unverified on device |
| mininggadgets | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A laser mining gadget that clears a plane of blocks for FE, with its upgrade dat |
| modern_industrialization | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of modern_industrialization. |
| moderndynamics | LGPL-3.0-only | COPYLEFT-LGPL | lgpl opt-in | unverified on device; the entry gives no mobile detail: The item pipe and extractor attachment: 4 items every 40 ticks between inventori |
| modularrouters | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of modularrouters. |
| morered | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of morered. |
| mysticalagradditions | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of mysticalagradditions. |
| mysticalagriculture | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: The inferium crop and essence loop: grow crops on farmland, harvest essence, cra |
| naturesaura | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of naturesaura. |
| neovitae | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of neovitae. |
| occultism | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of occultism. |
| occultism_horizon | MIT AND CC-BY-3.0 | ALLOW-PERMISSIVE | default (permissive) | rituals and spirits, 769 KB, UI keys only for menus; unverified on device |
| oritech | CC0-1.0 | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of oritech. |
| pneumaticcraft | GPL-3.0-only | COPYLEFT-GPL3 | gpl3 opt-in | unverified on device; the entry gives no mobile detail: A Horizon port of pneumaticcraft. |
| pocketstorage | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of pocketstorage. |
| powah | LGPL-3.0-only | COPYLEFT-LGPL | lgpl opt-in | unverified on device; the entry gives no mobile detail: The starter Furnator, Energy Cell and Energy Cable: generation, storage and FE t |
| quarryplus | LGPL-3.0-only | COPYLEFT-LGPL | lgpl opt-in | unverified on device; the entry gives no mobile detail: An FE-powered Quarry that mines a bounded 33 shaft and collects the drops, porte |
| rangedpumps | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of rangedpumps. |
| redstonepen | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of redstonepen. |
| refinedstorage | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of refinedstorage. |
| refinedstorage_quartz_arsenal | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: Refined Storage's two wireless crafting grid items, carried to 26.3 with 18 loca |
| refinedtypes | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: An add-on for Refined Storage that stores FE, Source and Souls: storage blocks, |
| restrictions | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of restrictions. |
| rftoolsbase | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of rftoolsbase. |
| rftoolsbuilder | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: RFTools Builder for Horizon: the Builder block and its shape cards. A card carri |
| rftoolspower | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of rftoolspower. |
| rftoolsstorage | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: Modular storage: a module block holding 6,400 items, sealed until locked. |
| rftoolsutility | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: The RFTools tank: 32,000 mB of one fluid, filled and drained with a bucket. |
| rootsclassic | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: The three Roots Classic herbs, the jar's herb-forage table, and the food, effect |
| securitycraft | MIT | ALLOW-PERMISSIVE | default (permissive) | keypads and reinforced doors, tap GUIs; unverified on device |
| sfm | MPL-2.0 | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of sfm. |
| silentgear | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: Assemble a pickaxe from a blueprint, head and rod; its stats fold the material p |
| simplebackups | Apache-2.0 | ALLOW-PERMISSIVE | default (permissive) | scheduled world backups: phone storage and I/O cost unverified |
| sound_physics_remastered | GPL-3.0-only | COPYLEFT-GPL3 | gpl3 opt-in | audio ray casting CPU cost unverified on a phone (GPL-3.0) |
| stepcrafter | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of stepcrafter. |
| techreborn | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: Solid Fuel Generator, Copper Cable and Electric Furnace, with the jar's own ener |
| theurgy | MIT AND CC-BY-SA-4.0 | ALLOW-PERMISSIVE | default (permissive) | alchemy mod with many machines; MIT code with CC-BY-SA-4.0 assets (allowed, mirrored unchanged) |
| toms_storage | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: Join chests into one network and reach it all from a storage or crafting termina |
| transfer_labels | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of transfer_labels. |
| twinsession | CC0-1.0 | ALLOW-PERMISSIVE | default (permissive) | CC0 port with no description in the entry; unverified |
| undergarden | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: The Undergarden's ceiling dimension for Horizon: the level undergarden:undergard |
| universalgrid | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of universalgrid. |
| vastadventures | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: Loot with rarities and affixes, gems and sockets, bosses, elites, rogue spawners |
| vastenchanting | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: An enchanting table that reads its shelves and goes past max levels, tomes for t |
| vastrifts | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: Rifts that bring waves of mobs, stronger wave by wave, and rewards for beating t |
| wayfarer_stones_native | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: Place stones around your world, activate them, and travel between the ones you k |
| wstweaks | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A Horizon port of wstweaks. |
| xnet | MIT | ALLOW-PERMISSIVE | default (permissive) | unverified on device; the entry gives no mobile detail: A controller, its cable network and an item channel that moves one item per ten |

### Tier 3, rank C (9)

| id | licence | bucket | pack | why |
|---|---|---|---|---|
| artifacts | MIT | ALLOW-PERMISSIVE | default (permissive) | artifacts mod wears items in curio slots (assumed from upstream; the entry gives no detail) Blockers: owned inventory slots (curio slots). |
| data_exporter | MIT | ALLOW-PERMISSIVE | default (permissive) | exports files to the user's computer through a file dialog; little value on a phone Blockers: file dialog. |
| earshot | MIT AND BSD-3-Clause | ALLOW-PERMISSIVE | default (permissive) | proximity voice: needs microphone capture and Windows-only dependencies were listed (probably cfg-gated) Blockers: microphone capture; push-to-talk key. |
| incontrol | MIT | ALLOW-PERMISSIVE | default (permissive) | JSON rule files edited by hand by a pack author |
| macro_keys | MIT | ALLOW-PERMISSIVE | default (permissive) | keys that send chat lines; the touch key editor already covers this |
| sophisticatedcore | GPL-3.0-only | COPYLEFT-GPL3 | gpl3 opt-in | backpacks and storage with upgrades, 1.5 MB (GPL-3.0) Blockers: owned inventory slots (backpack). |
| subsense | MIT | ALLOW-PERMISSIVE | default (permissive) | lower mouse sensitivity; touch look has its own sensitivity |
| vastbackpacks | MIT | ALLOW-PERMISSIVE | default (permissive) | backpacks with 18 to 54 slots Blockers: owned inventory slots (backpack). |
| vasttweaks | MIT | ALLOW-PERMISSIVE | default (permissive) | KubeJS-style scripts for pack authors; no player-facing use on a phone |

### Tier 3, rank Skip (4)

| id | licence | bucket | pack | why |
|---|---|---|---|---|
| crashutilities | MIT | ALLOW-PERMISSIVE | default (permissive) | server-admin commands, no player value on a phone client |
| dynamicfps | MIT | ALLOW-PERMISSIVE | default (permissive) | drops frame rate when the window loses focus; Android already suspends the app |
| skinsrestorer | GPL-3.0-only | COPYLEFT-GPL3 | gpl3 opt-in | server-side skin restore (GPL-3.0) |
| vmp_fabric | MIT | ALLOW-PERMISSIVE | default (permissive) | server-side networking optimisation, no client value |

### Pack rules

- GPL-2.0-only and GPL-3.0 code never go in the same pack. The only GPL-2.0-only mod is `chisel` (Tier 3), which would sit in its own pack.
- LGPL, GPL and AGPL native mods are opt-in, each group in its own pack, never in a permissive default pack. A GPL pack must also publish its matching source.
- Mixin mods that patch the same engine function can conflict inside one pack. This has not been checked; the first `.mnbundle` is permissive and small.
- `theurgy` (MIT code, CC-BY-SA-4.0 assets) is allowed: it is mirrored unchanged, which meets share-alike.

## Cannot legally port or redistribute

Blocked: All Rights Reserved, any custom `LicenseRef-*`, CC-BY-NC*, CCPL, a missing licence, and anything the Sunrise team wrote (PolyForm Shield, ideas only).

| id | licence | reason |
|---|---|---|
| abelha_skull | All Rights Reserved | All Rights Reserved: no redistribution right. |
| botania | LicenseRef-Botania-License | custom licence LicenseRef-Botania-License. |
| computercraft | CCPL-1.0 | CCPL-1.0: custom/non-OSI. |
| fluxxy_shader | LicenseRef-Chocapic13-Shaders | custom licence LicenseRef-Chocapic13-Shaders. |
| galaxy_sky | CC-BY-NC-SA-4.0 | CC-BY-NC-SA-4.0: non-commercial. Delisted 2026-12-06; not revoked, installed copies keep working. |
| inventory_blur | CC-BY-NC-4.0 | CC-BY-NC-4.0: non-commercial. |
| jade_horizon | CC-BY-NC-SA-4.0 | CC-BY-NC-SA-4.0: non-commercial. Delisted 2026-12-06; not revoked, installed copies keep working. |
| learnordie | LicenseRef-All-Rights-Reserved | All Rights Reserved: no redistribution right; custom licence LicenseRef-All-Rights-Reserved. |
| minelights | CC-BY-NC-SA-4.0 | CC-BY-NC-SA-4.0: non-commercial. |
| useful_stuff | LicenseRef-Useful-Stuff-Horizon | All Rights Reserved: no redistribution right; custom licence LicenseRef-Useful-Stuff-Horizon. |
| sunrise_controllers | PolyForm-Shield-1.0.0 | Sunrise team authored: ideas only, never code or binaries. Not in the Horizon mirror; listed for completeness. |
| sunrise_inventory | PolyForm-Shield-1.0.0 | Sunrise team authored: ideas only, never code or binaries. Not in the Horizon mirror; listed for completeness. |
| sunrise_video_plus | PolyForm-Shield-1.0.0 | Sunrise team authored: ideas only, never code or binaries. Not in the Horizon mirror; listed for completeness. |

Already decided and not blocked: `theurgy` (MIT AND CC-BY-SA-4.0), and the four Horizon-team MIT mods (`coords_hud`, `fps_overlay`, `keystrokes`, `zoom`).

## Benchmark sample (pending)

Eight mods that span the cases. The compile benchmark (clean and incremental build time with `tools/meridian_native_build.py`, a cached `CARGO_TARGET_DIR`, and the failure mode for anything that does not build for `aarch64-linux-android`) waits for two things: Meridian's first device-verified `.mnbundle` (AppleSkin first, then Universal Viewer and 3D Skins) and a free build slot (one heavy job at a time on the shared target dir).

| id | kind | licence | tier / rank / compile | why this one |
|---|---|---|---|---|
| additional_lights | content | MIT | 1 / A / none | no compile: baseline for install size and load time |
| speedometer | wasm, candidate | MIT | 1 / S / fast | wasm build against the 0.2 SDK; archive has no source, so the first step is finding it |
| zoom | wasm, rebuilt | MIT | 1 / A / fast | source is in `sources/zoom`: the one wasm build that can be timed today without any lookup |
| appleskin_hzn | native, no mixins | MIT | 3 / S / medium | the plan's first device test; small HUD mod |
| farmersdelight | native, no mixins | MIT | 3 / A / medium | largest common dependency (2.5 MB); three catalogue entries wait on it |
| universal_viewer | native, mixins | MIT | 2 / A / heavy | plan's second `.mnbundle` target; modifiers and tooltips |
| skins_3d | native, mixins | MIT | 2 / S / heavy | plan's third target; 16 KB, a render-side mixin |
| eternity_world_map | native, mixins | MIT | 2 / A / heavy | bigger mixin mod with HUD and many keys: shows how the cost grows |

Results go into the `benchmark` field of `catalog-triage.json` (null until then).

## 17 new Tier 1 candidates

Allowed licence, not yet in the catalogue. None is listed yet: listing needs a release asset on `10yukine/meridian-mods` (publishing) and the index generator (cargo), both waiting for the user.

**Mod API check.** The current mod API is `0.2`. `api` was read from each archive's `horizon-mod.toml` (`horizon-shaders.toml` for shaders). All 16 mod, shader and content candidates say `0.2`, so **no candidate is stale and none needs a rebuild from source for the API**. `scriptura_1` is a plain data pack with no API field. Two caveats: the `clumps` archive has no Rust source, so it cannot be rebuilt if the API moves; and the wasm files were built with toolchain 1.99.1, the same pin as Meridian's.

**Each needs** (before listing): an icon (PNG in `icons/<id>.png`; six archives carry an `icon.png` (or a pack icon) to reuse), a working source URL, the licence text (from the archive, or `LICENSES/` where the archive has none), and a release asset. For `day_counter`, `deepbore_quarry`, `flesh_to_leather`, `mcwdoors`, `mcwpaths`, `mvs`, `scriptura_1` and `wayfarer_stones` the authors' release files are gone, so the only copy is the mirrored file (SHA-256 verified).

| id | runtime | licence | rank | api | icon in archive | source URL | ready? | needs |
|---|---|---|---|---|---|---|---|---|
| speedometer | wasm | MIT | S | 0.2 | yes | https://github.com/abuzar310/horizon-mod-ports/tree/main/mods/speedometer | ready | nothing but publishing |
| alvorada | shader | MIT | B | 0.2 | yes | https://github.com/Fooyer/alvorada (unconfirmed: found by search, not stated in the mod) | ready | nothing but publishing |
| nocturne | shader | MIT | B | 0.2 | yes | https://github.com/mikolajlabuda17-lang/nocturne (unconfirmed: found by search, not stated in the mod) | ready | nothing but publishing |
| scriptura_1 | datapack | MIT | B | n/a | yes | https://github.com/JRMcodegit/Scriptura-B-blia-Cat-lica-para-Minecraft | ready | nothing but publishing |
| solis_pbr | shader | MIT | Skip | 0.2 | yes | https://github.com/mikolajlabuda17-lang/solis-pbr (unconfirmed: found by search, not stated in the mod) | ready | nothing but publishing |
| clumps | wasm | MIT | S | 0.2 | no | https://github.com/jaredlll08/Clumps | not ready | icon; Horizon wasm port source not located (archive has no src/); upstream link is the Java original |
| day_counter | content | MIT | S | 0.2 | no | https://github.com/CGRLabs/day-counter | not ready | icon; LICENSES/MIT.txt (archive has no licence file) |
| flesh_to_leather | content | MIT | S | 0.2 | no | https://github.com/CGRLabs/flesh-to-leather | not ready | icon; LICENSES/MIT.txt |
| clickthrough | wasm | MIT | A | 0.2 | no | https://github.com/RaggedyBlueBox/horizon-clickthrough (unconfirmed: found by search, not stated in the mod) | not ready | icon |
| mvs | content | LGPL-3.0-only | A | 0.2 | no | https://github.com/AdLf0208/mvs | not ready | icon; maintainer approval: manifest says "for local use only" |
| mcwdoors | content | MIT | B | 0.2 | no | https://github.com/AdLf0208/mcwdoors | not ready | icon; maintainer approval: manifest says "local-only until the maintainer approves publishing" |
| mcwpaths | content | MIT | B | 0.2 | no | https://github.com/AdLf0208/mcwpaths | not ready | icon; LICENSES/MIT.txt; maintainer approval: manifest says "for local use only" |
| deepbore_quarry | content | MIT | C | 0.2 | no | https://github.com/Bioneisme/deepbore-quarry | not ready | icon; LICENSES/MIT.txt; native deepbore_quarry_native (assets only: list only together with it) |
| finteredit | wasm | MIT | C | 0.2 | no | https://github.com/sinvides/finteredit (unconfirmed: found by search, not stated in the mod) | not ready | icon; file dialog engine blocker (rank C) |
| item_scroller | wasm | LGPL-3.0-only | C | 0.2 | yes | https://github.com/caskh/item-scroller | not ready | LGPL-3.0: ship a source link; rank C (wheel and drag, no touch path) |
| mifa | content | MIT | C | 0.2 | no | https://github.com/AdLf0208/mifa (unconfirmed: found by search, not stated in the mod) | not ready | icon; native industrialforegoing (Tier 3): assets only |
| wayfarer_stones | content | MIT | C | 0.2 | no | https://github.com/Bioneisme/wayfarer-stones | not ready | icon; LICENSES/MIT.txt; native wayfarer_stones_native (assets only: list only together with it) |

5 of 17 are ready apart from publishing; 12 need something first. Source URLs for `alvorada`, `nocturne`, `solis_pbr`, `clickthrough`, `finteredit` and `mifa` were found by searching GitHub for the manifest author and are not named in the archives: confirm each is the author's own repository before listing. `solis_pbr` is ready to list but ranked Skip (too heavy for the target phones); `item_scroller` is LGPL-3.0 and ranked C.
