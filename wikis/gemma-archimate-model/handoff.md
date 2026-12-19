# Handoff

Overdracht naar de volgende Sessie (2026-12-19). Wordt bij elke overdracht overschreven. De regels staan in AGENTS.md en de skills; dit bestand verwijst naar de commits, het plan en de todo.

## GGM 3.0.0 als GEMMA-GGM-model: blok 3a klaar, volgende blok 3b

- Plan: [plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md](plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md), sectie *Stand na blok 3a*.
- Blok 3a is af: de markering volgt besluit 2 (herzien) met `type` en `variant_van`, niets open, 317 BO's. Script, schema en tests zijn aangepast.
- De relaties en `relatienamen.yaml` volgen nog de oude regels van besluit 1.

## Volgende klus: blok 3b, de relaties herzien

1. `tools/gemma_ggm.py afleiden` volgens besluit 1 (herzien): Overerving, Opgaan via een keten, het type van de relatie, geen beperking per paar, self loops, en het relatietype per data-object uit het `type` van de markering.
2. De AI beoordeelt per data-object Opgaan, Schakel of Gedeeld in het register; twijfel in één bundel met meerkeuzeopties.
3. `check`, tests en `llmwiki lint`, AKKOORD, commit met prefix `add`. Daarna blok 3c (teksten) in een nieuwe Sessie.

## Andere open klussen

- De beoordeling van Graf herzien (GGM 3.0.0 heeft *Graf* uit IMBOR 2025, als specialisatie van *Straatmeubilair*; raakt terugmelding 3). Denkniveau hoog, skill `gemma-archimate-model-update`.
- [plannen/2026-10-18-afleidbare-indeling.md](plannen/2026-10-18-afleidbare-indeling.md), hoofdstuk 5, stap 1 tot en met 7. Denkniveau middel.

## Modeladvies

Blok 3b is oordeelswerk over ongeveer 140 data-objecten: denkniveau hoog. Begin een nieuwe Sessie.

## Startprompt

```text
Lees wikis/gemma-archimate-model/handoff.md en het plan plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md. Voer blok 3b uit: de relaties herzien volgens het herziene besluit 1, met het type uit de markering, en twijfel in één bundel met meerkeuzeopties voorleggen; de besluiten van de redacteur in het plan en de registers gelden en worden niet opnieuw gevraagd. Commit na AKKOORD met prefix add en commit-check.
```
