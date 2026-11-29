# Tier 0.5 — WoW Forever

By **JazzInMyPants**. A Polestar community guide for the complete Dungeon Set 2 quest chain, stages 1–4, all nine classes and both factions. Includes class-specific exchanges, specialization guidance and alternate Lord Valthalak quests.

## Status

Version 1.0.0 compiled with no errors and 351 warnings. Version 1.0.1 eliminated 183 navigation-related warnings but introduced a compiler error and a related item-objective warning. Version 1.0.2 fixes that objective and awaits official compiler validation and full in-game testing; see [CHANGELOG.md](CHANGELOG.md). Some Forever-specific quest IDs remain absent from Polestar's reference data. Navigation is handled by Polestar; no guarantee of optimal routing.

## Publish

Pack ID: `tier05`. Create a publish token in Polestar Studio and save it as the GitHub Actions repository secret `POLESTAR_TOKEN`. Do not commit tokens. The workflow uploads source on a version tag matching `pack.json` (e.g. `v1.0.0`). Review the build report before making the listing public.

For future releases, increment the pack version and guide version when appropriate, commit, and push a matching tag. See https://polestar.guide/docs/authors for authoring and publishing guidance.

## License

CC0-1.0 for original guide text only; game names and game content belong to their respective owners. This is an unofficial community project.

## Spanish / Español

The guide's original English route stays unchanged. The shared Spanish catalog is [`translations/es.json`](translations/es.json), covering both esMX and esES. GitHub Actions generates native `locales/esMX/` and `locales/esES/` files from Forge templates and reports unmatched keys before publishing. The preview workflow is separate from the publishing secret; a release tag refuses incomplete or invalid locale files. Some custom game names remain in English where client data is unavailable.

La guía incluye las cuatro etapas del Tier 0.5, las nueve clases y ambas facciones. El catálogo de español neutro se prepara para clientes esMX y esES sin cambiar las misiones, las coordenadas ni el progreso. El resultado debe validarse con el compilador oficial y probarse dentro del juego.
