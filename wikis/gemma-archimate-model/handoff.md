# Handoff

Overdracht naar de volgende Sessie (2026-12-19). Wordt bij elke overdracht overschreven. De regels staan in AGENTS.md en de skills; dit bestand verwijst naar de commits, het plan en de todo.

## GGM 3.0.0 als GEMMA-GGM-model: blok 4 klaar, export akkoord (2026-12-19)

- Plan: [plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md](plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md), sectie *Stand na blok 4*.
- Gebouwd en getest: conventie versie 2 in `~/ai/skills/archimate/archimate-export` (eigen commit in `~/ai`), `tools/gemma_ggm_export.py`, de referentieregel in `tools/archimate_export.py`, de skill `gemma-archimate-model-ggm-release` (stap 7) en ARCHITECTURE.md §6.5. Proefexport en roundtrip in Archi zijn gelukt.
- De redacteur gaf AKKOORD op de export (2026-12-19), met de schrijfwijze van de huidige groepen (*9 Interne organisatie*). Alles is gecommit; de redacteur importeert in blok 6.
- De definitieve bestanden staan in `export/` (`gemma-ggm.archimate`, `gemma-ggm-bedrijfsobjecten.archimate`, `rapport-gemma-ggm.md`), gemaakt tegen `.git/temp.archimate` van de Archi-repositories `gemma-ggm-archi-repository` (GGM-repository, branch develop) en `gemma-archi-repository` (GEMMA). Gecommit als `export`. Maak de bestanden opnieuw als de repositories wijzigen: kopieer die twee `temp.archimate` en run `uv run python tools/gemma_ggm_export.py --target <kopie GEMMA-GGM> --target-gemma <kopie GEMMA>`.

## Volgende klus: blok 5, de GEMMA Online-pagina's

Zie de tabel *Blokken en werkwijze* in het plan: *Modelleren bedrijfsobjecten en GGM* en *Koppeling met GGM* herschrijven via `wiki-sync-edit` in `wikis/gemma-online`, valideren en een publicatievoorstel doen; de redacteur geeft AKKOORD op publiceren. Eerst de twee pagina's, de specificatie, het GEMMA-GGM-model en de entiteitendekking als bron opnemen met `wiki-ingest`.

## Andere open klussen

- Blok 6 (import door de redacteur, stap voor stap, de AI controleert): het plan noemt de stappen.
- De beoordeling van Graf herzien (GGM 3.0.0 heeft *Graf* uit IMBOR 2025, als specialisatie van *Straatmeubilair*; raakt terugmelding 3). Denkniveau hoog, skill `gemma-archimate-model-update`.
- [plannen/2026-10-18-afleidbare-indeling.md](plannen/2026-10-18-afleidbare-indeling.md), hoofdstuk 5, stap 1 tot en met 7. Denkniveau middel.

## Modeladvies

Blok 5 is herschrijven en valideren van twee pagina's: denkniveau middel. Begin een nieuwe Sessie, ná het akkoord en de commits van blok 4.

## Startprompt

```text
Lees wikis/gemma-archimate-model/handoff.md en het plan plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md. Voer blok 5 uit: de GEMMA Online-pagina's Modelleren bedrijfsobjecten en GGM en Koppeling met GGM herschrijven via wiki-sync-edit, met wiki-ingest van de bronnen; de besluiten van de redacteur in het plan gelden en worden niet opnieuw gevraagd. Publiceren alleen na AKKOORD.
```
