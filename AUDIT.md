# Tier 0.5 v1.0.4 — route audit (2026-12-01)

## Source checks

- [x] 33 original step titles unchanged; 114 distinct accept/turn-in quest IDs unchanged.
- [x] 72 class/faction exchange branches: 18 combinations per exchange stage, no duplicate combinations.
- [x] 16 mutually exclusive accepts in four sets of four, confirmed Polestar either semantics.
- [x] All explicit coordinates marked live; no explicit Era flags remain.
- [x] Corrected or identified outdoor route targets: Anthion bridge, Stratholme service/main entrances, Dire Maul approach, Scholomance; added explicit Bodley, Ysida and Valthalak spirit NPC IDs.
- [x] Corrected Ring of Law banner timing; added warnings about duplicate armor, ectoplasm range/fuel, vendor pricing, key access, dungeon group sizes.
- [x] Added Jeering Spectre's Essence collection tracking (22224); retained generic completion for remaining materials.
- [x] Preserved Spanish catalog; extended it for edited instructions.
- [ ] Run official compiler and strict Spanish key validation on this commit.
- [ ] Verify Anthion 31.0,12.8 in game. Current Wowhead guide reports this location; several community databases report 26.1,11.3. The player's screenshot supports a mismatch but does not provide exact NPC coordinates.
- [ ] Verify city NPC coordinates and all outdoor farm pins in the live client. Wowhead and inherited community records disagree for several zones; do not indiscriminately change all pins.
- [ ] Verify specific instance portal placement and travel inside dungeons, especially Dire Maul wings (new pins are common outdoor approach points).
- [ ] Verify the 56 Forever quest IDs missing in the old compiler data; do not substitute Classic IDs based only on a title match. Current ForeverDB has both new and old records.
- [ ] Investigate quest 8947 showing ready in Questie but accept in Polestar. Check exact quest ID from the live quest log, current guide revision, and Polestar quest state. No unsupported tracking workaround applied.
- [ ] Verify Ash of Asharell (279415) objective with updated compiler data. The live quest requires it; earlier compiler data still references Cinder of Cynders, so the generic completion is retained to avoid an invalid quest objective.
- [ ] Playtest all four stages for both factions, a hybrid class, an alternate Bodley branch, and English/esMX/esES. Check every turn-in and progress when resuming a partially completed chain.

## Player feedback
Stand at the correct location, type /polestar where, and send the output plus quest title and screenshot. For the tracking issue run /run print(C_QuestLog.IsOnQuest(8947), C_QuestLog.IsQuestFlaggedCompleted(8947)) and report the two values.

## Sources
- https://www.wowhead.com/forever/guide/tier-05-dungeon-set-2-quest-locations-rewards
- https://www.wowhead.com/forever/guide/dungeons-overview-locations-details
- https://www.method.gg/wow-forever/dungeon-tier-sets-and-full-tier-dungeon-set-quest-chain-guide-in-wow-forever
- https://questing.wiki/wow-forever/quests/8947/
- https://questing.wiki/wow-forever/npcs/16033/
- https://questing.wiki/wow-forever/npcs/16073/
- https://www.foreverdb.app/en/forever/quests/8961/three-kings-of-flame
- https://polestar.guide/docs/authors/guide-format

## Follow-up player report — 2026-12-01

The v1.0.4 imported guide still routes The Challenge turn-in east of Anthion's quest marker. Revert the 31.0,12.8 waypoint to 26.1,11.3 **live**, consistent with multiple Forever NPC/quest records and the screenshot. Confirm in game before marking this fixed. No unrelated waypoint edits in this patch.
