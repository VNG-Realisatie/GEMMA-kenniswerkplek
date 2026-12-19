# Handoff

Overdracht naar de volgende Sessie (2026-12-19). Wordt bij elke overdracht overschreven. De regels staan in AGENTS.md en de skills; dit bestand verwijst naar de commits, het plan en de todo.

## GGM 3.0.0 als GEMMA-GGM-model: blok 3c klaar, volgende blok 4

- Plan: [plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md](plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md), sectie *Stand na blok 3c*.
- Blok 3c is af: elk BO heeft `tekst_uit` in `markering.yaml`, met `bo_naam` en `bo_definitie` als ze afwijken van het GGM. Niets staat open en `check --export` is schoon. De drie registers zijn klaar voor de export.

## Volgende klus: blok 4, de export

Zie de tabel *Blokken en werkwijze* in het plan: conventie versie 2 in de gedeelde skill (eerst `SPEC.md`), `tools/gemma_ggm_export.py` op de gedeelde export-skill (naam en definitie uit `bo_naam`/`bo_definitie`, de GGM-tekst in `GGM-naam`/`GGM-definitie` als die afwijkt, `wiki-gemma-ggm tekst uit` uit `tekst_uit`), de referentieregel in `archimate_export.py`, skill `gemma-archimate-model-ggm-release` uitbreiden, ARCHITECTURE.md §6.5. Akkoord van de redacteur op de export; commits `rules`/`tools`/`export`.

## Andere open klussen

- De beoordeling van Graf herzien (GGM 3.0.0 heeft *Graf* uit IMBOR 2025, als specialisatie van *Straatmeubilair*; raakt terugmelding 3). Denkniveau hoog, skill `gemma-archimate-model-update`.
- [plannen/2026-10-18-afleidbare-indeling.md](plannen/2026-10-18-afleidbare-indeling.md), hoofdstuk 5, stap 1 tot en met 7. Denkniveau middel.

## Modeladvies

Blok 4 is vooral codewerk met tests en een roundtrip in Archi: denkniveau middel. Begin een nieuwe Sessie.

## Startprompt

```text
Lees wikis/gemma-archimate-model/handoff.md en het plan plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md. Voer blok 4 uit: conventie versie 2 in de gedeelde export-skill, tools/gemma_ggm_export.py met naam en definitie uit markering.yaml (besluit 3), de referentieregel, de skill gemma-archimate-model-ggm-release en ARCHITECTURE.md §6.5; de besluiten van de redacteur in het plan en de registers gelden en worden niet opnieuw gevraagd. Commit na akkoord op de export, met de prefixen uit AGENTS.md en commit-check.
```
