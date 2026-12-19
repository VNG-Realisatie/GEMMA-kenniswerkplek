# Handoff

Overdracht naar de volgende Sessie (2026-12-19). Wordt bij elke overdracht overschreven. De regels staan in AGENTS.md en de skills; dit bestand verwijst naar de commits, het plan en de todo.

## GGM 3.0.0 als GEMMA-GGM-model: blok 3b klaar, volgende blok 3c

- Plan: [plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md](plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md), sectie *Stand na blok 3b*.
- Blok 3b is af: `afleiden` volgt besluit 1 (herzien), `relatienamen.yaml` heeft per data-object een type, niets open, `check --export` is schoon. `Afleiding.relaties()` geeft alle BO-relaties voor de export in blok 4.

## Volgende klus: blok 3c, de teksten

1. `bo_definitie` (en zo nodig `bo_naam`) in `markering.yaml` volgens besluit 3 (herzien): wiki-element, dan GEMMA-tekst, dan een verbetering van de GGM-tekst door de AI, dan de GGM-tekst. Schema, `check` en de pagina aanpassen.
2. De 4 afwijkende namen (waaronder de tikfouten Nertwerkcomponent en Perkeerzone) en 33 afwijkende definities uit *Stand in blok 3* beoordelen; een inhoudelijk afwijkende, foute GEMMA-tekst wordt een GEMMA-terugmelding.
3. Indiener (VTH en Griffie) en Declaratie (Jeugd/Wmo en HR): verschillende begrippen met dezelfde GGM-definitie, elk een eigen definitie.
4. Twijfel in één bundel, `check`, tests en `llmwiki lint`, AKKOORD, commit met prefix `add`.

## Andere open klussen

- De beoordeling van Graf herzien (GGM 3.0.0 heeft *Graf* uit IMBOR 2025, als specialisatie van *Straatmeubilair*; raakt terugmelding 3). Denkniveau hoog, skill `gemma-archimate-model-update`.
- [plannen/2026-10-18-afleidbare-indeling.md](plannen/2026-10-18-afleidbare-indeling.md), hoofdstuk 5, stap 1 tot en met 7. Denkniveau middel.

## Modeladvies

Blok 3c is tekst- en oordeelswerk over ongeveer 320 BO's, waarvan het meeste licht: denkniveau hoog. Begin een nieuwe Sessie.

## Startprompt

```text
Lees wikis/gemma-archimate-model/handoff.md en het plan plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md. Voer blok 3c uit: naam en definitie van elk BO volgens het herziene besluit 3, met bo_definitie in het register, GEMMA-terugmeldingen bij een afwijkende foute GEMMA-tekst, en twijfel in één bundel met meerkeuzeopties; de besluiten van de redacteur in het plan en de registers gelden en worden niet opnieuw gevraagd. Commit na AKKOORD met prefix add en commit-check.
```
