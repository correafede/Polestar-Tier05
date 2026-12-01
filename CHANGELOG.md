# v1.0.5 — Anthion correction, sequential quest gates and walkthrough audit

- Player screenshot of The Challenge turn-in shows the 31.0,12.8 destination east of the actual quest marker. Restore 26.1,11.3 in the live Forever map frame for all 27 Anthion-related goals, consistent with multiple Forever databases and the screenshot's approximate map geometry.
- Preserve quest IDs, class/faction filters, all 33 steps, 353 goals and Spanish text. Internal guide revision 8.
- Expanded all 33 step tips with practical quest instructions in English and Spanish; corrected the timed Stratholme requirement and added source-based farming and boss advice.
- Added prerequisite gates to later acceptance steps to reduce premature quest recommendations. Removed individual goal group fields for older importer compatibility, retaining group recommendations in text.
- Internal revision 9. Exact in-game NPC position, sequential progression, translation coverage and compiler output remain to be tested; no other coordinates changed.

References: https://questing.wiki/wow-forever/quests/9015/ ; https://azeroth.wiki/forever/map/eastern-plaguelands/anthion-harmon ; https://bindonforever.com/npc/16016

# v1.0.4 — Route audit and Forever map coordinate corrections

- Correct 26 Anthion Harmon waypoints in Eastern Plaguelands (26.1, 11.3) from Era to live map coordinates, following player feedback and Forever quest data.
- Correct 44 Bodley waypoints in Burning Steppes (32.3, 25.8) to the live frame, matching the published Forever map location.
- Point Dead Man's Plea completion to Stratholme's Service Gate (41.5, 17.3), rather than Anthion's position.
- Point the Jarien and Sothos objectives (8968 and 8991) to the main gate (26.1, 10.4).
- Keep all quest IDs, 33 steps, class/faction filters, authored text, Spanish catalog and guide ID unchanged. Internal revision 6 supersedes previous test import revision 5.
- Follow-up audit: use launch-era Wowhead bridge and dungeon approach coordinates; annotate group sizes and missing NPC identities; improve encounter, shopping and duplicate armor instructions; add Jeering Spectre's Essence tracking. Internal revision 7 supersedes 6. See [AUDIT.md](AUDIT.md) for remaining live checks and source conflicts.
- Official compiler and in-game navigation confirmation pending. No changes to automatic quest acceptance logic.

References: https://questing.wiki/wow-forever/quests/8947/ ; https://foreverdb.net/quests/burning-steppes ; https://wowbocho.com/forever/dungeon/strat-service/ ; https://wowbocho.com/forever/dungeon/strat-main/ ; https://polestar.guide/docs/authors/guide-format

# v1.0.3 — Spanish localization (esMX / esES)

- Added neutral Spanish translations for all 33 step titles, 120 unique instructions/tips, quest and item label fallbacks, and pack metadata (207 catalog entries).
- Use the official Forge i18n sync/check commands to derive native locale keys from the current guide; preserve exact game-name tokens and keep English as the normal fallback.
- Generate locale files on GitHub Actions using Polestar v0.4.3.1 and public reference data. The separate preview job reports gaps; a tag-triggered release requires all generated entries to be translated and pass Forge checks before the upload job can run.
- Package only the generated Spanish locale data files, not the Python tooling or translation catalog. Preserve the existing English guide, identifiers, navigation and hotfix.
- Public reference data may differ from Polestar's website build, so official build validation and in-game Spanish review remain required. Unverified custom item/quest names may remain in English for searchability.

# v1.0.2 — Fel Elemental Rod compiler hotfix

- Replace the invalid `complete ... npc` goal for A Shifty Merchant with `collect 21939 ... quest 8928.1 x1`, keeping the live waypoint.
- Preserve all quest IDs, class and faction filters and 33 step titles.
- v1.0.1 compiler report: 1 error, 169 warnings. All 151 zone warnings and 32 previous missing-location warnings disappeared. The two new diagnostics concern the same Fel Elemental Rod goal and are addressed by this patch. The 168 missing quest-data warnings remain unresolved; official recompilation and in-game tests are pending.
- Spanish localization deferred until the hotfix passes compilation.

# v1.0.1 — Navigation and build-warning cleanup

- Preserve guide ID `tier05/tier-05`, all 33 step titles, and all 72 class/faction exchange quest IDs.
- Declare the zones visited by the route. Explicit goal maps remain for cross-zone and faction-specific destinations.
- Add quest-objective collection goals and explicit farm/delivery/entrance points for all 32 previously flagged completion lines. Add further dungeon approach points where documented.
- Separate the three ectoplasm objectives; add Magma Lord Bokk, the component farms, Bloodkelp, and Blackrock Bracers.
- Keep the confirmed Forever Vi'el position (58.9, 78.4) and specify NPC 16015.
- Keep `either` for the mutually exclusive Bodley alternatives, whose downstream objectives apply only to the chosen quest (Polestar pack format 11).
- Three Kings of Flame: use the live Forever Executor Asharell location, not the stale Duke of Cynders objective; use generic completion for the changed third objective until Polestar's data catches up.

## Validation and remaining work

Source-level checks: 33 steps and all accept/turn-in quest IDs retained; every explicit waypoint map is declared somewhere in the guide; all 32 original no-place warnings have a targeted edit. These checks do not replace the official compiler. Some points are dungeon approaches rather than indoor boss coordinates; travel routing is determined by Polestar and still requires an in-game test.

The 168 missing-data warnings refer to 56 distinct quest IDs. The compiler's missing record is not proof of a wrong ID. Public ForeverDB records corroborate some class exchanges, including 84147, 84151, 84153, 84154, 84163, 84171, 84179, 84187, 84195, 84203, 84176, 84208, 97447, 97448 and 97450. The entire class/faction mapping still needs independent verification or in-game reports. No unverified ID has been substituted. Keep the release unlisted pending review of the v1.0.1 compiler report.

Sources (game facts, paraphrased):
- https://polestar.guide/docs/authors/guide-format
- https://foreverquestlog.com/quests/8921/
- https://foreverquestlog.com/quests/8924/
- https://foreverquestlog.com/quests/8925/
- https://foreverquestlog.com/quests/8949/
- https://foreverquestlog.com/quests/8961/
- https://foreverquestlog.com/quests/8962/
- https://foreverquestlog.com/quests/8963/
- https://foreverquestlog.com/quests/8964/
- https://foreverquestlog.com/quests/8965/
- https://foreverquestlog.com/quests/8970/
- https://foreverquestlog.com/quests/8994/
- https://www.zockify.com/forever/tier-0-5/
- https://azeroth.wiki/forever/map/silithus/stonelash-scorpid
- https://azeroth.wiki/forever/map/winterspring/vi-el
- https://bindonforever.com/npc/270451
- https://www.foreverdb.app/en/forever/quests/84147/an-earnest-proposition
- https://www.foreverdb.app/en/forever/quests/84163/just-compensation
- https://questing.wiki/wow-forever/dungeons/scholomance/
- https://questing.wiki/wow-forever/dungeons/blackrock-depths/
